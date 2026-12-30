# Resonator test (throwaway)

Question: if a resonator bank is tuned from the spectral peaks of a field recording, does it sound like a place, or like a ringing filter?

## Run

From this folder (Git Bash):

```bash
./.venv/Scripts/python.exe -I render.py                          # everything, about 3 minutes
./.venv/Scripts/python.exe -I render.py --only forest --start 900
./.venv/Scripts/python.exe -I render.py --only wind --decay 0.3 --out renders_short
./.venv/Scripts/python.exe -I -m pytest -q -p no:cacheprovider   # tests
```

Options: `--start` (needs `--only`), `--duration`, `--seconds`, `--decay`, `--decay-tilt`, `--modes`, `--root`, `--scale`, `--seed`, `--level`, `--out`. A run overwrites files with the same name, so use `--out` to keep a previous take.

To rebuild the venv: `python -m venv .venv`, then `./.venv/Scripts/python.exe -m pip install numpy scipy soundfile pytest`.

## Files in `renders/<recording>/`

| File | Excitation | Tuning |
|---|---|---|
| `00_source_excerpt` | (the recording itself) | none |
| `01_noise_raw` | pink noise | peaks as measured |
| `02_noise_snapped_D_minor_pent` | pink noise | peaks moved to the scale |
| `03_noise_CONTROL_random` | pink noise | random, 50 Hz to 8 kHz |
| `04_noise_CONTROL_random_same_octaves` | pink noise | random, same number of modes per octave as 01 |
| `05` to `08_self_...` | the recording | same four tunings, same order |
| `02b_noise_CONTROL_scale_random` | pink noise | random notes of the same scale, control for 02 |
| `02c_noise_CONTROL_scale_leastshared` | pink noise | same, avoiding 02's notes where the octave allows |
| `06b`, `06c` (`_self_`) | the recording | same two controls for 06 |
| `peaks_report.txt` | | frequencies, strengths, notes, reliability figures |

All files are 24-bit and matched to -23 dBFS RMS. RMS is not perceived loudness, so bright files can still seem louder.

## Does the recording matter for 02?

Compare **02 with 02c** first, then 02 with 02b, ideally blind. Then 06 with 06c and 06b.

Each control has the same number of modes as 02, the same number per octave, and the same list of gains: mode *i* keeps its gain, pan, drift and octave, and only its note changes. Excitation, decay rule and loudness matching are the same. (Decay depends slightly on pitch, so it follows the new note.)

The scale has only about five notes per octave, so a random control repeats many of 02's notes. `peaks_report.txt` says how many. The more notes shared, the less a "they sound alike" result tells you.

## What to listen for

1. **01 against 04.** This is the fair test: same brightness, only the exact pitches differ. If you cannot tell them apart blind, the analysis is not adding anything. 03 also differs in brightness, so it is easier to tell apart.
2. Then **05 against 08**, the same test with the recording as the exciter.
3. Does the result suggest the place in 00, or just a set of held tones?
4. 01 against 02: does snapping help it play as an instrument, and what is lost?
5. In the self files, separate what comes from the recording (rhythm, birds, gusts) from what the tuning adds. The recording may carry the sense of place by itself, even through the random bank.

Read `peaks_report.txt` first: for some recordings the measured peaks are not reliable.
