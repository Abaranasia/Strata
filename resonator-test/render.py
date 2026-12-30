"""Render the resonator-bank listening test. See README.md."""
import argparse
import sys
from pathlib import Path

import numpy as np
import soundfile as sf



HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # so `python -I render.py` works
import resonator as rz  # noqa: E402
AUDIO = HERE.parent / "test-audio"
RECORDINGS = {
    "wind": "wind/*.mp3",
    "forest": "forest/*.mp3",
    "mars": "mars/filtered/*.wav",
}
BLOCK_S = 0.5


def levels(path):
    """RMS level (dB) of every half second of the file, read in blocks."""
    size = int(sf.info(path).samplerate * BLOCK_S)
    return np.array(
        [rz.rms_db(b) for b in sf.blocks(path, blocksize=size, always_2d=True) if len(b) == size]
    )


def read(path, start, seconds):
    sr = sf.info(path).samplerate
    x, _ = sf.read(path, start=int(start * sr), frames=int(seconds * sr), always_2d=True)
    return (x if x.shape[1] > 1 else np.repeat(x, 2, axis=1))[:, :2], sr


def loop_to(x, n, sr):
    """Repeat a short excerpt up to n samples with a 1 s equal-power crossfade."""
    fade = min(sr, len(x) // 4)
    ramp = np.sin(np.linspace(0, np.pi / 2, fade))[:, None]
    out = x
    while len(out) < n:
        joined = out[-fade:] * ramp[::-1] + x[:fade] * ramp
        out = np.concatenate([out[:-fade], joined, x[fade:]])
    return out[:n]


def write(path, y, sr, target_db):
    y = y.copy()
    fade = int(0.02 * sr)
    y[:fade] *= np.linspace(0, 1, fade)[:, None]
    y[-fade:] *= np.linspace(1, 0, fade)[:, None]
    sf.write(path, rz.loudness_match(y, sr, target_db), sr, subtype="PCM_24")


# ------------------------------------------------------------- diagnostics

def consistency(path, duration, args):
    """Do separate stretches of the same file give the same peaks?"""
    total = sf.info(path).duration
    if total >= 6 * args.seconds:
        count, length = 6, args.seconds
        starts = np.linspace(5, total - length - 5, count)
    else:
        count, length = 3, total / 3
        starts = np.arange(count) * length
    sets = []
    for s in starts:
        x, sr = read(path, s, length)
        sets.append([m.freq for m in rz.find_modes(x, sr, args.modes)])

    def shuffled(freqs, seed):
        modes = [rz.Mode(f, 0.0) for f in freqs]
        return [m.freq for m in rz.random_modes(modes, seed, same_octaves=True)]

    found, chance, found10, chance10 = [], [], [], []
    for i, a in enumerate(sets):
        for j, b in enumerate(sets):
            if i == j:
                continue
            fakes = [shuffled(b, 1000 * i + 10 * j + k) for k in range(20)]
            found.append(rz.match_fraction(a, b))
            chance.append(np.mean([rz.match_fraction(a, f) for f in fakes]))
            found10.append(rz.match_fraction(a[:10], b))
            chance10.append(np.mean([rz.match_fraction(a[:10], f) for f in fakes]))
    everywhere = [
        f for f in sets[0] if all(rz.match_fraction([f], other) == 1 for other in sets[1:])
    ]
    head = f"{count} excerpts of {length:.0f} s, starting at " + ", ".join(f"{s:.0f}s" for s in starts)
    return [
        head,
        f"all {args.modes} peaks shared between two excerpts (+/-25 cents): "
        f"{100 * np.mean(found):.0f}%  (chance with random pitches: {100 * np.mean(chance):.0f}%)",
        f"10 strongest peaks found again in another excerpt: "
        f"{100 * np.mean(found10):.0f}%  (chance: {100 * np.mean(chance10):.0f}%)",
        f"peaks of excerpt 1 present in ALL {count} excerpts: {len(everywhere)}: "
        + ", ".join(f"{f:.0f}" for f in sorted(everywhere)),
    ]


def noise_only_prominence(n, sr, args):
    """Strongest 'peak' that featureless noise of the same length produces."""
    x = rz.noise_excitation(n, sr, args.seed + 999)
    return rz.find_modes(x, sr, args.modes)[0].strength


def overlap_lines(snapped, controls, root, scale):
    """How different the same-scale controls really are from the snapped bank."""
    lines = ["", "same-scale controls against the snapped bank (same count, octaves and gains)"]
    for label, modes in controls:
        shared, gain = rz.note_overlap(snapped, modes)
        lines.append(
            f"{label}: {shared} of {len(modes)} notes shared "
            f"({100 * shared / len(modes):.0f}%), {100 * gain:.0f}% of its gain on shared notes"
        )
    fmax = max(rz.FMAX, max(m.freq for m in snapped))
    octaves = [int(np.floor(np.log2(m.freq / rz.FMIN))) for m in snapped]
    lines.append(
        "notes used / available per octave: "
        + ", ".join(
            f"{rz.FMIN * 2**k:.0f}Hz:{octaves.count(k)}/"
            f"{len(rz.scale_notes(root, scale, k, fmax))}"
            for k in sorted(set(octaves))
        )
    )
    return lines


def report(path, start, duration, sr, raw, snapped, args, controls):
    cents = []
    lines = [
        f"file: {path.name}",
        f"analysis excerpt: {start:.1f}s to {start + duration:.1f}s",
        f"scale: {args.root} {args.scale}",
        "",
        f"{'#':>3} {'Hz':>9} {'dB over floor':>14} {'note':>6} {'snapped Hz':>11} {'cents':>6}",
    ]
    for i, m in enumerate(raw, 1):
        f, note = rz.snap(m.freq, args.root, args.scale)
        cents.append(1200 * np.log2(f / m.freq))
        lines.append(
            f"{i:>3} {m.freq:>9.1f} {m.strength:>14.1f} {note:>6} {f:>11.1f} {cents[-1]:>+6.0f}"
        )
    floor = noise_only_prominence(int(duration * sr), sr, args)
    bands = [50, 100, 200, 400, 800, 1600, 3200, 8000]
    hist = np.histogram([m.freq for m in raw], bands)[0]
    facts = [
        "",
        f"raw modes: {len(raw)}; snapped modes after merging shared notes: {len(snapped)}",
        f"snapping moves peaks by {np.mean(np.abs(cents)):.0f} cents on average, "
        f"{np.max(np.abs(cents)):.0f} at most",
        f"peaks above the strongest peak of featureless noise ({floor:.1f} dB): "
        f"{sum(m.strength > floor for m in raw)} of {len(raw)}",
        "modes per band: "
        + ", ".join(f"{a}-{b}Hz:{c}" for a, b, c in zip(bands, bands[1:], hist)),
        "",
        "consistency across excerpts",
        *consistency(path, duration, args),
        *overlap_lines(snapped, controls, args.root, args.scale),
    ]
    return "\n".join(lines + facts) + "\n"


# ------------------------------------------------------------------- main

def process(name, path, args):
    total = sf.info(path).duration
    duration = min(args.duration or args.seconds, total)
    if args.start is not None:
        start = min(args.start, max(0.0, total - duration))
    else:
        start = rz.pick_excerpt(levels(path), BLOCK_S, duration)
    source, sr = read(path, start, duration)
    raw = rz.find_modes(source, sr, args.modes)
    snapped = rz.snap_modes(raw, args.root, args.scale)
    out = Path(args.out) / name
    out.mkdir(parents=True, exist_ok=True)

    controls = [
        (label, rz.scale_random_modes(snapped, args.seed, args.root, args.scale, least))
        for label, least in (("CONTROL_scale_random", False), ("CONTROL_scale_leastshared", True))
    ]
    text = report(path, start, duration, sr, raw, snapped, args, controls)
    (out / "peaks_report.txt").write_text(text, encoding="utf-8")
    print(f"=== {name} ===")
    print(text)

    write(out / "00_source_excerpt.wav", source, sr, args.level)

    short = "pent" if "pentatonic" in args.scale else args.scale
    banks = [
        ("raw", raw),
        (f"snapped_{args.root}_{args.scale.split('_')[0]}_{short}", snapped),
        ("CONTROL_random", rz.random_modes(raw, args.seed)),
        ("CONTROL_random_same_octaves", rz.random_modes(raw, args.seed, same_octaves=True)),
    ]
    n = int(args.seconds * sr)
    pre = int(min(args.decay, 4.0) * sr)  # warm-up, trimmed off afterwards
    looped = loop_to(source, n, sr)
    excitations = [
        ("noise", rz.noise_excitation(n + pre, sr, args.seed)),
        ("self", np.concatenate([looped[-pre:], looped])),
    ]
    def render(tag, exc_name, exc, bank_name, modes):
        y = rz.render_bank(exc, sr, modes, args.decay, args.seed, tilt=args.decay_tilt)
        write(out / f"{tag}_{exc_name}_{bank_name}.wav", y[pre:], sr, args.level)

    number = 1
    for exc_name, exc in excitations:
        snapped_number = number + 1
        for bank_name, modes in banks:
            render(f"{number:02d}", exc_name, exc, bank_name, modes)
            number += 1
        # lettered so they sort right after the snapped render they control
        for letter, (bank_name, modes) in zip("bc", controls):
            render(f"{snapped_number:02d}{letter}", exc_name, exc, bank_name, modes)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--only", choices=RECORDINGS, help="render one recording")
    p.add_argument("--start", type=float, help="excerpt start in seconds (needs --only)")
    p.add_argument("--duration", type=float, help="excerpt length (default: --seconds)")
    p.add_argument("--seconds", type=float, default=30.0, help="render length")
    p.add_argument("--decay", type=float, default=1.5, help="decay time (-60 dB) at 500 Hz, seconds")
    p.add_argument("--decay-tilt", type=float, default=0.3, help="0 = same decay for every mode")
    p.add_argument("--modes", type=int, default=40)
    p.add_argument("--root", default="D", type=str.upper, choices=rz.NOTES)
    p.add_argument("--scale", default="minor_pentatonic", choices=rz.SCALES)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--level", type=float, default=-23.0, help="target RMS in dBFS")
    p.add_argument("--out", default=HERE / "renders", help="output folder")
    args = p.parse_args()
    if args.start is not None and not args.only:
        p.error("--start needs --only")
    if args.duration is not None and args.duration <= 0:
        p.error("--duration must be positive")
    for name, pattern in RECORDINGS.items():
        if args.only in (None, name):
            found = sorted(AUDIO.glob(pattern))
            if not found:
                p.error(f"no audio found for {name}: {AUDIO / pattern}")
            process(name, found[0], args)


if __name__ == "__main__":
    main()
