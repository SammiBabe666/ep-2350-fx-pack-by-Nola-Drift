# Effect Reference

What this collection uses, taken from the [official EP-2350 guide](https://teenage.engineering/guides/ep-2350). Only these effects and parameters appear in the configs.

## Effects and ranges

| Effect | Parameter | Range | Notes |
|---|---|---|---|
| DELAY* | time | 0.0–1.1 | |
| | lowpass-cutoff, highpass-cutoff | 0.0–1.0 | darkens / thins the repeats |
| | wet-level, dry-level | 0.0–1.0 | |
| | echo | 0.0–1.0 | feedback |
| | cross-feed | 0.0–1.0 | stereo ping-pong amount |
| DIST | amount | 0.0–40.0 | |
| | mix | 0.0–1.0 | |
| EQUALISER | CUTOFF, Q | 0.0–1.0 | uppercase names (not used in these packs) |
| | GAIN | -1.0–1.0 | |
| HARMONY* | pitch | 0.5–2.0 | ratio: 0.5 = octave down, 1.0 = unison, 1.5 = fifth up, 2.0 = octave up |
| | dry-level | 0.0–1.0 | |
| LOWPASS | cutoff | 0.0–1.0 | |
| HIGHPASS | cutoff | 0.0–1.0 | |
| REVERB* | time, wet-level, dry-level | 0.0–1.0 | |
| | spring-mix | 0.0–1.0 | spring colour (there is no separate SPRING effect) |
| | highpass-cutoff | 0.0–1.0 | keeps low end out of the tail |
| RING | frequency | 0.0–20000.0 Hz | below ~40 Hz throbs, above ~300 Hz turns metallic |
| | mix | 0.0–1.0 | |
| SSB* | frequency | -20000.0–20000.0 Hz | shifts every partial by the same Hz, so it never stays in tune |
| SAMPLE | speed | 0.0–4.0 | |
| | pitch | -24.0–24.0 semitones | |
| | level, balance | 0.0–1.0 | |

\* Single instance: use once per effect chain.

## Chain order

Effects run top to bottom. The `row` in a modulation block is the zero-based position in `list`.

Every preset here starts with `{ "effect": "SAMPLE" }`, so your samples go through the whole chain. To make samples play dry in a preset, move it to the end of that `list`, then subtract 1 from every `row` in that preset's `handle`, `shake` and `lfo` (except a row that pointed at SAMPLE itself, which becomes the last row).

## Modulation

| Block | Keys | Behaviour |
|---|---|---|
| `handle` | `row`, `param`, `depth` | Handle position 0–100% adds 0 to `depth` to the starting value. Negative depth lowers it. |
| `handle` (LFO) | `"target": "lfo"`, `param`, `depth` | Handle drives the LFO instead, e.g. its `speed`. Used in RITUAL STUTTER. |
| `shake` | `row`, `param`, `depth` | Shaking adds `depth`. Timing is set by the device and isn't configurable. |
| `lfo` | `row`, `param`, `depth`, `shape`, `speed`, `phase` | Shapes: `sine`, `square`, `sawtooth`, `random` |

Starting value + handle depth stays inside the documented range for every preset in this collection.

## What the hardware can't do

- **No true stutter or granular engine.** RITUAL STUTTER fakes a chop with a square LFO slamming a lowpass open and shut.
- **No independent extra voices.** HARMONY is one pitched copy of the input.
- **Parallel `BUS` routing** is mentioned in the guide but its syntax isn't documented, so it isn't used here.
- **`trigger`** appears in one official example but isn't documented, so it isn't used here.
- **LFO speed units and whether LFO depth is one- or two-sided** aren't documented. Values here were chosen to work either way; see the testing checklist.
