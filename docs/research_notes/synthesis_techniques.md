# Synthesis and audio-processing techniques for drones, atmospheres and textures (real-time C++/JUCE)

## Which techniques make drones, atmospheres and textures, and with what tradeoffs (CPU, complexity, sonic character)?

### Takeaway
The cheap, robust core for many layers is: granular, PaulStretch-style random-phase stretching, filtered noise, resonator banks, wavetable/additive and a shared FDN/shimmer bus. McDermott–Simoncelli statistics matching and CNN texture synthesis are iterative offline methods, best used offline (or as inspiration for a hand-built "statistics-controlled" noise synth).

### Cited Findings

**Comparison table.** The ratings are the researcher's engineering estimates, not benchmarks. Sources for each technique follow below.

| Technique | CPU per layer (est.) | Complexity | Sonic character | Audio-thread fit |
|---|---|---|---|---|
| Granular | Low–medium, scales with overlapping grains | Low–medium | clouds, shimmer, smear of a recording | Yes, preallocated voice pool |
| PaulStretch | Low (FFT per half window) | Low | very smooth, diffuse, loses transients | Yes, latency = window |
| Phase-vocoder / freeze | Low–medium | Medium–high | sustained timbre; can sound phasey/static | Yes |
| Concatenative/corpus | Low playback; search scales with corpus | High (analysis, DB) | "real" detail, recombined | Yes if analysis is offline |
| Texture statistics (McDermott) | Very high, iterative | High | convincing rain/water/insects | No (offline) |
| Additive / sines+noise | Linear in partials; iFFT for many | Medium | precise, glassy, evolving | Yes |
| Wavetable | Very low | Low | static to evolving tonal pads | Yes |
| Modal / resonator bank | Linear in modes, SIMD-friendly | Low–medium | bells, bowls, metal, "singing" noise | Yes |
| FDN / shimmer | Low–medium, shared bus | Medium | space, bloom, orchestral halo | Yes |
| Feedback networks | Low | Medium (stability) | living drones, self-oscillation | Yes with limiter in loop |
| Farnell physical/procedural | Very low–low | Medium (tuning) | wind, water, rain, fire | Yes |
| Filtered noise | Very low | Very low | air, surf, rumble | Yes |

