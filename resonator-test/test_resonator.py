import numpy as np
import pytest

import resonator as rz

SR = 48000


def cents(a, b):
    return 1200 * np.log2(a / b)


def synth(freqs, seconds=12.0, noise=0.05, seed=1):
    rng = np.random.default_rng(seed)
    t = np.arange(int(seconds * SR)) / SR
    x = noise * rng.standard_normal(t.size)
    for f in freqs:
        x += 0.1 * np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28))
    return np.stack([x, x], axis=1)


def test_known_sines_in_noise_are_recovered():
    freqs = [73.4, 220.0, 587.3, 1234.0, 3150.0, 6500.0]
    peaks = rz.find_modes(synth(freqs), SR, n_modes=len(freqs))
    found = sorted(p.freq for p in peaks)
    assert len(found) == len(freqs)
    for got, want in zip(found, freqs):
        assert abs(cents(got, want)) < 10


def test_low_rumble_does_not_win_over_a_narrow_peak():
    rng = np.random.default_rng(2)
    x = synth([2000.0], noise=0.01)
    brown = np.cumsum(rng.standard_normal(x.shape[0]))
    brown -= np.linspace(brown[0], brown[-1], brown.size)
    x += (0.5 * brown / np.abs(brown).max())[:, None]
    best = rz.find_modes(x, SR, n_modes=8)[0]
    assert abs(cents(best.freq, 2000.0)) < 10


def test_modes_respect_minimum_spacing_and_range():
    peaks = rz.find_modes(synth([], noise=0.2), SR, n_modes=40, min_spacing=0.7)
    f = np.sort([p.freq for p in peaks])
    assert len(f) == 40
    assert f[0] >= 50 and f[-1] <= 8000
    assert np.min(12 * np.log2(f[1:] / f[:-1])) >= 0.7 - 1e-9


@pytest.mark.parametrize(
    "freq, want, name",
    [
        (440.0, 440.0, "A4"),
        (150.0, 146.832, "D3"),
        (167.0, 174.614, "F3"),  # E is not in D minor pentatonic
        (270.0, 261.626, "C4"),
    ],
)
def test_snap_to_d_minor_pentatonic(freq, want, name):
    got, note = rz.snap(freq, "D", "minor_pentatonic")
    assert got == pytest.approx(want, abs=0.01)
    assert note == name


def test_snapped_duplicates_are_merged_keeping_the_strongest():
    modes = [rz.Mode(438.0, 10.0), rz.Mode(445.0, 20.0), rz.Mode(880.0, 5.0)]
    out = rz.snap_modes(modes, "D", "minor_pentatonic")
    assert [(round(m.freq), m.strength) for m in out] == [(440, 20.0), (880, 5.0)]


@pytest.mark.parametrize("freq", [50.0, 440.0, 8000.0])
@pytest.mark.parametrize("t60", [0.1, 2.0, 12.0])
def test_resonator_is_stable_and_rings_at_frequency(freq, t60):
    b, a = rz.resonator_coeffs(freq, t60, SR)
    assert np.max(np.abs(np.roots(a))) < 1.0
    impulse = np.zeros(int(SR * max(t60, 1.0)))
    impulse[0] = 1
    y = rz.lfilter(b, a, impulse)
    assert np.all(np.isfinite(y))
    spec = np.abs(np.fft.rfft(y, 1 << 20))
    peak = np.argmax(spec) * SR / (1 << 20)
    assert abs(cents(peak, freq)) < 15
    # envelope is 60 dB down after t60 seconds
    w = int(0.05 * SR)
    end = int(t60 * SR)
    early = np.sqrt(np.mean(y[:w] ** 2))
    late = np.sqrt(np.mean(y[end - w : end] ** 2))
    expected = -60 * (end - w) / end
    assert 20 * np.log10(late / early) == pytest.approx(expected, abs=4)


def test_resonator_peak_gain_is_unity():
    b, a = rz.resonator_coeffs(1000.0, 1.0, SR)
    z = np.exp(-2j * np.pi * 1000.0 / SR)
    h = np.polyval(b[::-1], z) / np.polyval(a[::-1], z)
    assert abs(h) == pytest.approx(1.0, abs=1e-6)


