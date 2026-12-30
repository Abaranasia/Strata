# Test audio manifest

Date accessed for all files: 2026-12-29. No ffmpeg on this machine, so no WAV copies of the MP3 files were made.
None of the files were auditioned by ear: human-noise and content notes come from the source page descriptions only.

## Licence statements

**NPS Rocky Mountain sound library** (https://www.nps.gov/romo/learn/photosmultimedia/soundlibrary.htm), verbatim:

> "The recordings found here are in the public domain and may be downloaded and used without limitation; however, please credit the \"National Park Service\" where appropriate."

The statement is on the library index page. The "Natural Soundscapes" page that hosts the two files shows only "Credit / Author: J. Job" and no licence line of its own. The index page says the files were recorded by Jacob Job, "a researcher with Colorado State University and the NPS Natural Sounds & Night Skies Division".

**NASA Images and Media Usage Guidelines** (https://www.nasa.gov/nasa-brand-center/images-and-media/), verbatim excerpts. This is NOT CC0:

> "NASA content – images, audio, video, and media files used in the rendition of 3-dimensional models, such as texture maps and polygon data in any format – generally are not subject to copyright in the United States."

> "NASA should be acknowledged as the source of the material."

> "If the NASA material is to be used for commercial purposes, including advertisements, it must not explicitly or implicitly convey NASA's endorsement of commercial goods or services."

## 1. Wind

- Local path: `wind\romo-WindAmbientGemLakeROMO52516Final1.mp3`
- Title: Wind Soundscape from Gem Lake (Rocky Mountain National Park; recorded 2016-05-25, 6:45 AM)
- Source page: https://www.nps.gov/romo/learn/photosmultimedia/sounds-ambient-soundscapes.htm
- Direct URL: https://www.nps.gov/nps-audiovideo/legacy/mp3/imr/avElement/romo-WindAmbientGemLakeROMO52516Final1.mp3
- Licence: NPS Rocky Mountain statement above (public domain)
- Credit: National Park Service / J. Job
- Format: MP3, VBR, 48 kHz, stereo, 271.5 s, 8,602,680 bytes
- SHA-256: aa4bd8042d04eb6b956bc1721fe6856145526bda5ff89edd8bc78559cd38451c
- Caveats: lossy. May contain wildlife or other background sounds.

## 2. Forest / birds

- Local path: `forest\romo-FinchLakeAmbientROMO62016Final1.mp3`
- Title: Morning Soundscape from Finch Lake (recorded 2016-06-20, about 7:30 AM)
- Source page: https://www.nps.gov/romo/learn/photosmultimedia/sounds-ambient-soundscapes.htm
- Direct URL: https://www.nps.gov/nps-audiovideo/legacy/mp3/imr/avElement/romo-FinchLakeAmbientROMO62016Final1.mp3
- Licence: NPS Rocky Mountain statement above (public domain)
- Credit: National Park Service / J. Job
- Format: MP3, 192 kbps CBR, 44.1 kHz, stereo, 2549.9 s (about 42 min 30 s), 61,111,364 bytes
- SHA-256: 0d71302843d107b706717c6ea593c11366d5678ce00635f39913b392dba687fb
- Caveats: lossy. Remote site (about 4.5 miles from the trailhead), but not checked for aircraft or people.

## 3. Mars (Perseverance side microphone, 2021-02-20)

- Source page: https://science.nasa.gov/resource/nasas-perseverance-rover-microphone-captures-sounds-from-mars/
- Title: NASA's Perseverance Rover Microphone Captures Sounds from Mars
- Page credit: NASA/JPL-Caltech
- Licence: NASA media guidelines above (not CC0). Page date February 22, 2021.
- Format of both: WAV PCM 16-bit, 48 kHz, 2 channels (both channels identical, so effectively mono), 18.02 s
- Page description: "In the first set, sounds from the rover itself dominate. In the second set, the sound was filtered to make sounds from Mars more audible. You can hear a little wind in the second set."

### 3a. Filtered (rover noise reduced)

- Local path: `mars\filtered\45704_1st_Sounds_from_Mars_filters_out_rover_self-noise.wav`
- Direct URL: https://assets.science.nasa.gov/content/dam/science/psd/mars/downloadable_items/4/5/45704_1st_Sounds_from_Mars_filters_out_rover_self-noise.wav
- Size: 3,474,680 bytes
- SHA-256: 91fa1e9312217bf6da367ea280a8cf9f5e59cfd1be74f3bdab8784fbf51a11fc
- Caveats: processed by NASA, so its spectral peaks reflect the filtering. Under the 20 s target.

### 3b. Original (with rover noise)

- Local path: `mars\original\45705_1st_Sounds_from_Mars_includes_rover_self-noise.wav`
- Direct URL: https://assets.science.nasa.gov/content/dam/science/psd/mars/downloadable_items/4/5/45705_1st_Sounds_from_Mars_includes_rover_self-noise.wav
- Size: 3,474,642 bytes
- SHA-256: 9c0365931ea2b9c8bd213b769856f54664a3c7db243dd203556a731e8b9b149b
- Caveats: rover machinery dominates. Under the 20 s target.

## Before commercial bundling

- "Not subject to copyright in the United States" does not settle rights in other countries.
- Do not use NASA, JPL or NPS names or logos in a way that implies endorsement.
- The JPL image use policy page (https://www.jpl.nasa.gov/jpl-image-use-policy) refused automated access (HTTP 403) and was not reviewed. The files are credited NASA/JPL-Caltech, so read it in a browser first.

## Considered and not used

- SuperCam Mars wind (sol 1 and sol 4): credited NASA/JPL-Caltech/LANL/CNES/CNRS/ISAE-Supaero; partner rights are unclear.
