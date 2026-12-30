# Strata

Working name for a generative ambient instrument (JUCE/C++, standalone and VST3) that creates
slowly evolving textures from synthesis and audio recordings, with limited user control.

No plugin code yet. The current stage is testing the core idea.

## Where things are

- `docs/Generative ambient synth ideas.md` - concepts, recommended first version, licences
- `docs/research_notes/` - source notes behind the report
- `test-audio/` - test recordings (not in git); download links, licences and credits in `MANIFEST.md`
- `resonator-test/` - throwaway Python prototype; see its `README.md`

## Status (2026-12-30)

Question under test: can a recording tune the synth and still sound like a place?

- The listener liked `02` (noise through resonators snapped to D minor pentatonic) on all three
  recordings, in `resonator-test/renders/`.
- At 40 peaks that bank is close to the whole scale, so it does not show that the recording matters.
- Spectral peaks are unstable for wind and forest. Mars peaks are stable, mostly one ~195 Hz series.
- A sparser 8-resonator set is rendered in `resonator-test/renders_8modes/`. Not listened to yet.

## Next step

In `resonator-test/renders_8modes/`, for wind and Mars:

1. Does `02` still sound good with so few resonators?
2. Does `02` sound more like the place than `02c` (same scale, different notes), or only different?

Skip forest: its two banks share too many notes.

If the recording's notes make no audible difference, keep scale plus resonators for pitch and use
the recording for texture, movement and loudness shape instead.

## Open decisions

- Licence: AGPL or closed source (limits which outside code can be used).
- Whether Cartographer moves in a similar direction.
