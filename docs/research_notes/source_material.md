# Source material for an ambient soundworld synthesizer: planetary sounds, field recordings, licences

Research date: 29 December 2026. Not legal advice.

How to read the citations: quotes come from a fetch tool that summarises pages through a small model, so re-check any wording against the live page before relying on it legally. **[snippet]** marks a claim taken only from a search-result summary (the page itself was not opened). "Bundling" means shipping the audio files inside a plugin that is distributed, possibly sold.

## What are "planet recordings" really?

### Takeaway
Most famous "space sounds" (Voyager, Cassini, Juno-type plasma waves, Rosetta's "singing comet", Chandra sonifications) are not acoustic recordings. True microphone recordings from other worlds are few: Perseverance on Mars and the Huygens acoustic sensor on Titan (and the latter's ESA clip is a "laboratory reconstruction").

### Cited Findings
Classification:

| Material | Type | Processing |
|---|---|---|
| Perseverance SuperCam and EDL (chassis) microphones | True acoustic | Editing of public clips not stated |
| Huygens HASI acoustic sensor, ESA "File 1" | Acoustic, reconstructed | Several samples combined into ~1 min |
| Huygens radar, ESA "File 2" | Sonified radar echoes | Converted to audible sound |
| InSight seismometer | Real mechanical vibration (not a microphone) | Original plus a version raised two octaves |
| InSight pressure sensor (APSS) | Real pressure fluctuations (not a microphone) | Sped up 100x |
| Voyager PWS plasma waves | Electric-field antenna data, audified | Near real time |
| Rosetta "singing comet" | Magnetometer data, sonified | Frequencies raised ~10,000x |
| Chandra/Webb/Hubble sonifications | Artistic data mapping | Instruments/synth assigned to data |

