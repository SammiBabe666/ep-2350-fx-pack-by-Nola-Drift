# DEAD FREQUENCY
*Industrial / Witch House / Analog Horror*  ·  part of the Nola Drift EP-2350 FX Collection

The mic as a possessed radio, damaged transmitter or dying intercom. The most aggressive and experimental pack, for industrial vocal samples, witch house drops and horror interludes.

Includes **four original sounds**, one made for each effect (839 KB, under the ~1 MB limit). Swap in your own WAVs any time; see [Samples](#samples).

## 0 · POSSESSED RECEIVER

Your voice is buried inside an overdriven, nearly untuned radio. Dark, crushed and narrow, with a jittery random flutter like a failing signal.

**Play it:** Pushing the handle tunes the signal in: the filter opens and the voice comes through clearly. Shake overloads the receiver with a burst of extra distortion.

**Best for:** Horror interludes, "voice from the other side" spoken word, witch house intros.

**Its sound: Tuning Sweep** (`1.wav`, white button slot 0, `oneshot`, 4.7 s). Static and a falling heterodyne whistle while someone turns the dial, until a ghostly D-minor choir almost tunes in, then drops out.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `HIGHPASS` (cutoff 0.15) → `DIST` (amount 14, mix 0.55) → `LOWPASS` (cutoff 0.18) |
| **Handle** | row 3 LOWPASS `cutoff` +0.65 (0.18 → 0.83) |
| **Shake** | row 2 DIST `amount` +14 (14 → 28) |
| **LFO** | random on row 3 `cutoff`, depth 0.05, speed 6 |

</details>

## 1 · BROKEN TRANSMISSION

The voice is frequency-shifted so it never sits in tune: metallic, alien, uneasy. A short slapback echo makes it sound like a bad satellite link.

**Play it:** The handle detunes the shift further and further toward a robotic shriek. Shake spikes the echo feedback for a burst of repeats. A random LFO wobbles the shift constantly.

**Best for:** Robotic spoken word, haunted announcements, glitchy transitions.

**Its sound: Séance Code** (`2.wav`, white button slot 1, `oneshot`, 4.9 s). Detuned bell tones tapping out "N-O-L-A" in Morse code over a faint, moaning choir and radio hiss. Reverse swell in.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `HIGHPASS` (cutoff 0.2) → `SSB` (frequency 120) → `DELAY` (time 0.22, echo 0.45, lowpass-cutoff 0.5, highpass-cutoff 0.3, wet-level 0.3, dry-level 1) |
| **Handle** | row 2 SSB `frequency` +900 (120 → 1020) |
| **Shake** | row 3 DELAY `echo` +0.4 (0.45 → 0.85) |
| **LFO** | random on row 2 `frequency`, depth 60, speed 3 |

</details>

## 2 · DIGITAL EXORCISM

Ring modulation turns the voice into a growling, mechanical demon, then distortion roughens it further.

**Play it:** Pushing the handle sweeps the ring carrier up from a low growl (70 Hz) into a metallic shriek. Shake doubles the distortion. A slow LFO keeps the growl moving.

**Best for:** Demon voices, aggressive drops, industrial vocal percussion.

**Its sound: Demon Scream** (`3.wav`, white button slot 2, `hold`, 4.2 s). A falling, bit-crushed vocal shriek gated into a stutter, over a distorted D sub. Plays only while held, so you can chop it.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `RING` (frequency 70, mix 0.5) → `DIST` (amount 8, mix 0.35) → `LOWPASS` (cutoff 0.6) |
| **Handle** | row 1 RING `frequency` +1400 (70 → 1470) |
| **Shake** | row 2 DIST `amount` +16 (8 → 24) |
| **LFO** | sine on row 1 `frequency`, depth 20, speed 0.5 |

</details>

## 3 · THE SIGNAL DIES

A thin, faraway transmission: everything below the mid-range is cut away and the voice drifts in dark echoes, like the last broadcast before the station goes silent.

**Play it:** The handle opens the high-pass filter back down, so the voice gains body as you push. Shake raises the echo intensity. A very slow LFO makes the signal fade in and out.

**Best for:** Outros, transitions, distant voices in ambient tracks.

**Its sound: Dead Air** (`4.wav`, white button slot 3, `startstop`, 5.7 s). An abandoned frequency: mains hum, static, a descending interval signal and a ghost choir rising and falling. Loops seamlessly: press once to start, again to stop.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `HIGHPASS` (cutoff 0.65) → `DELAY` (time 0.5, echo 0.5, lowpass-cutoff 0.45, highpass-cutoff 0.4, wet-level 0.4, dry-level 0.9) → `LOWPASS` (cutoff 0.7) |
| **Handle** | row 1 HIGHPASS `cutoff` -0.6 (0.65 → 0.05) |
| **Shake** | row 2 DELAY `echo` +0.4 (0.5 → 0.9) |
| **LFO** | sine on row 1 `cutoff`, depth 0.05, speed 0.2 |

</details>

## Samples

| Slot | File | Sound | Mode | Length | Made for |
|---|---|---|---|---|---|
| 0 | `samples/1.wav` | Tuning Sweep | `oneshot` | 4.7 s | POSSESSED RECEIVER |
| 1 | `samples/2.wav` | Séance Code | `oneshot` | 4.9 s | BROKEN TRANSMISSION |
| 2 | `samples/3.wav` | Demon Scream | `hold` | 4.2 s | DIGITAL EXORCISM |
| 3 | `samples/4.wav` | Dead Air | `startstop` | 5.7 s | THE SIGNAL DIES |

Every sound is original and synthesized from scratch in D minor: mono, 16-bit, 22.05 kHz. They were made with [`tools/make_samples.py`](../tools/make_samples.py). Each preset starts with `SAMPLE`, so every slot plays through whichever effect is active. Try each sound through all four presets, not only its own.

**Using your own sounds:** replace any of `1.wav`–`4.wav` with your own WAV (mono or stereo, up to 96 kHz, ~1 MB total for all four). More Nola Drift base samples: [WitchHouseFXforep2350](https://github.com/SammiBabe666/WitchHouseFXforep2350) ([Vol. I](https://github.com/SammiBabe666/WitchHouseFXforep2350/tree/main/vol-1-witch-house) · [Vol. II](https://github.com/SammiBabe666/WitchHouseFXforep2350/tree/main/vol-2-nola-drift)). If a new sound suits a different play mode, change its `playmode` in `config.json`.

## Install

1. Connect the EP-2350 by USB-C and power it on with the handle. The **fx-mic** disk appears.
2. Copy `config.json` and the four WAVs from `samples/` to the **root** of the disk (not into a folder).
3. Eject. The mic restarts with the pack loaded.

Optional check before copying: `python3 tools/validate_config.py 02_DEAD_FREQUENCY/config.json` from the repo root.
