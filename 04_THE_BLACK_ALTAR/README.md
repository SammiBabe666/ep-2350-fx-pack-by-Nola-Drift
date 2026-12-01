# The Black Altar

*Industrial Performance / Gothic Club / Rhythmic Vocals.* The mic as a live rhythmic weapon: an underground ritual inside an industrial club. Built for live witch house, darkwave and industrial sets and for transitions.

Four effects (orange button) and four original sounds (white button), one made for each effect. Install it on its own; see the [main README](../README.md#install-a-pack).

## At a glance

| Slot | Preset | At rest | Handle (push) | Shake | LFO |
|---|---|---|---|---|---|
| 1 | **Iron Tongue** | Thin, cutting, aggressive drive | Drive climbs from bite to scream | Distortion goes fully wet | — |
| 2 | **Ritual Stutter** | Filter slams open and shut, chopping the voice | The chop speeds up | Distortion kicks in | Square wave gating the filter: the chop itself |
| 3 | **Flesh Machine** | Sub-audio ring mod, a mechanical throb | Throb rises into a metal drone | Filter rips open | Sawtooth ratchet on the ring frequency |
| 4 | **Final Invocation** | Saturated voice in a dark hall | Distortion builds | Reverb floods | — |

## Presets

### Slot 1: Iron Tongue
`SAMPLE → HIGHPASS → DIST → LOWPASS`

A thin, cutting, aggressively distorted voice. Low end is cut so it sits on top of a heavy mix instead of muddying it.

- **Handle:** DIST amount goes from 6 to 26. Drive climbs from bite to scream.
- **Shake:** DIST mix goes from 0.6 to 1. Distortion goes fully wet.
- **No LFO.** The handle and shake carry the movement.
- **Use it for:** shouted hooks, aggressive spoken word, live performance.
- **Its sound:** sample 1, *Iron Kick*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `HIGHPASS` | cutoff 0.25 |
| 2 | `DIST` | amount 6, mix 0.6 |
| 3 | `LOWPASS` | cutoff 0.75 |

</details>

### Slot 2: Ritual Stutter
`SAMPLE → LOWPASS → DELAY → DIST`

A square LFO slams a filter open and shut, chopping the voice into a gated, rhythmic stutter with a short echo behind it. It isn't a true sample-stutter engine, but it hits like one.

- **Handle:** LFO speed goes from 4 to 16. The chop speeds up.
- **Shake:** DIST mix goes from 0 to 0.7. Distortion kicks in.
- **LFO:** square (speed 4) moves LOWPASS cutoff ±0.5. Square wave gating the filter: the chop itself.
- **Use it for:** chants, held vowels, rhythmic vocal chops, build-ups.
- **Its sound:** sample 2, *Altar Chant*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `LOWPASS` | cutoff 0.45 |
| 2 | `DELAY` | time 0.18, echo 0.3, lowpass-cutoff 0.6, highpass-cutoff 0.3, wet-level 0.3, dry-level 1 |
| 3 | `DIST` | amount 3, mix 0 |

</details>

### Slot 3: Flesh Machine
`SAMPLE → RING → LOWPASS → HIGHPASS`

Very low ring modulation becomes a mechanical throb; push it and the voice turns to metal. A filter keeps it dark.

- **Handle:** RING frequency goes from 30 to 630. Throb rises into a metal drone.
- **Shake:** LOWPASS cutoff goes from 0.5 to 0.95. Filter rips open.
- **LFO:** sawtooth (speed 2) moves RING frequency ±40. Sawtooth ratchet on the ring frequency.
- **Use it for:** industrial vocal percussion, cyborg voices, mechanical textures.
- **Its sound:** sample 3, *Coffin Nails*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `RING` | frequency 30, mix 0.55 |
| 2 | `LOWPASS` | cutoff 0.5 |
| 3 | `HIGHPASS` | cutoff 0.1 |

</details>

### Slot 4: Final Invocation
`SAMPLE → HIGHPASS → DIST → LOWPASS → REVERB`

A big, saturated voice in a dark hall. Dramatic and powerful, made for the moment before the drop.

- **Handle:** DIST amount goes from 5 to 23. Distortion builds.
- **Shake:** REVERB wet-level goes from 0.3 to 0.9. Reverb floods.
- **No LFO.** The handle and shake carry the movement.
- **Use it for:** drops, climaxes, final words of a set.
- **Its sound:** sample 4, *Invocation Loop*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `HIGHPASS` | cutoff 0.12 |
| 2 | `DIST` | amount 5, mix 0.45 |
| 3 | `LOWPASS` | cutoff 0.65 |
| 4 | `REVERB` | time 0.7, wet-level 0.3, dry-level 0.85, highpass-cutoff 0.25 |

</details>

## What the samples play (white button)

Press the **white button** to pick a sample, then the **grey button** to play it.

- **oneshot:** plays once, all the way through.
- **hold:** plays while you hold the grey button.
- **startstop:** press once to start it looping, press again to stop.

Every preset puts `SAMPLE` first in its chain, so each sound runs through whichever effect is active.

All are original, synthesized from scratch in D minor: mono, 16-bit, 22.05 kHz. The four total **479 KB**.

| Slot | File | Sound | What it is | Length | Mode | Made for |
|---|---|---|---|---|---|---|
| 1 | `samples/1.wav` | **Iron Kick** | A distorted kick fused with an anvil clank and a cathedral bell strike, with a screwed ghost tail. Dry start so it plays on the beat. | 1.6 s | oneshot | Iron Tongue |
| 2 | `samples/2.wav` | **Altar Chant** | A distorted D-minor choir stab ("HAA") with a long decay, so the stutter has something to chop. Reverse swell in. | 3.1 s | oneshot | Ritual Stutter |
| 3 | `samples/3.wav` | **Coffin Nails** | Four hammer blows nailing a coffin lid shut, each followed by a chain rattle, over a moaning voice and a low motor drone. | 3.0 s | oneshot | Flesh Machine |
| 4 | `samples/4.wav` | **Invocation Loop** | A half-time witch house beat at 140 BPM (felt at 70): distorted kicks, an 808-style sub drop, triplet hi-hats, metal clanks, choir stabs and a D drone. Loops seamlessly: press once to start, again to stop. | 3.4 s | startstop | Final Invocation |

**Your own sounds:** replace any `samples/N.wav` with your own WAV (mono or stereo, up to 96 kHz, ~1 MB total), and change its `playmode` in `config.json` if needed. More Nola Drift base samples: [WitchHouseFXforep2350](https://github.com/SammiBabe666/WitchHouseFXforep2350).

## Install

1. Connect the FX-MIC to your computer with USB-C while it's on. A disk called **fx-mic** appears.
2. Back up the `config.json` and `1.wav`–`4.wav` already on the disk if you want to keep them.
3. Copy these five files from **one** pack folder to the **root** of the disk, not into a subfolder:
   `config.json` plus `samples/1.wav`, `2.wav`, `3.wav`, `4.wav`
4. Eject the disk. The mic restarts and loads the pack.

If the mic won't start after a bad edit, hold the **white and grey buttons** while powering on with it connected to the computer, then copy a valid `config.json` back.

Check edits first with `python3 tools/validate_config.py 04_THE_BLACK_ALTAR/config.json` from the repo root.
