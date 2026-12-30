# Let your recordings tune the landscape

Build **Strata** (a working name): a self-conducting instrument with four slow layers, where your field recordings are both heard and analysed to tune the synthetic sound around them. The first version needs no neural network and no real-time spectral engine: a tonal drone, a granular cloud, a resonator bank and a procedural weather bed, driven by loops of unequal length, bounded random drift and a single seed. Much of the plumbing already exists in Grains and Cartographer. The main catch is that **Cartographer is already a generative ambient synth** with planets, drones and grains, and has user samples on its roadmap, so a new plugin earns its place only if recordings become the primary material. The closest open-source rival I found, [Noctuary](https://github.com/reneweller-coding/Noctuary), already covers long-form drone conducting, so "evolving drones" alone will not set you apart. Decide the licence early, because it controls which outside code you can touch.

In this report, linked statements and statements about your local code are findings. The concepts, mappings, scope and recommendation are my design judgement.

## Three instruments are worth building, and Strata comes first

The three concepts differ in what drives the sound. Strata treats it as an ecosystem, Lithophone as a physical object, and Long Exposure as a memory.

| | **Strata** (recommended) | **Lithophone** | **Long Exposure** |
|---|---|---|---|
| Idea | A landscape with a ground, weather and inhabitants | Recordings become resonant matter you excite | A tape memory that slowly forgets |
| Engine layers | Drone, grain cloud, tuned resonators, weather noise | Large modal bank, several exciters, spectral morph between two bodies | Six unequal loops, spectral freeze, degradation chain |
| Generative behaviour | Loops and random walks steered by two mood axes | Energy wanders between coupled resonators; strikes are sparse | Loops record the synth and recordings, then mutate on each pass |
| Main controls | Mood pad, Evolve, Time, layer levels | Material, Excitation, Tension, Morph | Loop spread, Memory, Decay, Freeze |
| Strength | Widest range of soundworlds; reuses the most code | Strongest identity; recordings stay consonant | Most musical repetition; simplest control story |
| Risk | Can sound like generic layering | Narrow palette; gain and tuning are fiddly | Needs good input; muddy build-up |

**Strata** borrows its layers from acoustic ecology, which separates living sounds (biophony), non-living natural sounds (geophony) and human ones (anthropophony) ([soundscape ecology overview](https://www.Wikipedia.org/wiki/Biophony), search summary). Weather noise and stretched recordings form the ground, the drone supplies a tonal centre, and sparse grain "calls" and resonator strikes act as inhabitants, each kept in its own frequency region. The mood pad has two axes, Pleasantness and Eventfulness, taken from the ISO 12913 soundscape model ([Mitchell et al.](https://discovery.ucl.ac.uk/10145434/1/10.0009794.pdf)). That model was built to assess environments, not to control synthesizers, so the mapping is mine to defend by ear: Eventfulness raises event density and modulation speed, while Pleasantness lowers roughness and harsh high-frequency energy.

**Lithophone** analyses a recording of wind, surf or a Mars microphone clip, picks its spectral peaks, and tunes a resonator bank to them, snapped to a scale. Noise, grains or a second recording then "plays" that body. Its most ambitious feature is gliding between two bodies with optimal transport, which moves spectral energy between pitches instead of crossfading and has been reported running in real time ([Audio Transport, DAFx 2019](https://arxiv.org/pdf/1906.06763)).

**Long Exposure** follows Brian Eno's tape-loop method, where loops of about 20 to 30 seconds with incommensurable lengths each held a single sung note ([Parviainen, quoting Eno](https://teropa.info/blog/2016/07/28/javascript-systems-music.html)). Six loops capture the instrument's own output and your recordings, and degrade through tape-like stages.

I recommend Strata because it matches your whole brief (drones, planets, nature, synthesis plus audio), and because it can absorb Lithophone's best idea. Its resonator layer **is** a small Lithophone: that analysis link between recording and synthesis is what makes it more than a mixer. Long Exposure's loop memory is a natural second release.

The alternative is to build no new plugin and ship Cartographer's planned `sampled-sounds` change, described in `Cartographer/openspec/ROADMAP.md` as user samples feeding the grain cloud and bells. That is far less work and keeps one product. It also keeps the orbital metaphor, which fits planet drones well and forest ambience badly. Take that route if you mainly want recordings inside the instrument you have.

## Version one needs four layers, one conductor, eight controls

| Area | In version one | Left for later |
|---|---|---|
| Drone | Wavetable or additive voices in just intonation | Adaptive tuning |
| Cloud | Two recording slots granulated through `grains_core` | Corpus selection by descriptors |
| Resonator | 32 to 64 modes tuned from a slot's spectral peaks | Morphing, coupled modes |
| Weather | Filtered noise for wind, surf and rumble, plus sparse droplets | Full rain, fire and water models |
| Space | One shared feedback-delay-network reverb and one "distance" control | Shimmer, convolution |
| Stretch | Smeared drone version rendered on a background thread at load time | Live spectral freeze |
| Host | Standalone and VST3, MIDI note sets the root, state recall | Tempo sync, preset morphing, WAV export |
| Content | About 12 cleared recordings, user file loading, 10 presets | Data sonification, downloadable packs |

**The eight controls** are Seed, the Pleasantness/Eventfulness pad, Evolve, Time, Distance, Freeze and Root/Scale, plus per-layer levels as a mixer strip. Evolve copies the "Déjà Vu" idea from Mutable Instruments' Marbles: one knob moves from fresh random choices to a locked, repeating memory of them ([Sound on Sound](https://www.soundonsound.com/reviews/mutable-instruments-marbles), search summary). Distance copies Noctuary, where one parameter drives brightness, level, dryness and reverb together ([README](https://raw.githubusercontent.com/reneweller-coding/Noctuary/master/README.md)). Keep the layer levels: the author of a comparable six-layer generative instrument records a user noting their absence ([Gupta](https://arxiv.org/pdf/2607.00309)).

The **conductor** is one small control-rate module. It runs five to eight event loops with unrelated periods, moves timbre with random walks that are pulled back toward a centre, and changes scale or root rarely, with a long crossfade. Every choice comes from the seed and musical position, so a session renders the same way twice. Curate parameter ranges so that every seed sounds acceptable; a DDSP synth study found that users liked the interface (4.43/5) but criticised the default sound and scored control sufficiency only 2.71/5, from just seven testers ([Ganis et al.](https://arxiv.org/pdf/2103.07220)).

### Your two plugins supply the plumbing, not the signature sound

I read both READMEs, parts of both cores and Cartographer's roadmap. I did not build or run tests, review code quality, or look at your other projects or `_shared`.

| Reuse candidate | What it gives | What needs work |
|---|---|---|
| `grains_core` (Grains) | JUCE-free, allocation-free granular engine with seeded randomness and a sample buffer type | One source per engine, and `setSource` clears active grains, so swapping recordings needs two instances and a crossfade. Output is soft-limited inside each engine |
| Grains plugin shell | Sample loading and a path resolver for moved files | Loads up to 5 minutes per file (README) |
| Cartographer `Rng`, control grid | Seeded streams and block-size-independent output on a 32-sample grid | Extract into a shared library or copy |
| Cartographer `NoiseTexture` | Pink noise through a lowpass, a start for Weather | Needs more characters than one |
| Cartographer `GrainCloud` | Granulates a live 2.5 s buffer | Use `grains_core` for recordings instead |
| Cartographer `MasterStage` | Compact Freeverb-style reverb and limiter | Replace the reverb for very long, smooth tails |

The genuinely new work is the recording analysis, the tuned resonator bank, the conductor and the reverb. Build them in that order of risk: first an offline test that tunes resonators from three real recordings, because **if that does not sound good, the recommendation changes**. Then add the conductor and cloud, then weather, space and the editor. Each core piece suits your strict test-first setup, with tests for determinism, bounded output and no audio-thread allocation.

## Slow, constrained randomness beats cleverer algorithms

Unequal loops give practical non-repetition very cheaply. Taking Eno's three published loop lengths of 23½, 25⅞ and 29 15/16 seconds as exact, my arithmetic puts their joint realignment at about **27 days**. Each loop's content still repeats audibly, which is why slow mutation through Evolve matters. Voss and Clarke linked 1/f-like fluctuation to music in 1975 ([Nature](https://www.nature.com/articles/258317a0), search summary), though the breadth of that result has been challenged ([Times Higher Education](https://www.timeshighereducation.com/node/4571), search summary). Cellular automata tend to produce interesting but somewhat unmusical patterns ([algorithmic composition survey](https://arxiv.org/pdf/1402.0585), search summary), so I would keep them, L-systems and swarms out of version one. No comparative listening study of these methods for ambient music turned up.

On the synthesis side, granular, filtered noise, wavetables, resonator banks and a shared reverb are all cheap enough to stack, though that ranking rests on engineering estimates and needs profiling. The stretched sound comes from a simple recipe: keep each FFT frame's magnitudes, randomise its phases and overlap-add ([PaulStretch reference script](https://raw.githubusercontent.com/paulnasca/paulstretch_python/master/paulstretch_stereo.py), public domain). Rendering it at load time keeps it off the audio thread. When you move it into real time, note that JUCE's fallback FFT takes a spin lock on the current master branch ([source](https://raw.githubusercontent.com/juce-framework/JUCE/master/modules/juce_dsp/frequency/juce_FFT.cpp)); check your pinned version, or use the permissively licensed [PFFFT](https://raw.githubusercontent.com/marton78/pffft/master/README.md).

Neural synthesis is the wrong starting point. [RAVE](https://raw.githubusercontent.com/acids-ircam/RAVE/master/LICENSE) and its [plugin](https://raw.githubusercontent.com/acids-ircam/rave_vst/main/LICENSE) are licensed for non-commercial use only, the plugin was [archived in 2023](https://github.com/acids-ircam/rave_vst), and one study measured [best average latencies of about 245 to 440 ms, or 130 to 144 ms for a stripped-down causal variant](https://arxiv.org/html/2503.11562v2). Latency matters little for slow textures, but packaging, licensing and training data still do.

The market is busy. [VEIRA Atmosphere](https://veiraaudio.com/plugins/atmosphere) offers five layers plus a nature bed with seeded generation and no samples, [Liquid Sky's Sonic Weather Machine](https://synthanatomy.com/2026/12/liquid-sky-sonic-weather-machine-ambient-droning-and-processing-in-a-single-plugin-desktop-ipados.html) combines drones, grains and loaded audio, and [Cycles](https://www.native-instruments.com/products/cycles) does deep granular work on samples. My small survey surfaced no product built around **your recording tuning the synthesizer**. That is a lead to test, not proof of a gap.

## Licences decide what you can ship, for code and for sound

Grains is AGPL-3.0-or-later (its README), and I saw no licence file in Cartographer. If you hold all the copyright in your own code, you can license it again for a new product; I did not check contributors. The choice for Strata is then simple to state.

| If Strata is | You can use | You must avoid |
|---|---|---|
| Open source under AGPL | Your cores, [Noctuary](https://github.com/reneweller-coding/Noctuary), [Surge's GPL-3.0 libraries](https://github.com/surge-synthesizer/surge), after checking version compatibility | Non-commercial components such as RAVE |
| Closed source | Your own code, MIT code such as [Mutable Instruments' STM32 modules](https://github.com/pichenettes/eurorack), [Signalsmith](https://github.com/Signalsmith-Audio/dsp) and [DaisySP core](https://github.com/daisyaudio/DaisySP); a [JUCE commercial licence](https://juce.com/legal/juce-9-licence/) tier | GPL and AGPL code, including [several chowdsp modules](https://github.com/Chowdhury-DSP/chowdsp_utils) |

**Most "planet sounds" are not recordings of sound.** Voyager audio is [electric-field antenna data](https://space.physics.uiowa.edu/plasma-wave/voyager-audio.html), and Rosetta's "singing comet" is [magnetometer data raised about 10,000 times in frequency](https://sci.esa.int/web/rosetta/-/55034-the-singing-comet-67pchuryumov-gerasimenko). Perseverance did capture [real microphone audio on Mars](https://science.nasa.gov/mission/mars-2020-perseverance/sounds-of-mars/), including wind. Label presets accordingly.

| Source | Ship inside the plugin? |
|---|---|
| [NASA](https://www.nasa.gov/nasa-brand-center/images-and-media/) Mars clips | Likely yes, with credit, no logos or implied endorsement; the wording stresses educational and informational use, so record each file's terms |
| [space-audio.org](https://jupiter.physics.uiowa.edu/space-audio/citation.html) plasma waves | Yes, CC BY 4.0 with attribution |
| [US National Park Service](https://www.nps.gov/subjects/sound/gallery.htm) gallery | Yes, public domain, credit requested |
| [Freesound](https://freesound.org/help/faq/) | CC0 and CC BY yes (verify provenance); non-commercial no |
| [ESA comet audio](https://sci.esa.int/web/rosetta/-/55034-the-singing-comet-67pchuryumov-gerasimenko) | No commercial use without permission; other ESA items vary |
| [Sonniss GDC bundle](https://sonniss.com/gdc-bundle-license/) | No, the licence bars redistributing effects as effects |
| BBC Sound Effects | No without a separate licence ([secondary source](https://cdm.link/bbc-gives-away-16k-wav-sound-effects-disallows-using/)); primary terms not read |

Keep a manifest for every bundled file with its address, date, licence and credit line. None of this is legal advice, and no patent clearance search was done.

## Conclusion

The distinctive instrument here is not another drone generator. It is one in which a recording changes what the synthesizer does: its peaks become the tuning of the resonators, its stretched spectrum becomes the ground, and its grains become the inhabitants. That gives a user with limited controls something personal that factory presets cannot, because loading a different forest or a different Mars clip changes the whole world and not one layer of it.

The open question is musical, not technical: whether peak-tuned resonators from noisy field recordings sound like a place or like a ringing filter. A small offline prototype on three recordings answers it before you commit to a new plugin, a new editor or a licence. If it fails, add recordings to Cartographer and save the effort.
