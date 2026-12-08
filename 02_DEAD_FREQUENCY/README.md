# Dead Frequency

*Industrial / Witch House / Analog Horror.* The mic as a possessed radio, damaged transmitter or dying intercom. The most aggressive and experimental pack, for industrial vocal samples, witch house drops and horror interludes.

Four effects (orange button) and four original sounds (white button), one made for each effect. Install it on its own; see the [main README](../README.md#install-a-pack).

## At a glance

| Slot | Preset | At rest | Handle (push) | Shake | LFO |
|---|---|---|---|---|---|
| 1 | **Possessed Receiver** | Voice buried in a distorted, half-tuned radio | Signal tunes in clear | Receiver overloads with drive | Random flutter on the filter, like a failing signal |
| 2 | **Broken Transmission** | Frequency-shifted, never in tune, with slapback | Shift detunes toward a robotic shriek | Burst of echo repeats | Random wobble on the shift |
| 3 | **Digital Exorcism** | Low ring-mod growl roughened with distortion | Growl sweeps up into a metal shriek | Distortion doubles | Slow wander on the ring frequency |
| 4 | **The Signal Dies** | Thin, faraway voice drifting in dark echoes | Body returns to the voice | Echoes intensify | Very slow fade in and out of the signal |

## Presets

### Slot 1: Possessed Receiver
`SAMPLE → HIGHPASS → DIST → LOWPASS`

Your voice is buried inside an overdriven, nearly untuned radio. Dark, crushed and narrow, with a jittery random flutter like a failing signal.

- **Handle:** LOWPASS cutoff goes from 0.18 to 0.83. Signal tunes in clear.
- **Shake:** DIST amount goes from 14 to 28. Receiver overloads with drive.
- **LFO:** random (speed 6) moves LOWPASS cutoff ±0.05. Random flutter on the filter, like a failing signal.
- **Use it for:** horror interludes, "voice from the other side" spoken word, witch house intros.
- **Its sound:** sample 1, *Tuning Sweep*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `HIGHPASS` | cutoff 0.15 |
| 2 | `DIST` | amount 14, mix 0.55 |
| 3 | `LOWPASS` | cutoff 0.18 |

</details>

### Slot 2: Broken Transmission
`SAMPLE → HIGHPASS → SSB → DELAY`

The voice is frequency-shifted so it never sits in tune: metallic, alien, uneasy. A short slapback echo makes it sound like a bad satellite link.

- **Handle:** SSB frequency goes from 120 to 1020. Shift detunes toward a robotic shriek.
- **Shake:** DELAY echo goes from 0.32 to 0.59. Burst of echo repeats.
- **LFO:** random (speed 3) moves SSB frequency ±60. Random wobble on the shift.
- **Use it for:** robotic spoken word, haunted announcements, glitchy transitions.
- **Its sound:** sample 2, *Séance Code*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `HIGHPASS` | cutoff 0.2 |
| 2 | `SSB` | frequency 120 |
| 3 | `DELAY` | time 0.22, echo 0.32, lowpass-cutoff 0.5, highpass-cutoff 0.3, wet-level 0.3, dry-level 1 |

</details>

### Slot 3: Digital Exorcism
`SAMPLE → RING → DIST → LOWPASS`

Ring modulation turns the voice into a growling, mechanical demon, then distortion roughens it further.

- **Handle:** RING frequency goes from 70 to 1470. Growl sweeps up into a metal shriek.
- **Shake:** DIST amount goes from 8 to 24. Distortion doubles.
- **LFO:** sine (speed 0.5) moves RING frequency ±20. Slow wander on the ring frequency.
- **Use it for:** demon voices, aggressive drops, industrial vocal percussion.
- **Its sound:** sample 3, *Demon Scream*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `RING` | frequency 70, mix 0.5 |
| 2 | `DIST` | amount 8, mix 0.35 |
| 3 | `LOWPASS` | cutoff 0.6 |

</details>

### Slot 4: The Signal Dies
`SAMPLE → HIGHPASS → DELAY → LOWPASS`

A thin, faraway transmission: everything below the mid-range is cut away and the voice drifts in dark echoes, like the last broadcast before the station goes silent.

- **Handle:** HIGHPASS cutoff goes from 0.65 to 0.05. Body returns to the voice.
- **Shake:** DELAY echo goes from 0.33 to 0.59. Echoes intensify.
- **LFO:** sine (speed 0.2) moves HIGHPASS cutoff ±0.05. Very slow fade in and out of the signal.
- **Use it for:** outros, transitions, distant voices in ambient tracks.
- **Its sound:** sample 4, *Dead Air*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `HIGHPASS` | cutoff 0.65 |
| 2 | `DELAY` | time 0.5, echo 0.33, lowpass-cutoff 0.45, highpass-cutoff 0.4, wet-level 0.4, dry-level 0.9 |
| 3 | `LOWPASS` | cutoff 0.7 |

</details>

## What the samples play (white button)

Press the **white button** to pick a sample, then the **grey button** to play it.

- **oneshot:** plays once, all the way through.
- **hold:** plays while you hold the grey button.
- **startstop:** press once to start it looping, press again to stop.

Every preset puts `SAMPLE` first in its chain, so each sound runs through whichever effect is active.

All are original, synthesized from scratch in D minor: mono, 16-bit, 22.05 kHz. The four total **839 KB**.

| Slot | File | Sound | What it is | Length | Mode | Made for |
|---|---|---|---|---|---|---|
| 1 | `samples/1.wav` | **Tuning Sweep** | Static and a falling heterodyne whistle while someone turns the dial, until a ghostly D-minor choir almost tunes in, then drops out. | 4.7 s | oneshot | Possessed Receiver |
| 2 | `samples/2.wav` | **Séance Code** | Detuned bell tones tapping out "N-O-L-A" in Morse code over a faint, moaning choir and radio hiss. Reverse swell in. | 4.9 s | oneshot | Broken Transmission |
| 3 | `samples/3.wav` | **Demon Scream** | A falling, bit-crushed vocal shriek gated into a stutter, over a distorted D sub. Plays only while held, so you can chop it. | 4.2 s | hold | Digital Exorcism |
| 4 | `samples/4.wav` | **Dead Air** | An abandoned frequency: mains hum, static, a descending interval signal and a ghost choir rising and falling. Loops seamlessly: press once to start, again to stop. | 5.7 s | startstop | The Signal Dies |

**Your own sounds:** replace any `samples/N.wav` with your own WAV (mono or stereo, up to 96 kHz, ~1 MB total), and change its `playmode` in `config.json` if needed. More Nola Drift base samples: [WitchHouseFXforep2350](https://github.com/SammiBabe666/WitchHouseFXforep2350).

## Install

1. Connect the FX-MIC to your computer with USB-C while it's on. A disk called **fx-mic** appears.
2. Back up the `config.json` and `1.wav`–`4.wav` already on the disk if you want to keep them.
3. Copy these five files from **one** pack folder to the **root** of the disk, not into a subfolder:
   `config.json` plus `samples/1.wav`, `2.wav`, `3.wav`, `4.wav`
4. Eject the disk. The mic restarts and loads the pack.

If the mic won't start after a bad edit, hold the **white and grey buttons** while powering on with it connected to the computer, then copy a valid `config.json` back.

Check edits first with `python3 tools/validate_config.py 02_DEAD_FREQUENCY/config.json` from the repo root.
