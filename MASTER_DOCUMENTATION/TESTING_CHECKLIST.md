# Testing Checklist

Run through this once per pack after installing. If something sounds wrong, note the preset and which control (handle, shake, LFO), then adjust that one value in `config.json` rather than redesigning the preset.

## Before loading

- [ ] `python3 tools/validate_config.py` says `OK`
- [ ] Four WAVs present, named `1.wav`–`4.wav`, total under ~1 MB
- [ ] Copied to the **root** of the fx-mic disk, then ejected

## Per preset (orange button 0–3)

Test each with these sources:

- [ ] Whisper right on the mic
- [ ] Normal speaking voice
- [ ] Shouting or singing (watch for clipping)
- [ ] A sustained vowel ("aaah") for 5 seconds
- [ ] Its own sound (white button slot with the same number), then the other three

Then check the controls:

- [ ] **Handle** moves smoothly from rest to full with no sudden jump
- [ ] **Shake** gives an obvious transformation and settles back
- [ ] **LFO** (where used) moves at a musical rate

## In context

- [ ] Over a witch house instrumental at performance volume
- [ ] Into a mixer channel live: no feedback howl with reverb-heavy presets at your monitor level
- [ ] Recorded into the **OP-XY** as a sample: level and tail sound right after trimming
- [ ] Through the **EP-1320**: doesn't stack too much reverb (try the drier presets: Confessional, Iron Tongue, Possessed Receiver)

## Known things to listen for

| Preset | Watch for | Fix in config.json |
|---|---|---|
| Saint in Ruins | Echoes building too long at full handle (feedback reaches 0.8) | handle `depth` 0.4 → 0.3 |
| Moonwater | Pitch smear when moving the handle (delay time change) | intended; slow the handle, or lower handle `depth` |
| Possessed Receiver | Harsh when shaken while shouting | shake `depth` 14 → 8 |
| Digital Exorcism | Shrill at full handle (carrier ~1470 Hz) | handle `depth` 1400 → 900 |
| Iron Tongue | Very loud at full handle (amount 26) | handle `depth` 20 → 14 |
| Ritual Stutter | Chop too subtle or fully silent | LFO `depth` 0.5 up or down; LFO `speed` 4 → 2 for slower chops |
| The Choir Below | Choir voice wobbly | LFO `depth` 0.01 → 0.005 |
| Sleepwalking | Samples too slow/low at rest | SAMPLE `speed` 0.5 → 0.75, `pitch` -12 → -7 |
| Any reverb preset | Muddy low end on close-mic voice | raise REVERB `highpass-cutoff` by 0.1 |

## Undocumented behaviour to confirm on hardware

- **LFO depth direction:** the guide doesn't say whether LFO depth swings both ways around the starting value or only upward. Ritual Stutter is set so it chops either way; if it chops too hard, raise LOWPASS `cutoff` 0.45 → 0.55.
- **LFO speed units** aren't documented. If an LFO is far too fast or slow, scale `speed` by 2–4× and report back.