- Perseverance's SuperCam microphone page calls its clip the "First Acoustic Recording of Laser Shots on Mars", and it also captured wind; the side-mounted EDL mic recorded rover driving sounds — [NASA Science, Sounds of Mars](https://science.nasa.gov/mission/mars-2020-perseverance/sounds-of-mars/)
- SuperCam's mic records pressure fluctuations from 20 Hz up to 12.5 kHz or 50 kHz, at 25 or 100 kHz sampling — [Nature 2022, "In situ recording of Mars soundscape"](https://doi.org/10.1038/s41586-022-04679-0) [snippet]
- The same Mars page includes a Voyager Golden Record greeting rendered "As it would sound on Earth, and Mars". It is not a Mars recording — [NASA Science](https://science.nasa.gov/mission/mars-2020-perseverance/sounds-of-mars/)
- Huygens File 1 comes from HASI's acoustic sensor and is described as "a laboratory reconstruction of the sounds heard by Huygens' microphones"; File 2 "was produced by converting into audible sounds some of the radar echoes received by Huygens" — [ESA, Sounds of an alien world](https://www.esa.int/Science_Exploration/Space_Science/Cassini-Huygens/Sounds_of_an_alien_world)
- InSight's seismometer picked up lander vibrations from wind over the solar panels (1 Dec 2018, 10–15 mph winds); NASA released the original and a version raised two octaves — [NASA/JPL, InSight hears Martian winds](https://www.jpl.nasa.gov/news/nasa-insight-lander-hears-martian-winds/) [snippet]
- The InSight air-pressure sample was sped up by a factor of 100 — [NASA Science, sounds from InSight's pressure sensor](https://science.nasa.gov/resource/sounds-from-insights-pressure-sensor-on-mars?site=insight) [snippet]
- Voyager's wideband instrument samples the **electric field on a dipole antenna** at 28,800 4-bit samples/s with automatic gain control; audio is "slightly better than telephone quality"; packet gaps are removed so playback takes 1600/1728 of real time; no noise is removed — [University of Iowa, Voyager audio](https://space.physics.uiowa.edu/plasma-wave/voyager-audio.html)
- JPL: the interstellar "sounds" are plasma waves detected by the antennas, amplified and played through a speaker — [JPL PIA17045](https://www.jpl.nasa.gov/images/pia17045-voyager-captures-sounds-of-interstellar-space) [snippet]
- Rosetta's singing comet is RPC-Mag magnetometer data, with frequencies "increased by a factor of about 10 000", compiled by composer Manuel Senfft — [ESA Science](https://sci.esa.int/web/rosetta/-/55034-the-singing-comet-67pchuryumov-gerasimenko)
- NASA/Chandra sonifications assign each wavelength to a different instrument or synthesized sound (e.g. piano for X-ray, strings/brass for infrared in Cas A) and release layers separately — [NASA Science, astronomy data sonification](https://science.nasa.gov/open-science/astronomy-data-sonification/)

### Inferences
- Product copy should not call plasma-wave or sonified material "the sound of a planet". "Sonified plasma-wave data from..." is accurate.
- Perseverance clips are the best real-acoustic source. Much of the interesting content is rover noise and may need spectral processing to become ambient pads.
- Chandra-style sonifications are musical compositions more than raw data. As source material they behave like someone's music.
- A raw data series is reusable more freely than a finished sonification made from it by a third party (see the Rosetta case below).

### Gaps
- **Cassini and Juno** plasma-wave clips were not researched at page level. That they are sonified radio/plasma data, not acoustic, is background knowledge (unverified here). Their per-clip terms were not checked.
- Whether NASA's published Perseverance clips are filtered or denoised was not established.

## Licence and usage terms: NASA, ESA, other agencies

### Takeaway
NASA/JPL material is generally usable commercially (no endorsement, no logos, third-party and personality rights excepted), and University of Iowa space audio is CC BY 4.0. ESA is **per item**: some audio is CC BY-SA IGO, some is explicitly non-commercial or needs permission.

### Cited Findings
NASA
- NASA content (images, audio, video, media) "generally [is] not subject to copyright in the United States". The guidance grants use for "educational or informational purposes"; use must not explicitly or implicitly convey NASA endorsement — [NASA images and media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/)
- NASA sometimes uses third-party copyrighted material; "NASA's use does not convey any rights to others to use the same material" — [same](https://www.nasa.gov/nasa-brand-center/images-and-media/)
- Insignia/logotype/identifiers are legally protected. Commercial use of an identifiable person (audio included) may need that person's permission; current astronauts and employees cannot have names/likenesses displayed in commercial material — [same](https://www.nasa.gov/nasa-brand-center/images-and-media/)

JPL
- "Unless otherwise noted, images and video" on JPL sites "may be used for any purpose without prior permission", subject to special cases; third-party-owned material may restrict commercial use; no implied endorsement by NASA, JPL or Caltech; default credit "Courtesy NASA/JPL-Caltech." The policy text speaks of images and video, **not audio** — [JPL image use policy](https://www.jpl.nasa.gov/jpl-image-use-policy/)

University of Iowa (Voyager and other plasma-wave audio)
- The space-audio citation page licenses its audio under **Creative Commons Attribution 4.0** and asks for: "Original space audio recordings provided courtesy of NASA and The University of Iowa. https://space-audio.org/" (short form "Original audio from space-audio.org") — [citation page](https://jupiter.physics.uiowa.edu/space-audio/citation.html)
- **Conflict:** the older Iowa Voyager audio page says "© The University of Iowa 1994 - 2021. All rights reserved." and gives no reuse terms — [Voyager audio page](https://space.physics.uiowa.edu/plasma-wave/voyager-audio.html)
- CC BY 4.0 requires attribution and an indication of modifications; forbids imposing additional terms or applying "Effective Technological Measures" that restrict recipients' licensed rights; grants no endorsement — [CC BY 4.0 legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en)

Chandra / Smithsonian
- "No claim to copyright is being asserted" for Chandra content, usable under NASA guidelines; credit requested; logos excluded; multiwavelength/third-party material may be copyrighted by others; music or narration inside audio pieces may need permission from its source — [Chandra image use](https://chandra.harvard.edu/photo/image_use.html)

ESA
- Singing comet: "The audio file is copyright protected and is NOT available under any CC licensing." and "It may be used only for non-profit, education or personal use." Other uses require contacting Rosetta RPC-MAG — [ESA Science](https://sci.esa.int/web/rosetta/-/55034-the-singing-comet-67pchuryumov-gerasimenko)
- **Conflict:** the SoundCloud upload of the same sonification is reportedly listed as CC BY-NC-SA 4.0 — [SoundCloud, ESA "A Singing Comet"](https://soundcloud.com/esa/a-singing-comet) [snippet]. Both readings bar ordinary commercial use.
- The Philae touchdown sound is reportedly CC BY-SA IGO 3.0, credit ESA/Rosetta/Philae/SESAME/DLR — [ESA, the sound of touchdown](https://sci.esa.int/web/rosetta/-/55036-the-sound-of-touchdown) [snippet]
- ESA's SoundCloud licences vary by item; many are Share Alike, which permits commercial music if the result is released under the same licence (2015 article) — [CDM](https://cdm.link/2015/07/space-sounds-esa-now-free-use-soundcloud/)
- The Huygens sound page states no licence for either file — [ESA](https://www.esa.int/Science_Exploration/Space_Science/Cassini-Huygens/Sounds_of_an_alien_world)
- ESA science-archive terms reportedly require authorisation from ESA Legal before any commercial use of archive data or data products — [ESDC terms](https://cosmos.esa.int/web/esdc/terms-and-conditions) [snippet; scope is the archives, not necessarily ESA's public audio]

### Inferences
- Bundling-safe candidates: NASA-produced Mars microphone clips (credit NASA/JPL-Caltech, no logos, no endorsement) and space-audio.org files (CC BY 4.0, credit in manual and About box). NASA's "educational or informational" wording and JPL's images-and-video scope leave some room for doubt on a commercial audio product, so keeping a per-file record (URL, date, credit, page capture) is prudent. NASA status is stated as US copyright; it may differ elsewhere.
- CC BY 4.0 audio in a plugin: do not encrypt or obfuscate those files in a way that blocks recipients' rights, and do not let the EULA override CC BY for them. Shipping them as plain files with their own licence notice is the simple route.
- Do not bundle ESA audio without an item-level licence allowing it. Avoid Share Alike material in a commercial soundbank unless the obligations on derivatives are acceptable.
- Verify a space-audio.org file is actually on the CC BY site rather than assuming the CC grant covers the older Iowa pages.

### Gaps
- ESA's general images/videos terms page URL tried returned 404, and open.esa.int did not resolve; ESA's site-wide audio terms were not verified.
- Huygens audio licence: unknown. Ask ESA.
- Other agencies (JAXA, ISRO, CNES, CNSA, NOAA) were not researched. CNES/ISAE have a role in SuperCam's microphone (background knowledge, unverified), and whether that affects rights to the clips was not checked.
- The Voyager Golden Record contents include third-party music and recordings; their copyright status was not researched. Treat as not cleared.

## Field recording sources: can each be bundled in a product?

### Takeaway
Cleanest for bundling: Freesound **CC0**, NPS public-domain recordings, then CC BY with attribution. BBC RemArc, CC BY-NC and Sonniss GDC (as raw or modified sounds inside an instrument) are not acceptable without a separate licence.

### Cited Findings

| Source | Bundle raw audio in a commercial plugin? |
|---|---|
| Freesound CC0 | Yes (check provenance) |
| Freesound CC BY | Yes, with attribution and CC BY conditions |
| Freesound CC BY-NC / Sampling+ | No |
| Xeno-canto | Per recording; mostly NC (anecdotal), so usually no |
| BBC Sound Effects (RemArc) | No |
| NPS sound gallery | Yes, credit requested |
| Sonniss GDC bundle | No (not as sound effects in an instrument/library) |

Freesound
- CC0: "you can do pretty much what you want with the sound" (including selling), but not claim authorship. CC BY: credit creators. BY-NC: you "can't earn any money" with the work. Sampling+ is retired and also bars advertising use. The FAQ does not address software or plugins — [Freesound FAQ](https://freesound.org/help/faq/)
- Licence is chosen per sound by the uploader and applies to its metadata. The website terms say you may not use the Freesound **portal** for commercial purposes unless agreed in writing — [Freesound website ToS](https://freesound.org/help/tos_web/)
- API: commercial API terms are "negotiated on a case by case basis with UPF"; licence is non-transferable and non-sublicensable; no full copies of the database; content must follow its own licence — [Freesound API ToS](https://freesound.org/help/tos_api/)

Xeno-canto
- Each recordist chooses among several Creative Commons licences (BY, NC, SA, ND combinations, plus CC0); pages show recordist, licence and catalogue number — [xeno-canto terms](https://xeno-canto.org/about/terms) and [search help](https://xeno-canto.org/help/search) [snippet; the terms page refused the automated fetch]
- One third-party sample (US) found ~87% CC BY-NC-SA, ~10% BY-NC-ND, ~2% BY-SA, ~0 CC BY/CC0 — [GitHub issue](https://github.com/lightsailvr/BirdJournal/issues/41) [snippet, anecdotal]. Another reports a very different mix (mostly BY-SA) — [GitHub repo](https://github.com/Leo-Zh9/InsectSongCNN) [snippet]

BBC Sound Effects
- Secondary sources agree RemArc covers personal, educational and research use only; commercial use is licensed separately through Pro Sound Effects; sounds remain BBC copyright — [CDM](https://cdm.link/bbc-gives-away-16k-wav-sound-effects-disallows-using/), [copyrightfree.com](https://www.copyrightfree.com/resources/bbc-sound-effects/) [snippet]. Primary page (to check by hand): https://sound-effects.bbcrewind.co.uk/licensing

US National Park Service
- "The files are in the public domain and may be downloaded. Enjoy, and please give the appropriate credit." — [NPS Sound Gallery](https://www.nps.gov/subjects/sound/gallery.htm)
- Rocky Mountain library: public domain, "may be downloaded and used without limitation", credit NPS where appropriate — [NPS ROMO](https://www.nps.gov/romo/learn/photosmultimedia/soundlibrary.htm) [snippet]; Yellowstone's library is likewise described as public domain — [NPS Yellowstone](https://www.nps.gov/yell/photosmultimedia/soundlibrary.htm) [snippet]
- Not everything on NPS-hosted systems is public domain; NPGallery assets may require the copyright owner's permission — [NPGallery](https://npgallery.nps.gov/AssetDetail/a304806e-01fd-4d7c-b15c-2f00fb22f10b) [snippet]

Sonniss GDC bundles (licence v2.0, effective 27 August 2026)
- "Licensee may not distribute, publish, sub-license or otherwise supply the sound effects as sound effects to any other person", including modified or re-designed versions, alone or in a library, sample pack, asset pack, project template or SDK. Finished projects "may be shared, published and sold in the normal way". AI training use is prohibited. Terms are those published on the day of download — [Sonniss licence](https://sonniss.com/gdc-bundle-license/)

### Inferences
- A synth whose presets play back Sonniss audio hands users the sounds as sounds, so it very likely breaches the redistribution clause. Plugins are not named; get written permission from Sonniss if wanted. Older downloads may be under earlier terms.
- BY-NC material should be excluded even from a free plugin if there is any commercial angle (paid tier, promotion).
- Freesound CC0 is uploader-declared; vet for re-uploaded commercial content and keep a manifest. Download files manually and check each licence; an in-plugin Freesound browser would need a negotiated commercial API agreement.
- Bird recordings could also be sourced from Freesound CC0 or commissioned, avoiding Xeno-canto NC.

### Gaps
- BBC RemArc primary text not obtained (site blocks the fetcher), including exact redistribution/software wording.
- Xeno-canto current terms text not obtained.
- Other sources (Macaulay Library, NOAA acoustics, commercial CC0 packs) not researched.

## Alternatives: synthesize "planetary" sound or sonify open data

### Takeaway
Synthesizing from data or from scratch avoids most audio-licensing problems and suits a synthesizer. The established methods are audification, parameter mapping and model-based sonification.

### Cited Findings
- Audification is direct playback of a data stream as sound with only minor processing (e.g. speeding up seismic data into the audible range); parameter-mapping sonification links data values to pitch, loudness, timbre, duration, position, etc.; model-based sonification uses a simulated acoustic/physical system perturbed by data — [State-of-the-art report, arXiv 2402.16558](https://arxiv.org/html/2402.16558v2) [snippet]
- A systematic review of 179 publications found mappings are properly evaluated in only a small share of work — [Dubus & Bresin, PLoS ONE 2013](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3866150/) [snippet]
- NASA's team maps openly available telescope data to instruments/synth voices, a working example of parameter mapping — [NASA Science](https://science.nasa.gov/open-science/astronomy-data-sonification/)
- Spacecraft measurements behind the Iowa audio are generally available from science archives such as the Planetary Data System — [Iowa citation page](https://jupiter.physics.uiowa.edu/space-audio/citation.html) [snippet]

### Inferences
Design proposals (engineering judgement, not sourced):
- **Data to partials:** treat a spectrum or time series slice as amplitudes of an additive bank or an FFT-frame resynthesis, with log frequency mapping and random or phase-vocoder phases for drones.
- **Data to wavetable:** resample light curves, magnetometer windows or terrain profiles into single cycles; remove DC and band-limit per octave.
- **Data as modulation:** drive filter cutoff, grain density or resonator tuning from wind, pressure or orbital series. Usually more musical than raw audification.
- **Physical modelling:** noise excitation into resonator banks, with "atmosphere" presets (lowpass/absorption, speed-of-sound-scaled delay times) for a plausible Mars or Titan character. Label it as simulated.
- **Ship data, not audio:** small numeric tables rendered at runtime are compact and give generative variation.
- Licensing still attaches to datasets: check each one's terms (NASA vs ESA archives differ, see above). "Facts are not copyrightable" is jurisdiction-dependent and EU database rights may apply; not researched.

### Gaps
- No source found/checked on spectral-mapping synthesis specifically.
- Terms for PDS and other open data archives were not verified.