**Granular**
- Longer grains and higher grain density mean more simultaneous voices and more CPU — [Cycling '74 granular tutorial](https://docs.cycling74.com/api/latest/max8/tutorials/11_polychapter02)
- The standard implementation reference is Bencina, "Implementing Real-Time Granular Synthesis" (Audio Anecdotes III). Its text was not retrieved — [listing](https://Www.wikipedia.org/wiki/Microsound)

**PaulStretch**
- Algorithm in Nasca's reference script: window `(1-x^2)^1.25`, rFFT, keep magnitudes, apply uniform random phase 0..2π per bin and channel, iFFT, window again, 50% overlap-add. The input hop is `(windowsize*0.5)/stretch` while the output hop stays fixed. The script header says "released under Public Domain" — [paulstretch_stereo.py](https://raw.githubusercontent.com/paulnasca/paulstretch_python/master/paulstretch_stereo.py)

**Phase vocoder and spectral freeze**
- Průša & Holighaus, "Phase Vocoder Done Right", estimates the time and frequency phase derivatives and integrates them adaptively (RTPGHI). It reports avoiding typical PV artifacts even at extreme stretch, with no peak picking or transient detection — [arXiv 2202.07382](https://arxiv.org/abs/2202.07382)
- A small random phase deviation per bin plus random variation of the read position makes a freeze sound less mechanical — [Cycling '74, Phase Vocoder Part II](https://cycling74.com/tutorials/the-phase-vocoder-part-ii)
- J.-F. Charles's Computer Music Journal 32(3), 2008 tutorial on extending spectral freeze is the usual reference (not read here) — [copy listing](https://www.scribd.com/doc/123660629/comj-2E2008-2E32-2E3-2E87)

**Corpus-based / concatenative**
- CataRT (DAFx 2006) is a content-based extension of granular synthesis. It plays grains from a descriptor-analysed corpus by proximity to a target point in descriptor space — [DAFx archive](https://dafx.de/paper-archive/details/NJTiiDRZJmF9nDRvdE6qmg)
- "The Concatenator" (2024) uses a particle filter whose cost, O(LPMpT), does not depend on corpus size. The authors estimate about 30x speed-up over Driedger et al. on a 60-minute corpus (P=1000, p=5). It uses window 2048 and hop 1024, and was tested on corpora up to about 1.6 h. It is a Python prototype with no hardware timings and no stated code licence. P may need to grow with corpus size for quality — [arXiv 2411.04366](https://arxiv.org/html/2411.04366)

**Texture synthesis from statistics (McDermott & Simoncelli, Neuron 71:926, 2011)**

The details below were extracted from the PDF text stream — [paper PDF](https://mcdermottlab.mit.edu/papers/McDermott_Simoncelli_2011_sound_texture_synthesis.pdf)
- Analysis uses 30 cosine-shaped bandpass filters spaced on the ERB scale over 52–8844 Hz. Envelopes are compressed (power 0.3) and downsampled to 400 Hz. A modulation filterbank follows.
- Statistics: envelope marginals (mean, variance, skew, kurtosis), envelope autocorrelation and cross-band correlations, modulation power, and two kinds of modulation correlations (C1, C2).
- Synthesis starts from noise and uses conjugate-gradient descent on subband envelopes, then recombines them with fine structure. It iterates until every statistic class reaches 30 dB SNR or 60 iterations; convergence means average SNR ≥ 20 dB. It occasionally ends in a local minimum.
- Experiments used 7 s originals resampled to 20 kHz.
- Notable failures: pitched sounds, rhythmic structure and reverberation.
- Matching marginals alone generally gives realistic results only for water — [authors' examples page](https://mcdermottlab.mit.edu/texture_examples/index.html)

**Later texture synthesis**
- Caracalla & Roebel (2019) optimise a signal until cross-correlations of feature maps from untrained 2D CNNs on compressed real/imaginary spectrograms match the original, and report more realistic results than parametric methods — [arXiv 1910.09497](https://ar5iv.arxiv.org/html/1910.09497)
- Their earlier log-spectrogram version names long computation time as a limitation — [arXiv 1905.03637](https://ar5iv.arxiv.org/html/1905.03637)
- NoiseBandNet: neural control of filtered-noise filterbanks for time-varying sound effects — [arXiv 2307.08007](https://arxiv.org/pdf/2307.08007)
- RAVE reports about 20x faster than real time on a laptop CPU — [arXiv 2111.05011](https://arxiv.org/pdf/2111.05011.pdf)

**Additive / partial-based**
- SMS models sound as sinusoids (piecewise-linear amplitude and frequency) plus time-varying filtered noise — [SMS overview](https://www.dsprelated.com/freebooks/sasp/Spectral_Modeling_Synthesis_I.html)
- For large numbers of sinusoids, inverse-FFT synthesis is more efficient than an oscillator bank — [J.O. Smith, SASP](https://ccrma.stanford.edu/%7ejos/sasp/Sines_Noise_Synthesis.html)
- The classic iFFT reference is Rodet & Depalle, AES 93rd Convention, 1992 (cited, not read) — [UPF SMS tools](https://www.upf.edu/web/mtg/sms-tools)

**Wavetable**
- The common anti-aliasing practice is band-limited tables per octave (or a few per octave), trading RAM against quality. Switching or morphing tables at audio rate creates sidebands. This comes from practitioner forum posts — [KVR thread](https://www.kvraudio.com/forum/viewtopic.php?p=7138990)
- Peer-reviewed context: wavetables can be perfectly band-limited but have limits under wide fundamental variation — [Nam et al., IEEE TASLP 2010](https://mac.kaist.ac.kr/pubs/jnam-taslp2010.pdf)

**Modal / resonator banks**
- CPU cost in real-time modal computation is reported as linear in the number of modes — [Cerioli et al., nordicSMC 2021](https://cris.unibo.it/bitstream/11585/836876/1/nordicSMC_2021.pdf)
- A structure-of-arrays layout lets the compiler auto-vectorise several modes per SIMD lane (code comment, not a benchmark) — [garjan crate source](https://docs.rs/crate/garjan/1.1.0/source/src/modal.rs)
- Poirot & Kronland-Martinet add energy transfer between coupled resonant filters (Mathews–Smith phasor design) for nonlinear-sounding sources — [DAFx23](https://www.dafx.de/paper-archive/2023/DAFx23_paper_42.pdf)
- A 2025 study compares CPU, GPU and FPGA maximum mode counts and latency for modal reverb (numbers not extracted) — [Frontiers in Signal Processing](https://www.frontiersin.org/journals/signal-processing/articles/10.3389/frsip.2025.1522604/full)

**FDN, shimmer and feedback networks**
- Schlecht & Habets generalise FDN feedback to lossless filter matrices; the "velvet" feedback matrix gives dense responses at low cost — [arXiv 1912.08888](https://arxiv.org/abs/1912.08888)
- MATLAB design tool for prototyping FDNs — [FDN Toolbox, DAFx-20](https://dafx2020.mdw.ac.at/Proceedings/papers/DAFx2020_paper_53.pdf)
- ValhallaShimmer's developer describes high-order Schroeder-style diffusion with a pitch shifter in the feedback loop (±12 semitones), in the lineage of Eno/Lanois. Randomisation in the shifter yields noisy sidebands and a string-section-like texture; dual mode shifts up and down in parallel — [design notes](https://www.valhalladsp.com/shimmer/ValhallaShimmerNotes.pdf), [history](https://valhalladsp.com/?p=549), [controls](https://valhalladsp.com/?p=553)

**Physical / procedural models (Farnell, "Designing Sound", MIT Press 2010)**
- The companion Pd patches are public — [rain practical](https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/8375/designing_sound.zip/practical15.html)
- Rain is built from:
  - random-timed parabolic pulses, high-passed at 900 Hz;
  - band-passed and clipped noise droplets;
  - enveloped sine "drops" with a feedback delay for water;
  - drops exciting four band-pass resonators for glass.
  — [same page](https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/8375/designing_sound.zip/practical15.html)
- Other practicals cover fire, flowing and poured water, and wind. The author notes that much better water comes cheaply from running more bubble models concurrently. This was seen only in search snippets — [practical index example](https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/8375/designing_sound.zip/practical14.html)

### Inferences
Everything in this subsection is the researcher's analysis or DSP background, not sourced.
- **Granular cost.** About 10–20 flops per grain-sample (interpolated read, window lookup, pan). 200 stereo grains at 48 kHz is therefore on the order of 0.1–0.2 GFLOP/s, a few percent of one core. Cache misses on long source files are likely to matter more than arithmetic.
- **STFT cost.** A 4096-point FFT/iFFT pair every 1024 samples is about 240 flops per sample per channel, which is cheap. The problem is burstiness: with many layers, stagger the hop phases so FFTs do not all land in the same block. This matters at 64–128 sample buffers.
- **Modal cost.** About 6 flops per mode-sample; 1000 modes at 48 kHz is about 0.3 GFLOP/s before SIMD.
- **Freeze recipe.** Store the magnitudes and per-bin instantaneous frequency of one or a few frames. Advance phase by ω·hop, with jitter as a "stillness ↔ diffusion" control. Full phase randomisation turns it into PaulStretch. Crossfading between stored magnitude frames gives slow morphing drones.
- **Real-time "statistics" substitute.** A forward-only synthesiser with about 16–32 noise subbands, each envelope driven by a random process whose variance, sparsity, modulation rate and inter-band correlation are taken from offline analysis, borrows McDermott's insight without the optimiser. It would be an approximation and would need listening tests.
- **Feedback networks.** Keep loop gain bounded with a soft saturator plus DC blocker and damping filter inside the loop, smooth delay-time changes, and flush denormals (`juce::ScopedNoDenormals`).
- **Shimmer.** Band-limit the signal before the pitch shifter in the loop, because repeated upward shifts push energy towards Nyquist.

### Gaps
- No published per-technique CPU benchmark comparable across methods was found. All CPU ratings above are estimates and should be profiled.
- No dedicated 2024–2026 survey of real-time texture synthesis was found. The nearest is a 2025 scope review of neural sound-effect synthesis — [ResearchGate](https://www.researchgate.net/publication/398848537_Neural_Audio_Synthesis_for_Sound_Effects_A_Scope_Review)
- A DAFx26 paper that surfaced for the shimmer query timed out and was not read — [DAFx26 paper 05](https://www.dafx.de/paper-archive/2026/papers/DAFx26_paper_05.pdf)
- Dattorro's 1997 plate topology and Jot's FDN absorption-filter design were not researched.
- Farnell's fire, wind and bubble patch internals were not fetched. The book's text and patch licence terms were not checked.

## How can recordings be fused with synthesis (cross-synthesis, analysis-tuned resonators, spectral morphing, envelope/centroid following)?

### Takeaway
The practical pattern is to analyse recordings offline (partials, envelopes, NMF bases, descriptors) and do cheap control or filtering in real time. Optimal-transport morphing is the standout for gliding between two timbres rather than crossfading them.

### Cited Findings
- **NMF + optimal transport morphing** (Roma, Green, Tremblay, DAFx 2020): interpolates NMF spectral components of source and target while keeping temporal structure, with Hungarian assignment, automatic rank selection, HPSS pre-processing and PGHI phase. Analysis is non-real-time; morph parameters are then real-time — [paper](https://dafx2020.mdw.ac.at/proceedings/papers/DAFx2020_paper_42.pdf), [companion page](https://www.flucoma.org/DAFX-2020/)
- **Audio Transport** (DAFx 2019): optimal transport on spectra gives a "generalised portamento" between arbitrary sources. The authors report real-time operation with an open-source implementation — [arXiv 1906.06763](https://arxiv.org/pdf/1906.06763)
- **FluCoMa**: C++ core for decomposition (NMF, HPSS, sines/transients), descriptors and morphing, used by the Max, Pd, SuperCollider and CLI front ends. It depends on Eigen 3.4, Spectra, fmt and nlohmann JSON and requires C++14 — [flucoma-core](https://github.com/flucoma/flucoma-core). Licence is BSD 3-Clause, University of Huddersfield — [LICENSE.md](https://raw.githubusercontent.com/flucoma/flucoma-core/main/LICENSE.md)
- **Descriptor matching on live input**: live audio analysed with the same descriptors as the corpus can drive CataRT selection — [Einbond, Schwarz, Bresson](https://openaccess.city.ac.uk/id/eprint/16733/1/Einbond09.pdf)
- **Musaicing**: The Concatenator reconstructs a target (which can be live) from corpus windows, with a continuity probability and a fit "temperature" as musical controls — [arXiv 2411.04366](https://arxiv.org/html/2411.04366)
- **Sines + noise analysis**: partial tracks by STFT peak tracking, then spectral subtraction leaves a residual modelled by envelopes/filtered noise. This is the source data for resynthesis and resonator tuning — [SASP](https://www.dsprelated.com/freebooks/sasp/Spectral_Modeling_Synthesis_I.html)

### Inferences
Researcher's design suggestions, not sourced:

| Fusion method | Offline step | Real-time step | Cost | Character / risk |
|---|---|---|---|---|
| Analysis-tuned resonators | peak-pick a long-term average spectrum, estimate decay per peak | excite the SVF/phasor bank with noise, grains or another recording | low | recording "rings" as a chord; normalise gain per mode or it blows up |
| STFT cross-synthesis (envelope of A on fine structure of B) | optional | cepstral or smoothed-magnitude envelope per frame | low–medium | talking wind; muddy if B is not broadband (whiten B) |
| Magnitude multiply / geometric-mean morph | none | per-bin ops | low | cheap hybrids; level jumps need compensation |
| Optimal-transport morph | NMF bases optional | 1-D transport per frame, O(bins) after cumulative sums | medium | pitches glide; phase handling is the hard part |
| Band-envelope following (channel vocoder) | none | filterbank + followers | low | the recording's movement imposed on a drone |
| Centroid / flux / RMS following | optionally precompute as automation curves | map to cutoff, grain density, position, shimmer send | very low | coherent "one organism" feel; smooth to avoid zipper noise |

- Precomputing descriptors at sample-load time on a background thread, then handing them to the audio thread by atomic pointer swap, keeps all analysis out of `processBlock`.
- For layered drones, tune resonators to quantised versions of analysed peaks (snap to a scale) so multiple recordings stay consonant.

### Gaps
- No source was fetched specifically for analysis-driven modal tuning, classic vocoder cross-synthesis or centroid following. The table rests on general DSP knowledge.
- Spectral morphing methods were not compared in listening tests in anything read here.

## Which are realtime-safe and CPU-affordable for many layers, and what patent or licence issues apply?

### Takeaway
All forward-only DSP methods can be made realtime-safe with preallocation; statistics/CNN optimisation cannot. The main legal traps are GPL libraries (FFTW, Rubber Band, PaulStretch application code) and non-commercial RAVE. Permissive options exist (PFFFT, KissFFT, Signalsmith Stretch, FluCoMa).

### Cited Findings

**JUCE licensing**
- JUCE 9 tiers: Starter free up to $20k annual revenue/funding; Indie $40/user/month or $800 perpetual up to $300k; Pro $175/user/month or $3,500 perpetual; Educational free for non-commercial institutional use. AGPLv3 is a separate alternative to the EULA — [JUCE 9 EULA](https://juce.com/legal/juce-9-licence/)
- EULA §2.3 forbids doing anything that could make the JUCE Framework subject to an open-source licence requiring source disclosure, derivative licensing or free redistribution — [JUCE 9 EULA](https://juce.com/legal/juce-9-licence/)
- JUCE says pricing and EULA are unchanged from JUCE 8 — [forum announcement](https://forum.juce.com/t/juce-9-no-pricing-or-eula-changes/69000)

**juce::dsp::FFT (current master source)**
- Engines by priority: static FFTW (10), Intel IPP (9), MKL (8), Apple vDSP (5), shared FFTW (3), built-in fallback (-1, always compiled) — [juce_FFT.cpp](https://raw.githubusercontent.com/juce-framework/JUCE/master/modules/juce_dsp/frequency/juce_FFT.cpp)
- **The fallback `perform` takes a `SpinLock`.** Its real-only transforms use `alloca` below 256 KiB of scratch and a `HeapBlock` above. The other engines' perform paths show no locks or heap allocation — [juce_FFT.cpp](https://raw.githubusercontent.com/juce-framework/JUCE/master/modules/juce_dsp/frequency/juce_FFT.cpp)
- The docs call it a simple implementation not tuned for speed; create and cache one object per size — [JUCE docs](https://docs.juce.com/master/classjuce_1_1dsp_1_1FFT.html)

**FFT libraries**
- FFTW is GPL, with paid non-free licences available for proprietary use — [FFTW FAQ](https://www.fftw.org/faq/section1.html). MIT lists the commercial licence (e.g. $7,500 cited for 3.2) — [MIT TLO](https://tlo.mit.edu/technologies/fftw-fastest-fourier-transform-west)
- PFFFT (marton78 fork):
  - BSD-like licence, stated compatible with proprietary projects;
  - reports being faster than most libraries, with only FFTW and vDSP often faster;
  - transforms take a caller-supplied work array and do not allocate;
  - sizes must be 2^a·3^b·5^c, with a multiple of 32 for real transforms under SIMD;
  - needs aligned buffers.
  — [README](https://raw.githubusercontent.com/marton78/pffft/master/README.md)
- Some PFFFT-based convolution wrappers are GPL, so check wrapper code separately — [unevens/pffft](https://github.com/unevens/pffft)
- KissFFT is BSD-style — [licence text](https://www.sidefx.com/docs/houdini/licenses/kissfft.html)

**Time-stretch and pitch libraries**
- Rubber Band is GPL v2-or-later; proprietary distribution needs a purchased licence (perpetual, no royalties) — [Breakfast Quay licensing](https://breakfastquay.com/rubberband/license.html), [terms](https://breakfastquay.com/technology/license.html). Version 4.0 was released in October 2024 — [project page](https://breakfastquay.com/rubberband/)
- Signalsmith Stretch: header-only C++11 pitch/time library under MIT, © Geraint Luff / Signalsmith Audio — [Qt attribution](https://doc.qt.io/qt-6.9/qtmultimedia-attribution-signalsmith-stretch.html), [mirror](https://gh.r-mj.com/Signalsmith-Audio/signalsmith-stretch)
- PaulStretch: the Python reference script is public domain — [script](https://raw.githubusercontent.com/paulnasca/paulstretch_python/master/paulstretch_stereo.py). The original application is listed as GPL-2.0 — [AlternativeTo](https://alternativeto.net/software/paulstretch/about). PaulXStretch is GPLv3 with an App Store exception — [README](https://github.com/essej/paulxstretch/blob/main/README.md)

**Neural**
- The RAVE repository licence is **CC BY-NC 4.0** (non-commercial) — [LICENSE](https://raw.githubusercontent.com/acids-ircam/RAVE/master/LICENSE). The ACIDS project site states CC BY-NC-SA for its projects, a discrepancy — [ACIDS](https://acids-ircam.github.io/projects)
- RTNeural targets hard real-time; its compile-time API avoids the run-time API's dynamic allocation — [arXiv 2106.03037](https://arxiv.org/pdf/2106.03037.pdf)

**Patents**
- US6549884 (Laroche & Dolson, phase-vocoder pitch shifting by shifting peak regions; Creative Technology; filed 21 Sep 1999) is shown as "Expired – Lifetime", anticipated expiry 21 Sep 2019. Google notes the status is not a legal conclusion — [Google Patents](https://patents.google.com/patent/US6549884)
- A related Laroche/Dolson multiband phase-vocoder patent exists, US6868377 (status not checked) — [Google Patents](https://patents.google.com/patent/US6868377)

### Inferences
Researcher's analysis, not legal advice:
- **Safe for many layers (rough order, cheapest first):** filtered noise, wavetable, procedural wind/rain/fire, modal banks (SIMD), granular, then STFT layers (freeze/PaulStretch), with one or two shared FDN/shimmer buses rather than per-layer reverb.
- **Keep off the audio thread:** file I/O, decoding, corpus and descriptor analysis, NMF, partial tracking, texture-statistics optimisation and FFT object construction. A useful hybrid renders statistics-matched or CNN textures offline into loops, then plays them granularly.
- **JUCE FFT on Windows:** without IPP or MKL the fallback (with its SpinLock) is what runs, unless FFTW is enabled. An FFT instance shared across threads could spin, so use one instance per processing context, or use PFFFT. PFFFT is the sensible default for a many-layer STFT engine on Windows.
- **GPL and a closed-source plugin:** GPL code conflicts with a proprietary release, and JUCE §2.3 adds a second constraint under the commercial EULA. If the plugin is released open source under AGPLv3, GPLv3-compatible dependencies are generally usable; verify each one's version terms. Note that VST3 and other SDK terms also apply.
- **Public-domain algorithm vs GPL program:** reimplementing PaulStretch from the public-domain script is low-risk. Do not copy code from the GPL application or PaulXStretch into a closed product.
- **RAVE:** treat the code (and probably pretrained models) as unusable commercially without permission from IRCAM. Check each model's licence separately.
- **Trademarks:** avoid marketing with third-party names such as "PaulStretch" or "Shimmer" product names without checking.

### Gaps
- No freedom-to-operate search was done. No blocking patent on granular synthesis, spectral freeze, shimmer or PaulStretch surfaced, but **absence in these searches is not clearance**.
- KissFFT and Signalsmith licence files were not read directly from upstream (secondary sources). The PaulStretch PyPI package licence is unnamed.
- Rubber Band commercial pricing was not retrieved.
- The `juce_FFT.cpp` reading is from the `master` branch, summarised by a fetch tool; confirm against the pinned JUCE tag before relying on the lock/alloca behaviour.
- Whether the JUCE AGPL path or EULA suits this project depends on the owner's distribution plans.
