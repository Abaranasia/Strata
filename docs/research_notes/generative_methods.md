# Generative methods for automatically evolving ambient textures with limited user control

_Research date: 2026-12-29. Citation status: claims are tagged **[snippet]** when they rest on a search-result summary rather than a fetched page or paper. Verify those before quoting them. Untagged claims were read from the fetched source._

## 1. Which algorithmic methods suit slowly evolving ambient music?

### Takeaway
The best-documented fit is layered **incommensurate loops** (Eno), driven by slow correlated randomness (1/f, random walks) and held in a restricted pitch space (scale or just intonation). CA, L-systems, chaos and swarms all have music literature, but mostly as raw material that needs a careful mapping layer. I found no comparative listening study that ranks these methods for ambient music.

### Cited Findings

**Incommensurate loops / phasing**
- *Music for Airports* layers tape loops of differing lengths and was conceived as a continuously looping installation. — [Wikipedia](https://en.wikipedia.org/wiki/Ambient_1:_Music_for_Airports) [snippet]
- Eno's loops on 2/1 ran roughly 20–30 s; three cited lengths are 23½ s, 25⅞ s and 29 15/16 s, described by Eno as "incommensurable" cycles. Each loop holds a single sung note. — [Parviainen, "JavaScript Systems Music"](https://teropa.info/blog/2016/07/28/javascript-systems-music.html) (secondary, quoting Eno)
- Parviainen's recreation uses loop periods of 19.7, 17.8, 21.3, 22.1, 18.4, 20.0 and 17.7 s, with start delays of 3.1–14.1 s. — [same](https://teropa.info/blog/2016/07/28/javascript-systems-music.html)
- Reich-style phasing: a 0.82 s loop against a copy at playback rate 1.002 yields about six minutes of evolving material. — [same](https://teropa.info/blog/2016/07/28/javascript-systems-music.html)
- *Discreet Music* used two phrase sequences of slightly different length. — [same](https://teropa.info/blog/2016/07/28/javascript-systems-music.html)
- Eno's framing: design the system and choose what you feed it, then let it run. The pieces are of "almost infinite length". — [Parviainen, "How Generative Music Works"](https://teropa.info/loop/)

**Stochastic processes and 1/f**
- Voss & Clarke (1975) reported 1/f-like spectra in loudness and pitch fluctuations and used 1/f sources to generate melodies. — [Nature](https://www.nature.com/articles/258317a0) [snippet]; [Yale fractals page](https://gauss.math.yale.edu/fractals/Panorama/Music/VossClarke/VossClarke.html) [snippet]
- Critique: their samples were hours long and merged many pieces and non-musical radio sound, and some modern works do not show 1/f. — [Times Higher Education](https://www.timeshighereducation.com/node/4571) [snippet]
- 1/f noise is self-similar across several orders of magnitude, which is why it was adopted for composition. — [Fernández & Vico survey, arXiv 1402.0585](https://arxiv.org/pdf/1402.0585) [snippet]
- DDSP plugin authors expose a 1/f^α noise "colour" control. — [Ganis et al., arXiv 2103.07220](https://arxiv.org/pdf/2103.07220)

**Markov chains and constraints**
- Markov generation can be recast as constraint satisfaction, compiling user constraints into a non-homogeneous Markov model (arc consistency plus renormalisation). Real-time sketches use gesture-controller constraints. — [Pachet et al., IJCAI 2011](https://ijcai.org/proceedings/2011/113); [Constraints journal](https://link.springer.com/article/10.1007/s10601-010-9101-4) [snippet]
- The meter extension handles local constraints well but performs poorly on global ones. — [AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/8661) [snippet]
- Eigenfeldt & Pasquier (ICCC 2010), "Realtime generation of harmonic progressions using controlled Markov selection" (jazz oriented, not ambient). — described in [arXiv 1402.0585](https://arxiv.org/pdf/1402.0585) [snippet]

**Cellular automata**
- CA in music span 1D elementary, 2D Life and reaction–diffusion systems. — [Burraston et al., ICMC 2004](https://opus.lib.uts.edu.au/bitstream/10453/6862/1/2004001187.pdf) [snippet]; review: [Burraston & Edmonds 2005](https://web2.qatar.cmu.edu/~gdicaro/15382/additional/generative-music-ca-review.pdf) [snippet]
- CA tend to give interesting but somewhat unmusical patterns, used as raw material more than finished music. — [arXiv 1402.0585](https://arxiv.org/pdf/1402.0585) [snippet]
- Chaotic behaviour dominates CA rule space, which affects rule choice. — [Burraston, MUSE](https://muse.jhu.edu/article/218638/pdf) [snippet]
- Coupled map lattices used for sound often settle to an equilibrium, producing a sustained tone. — [Gravner & Johnson, CMJ 2018](https://math.ucdavis.edu/~gravner/hidden/clanki/CMJ_2018.pdf) [snippet]

**L-systems**
- First musical application: Prusinkiewicz, "Score generation with L-systems", ICMC 1986. — [Algorithmic Botany](https://www.algorithmicbotany.org/papers/score.icmc86.html) [snippet]
- Manousakis applies L-systems to non-standard sound synthesis, merging synthesis and score levels. — [PDF](https://ccrma.stanford.edu/~elisse/256A/final/Non-Standard%20Sound%20Synthesis%20with%20L-Systems.pdf) [snippet]
- McCormack used context-sensitive, parametric L-systems to add expressiveness and polyphony. — [arXiv 1402.0585](https://arxiv.org/pdf/1402.0585) [snippet]

**Chaotic maps / attractors**
- Pressing, "Nonlinear maps as generators of musical design", *CMJ* 12(2):35–46 (1988), worked near the periodic/chaotic border and used 2D logistic maps to couple two note parameters. — [eScholarship](https://escholarship.org/content/qt8p24s3v0/qt8p24s3v0.pdf) [snippet]
- Battey proposed variable-coupled iterated map networks for generating musical textures. — [Organised Sound](https://www.cambridge.org/core/journals/organised-sound/article/abs/musical-pattern-generation-with-variablecoupled-iterated-map-networks/A49D19DBFCF0DEAB7C779B7BFC1BE5DE) [snippet]

**Agents / swarms**
- Blackwell & Young, "Self-organised music" (*Organised Sound*, 2004): Swarm Music (events as particles in 3D space) and Swarm Granulator (swarms of grains producing self-organising textures). — [Goldsmiths](https://research.gold.ac.uk/106) [snippet]

**Euclidean rhythms**
- Toussaint (Bridges 2005): the Euclidean algorithm yields maximally even onset patterns that match many traditional timelines. — [Toussaint PDF](https://cgm.cs.mcgill.ca/~godfried/publications/banff.pdf) [snippet]

**Just intonation / adaptive tuning**
- Sethares' adaptive tuning retunes sounding notes in real time toward local minima of sensory dissonance, adapts to the timbre's spectrum and needs no key knowledge; there is a drone variant (AlignDrone). — [Sethares](https://sethares.engr.wisc.edu/html/adaptun.html) [snippet]
- Dynamic JI in any key, with open-source software (Stange, Wick & Hinrichsen). — [arXiv 1706.04338](https://arxiv.org/pdf/1706.04338) [snippet]

### Inferences
- **Recommended core stack for a CPU-cheap plugin:** (a) 5–8 event loops with incommensurate periods, (b) 1/f or bounded random-walk (Ornstein–Uhlenbeck style) modulation of timbre at periods of 10 s to minutes, (c) a slow constrained Markov walk over chords or pitch sets, (d) a JI drone bed. All are O(control-rate) and trivially deterministic.
- Arithmetic on the three cited Eno periods (in 1/16 s units: 376, 414, 479) gives a joint realignment period of about 2.33 million seconds (~27 days). This is my calculation, and it treats the rounded figures as exact. It shows that a few loops are enough for practical non-repetition.
- Short-term similarity will still be audible because each loop's content repeats. Slow mutation of loop contents (a Marbles-like probability, see §3) addresses this.
- Euclidean rhythms are useful for sparse "events/granular pulse" layers, much less for beatless drones.
- CA, L-systems, chaos and swarms are better used as modulation sources behind a quantiser and smoother than as direct note generators.
- A random walk without restoring force drifts to the parameter limits, so use reflecting bounds or mean reversion.

### Gaps
- No source found or searched successfully for **Perlin/simplex noise** as an audio control source. Treat its suitability as engineering judgement, not literature.
- Random walks / mean-reverting processes in music were not specifically sourced.
- No DAFx paper found on generative harmony constraints or JI drones.
- No controlled perceptual comparison of these methods for ambient music found.
- No dedicated peer-reviewed survey of *generative ambient* music found; the closest is the general [algorithmic composition survey](https://arxiv.org/pdf/1402.0585). There is an Aalborg thesis on [ambient texture generation](https://projekter.aau.dk/projekter/files/52575586/Cioslowski_Ambient_texture_generation.pdf) (not read).

## 2. What theory applies to textures and soundscapes?

### Takeaway
Spectromorphology gives a vocabulary for *how* a texture moves. Krause's source taxonomy gives a layering model, and ISO 12913's pleasantness × eventfulness circumplex is a ready-made two-axis macro space. None of them is a generative algorithm, so the mapping to DSP parameters is design work.

### Cited Findings

**Spectromorphology (Smalley)**
- Smalley, "Spectromorphology: explaining sound-shapes", *Organised Sound* 2(2):107–126 (1997), doi 10.1017/S1355771897009059. It concerns the perceived shaping of spectra over time, with motion and growth processes, gesture, and texture. — [PDF](https://www.yorku.ca/vannort/smalley-spectromorphology.pdf) [snippet]; [Wikipedia](https://en.wikipedia.org/wiki/Spectromorphology) [snippet]
- Gesture drives music toward goals. Texture is internal behaviour and needs consistency for motion to stay coherent. — [same](https://www.yorku.ca/vannort/smalley-spectromorphology.pdf) [snippet]
- It is a descriptive listening tool, not a compositional method. — [same](https://www.yorku.ca/vannort/smalley-spectromorphology.pdf) [snippet]

**Acoustic ecology**
- Sources divide into biophony (organisms), geophony (non-biological nature: wind, water, weather) and anthropophony (humans); the terms come from Krause and Gage. — [Wikipedia, soundscape ecology](https://www.Wikipedia.org/wiki/Biophony) [snippet]

**ISO 12913**
- ISO 12913-1:2014 defines soundscape as the acoustic environment as perceived by people in context; parts 2 and 3 are technical specifications for data collection and analysis. — [Springer chapter](https://link.springer.com/chapter/10.1007/978-3-030-97540-1_7) [snippet]
- Eight attributes form a circumplex. Coordinates are: P = [(pleasant − annoying) + cos45°·(calm − chaotic) + cos45°·(vibrant − monotonous)] / (4+√32); E = [(eventful − uneventful) + cos45°·(chaotic − calm) + cos45°·(vibrant − monotonous)] / (4+√32), range −1..1. — [Mitchell, Aletta & Kang, JASA-EL 2022](https://discovery.ucl.ac.uk/10145434/1/10.0009794.pdf) (both equations read from extracted PDF text; the "+" in 4+√32 was garbled but is confirmed by the −1..1 range with 1–5 ratings)
- A 2025 second edition of TS 12913-3 replaces the 2019 one. — [iTeh catalogue](https://standards.iteh.ai/catalog/standards/iso/f8d4782d-21c6-49a9-8b62-1e0f30e72f07/iso-ts-12913-3-2025) [snippet]
- The scaling between attributes and the strict 45°/90° relations have been debated. — [Mitchell et al.](https://discovery.ucl.ac.uk/10145434/1/10.0009794.pdf)

**Automatic soundscape generation**
- Audio Metaphor / AUME assembles soundscapes from a text query plus user-drawn valence and arousal curves, over a database of nearly half a million files. AUME 2.0 reports r² of 72.2 % (valence) and 92.0 % (arousal) for its affect predictors. — [AUME 2.0](https://zenodo.org/record/6573411) [snippet]
- Fan, Thorogood & Pasquier (JAES 2016) built dimensional (valence/arousal) soundscape affect recognition; listeners showed high agreement on ratings. — [AES eLibrary](https://aes2.org/publications/elibrary-page/?id=18373) [snippet]
- NIME 2026 instrument (Gupta): a text prompt resolves to a 34-field categorical config driving a **deterministic** procedural engine with six layers (bass, pad, melody, rhythm, texture, accent). Its strongest outputs are ambient/cinematic/loop-adjacent. Evaluation is informal (5 lay listeners) plus a CLAP proxy. — [arXiv 2607.00309](https://arxiv.org/pdf/2607.00309)

**Sound textures**
- McDermott & Simoncelli-style statistical texture synthesis: parametric methods can give soft, "watery" artefacts on impulsive material. — [Caracalla & Roebel, arXiv 1910.09497](https://arxiv.org/pdf/1910.09497) [snippet]

### Inferences
- A layer model of "geophony bed (filtered noise, continuous) / biophony (sparse agent calls in separate frequency niches) / tonal or human layer" follows naturally from Krause. The frequency-niche rule comes from Krause's niche hypothesis as I recall it, which I did **not** verify here.
- **Pleasantness and Eventfulness make good top-level macros.** Eventfulness → event density, onset sharpness, modulation rate. Pleasantness → roughness/inharmonicity, high-frequency energy, consonance. These mappings are hypotheses to tune by ear. ISO 12913 was built for assessing environments, not for synth control, so don't market the plugin as "ISO 12913 compliant".
- Smalley suggests exposing motion type (drift, swell, flow, flocking, turbulence) as a selector that switches the modulation process.

### Gaps
- Schafer (keynote, signal, soundmark; hi-fi/lo-fi) was not searched; no citation here.
- Soundscape composition as a genre (Truax, Westerkamp) was not researched.
- No source found linking Krause's categories to ISO axes.
- Smalley's full text was not read.

## 3. How do papers and systems expose high-level control?

### Takeaway
The recurring patterns are: a few perceptual macros (often 2D), spatial or latent preset interpolation, ordered categorical steps, a "lock vs. randomise" control over generator memory, and seeds for reproducibility.

### Cited Findings
- 2D preset interpolators (e.g. Voronoi, Delaunay triangulation, natural-neighbour) blend presets spatially; visualisations helped in sound design tasks. — [NIME 2020](https://www.nime.org/proceedings/2020/nime2020_paper10.pdf) [snippet]
- A VAE for black-box synth preset interpolation allows non-linear paths and was compared with linear interpolation on a commercial synth. — [Le Vaillant & Dutoit](https://orbi.umons.ac.be/bitstream/20.500.12907/49507/1/taslp24_accepted.pdf) [snippet]
- FlowSynth (Esling et al.): normalising flows disentangle variation into latent dimensions usable directly as macro-parameters, including by hand gesture. — [IJCAI 2020](https://www.ijcai.org/proceedings/2020/767) [snippet]
- Latent spaces are often high-dimensional and semantically opaque, which is the central control problem. — [NIME 2026](https://nime.org/proceedings/2026/nime2026_58.pdf) [snippet]
- Low-dimensional gestural controllers with learned mappings to parameter space. — [NIME 2019](https://www.nime.org/proceedings/2019/nime2019_paper085.pdf) [snippet]
- Gupta's schema uses ordered categorical labels (`Step(±1)`), aims for "most valid combinations sound coherent", guarantees same config + seed → identical output, and crossfades to new configs without stopping audio. User-noted limitation: no per-layer volume. — [arXiv 2607.00309](https://arxiv.org/pdf/2607.00309)
- Mutable Instruments Marbles "Déjà Vu": one knob sets the probability of reusing remembered random choices versus drawing new ones, moving from free randomness to a locked loop (1–16 steps) to shuffled loop; firmware 1.2 added a hard lock. — [Sound on Sound](https://www.soundonsound.com/reviews/mutable-instruments-marbles) [snippet]; [manual copy](https://www.scribd.com/document/523455391/Marbles-manual) [snippet]
- DDSP synth plugin with macro-style controls (harmonic shift/stretch, noise colour, modulation, reverb). Seven-user test: interface appealing (4.43/5), but "enough controls to obtain the wanted result" only 2.71/5, and default sound was criticised. — [Ganis et al.](https://arxiv.org/pdf/2103.07220)
- AUME exposes time curves of valence and arousal. — [AUME 2.0](https://zenodo.org/record/6573411) [snippet]

### Inferences
- Suggested surface for "limited control": Seed; Evolve (Déjà Vu-like mutation probability); Rate (global time scale); Density/Eventfulness; Colour/Pleasantness; Space; preset XY morph; Freeze.
- **Determinism in a plugin** (engineering advice, not from the literature): derive all generator state from (seed, musical/sample position) or serialise it in the plugin state; use your own PRNG (e.g. PCG/xoshiro), not `std::` distributions, whose output differs between standard libraries; run generators at a fixed control rate independent of host block size so renders match live playback. Decide what transport loops and offline bounce do.
- Interpolate in perceptual domains (log frequency, dB, equal-power). Discrete items (scale, loop periods) need crossfaded engine states, not interpolation.
- Curate ranges so every seed sounds acceptable. The Ganis default-sound complaint and Gupta's coherence-by-schema both point this way.

### Gaps
- No study found on how many macros users prefer for generative instruments, or on seed-based workflows.
- Gupta paper is an arXiv/NIME-formatted preprint; acceptance not independently verified.

## 4. Are neural approaches practical for real-time use in a C++ plugin, and at what cost and licence?

### Takeaway
Feasible but heavy. **RAVE and its plugin/external tooling are CC BY-NC 4.0, so unsuitable for a commercial product without separate permission.** DDSP-VST is Apache-2.0 but designed for monophonic harmonic timbre, not ambient textures. For slow textures latency matters little, while packaging, CPU, licensing and training data matter a lot.

### Cited Findings

**Licences**
| Component | Licence | Source |
|---|---|---|
| acids-ircam/RAVE (code) | CC BY-NC 4.0 | [LICENSE](https://raw.githubusercontent.com/acids-ircam/RAVE/master/LICENSE) |
| acids-ircam/rave_vst | CC BY-NC 4.0 | [LICENSE](https://raw.githubusercontent.com/acids-ircam/rave_vst/main/LICENSE) |
| acids-ircam/nn_tilde | CC BY-NC 4.0 | [LICENSE](https://raw.githubusercontent.com/acids-ircam/nn_tilde/master/LICENSE) |
| magenta/ddsp-vst (code) | Apache-2.0 | [LICENSE](https://raw.githubusercontent.com/magenta/ddsp-vst/main/LICENSE) |
| anira (inference wrapper) | Apache-2.0 | [docs](https://anira-project.github.io/anira) [snippet] |
| JUCE 9 | AGPLv3 or commercial; pricing/EULA unchanged from JUCE 8 | [JUCE forum](https://forum.juce.com/t/juce-9-no-pricing-or-eula-changes/69000) [snippet] |

- Intelligent Instruments Lab RAVE models are tagged cc-by-nc-4.0, stated as inherited from the ACIDS software; they are not to be sold as part of a product. — [HF README](https://huggingface.co/Intelligent-Instruments-Lab/rave-models/raw/main/README.md) [snippet]; [IIL news](https://iil.is/news/ravemodels) [snippet]

**RAVE performance**
- Original claim: 20–80× faster than real time on a laptop CPU for the streaming method. — [arXiv 2204.07064](https://arxiv.org/pdf/2204.07064) [snippet]
- RAVE v1: 17.6 M parameters, receptive field ~1047 ms, real-time factor 0.16 at 2048-sample blocks on an Apple M1 Pro (LibTorch). — [arXiv 2503.11562](https://arxiv.org/html/2503.11562v2)
- Latency: 4096 samples (92.9 ms) buffering plus 512 (12 ms) PQMF; about 566 ms cumulative for a non-causally trained model in streaming mode. Best measured averages 244.83 ms (Filosax) and 439.89 ms (drums); causal variant without noise generator ~130–144 ms, with large jitter. — [same](https://arxiv.org/html/2503.11562v2)
- In that study RTNeural was slower than LibTorch for the small causal model (RTF 0.30 vs 0.15). — [same](https://arxiv.org/html/2503.11562v2)
- Streaming export is mandatory (otherwise clicks); a `causal` config reduces latency; a `raspberry` config targets Raspberry Pi 4; `temperature` 0 is deterministic; latent priors can be exported with the model; minimum training GPU memory 5–32 GB by config. — [RAVE README](https://github.com/acids-ircam/RAVE)
- rave_vst was archived on 2023-06-21 (unsupported); Windows support experimental, standalone only; it uses JUCE plus downloaded PyTorch libraries. — [rave_vst](https://github.com/acids-ircam/rave_vst)

**DDSP**
- DDSP-VST is a cross-platform real-time synth/effect. It uses a ~160k-parameter pitch model, a reduced control RNN and control frames every 20 ms (from 4 ms, 5× efficiency gain). Training needs a few minutes of audio and a couple of hours on a free Colab GPU. — [Magenta blog](https://magenta.tensorflow.org/ddsp-vst-blog)
- Independent JUCE DDSP build (TensorFlow C API, inference on a separate thread): timbre quality below the offline demos, custom-trained models failed in the plugin, and VST3 packaging of libraries/models caused DAW problems. Good results assume 10–20 min of monophonic single-source audio. — [Ganis et al.](https://arxiv.org/pdf/2103.07220)

**Inference engineering**
- anira runs inference on a thread pool off the audio callback; supports ONNX Runtime, LibTorch and TensorFlow Lite on Linux/macOS/Windows and reports latency in samples. — [docs](https://anira-project.github.io/anira) [snippet]
- Its benchmarks: all three engines committed real-time violations (LibTorch the most); anira's own process call showed none; ONNX Runtime was fastest for stateless models, LibTorch beat TFLite for stateful and larger CNNs; warm-up inferences recommended. Tested models were small (1k–29k parameters), far below RAVE's size. — [arXiv 2506.12665](https://arxiv.org/html/2506.12665v1)
- RTNeural is a C++ library for hard real-time inference of small networks. — [CCRMA](https://ccrma.stanford.edu/~jatin/rtneural) [snippet]

### Inferences
- **Recommendation: build the first version with no neural component.** Procedural DSP meets the goal with deterministic output, tiny CPU and no model-licence exposure.
- If neural is wanted later: train your own small model on owned or CC0 audio with a permissively licensed or clean-room implementation, run it via ONNX Runtime or RTNeural off the audio thread. Training your own weights with NC-licensed RAVE code does not obviously remove the restriction for commercial use. This is a legal question, so get advice or ask IRCAM.
- RTF 0.16 means roughly 16 % of real time for one stream on a fast laptop core; several decoders or weaker x86 hardware would be a significant budget. It is not a measurement on Windows.
- AGPLv3 and CC BY-NC are generally considered incompatible for a combined distributed work, so even a free open-source JUCE plugin should check this before linking RAVE code. Not verified here.

### Gaps
- Licences of LibTorch, ONNX Runtime, TensorFlow Lite, RTNeural and the Magenta pretrained weights were not verified (from memory the runtimes are permissive; confirm).
- No official IRCAM statement found on commercial licensing of RAVE.
- No Windows/x86 CPU benchmark for RAVE or DDSP-VST found.
- Newer alternatives (e.g. small causal or diffusion models released in 2026) were not surveyed.
