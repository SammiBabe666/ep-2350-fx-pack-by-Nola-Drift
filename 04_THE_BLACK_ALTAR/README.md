# THE BLACK ALTAR
*Industrial Performance / Gothic Club / Rhythmic Vocals*  ·  part of the Nola Drift EP-2350 FX Collection

The mic as a live rhythmic weapon: an underground ritual inside an industrial club. Built for live witch house, darkwave and industrial sets and for transitions.

Includes **four original sounds**, one made for each effect (479 KB, under the ~1 MB limit). Swap in your own WAVs any time; see [Samples](#samples).

## 0 · IRON TONGUE

A thin, cutting, aggressively distorted voice. Low end is cut so it sits on top of a heavy mix instead of muddying it.

**Play it:** The handle is a drive knob: rest is bite, full push is a scream. Shake slams the distortion fully wet for a burst.

**Best for:** Shouted hooks, aggressive spoken word, live performance.

**Its sound: Iron Kick** (`1.wav`, white button slot 0, `oneshot`, 1.6 s). A distorted kick fused with an anvil clank and a cathedral bell strike, with a screwed ghost tail. Dry start so it plays on the beat.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `HIGHPASS` (cutoff 0.25) → `DIST` (amount 6, mix 0.6) → `LOWPASS` (cutoff 0.75) |
| **Handle** | row 2 DIST `amount` +20 (6 → 26) |
| **Shake** | row 2 DIST `mix` +0.4 (0.6 → 1) |
| **LFO** | none |

</details>

## 1 · RITUAL STUTTER

A square LFO slams a filter open and shut, chopping the voice into a gated, rhythmic stutter with a short echo behind it. It isn't a true sample-stutter engine, but it hits like one.

**Play it:** The handle speeds up the chop from a slow pulse to a fast flutter. Shake kicks in distortion.

**Best for:** Chants, held vowels, rhythmic vocal chops, build-ups.

**Its sound: Altar Chant** (`2.wav`, white button slot 1, `oneshot`, 3.1 s). A distorted D-minor choir stab ("HAA") with a long decay, so the stutter has something to chop. Reverse swell in.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `LOWPASS` (cutoff 0.45) → `DELAY` (time 0.18, echo 0.3, lowpass-cutoff 0.6, highpass-cutoff 0.3, wet-level 0.3, dry-level 1) → `DIST` (amount 3, mix 0) |
| **Handle** | LFO `speed` +12 |
| **Shake** | row 3 DIST `mix` +0.7 (0 → 0.7) |
| **LFO** | square on row 1 `cutoff`, depth 0.5, speed 4 |

</details>

## 2 · FLESH MACHINE

Very low ring modulation becomes a mechanical throb; push it and the voice turns to metal. A filter keeps it dark.

**Play it:** Pushing the handle raises the ring carrier from a throb to a metallic drone. Shake rips the filter open. A sawtooth LFO adds a mechanical ratchet.

**Best for:** Industrial vocal percussion, cyborg voices, mechanical textures.

**Its sound: Coffin Nails** (`3.wav`, white button slot 2, `oneshot`, 3.0 s). Four hammer blows nailing a coffin lid shut, each followed by a chain rattle, over a moaning voice and a low motor drone.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `RING` (frequency 30, mix 0.55) → `LOWPASS` (cutoff 0.5) → `HIGHPASS` (cutoff 0.1) |
| **Handle** | row 1 RING `frequency` +600 (30 → 630) |
| **Shake** | row 2 LOWPASS `cutoff` +0.45 (0.5 → 0.95) |
| **LFO** | sawtooth on row 1 `frequency`, depth 40, speed 2 |

</details>

## 3 · FINAL INVOCATION

A big, saturated voice in a dark hall. Dramatic and powerful, made for the moment before the drop.

**Play it:** Pushing the handle builds the distortion. Shake floods the reverb for transitions and endings.

**Best for:** Drops, climaxes, final words of a set.

**Its sound: Invocation Loop** (`4.wav`, white button slot 3, `startstop`, 3.4 s). A half-time witch house beat at 140 BPM (felt at 70): distorted kicks, an 808-style sub drop, triplet hi-hats, metal clanks, choir stabs and a D drone. Loops seamlessly: press once to start, again to stop.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `HIGHPASS` (cutoff 0.12) → `DIST` (amount 5, mix 0.45) → `LOWPASS` (cutoff 0.65) → `REVERB` (time 0.7, wet-level 0.3, dry-level 0.85, highpass-cutoff 0.25) |
| **Handle** | row 2 DIST `amount` +18 (5 → 23) |
| **Shake** | row 4 REVERB `wet-level` +0.6 (0.3 → 0.9) |
| **LFO** | none |

</details>

## Samples

| Slot | File | Sound | Mode | Length | Made for |
|---|---|---|---|---|---|
| 0 | `samples/1.wav` | Iron Kick | `oneshot` | 1.6 s | IRON TONGUE |
| 1 | `samples/2.wav` | Altar Chant | `oneshot` | 3.1 s | RITUAL STUTTER |
| 2 | `samples/3.wav` | Coffin Nails | `oneshot` | 3.0 s | FLESH MACHINE |
| 3 | `samples/4.wav` | Invocation Loop | `startstop` | 3.4 s | FINAL INVOCATION |

Every sound is original and synthesized from scratch in D minor: mono, 16-bit, 22.05 kHz. They were made with [`tools/make_samples.py`](../tools/make_samples.py). Each preset starts with `SAMPLE`, so every slot plays through whichever effect is active. Try each sound through all four presets, not only its own.

**Using your own sounds:** replace any of `1.wav`–`4.wav` with your own WAV (mono or stereo, up to 96 kHz, ~1 MB total for all four). More Nola Drift base samples: [WitchHouseFXforep2350](https://github.com/SammiBabe666/WitchHouseFXforep2350) ([Vol. I](https://github.com/SammiBabe666/WitchHouseFXforep2350/tree/main/vol-1-witch-house) · [Vol. II](https://github.com/SammiBabe666/WitchHouseFXforep2350/tree/main/vol-2-nola-drift)). If a new sound suits a different play mode, change its `playmode` in `config.json`.

## Install

1. Connect the EP-2350 by USB-C and power it on with the handle. The **fx-mic** disk appears.
2. Copy `config.json` and the four WAVs from `samples/` to the **root** of the disk (not into a folder).
3. Eject. The mic restarts with the pack loaded.

Optional check before copying: `python3 tools/validate_config.py 04_THE_BLACK_ALTAR/config.json` from the repo root.
