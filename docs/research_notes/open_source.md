# Open-source generative ambient, soundscape and texture instruments (as of 29 Dec 2026)

## Which notable projects exist, and for each: URL, language, license, activity, design idea to borrow?

### Takeaway
The best MIT-licensed design and code source is the Mutable Instruments repo (Clouds, Rings, Marbles, and Beads firmware, apparently newly published in Oct 2026). Most complete synths and granulators (Surge XT, Vital, Cardinal, Argotlunar, Noctuary/Zodiacal) are GPL or AGPL, so for a closed-source product they are idea sources only.

"Last push" dates below come from the GitHub REST API (`https://api.github.com/repos/<owner>/<repo>`), queried 29 Dec 2026. A push date is not the same as a release date. API license values are GitHub's automatic detection.

### Cited Findings

**Mutable Instruments (Émilie Gillet): highest value**
- URL https://github.com/pichenettes/eurorack. C++. STM32F code is MIT, AVR code is GPL-3.0, hardware is CC-BY-SA-3.0. — [repo](https://github.com/pichenettes/eurorack)
- The file headers of `beads/beads.cc`, `marbles/marbles.cc`, `clouds/clouds.cc`, `rings/rings.cc` and `plaits/plaits.cc` each carry the MIT permission text. — [beads.cc](https://raw.githubusercontent.com/pichenettes/eurorack/master/beads/beads.cc), [marbles.cc](https://raw.githubusercontent.com/pichenettes/eurorack/master/marbles/marbles.cc)
- A `beads/` folder exists, with `dsp/` files including `granular_processor.h`, `grain.h`, `delay_granular_player.h`, `wavetable_grain.h`, `delay_clock.cc`, `randomized_parameter.h` and `trigger_generator.cc`. — [beads/dsp](https://github.com/pichenettes/eurorack/tree/master/beads/dsp)
- The only commit returned for `beads/` is dated 2026-10-11 ("Beads code/sch..."). The README says the Beads code is "provided as is, builds on a Desktop platform but not verified to build and run on a module." — [commits](https://github.com/pichenettes/eurorack/commits/master/beads), [README](https://raw.githubusercontent.com/pichenettes/eurorack/master/README.md)
- Borrow from Beads ([manual](https://pichenettes.github.io/mutable-instruments-documentation/modules/beads/manual/)):
  - Recording-buffer "quality" characters (cold digital, sunny tape, scorched cassette with wow and flutter).
  - Grain seeding modes: latched with density, clocked with divider/probability, and gated.
  - "Attenurandomizers": one knob that sets CV depth in one direction and randomization amount in the other, with peaky or uniform distributions.
  - Freeze; a delay/beat-slicer mode when size is infinite; built-in reverb; auto gain.
- Borrow from Marbles ([manual](https://pichenettes.github.io/mutable-instruments-documentation/modules/marbles/manual/)):
  - DEJA VU: a continuum from fresh randomness to a locked loop to jumps within the loop, with loop lengths 5/7/10/14.
  - SPREAD and BIAS to shape the probability distribution.
  - STEPS: goes from smooth to stepped to scale-quantized, removing the least-important notes until only the root remains.
  - Scales learned from played input.
  - Jittery gates that are all derived from one master clock, so they stay related.

**Surge XT and the sst libraries**
- https://github.com/surge-synthesizer/surge. GPL-3.0; C++ (GitHub labels it "C"). Last push 2026-12-29. — [repo](https://github.com/surge-synthesizer/surge), [API](https://api.github.com/repos/surge-synthesizer/surge)
- Its effects folder includes Nimbus, Resonator, Combulator, FrequencyShifter, FloatyDelay, BBDEnsemble, Reverb1, Reverb2, Convolution, Treemonster, plus `airwindows` and `chowdsp` folders. — [effects folder](https://github.com/surge-synthesizer/surge/tree/main/src/common/dsp/effects)
- `NimbusEffect.cpp` is GPL-3.0-or-later and includes `sst/effects/NimbusImpl.h`. — [source](https://raw.githubusercontent.com/surge-synthesizer/surge/main/src/common/dsp/effects/NimbusEffect.cpp)
- `sst-effects`, `sst-filters` and `sst-basic-blocks` are all detected as GPL-3.0, with last pushes 27, 20 and 29 Dec 2026. — [sst-effects API](https://api.github.com/repos/surge-synthesizer/sst-effects), [sst-filters API](https://api.github.com/repos/surge-synthesizer/sst-filters), [sst-basic-blocks API](https://api.github.com/repos/surge-synthesizer/sst-basic-blocks)
- Borrow: a reference architecture for wrapping third-party DSP (Clouds, Airwindows, chowdsp) behind one effect interface.

**Vital**
- https://github.com/mtytel/vital. C++, GPL-3.0; other licensing via licensing@vital.audio. The names "Vital" and "Tytel" may not be used; presets are under a separate non-redistributable license; no pull requests accepted. — [repo](https://github.com/mtytel/vital)
- Last push 2023-05-25. — [API](https://api.github.com/repos/mtytel/vital)

**Cardinal / VCV Rack**
- https://github.com/DISTRHO/Cardinal. C++, GPLv3+. All bundled modules must be GPLv3+ compatible; they include Audible Instruments (Mutable ports), Bogaudio, ChowDSP, Impromptu, Surge XT, Valley and Voxglitch. — [repo](https://github.com/DISTRHO/Cardinal)
- Last push 2026-12-26. — [API](https://api.github.com/repos/DISTRHO/Cardinal)
- VCV Rack (https://github.com/VCVRack/Rack): license not auto-detected; last push 2025-11-04. — [API](https://api.github.com/repos/VCVRack/Rack)

**Noctuary (JUCE drone-ambient synth): the closest open analogue to the target product**
- https://github.com/reneweller-coding/Noctuary. AGPL-3.0. Framework-free C++20 core with no allocation while rendering, plus a JUCE 9 shell; VST3, standalone, AU, LV2. 526 commits, 7 stars, latest release v2.14.0. — [repo](https://github.com/reneweller-coding/Noctuary)
- Last push 2026-12-26. — [API](https://api.github.com/repos/reneweller-coding/Noctuary)
- Borrow ([README](https://raw.githubusercontent.com/reneweller-coding/Noctuary/master/README.md)):
  - A "Cluster Brain" conductor that holds notes for minutes, places them on near and far planes, detects key drift, uses a self-exciting event clock and tunes each new note pure against what is sounding.
  - One "distance" parameter driving brightness, level, dryness, presence, interaural delay and reverb.
  - Presets rendered offline, measured by nine descriptors, then used for level matching and a 2-D preset map with blending.
  - "Journeys": timed, crossfaded preset sequences and a whole-night director.
  - Three reverb tiers (near room, 8-line far FDN, morphing convolution).
  - Deliberately no compressor or limiter.
- The README gives 15,616 presets, while the repo description says 14,592. — [README](https://raw.githubusercontent.com/reneweller-coding/Noctuary/master/README.md), [repo](https://github.com/reneweller-coding/Noctuary)

**Zodiacal (same author)**
- https://github.com/reneweller-coding/Zodiacal. AGPL-3.0, C++20, JUCE VST3 + standalone; requires Windows and an NVIDIA RTX GPU plus a roughly 100 GB sample library (2 GB starter). Last push 2026-12-26; 0 stars. — [repo](https://github.com/reneweller-coding/Zodiacal), [API](https://api.github.com/repos/reneweller-coding/Zodiacal)
- Borrow: chord-aware grain selection (each grain is picked for pitch-class fit, brightness and noisiness with minimal transposition); presets levelled to -16.8 LUFS; "journeys" that glide between presets and corpora. — [repo](https://github.com/reneweller-coding/Zodiacal)

**Argotlunar**
- https://github.com/mourednik/argotlunar. C++/JUCE (2013 snapshot), GPL-2.0, VST/AU granulator. Borrow: per-grain parameters and feedback. — [README](https://raw.githubusercontent.com/mourednik/argotlunar/master/README.md)
- Last push 2023-01-10. — [API](https://api.github.com/repos/mourednik/argotlunar)

**Emergence (Daniel Gergely)**
- No public source found. It is sold on itch.io (minimum $20), VST3/AU. Treat it as commercial, not open source. — [itch.io](https://daniel-gergely.itch.io/emergence1)

**Cecilia5 / pyo**
- https://github.com/belangeo/cecilia5. Python 3.11+, pyo engine, wxPython GUI. Borrow: DSP modules declare their own GUI (grapher, sliders, toggles, menus) with a simple syntax. — [repo](https://github.com/belangeo/cecilia5)
- Last push 2026-11-11; no license auto-detected. — [API](https://api.github.com/repos/belangeo/cecilia5)
- pyo (https://github.com/belangeo/pyo) is LGPL-3.0; last push 2026-12-16. — [API](https://api.github.com/repos/belangeo/pyo)

**SuperCollider / norns**
- SuperCollider: GPL-3.0, C++, last push 2026-12-27. — [API](https://api.github.com/repos/supercollider/supercollider)
- norns: GPL-3.0, Lua scripts over the platform, last push 2026-12-29. — [API](https://api.github.com/repos/monome/norns)
- bloom (https://github.com/schollz/bloom): Lua + SuperCollider, MIT, last push 2025-11-16. A norns take on Eno/Chilvers' Bloom: each tap makes a sound that recurs and fades, with "evolve when idle", scales and parallel sequencer "lanes". — [README](https://github.com/schollz/bloom), [API](https://api.github.com/repos/schollz/bloom)
- oooooo (https://github.com/schollz/oooooo): Lua, MIT, last push 2023-09-14. — [API](https://api.github.com/repos/schollz/oooooo)
- mangl (https://github.com/schollz/mangl): 7-track granular sample player; no license detected; last push 2020. — [API](https://api.github.com/repos/schollz/mangl)
- streams (https://github.com/mimetaur/streams): granular "clouds" moving across the screen as the interface metaphor; no license detected; last push 2019. — [repo](https://github.com/mimetaur/streams), [API](https://api.github.com/repos/mimetaur/streams)

**TidalCycles / Strudel**
- Tidal (https://github.com/tidalcycles/Tidal): Haskell, GPL-3.0; the GitHub repo is archived, last push 2025-06-13. — [API](https://api.github.com/repos/tidalcycles/Tidal). The archive flag may reflect a move elsewhere (unverified).
- Strudel (https://codeberg.org/uzu/strudel): a JavaScript port of Tidal; secondary sources say AGPL-3.0; Codeberg API shows an update on 2026-12-29. — [a fork's description](https://github.com/catcam/t8live), [Codeberg](https://codeberg.org/uzu/strudel)

**Other JUCE/Rust granular projects**
- Blackwidow-sudo/granulator: MIT, C++, JUCE 9, last push 2026-11-07, 0 stars. — [repo](https://github.com/Blackwidow-sudo/granulator), [API](https://api.github.com/repos/Blackwidow-sudo/granulator)
- davemollen/dm-TimeWarp: granular delay/looper/sampler with time stretch, Rust, GPL-3.0, last push 2026-12-29. — [repo](https://github.com/davemollen/dm-TimeWarp), [API](https://api.github.com/repos/davemollen/dm-TimeWarp)
- browncreativenz/Granular-plugin: JUCE, AGPL-3.0 (from search summary only). — [repo](https://github.com/browncreativenz/Granular-plugin)
- ollierik/puro-juce-granular: built on the "puro" granular library (license not checked). — [repo](https://github.com/ollierik/puro-juce-granular)

### Inferences
- For a closed-source product, port from Mutable (MIT) with attribution and study the GPL/AGPL projects only for behaviour and ideas. Copying their code would require releasing the product under a compatible copyleft license.
- Use your own product names; do not market with "Mutable Instruments", "Clouds" or "Beads" (trademark caution; no trademark terms were verified here).
- Surge's Nimbus wraps GPL code around what is widely known to be the Clouds engine; go to the MIT original, not the wrapper. (The Clouds origin of Nimbus was not confirmed from a fetched source.)
- A combination that did not show up in any one open project reviewed: a Marbles-style controlled-randomness sequencer, a Noctuary-style long-form conductor and distance model, and a Beads-style texture processor, in a permissively licensed product. This was not an exhaustive search.

### Gaps
- Beads: whether the published code is the full shipping DSP was not verified, nor was it compiled. Only `beads.cc`'s header was checked, not every file in `beads/`.
- VCV Rack's exact license terms, Cecilia5's license, and Strudel's LICENSE file were not read directly.
- Cardinal/VCV individual generative modules were not audited for per-module license.

## Which permissively licensed C++ DSP libraries are reusable?

### Takeaway
Signalsmith (MIT), DaisySP core (MIT), Airwindows (MIT), FluCoMa core (BSD-3) and Mutable's STM32 code (MIT) are usable in closed-source products. chowdsp_utils' reverb, filter and DSP-utility modules and all the sst libraries are GPL.

### Cited Findings

| Library | License | Useful parts | Last push |
|---|---|---|---|
| [signalsmith dsp](https://github.com/Signalsmith-Audio/dsp) | MIT ([docs](https://signalsmith-audio.co.uk/code/dsp/html/index.html)) | delay lines and other DSP primitives | 2026-10-20 ([API](https://api.github.com/repos/Signalsmith-Audio/dsp)) |
| [signalsmith basics](https://github.com/Signalsmith-Audio/basics) | MIT ([LICENSE](https://raw.githubusercontent.com/Signalsmith-Audio/basics/main/LICENSE.txt)) | ready-made effects (contents not inspected) | 2026-09-30 ([API](https://api.github.com/repos/Signalsmith-Audio/basics)) |
| [signalsmith-stretch](https://github.com/Signalsmith-Audio/signalsmith-stretch) | MIT | C++11 polyphonic pitch and time stretch, formant control, split computation; stretch "sounds best" at 0.75x–1.5x, so not an extreme-stretch engine | 2026-10-22 ([API](https://api.github.com/repos/Signalsmith-Audio/signalsmith-stretch)) |
| [DaisySP](https://github.com/daisyaudio/DaisySP) | MIT ([LICENSE](https://raw.githubusercontent.com/daisyaudio/DaisySP/master/LICENSE)) | granular player, looper, Karplus-Strong, resonator, modal voice, particle/dust/fractal noise, aleatoric generators | 2026-09-28 ([API](https://api.github.com/repos/daisyaudio/DaisySP)) |
| [DaisySP-LGPL](https://github.com/daisyaudio/DaisySP-LGPL) | LGPL-2.1: distributors must let users relink with replaced components ([README](https://github.com/daisyaudio/DaisySP-LGPL)) | extra modules (not inspected) | 2023-12-21 ([API](https://api.github.com/repos/daisyaudio/DaisySP-LGPL)) |
| [airwindows](https://github.com/airwindows/airwindows) | MIT ([LICENSE](https://raw.githubusercontent.com/airwindows/airwindows/master/LICENSE), © Chris Johnson) | large effect collection; see `Airwindopedia.txt` | 2026-12-20 ([API](https://api.github.com/repos/airwindows/airwindows)) |
| [flucoma-core](https://github.com/flucoma/flucoma-core) | BSD-3-Clause | corpus manipulation and audio analysis algorithms; depends on Eigen, HISSTools, Spectra, Memory, fmt, nlohmann JSON | 2026-12-23 ([API](https://api.github.com/repos/flucoma/flucoma-core)) |
| [Mutable stmlib / modules](https://github.com/pichenettes/eurorack) | MIT for STM32F code | granular, resonator, random sequencer, oscillators | 2026-10-12 ([API](https://api.github.com/repos/pichenettes/eurorack)) |

DaisySP module list is from its [repo page](https://github.com/daisyaudio/DaisySP). The old `electro-smith/...` URLs now redirect to `daisyaudio/...`.

**chowdsp_utils, per module** ([README](https://github.com/Chowdhury-DSP/chowdsp_utils); last push 2026-12-17 per [API](https://api.github.com/repos/Chowdhury-DSP/chowdsp_utils)):
- BSD: `chowdsp_core`, `_data_structures`, `_json`, `_listeners`, `_logging`, `_reflection`, `_serialization`, `_buffers`, `_math`, `_simd`, `_rhythm`, `_clap_extensions`, `_parameters`, `_plugin_state`, `_presets`, `_presets_v2`, `_version`, `_fuzzy_search`.
- GPLv3: `chowdsp_compressor`, `_dsp_data_structures`, `_dsp_utils`, `_eq`, `_filters`, `_modal_dsp`, `_reverb`, `_sources`, `_waveshapers`, `_gui`, `_visualizers`, `_foleys`, `_plugin_base`, `_plugin_utils`. Non-GPL licensing is available on request.

**Not safe to copy**
- [Signalsmith reverb-example-code](https://github.com/Signalsmith-Audio/reverb-example-code): no license file found (LICENSE.txt returns 404), so learn the design only. Last push 2021.

**Framework**
- JUCE is dual-licensed AGPLv3 or commercial. JUCE 9 kept JUCE 8's tiers and prices; the free Starter tier applies to individuals up to $20,000 revenue. — [JUCE forum](https://forum.juce.com/t/juce-9-no-pricing-or-eula-changes/69000), [KVR](https://www.kvraudio.com/news/juce-9-now-available-67802) (from search summaries; check the current EULA).

### Inferences
- A permissive stack is feasible: JUCE (commercial tier), Mutable engines, signalsmith dsp/stretch, DaisySP core, selected Airwindows reverbs, and chowdsp BSD modules for state and presets. The reverb should come from MIT sources or be written in-house, not from `chowdsp_reverb` or `sst-effects`.
- Mutable code is written for fixed embedded sample rates and buffer sizes, so porting will likely need resampling and refactoring (engineering judgement, not verified here).

### Gaps
- Licenses of FluCoMa's dependencies (Eigen, HISSTools and others) were not verified, and neither was flucoma-core's `distribution.lic`.
- Individual Airwindows reverbs were not identified or evaluated.
- Other libraries (e.g. STK, Soundpipe, Q) were not checked.

## What commercial ambient generators exist (positioning)?

### Takeaway
The market splits into granular sample instruments and effects (Cycles, Portal, Straylight), generative music systems (Wotja), and new low-cost drone and ambient generators (VEIRA Atmosphere, Liquid Sky Sonic Weather Machine). Prices and dates below come mostly from search summaries unless a vendor page is cited.

### Cited Findings
- **VEIRA Atmosphere** (VST3/AU/AAX/standalone, Mac and Windows): generates long pieces with no samples; eight moods; offline text description to scene; five layers plus a nature bed; key, scale and tuning control; same seed gives the same piece; export of WAV, stems or MIDI, 30 s to 30 min, looping, at -20 LUFS. $49.99 (list $149.99), sale ending 31 Dec 2026. The one review shown notes no panning, EQ or effects controls. — [vendor](https://veiraaudio.com/plugins/atmosphere)
- **Liquid Sky Sonic Weather Machine** (announced 28 Dec 2026): 12-oscillator drone synth plus granular, freeze, shimmer, sub pulse, reverb and "chaos" modulation; loads and loops audio files. €19.99 desktop (VST3/AU), €9.99 iPadOS. — [Synth Anatomy](https://synthanatomy.com/2026/12/liquid-sky-sonic-weather-machine-ambient-droning-and-processing-in-a-single-plugin-desktop-ipados.html)
- **Wotja** (Intermorphic): generative music app and VST3/AU plugin, marketed as "AI-free", for ambient soundscapes, drones and MIDI; has a tempo-free ambient generator type. Current version and price tiers unverified. — [wotja.com guide](https://wotja.com/guide/), [KVR](https://www.kvraudio.com/product/wotja-live-generative-music-by-intermorphic)
- **Slate + Ash Cycles** (Kontakt Player): granular engine plus loop engine with generative sequencing; drag-and-drop user samples; about $279. Strength: deep, playable transformation of curated material. — [Native Instruments](https://www.native-instruments.com/products/cycles), [MusicTech review](https://www.musictech.com/reviews/software-instruments/slate-and-ash-cycles-review/)
- **Output Portal**: granular effect with a large XY macro control, scale-based pitch modulation, tempo sync, onboard FX and presets; about $149. Strength: accessible granular UX. — [Gearnews](https://www.gearnews.com/output-portal-a-granular-fx-plug-in-with-heaps-of-modulation/), [MusicRadar](https://www.musicradar.com/news/outputs-portal-fx-plugin-takes-you-down-the-granular-synthesis-rabbit-hole-without-making-your-head-hurt)
- **NI Straylight** (~$199) and **UVI Drone** (~$149) appear in 2026 round-ups as cinematic granular and drone instruments (listicle figures, unverified). — [Artists in DSP](https://artistsindsp.com/the-11-best-vst-plugins-for-ambient-and-drone-music/)
- **Worldscape** (free, VST3 + standalone): live-synthesized generative ambient, offline. — [Gumroad](https://lovacbeat.gumroad.com/l/worldscape)

### Inferences
- Possible positioning gap: a playable, continuously evolving instrument with deep control over randomness (Marbles-like repeatability), good spatial depth, and user-sample texture processing. Atmosphere is oriented to rendering fixed-length pieces, Cycles and Portal depend on source audio, and Wotja is a composition system. This rests on a small sample of products.
- Seed repeatability, stem/MIDI export and loudness-levelled presets look like expected features among newer generators.

### Gaps
- Vendor pages for Portal, Straylight, UVI Drone and Wotja pricing were not fetched; prices may be outdated.
- No user-reception or sales data was gathered; other products (e.g. Dawesome, Newfangled Generate, Omnisphere) were not researched.