def test_render_is_deterministic_stereo_and_seed_dependent():
    modes = [rz.Mode(220.0, 12.0), rz.Mode(1000.0, 6.0)]
    exc = rz.noise_excitation(SR * 2, SR, seed=3)
    assert np.array_equal(exc, rz.noise_excitation(SR * 2, SR, seed=3))
    a = rz.render_bank(exc, SR, modes, decay=1.0, seed=3)
    assert a.shape == (SR * 2, 2)
    assert np.array_equal(a, rz.render_bank(exc, SR, modes, decay=1.0, seed=3))
    assert not np.array_equal(a, rz.render_bank(exc, SR, modes, decay=1.0, seed=4))
    assert not np.array_equal(a[:, 0], a[:, 1])


def test_random_controls_keep_strengths_and_respect_constraints():
    modes = [rz.Mode(f, s) for f, s in [(60, 9), (70, 8), (900, 7), (4000, 6)]]
    anywhere = rz.random_modes(modes, seed=5)
    assert sorted(m.strength for m in anywhere) == [6, 7, 8, 9]
    assert all(50 <= m.freq <= 8000 for m in anywhere)
    same = rz.random_modes(modes, seed=5, same_octaves=True)
    assert [int(np.log2(m.freq / 50)) for m in same] == [0, 0, 4, 6]
    assert [m.freq for m in same] != [m.freq for m in modes]


def test_loudness_match_hits_rms_without_clipping():
    x = 0.01 * np.random.default_rng(0).standard_normal((SR * 3, 2))
    x[1000] = 1.0  # one huge transient
    y = rz.loudness_match(x, SR, target_db=-23, ceiling_db=-1)
    assert 20 * np.log10(np.sqrt(np.mean(y**2))) == pytest.approx(-23, abs=0.2)
    assert np.max(np.abs(y)) <= 10 ** (-1 / 20) + 1e-12


def test_auto_excerpt_avoids_loud_transient():
    levels = np.full(120, -40.0)  # one value per 0.5 s
    levels[10] = -10.0
    levels[60:] += np.where(np.arange(60) % 7 == 0, 8.0, 0.0)
    start = rz.pick_excerpt(levels, block_s=0.5, length_s=10.0)
    assert 5.5 <= start <= 20.0


def test_match_fraction():
    a = [100.0, 200.0, 400.0]
    b = [100.5, 300.0, 401.0]
    assert rz.match_fraction(a, b, tol_cents=25) == pytest.approx(2 / 3)


def scale_bank():
    notes = [146.83, 174.61, 220.0, 440.0, 1174.66, 1396.91, 7040.0, 8372.02]
    return [rz.Mode(f, 20.0 - i) for i, f in enumerate(notes)]


def octave(f):
    return int(np.floor(np.log2(f / 50)))


@pytest.mark.parametrize("least_shared", [False, True])
def test_scale_control_changes_only_the_note_choice(least_shared):
    bank = scale_bank()
    out = rz.scale_random_modes(bank, 1, "D", "minor_pentatonic", least_shared)
    # same order, gains and octave for every mode, so pan/drift/gain line up by index
    assert [m.strength for m in out] == [m.strength for m in bank]
    assert [octave(m.freq) for m in out] == [octave(m.freq) for m in bank]
    assert len({round(m.freq, 2) for m in out}) == len(bank)
    for m in out:
        assert rz.snap(m.freq, "D", "minor_pentatonic")[0] == pytest.approx(m.freq)
    assert out == rz.scale_random_modes(bank, 1, "D", "minor_pentatonic", least_shared)
    assert out != rz.scale_random_modes(bank, 2, "D", "minor_pentatonic", least_shared)


def test_least_shared_control_reuses_a_note_only_when_the_octave_is_full():
    # 100-200 Hz holds five D minor pentatonic notes; four are used here
    bank = [rz.Mode(rz.snap(f)[0], 1.0) for f in [110.0, 130.8, 146.8, 174.6]]
    out = rz.scale_random_modes(bank, 3, "D", "minor_pentatonic", least_shared=True)
    assert rz.note_overlap(bank, out)[0] == 3  # 2 * 4 - 5


def test_note_overlap_counts_notes_and_gain_share():
    a = [rz.Mode(220.0, 0.0), rz.Mode(440.0, -20.0)]
    b = [rz.Mode(220.0, -20.0), rz.Mode(880.0, 0.0)]  # -20 dB renders as the -18 dB clip
    g = 10 ** (-18 / 20)
    shared, gain_share = rz.note_overlap(a, b)
    assert shared == 1
    assert gain_share == pytest.approx(g / (1 + g))  # gain of b sitting on shared notes
