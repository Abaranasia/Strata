"""Spectral-peak analysis and resonator-bank rendering (throwaway prototype)."""
from dataclasses import dataclass

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import minimum_filter1d, uniform_filter1d
from scipy.signal import find_peaks, lfilter, welch

FMIN, FMAX = 50.0, 8000.0
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
SCALES = {
    "minor_pentatonic": [0, 3, 5, 7, 10],
    "major_pentatonic": [0, 2, 4, 7, 9],
    "minor": [0, 2, 3, 5, 7, 8, 10],
    "major": [0, 2, 4, 5, 7, 9, 11],
    "dorian": [0, 2, 3, 5, 7, 9, 10],
    "chromatic": list(range(12)),
}


@dataclass(frozen=True)
class Mode:
    freq: float
    strength: float  # dB above the smoothed spectral floor


# ---------------------------------------------------------------- analysis

def spectrum(x, sr, nperseg=32768):
    """Welch power spectrum averaged over channels (no mono sum, no cancellation)."""
    x = np.atleast_2d(np.asarray(x, dtype=float).T)
    f, p = welch(x, sr, nperseg=min(nperseg, x.shape[1]), axis=1)
    return f, 10 * np.log10(p.mean(axis=0) + 1e-20)


def spectral_floor(f, db, half_octaves=1 / 3, min_bins=31):
    """Running median with a window that is constant in octaves."""
    ratio = 2.0 ** half_octaves
    lo = np.searchsorted(f, f / ratio)
    hi = np.searchsorted(f, f * ratio)
    floor = np.empty_like(db)
    for i in range(db.size):
        a = max(0, min(lo[i], i - min_bins // 2))
        b = max(hi[i], i + min_bins // 2 + 1)
        floor[i] = np.median(db[a:b])
    return floor


def find_modes(x, sr, n_modes=40, min_spacing=0.6, fmin=FMIN, fmax=FMAX):
    """Strongest peaks above the floor, at least `min_spacing` semitones apart."""
    f, db = spectrum(x, sr)
    keep = f <= fmax * 1.6
    f, db = f[keep], db[keep]
    prom = db - spectral_floor(f, db)
    idx, _ = find_peaks(prom)
    chosen = []
    for i in idx[np.argsort(-prom[idx], kind="stable")]:
        a, b, c = db[i - 1], db[i], db[i + 1]
        curve = a - 2 * b + c
        shift = 0.5 * (a - c) / curve if curve < 0 else 0.0
        freq = (i + float(np.clip(shift, -0.5, 0.5))) * (f[1] - f[0])
        if not fmin <= freq <= fmax:
            continue
        if any(abs(12 * np.log2(freq / m.freq)) < min_spacing for m in chosen):
            continue
        chosen.append(Mode(float(freq), float(prom[i])))
        if len(chosen) == n_modes:
            break
    return chosen


def pick_excerpt(levels_db, block_s, length_s):
    """Start time of the steadiest, most typical window (avoids loud transients)."""
    n = max(1, int(round(length_s / block_s)))
    if n >= len(levels_db):
        return 0.0
    typical = np.median(levels_db)
    windows = np.lib.stride_tricks.sliding_window_view(levels_db, n)
    med = np.median(windows, axis=1)
    score = (windows.max(axis=1) - med) + 0.5 * np.abs(med - typical)
    return float(np.argmin(score) * block_s)


# ---------------------------------------------------------------- tuning

def snap(freq, root="D", scale="minor_pentatonic"):
    """Nearest equal-tempered scale note (A4 = 440 Hz)."""
    allowed = {(NOTES.index(root.upper()) + s) % 12 for s in SCALES[scale]}
    midi = 69 + 12 * np.log2(freq / 440)
    near = [m for m in range(int(midi) - 7, int(midi) + 8) if m % 12 in allowed]
    note = min(near, key=lambda m: abs(m - midi))
    return 440 * 2 ** ((note - 69) / 12), f"{NOTES[note % 12]}{note // 12 - 1}"


def snap_modes(modes, root="D", scale="minor_pentatonic"):
    """Snap all modes; peaks landing on one note merge into the strongest."""
    best = {}
    for m in modes:
        f, _ = snap(m.freq, root, scale)
        best[f] = max(best.get(f, -np.inf), m.strength)
    return [Mode(f, s) for f, s in sorted(best.items(), key=lambda kv: -kv[1])]


def random_modes(modes, seed, same_octaves=False, min_spacing=0.6):
    """Control: random frequencies, identical strengths.

    same_octaves=True keeps the number of modes per octave (same brightness)
    and only scrambles the exact pitches.
    """
    rng = np.random.default_rng([seed, 101, int(same_octaves)])
    out = []
    for m in modes:
        lo, hi = FMIN, FMAX
        if same_octaves:
            lo = FMIN * 2 ** np.floor(np.log2(m.freq / FMIN))
            hi = min(lo * 2, FMAX)
        for _ in range(1000):
            f = float(np.exp(rng.uniform(np.log(lo), np.log(hi))))
            if all(abs(12 * np.log2(f / o.freq)) >= min_spacing for o in out):
                break
        out.append(Mode(f, m.strength))
    return out


def scale_notes(root, scale, octave, fmax):
    """Scale notes (Hz) in one analysis octave, FMIN * 2**octave upwards."""
    lo, hi = FMIN * 2**octave, FMIN * 2 ** (octave + 1)
    allowed = {(NOTES.index(root.upper()) + s) % 12 for s in SCALES[scale]}
    freqs = (440 * 2 ** ((m - 69) / 12) for m in range(0, 140) if m % 12 in allowed)
    return [f for f in freqs if lo <= f < hi and f <= fmax + 1e-6]


def scale_random_modes(modes, seed, root="D", scale="minor_pentatonic", least_shared=False):
    """Control for a snapped bank: only the note choice changes.

    Mode i keeps its strength (so its gain, pan and drift) and its octave, and
    gets a random scale note from that octave, without repeats.
    least_shared=True takes notes the bank does not use first.
    """
    rng = np.random.default_rng([seed, 202, int(least_shared)])
    octaves = [int(np.floor(np.log2(m.freq / FMIN))) for m in modes]
    fmax = max(FMAX, max(m.freq for m in modes))
    used = {round(m.freq, 3) for m in modes}
    out = list(modes)
    for k in sorted(set(octaves)):
        slots = [i for i, o in enumerate(octaves) if o == k]
        pool = [float(f) for f in rng.permutation(scale_notes(root, scale, k, fmax))]
        if least_shared:
            pool.sort(key=lambda f: round(f, 3) in used)  # stable: stays random
        # shuffle again so the unused notes do not favour the first (strongest) slots
        for i, f in zip(slots, rng.permutation(pool[: len(slots)])):
            out[i] = Mode(float(f), modes[i].strength)
    return out


def note_overlap(bank, control):
    """(number of shared notes, share of the control's gain that sits on them)."""
    notes = {round(m.freq, 3) for m in bank}
    top = max(m.strength for m in control)
    gains = np.array([10 ** (np.clip(m.strength - top, -18, 0) / 20) for m in control])
    shared = np.array([round(m.freq, 3) in notes for m in control])
    return int(shared.sum()), float(gains[shared].sum() / gains.sum())


def match_fraction(a, b, tol_cents=25.0):
    """Fraction of frequencies in `a` with a one-to-one partner in `b`."""
    left = sorted(b)
    hits = 0
    for f in sorted(a):
        for i, g in enumerate(left):
            if abs(1200 * np.log2(f / g)) <= tol_cents:
                hits += 1
                del left[i]
                break
    return hits / len(a) if a else 0.0


# ---------------------------------------------------------------- synthesis

def resonator_coeffs(freq, t60, sr):
    """Two-pole resonator, zeros at DC and Nyquist, gain 1 at `freq`, -60 dB in t60 s."""
    r = np.exp(np.log(1e-3) / (t60 * sr))
    w = 2 * np.pi * freq / sr
    # pole angle chosen so the magnitude peak sits exactly on `freq`
    cos_theta = np.clip(np.cos(w) * (1 + r * r) / (2 * r), -1, 1)
    a = np.array([1.0, -2 * r * cos_theta, r * r])
    b = np.array([1.0, 0.0, -1.0])
    z = np.exp(-1j * w * np.arange(3))
    return b / abs(np.dot(b, z) / np.dot(a, z)), a


def drift(n, sr, rng, depth_db, period_s=3.0):
    """Smooth random gain curve, +/- depth_db."""
    points = int(n / sr / period_s) + 3
    t = (np.arange(points) - rng.uniform(0, 1)) * period_s
    curve = PchipInterpolator(t, rng.uniform(-depth_db, depth_db, points))
    hop = 256
    grid = np.arange(0, n + hop, hop)
    return 10 ** (np.interp(np.arange(n), grid, curve(grid / sr)) / 20)


def noise_excitation(n, sr, seed):
    """Stereo pink noise through a slowly wandering one-pole low-pass."""
    out = np.empty((n, 2))
    for ch in range(2):
        rng = np.random.default_rng([seed, 7, ch])
        spec = np.fft.rfft(rng.standard_normal(n))
        f = np.fft.rfftfreq(n, 1 / sr)
        spec /= np.sqrt(np.maximum(f, 20.0))
        x = np.fft.irfft(spec, n)
        x /= np.sqrt(np.mean(x**2))
        block = 512
        points = int(n / sr / 2.5) + 3
        log_cut = PchipInterpolator(
            np.arange(points) * 2.5, rng.uniform(np.log(1200), np.log(12000), points)
        )
        zi = np.zeros(1)
        for s in range(0, n, block):
            p = np.exp(-2 * np.pi * np.exp(log_cut(s / sr)) / sr)
            out[s : s + block, ch], zi = lfilter([1 - p], [1, -p], x[s : s + block], zi=zi)
        out[:, ch] *= drift(n, sr, rng, 4.0)
    return out


def t60_for(freq, decay, tilt):
    """Decay time of a mode: `decay` at 500 Hz, shorter above, longer below."""
    return decay * float(np.clip((freq / 500.0) ** -tilt, 0.35, 2.0))


def render_bank(excitation, sr, modes, decay, seed, tilt=0.3, drift_db=6.0):
    """Run a stereo excitation through the parallel bank."""
    n = excitation.shape[0]
    out = np.zeros((n, 2))
    top = max(m.strength for m in modes)
    for i, m in enumerate(modes):
        rng = np.random.default_rng([seed, 31, i])
        b, a = resonator_coeffs(m.freq, t60_for(m.freq, decay, tilt), sr)
        gain = 10 ** (np.clip(m.strength - top, -18, 0) / 20)
        angle = (rng.uniform(-0.8, 0.8) + 1) * np.pi / 4
        pan = (np.cos(angle), np.sin(angle))
        env = gain * drift(n, sr, rng, drift_db)
        for ch in range(2):
            out[:, ch] += pan[ch] * env * lfilter(b, a, excitation[:, ch])
    return out


# ---------------------------------------------------------------- output

def rms_db(x):
    return float(10 * np.log10(np.mean(np.square(x)) + 1e-20))


def limit(x, sr, ceiling):
    """Look-ahead peak limiter; the gain average never exceeds the required gain."""
    peak = np.max(np.abs(x), axis=1)
    need = np.minimum(1.0, ceiling / np.maximum(peak, 1e-12))
    w = int(0.005 * sr) | 1
    gain = uniform_filter1d(minimum_filter1d(need, 2 * w + 1), w)
    return np.clip(x * gain[:, None], -ceiling, ceiling)


def loudness_match(x, sr, target_db=-23.0, ceiling_db=-1.0):
    """Scale to a target RMS with limited peaks."""
    ceiling = 10 ** (ceiling_db / 20)
    gain = 10 ** ((target_db - rms_db(x)) / 20)
    for _ in range(12):
        y = limit(x * gain, sr, ceiling)
        gain *= 10 ** ((target_db - rms_db(y)) / 20)
    return y
