# Dreams Beneath the Skin

*Ethereal / Ambient / Emotional Vocals.* Moonlight, dark flowers and a voice from another version of yourself. The softest pack, for whispers, breaths, sustained vowels and close spoken word.

Four effects (orange button) and four original sounds (white button), one made for each effect. Install it on its own; see the [main README](../README.md#install-a-pack).

## At a glance

| Slot | Preset | At rest | Handle (push) | Shake | LFO |
|---|---|---|---|---|---|
| 1 | **Velvet Ghost** | Warm, close, softened whisper in a gentle room | Filter opens from velvet-dark to clear | Reverb blooms | Slow breathing on the filter |
| 2 | **Other Self** | A slightly detuned double of you, echoing left and right | Double rises from unison to a fifth above | Echoes run on | Tiny drift on the double's pitch |
| 3 | **Sleepwalking** | Samples play half speed, an octave down, warbling | Sample pitch bends back up to normal | Reverb wash | Tape warble on the sample pitch |
| 4 | **Moonwater** | Wide drifting echoes into a soft hall | Echo time stretches, pitch smears | Huge wash | Slow swell in stereo width |

## Presets

### Slot 1: Velvet Ghost
`SAMPLE → LOWPASS → REVERB`

Warm and close, like someone whispering beside you in the dark. Top end is softened and a gentle room surrounds the voice. A slow LFO makes the tone breathe.

- **Handle:** LOWPASS cutoff goes from 0.25 to 0.85. Filter opens from velvet-dark to clear.
- **Shake:** REVERB wet-level goes from 0.24 to 0.59. Reverb blooms.
- **LFO:** sine (speed 0.15) moves LOWPASS cutoff ±0.04. Slow breathing on the filter.
- **Use it for:** whispers, breaths, intimate spoken word.
- **Its sound:** sample 1, *Velvet Breath*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `LOWPASS` | cutoff 0.25 |
| 2 | `REVERB` | time 0.55, wet-level 0.24, dry-level 0.85, highpass-cutoff 0.15 |

</details>

### Slot 2: Other Self
`SAMPLE → HARMONY → DELAY`

A second you, slightly detuned and spread across the stereo field by ping-pong echoes. It feels like singing alongside your own reflection.

- **Handle:** HARMONY pitch goes from 1 to 1.5. Double rises from unison to a fifth above.
- **Shake:** DELAY echo goes from 0.24 to 0.60. Echoes run on.
- **LFO:** sine (speed 0.4) moves HARMONY pitch ±0.006. Tiny drift on the double's pitch.
- **Use it for:** sustained vowels, sung lines, hummed melodies.
- **Its sound:** sample 2, *Twin Hum*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `HARMONY` | pitch 1, dry-level 0.85 |
| 2 | `DELAY` | time 0.35, echo 0.24, lowpass-cutoff 0.5, highpass-cutoff 0.2, wet-level 0.3, dry-level 1, cross-feed 0.15 |

</details>

### Slot 3: Sleepwalking
`SAMPLE → LOWPASS → REVERB`

This preset is about the samples. They play at half speed and an octave down with a slow tape warble, like a memory replaying wrong. The mic gets a soft filter and reverb.

- **Handle:** SAMPLE pitch goes from -12 to 0. Sample pitch bends back up to normal.
- **Shake:** REVERB wet-level goes from 0.26 to 0.59. Reverb wash.
- **LFO:** sine (speed 0.25) moves SAMPLE pitch ±0.3. Tape warble on the sample pitch.
- **Use it for:** playing the samples, especially the music box; dreamy transitions.
- **Its sound:** sample 3, *Music Box*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | speed 0.5, pitch -12, level 0.8 |
| 1 | `LOWPASS` | cutoff 0.55 |
| 2 | `REVERB` | time 0.7, wet-level 0.26, dry-level 0.8, highpass-cutoff 0.2 |

</details>

### Slot 4: Moonwater
`SAMPLE → DELAY → REVERB`

Wide, drifting echoes melt into a soft hall: smooth, evolving and moonlit.

- **Handle:** DELAY time goes from 0.6 to 1. Echo time stretches, pitch smears.
- **Shake:** REVERB wet-level goes from 0.23 to 0.59. Huge wash.
- **LFO:** sine (speed 0.1) moves DELAY cross-feed ±0.2. Slow swell in stereo width.
- **Use it for:** ambient beds, long vowels, background textures under a track.
- **Its sound:** sample 4, *Night Water*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `DELAY` | time 0.6, echo 0.5, lowpass-cutoff 0.45, highpass-cutoff 0.2, wet-level 0.23, dry-level 1, cross-feed 0.19 |
| 2 | `REVERB` | time 0.75, wet-level 0.23, dry-level 0.8, highpass-cutoff 0.2 |

</details>

## What the samples play (white button)

Press the **white button** to pick a sample, then the **grey button** to play it.

- **oneshot:** plays once, all the way through.
- **hold:** plays while you hold the grey button.
- **startstop:** press once to start it looping, press again to stop.

Every preset puts `SAMPLE` first in its chain, so each sound runs through whichever effect is active.

All are original, synthesized from scratch in D minor: mono, 16-bit, 22.05 kHz. The four total **895 KB**.

| Slot | File | Sound | What it is | Length | Mode | Made for |
|---|---|---|---|---|---|---|
| 1 | `samples/1.wav` | **Velvet Breath** | A slow, haunted inhale and exhale with a faint sung tone hidden inside the air, a screwed ghost underneath and a reverse swell. | 4.5 s | oneshot | Velvet Ghost |
| 2 | `samples/2.wav` | **Twin Hum** | Two closed-mouth hums a minor third apart, D and F, gently wavering. Plays while held. | 4.5 s | hold | Other Self |
| 3 | `samples/3.wav` | **Music Box** | A warped, detuned music box playing a D-minor lullaby with mechanism hiss and a screwed ghost underneath. Through this preset it plays at half speed. Plays while held. | 6.2 s | hold | Sleepwalking |
| 4 | `samples/4.wav` | **Night Water** | A glassy D-minor pad with water drips in a dark room. Loops seamlessly: press once to start, again to stop. | 5.6 s | startstop | Moonwater |

**Your own sounds:** replace any `samples/N.wav` with your own WAV (mono or stereo, up to 96 kHz, ~1 MB total), and change its `playmode` in `config.json` if needed. More Nola Drift base samples: [WitchHouseFXforep2350](https://github.com/SammiBabe666/WitchHouseFXforep2350).

## Install

1. Connect the FX-MIC to your computer with USB-C while it's on. A disk called **fx-mic** appears.
2. Back up the `config.json` and `1.wav`–`4.wav` already on the disk if you want to keep them.
3. Copy these five files from **one** pack folder to the **root** of the disk, not into a subfolder:
   `config.json` plus `samples/1.wav`, `2.wav`, `3.wav`, `4.wav`
4. Eject the disk. The mic restarts and loads the pack.

If the mic won't start after a bad edit, hold the **white and grey buttons** while powering on with it connected to the computer, then copy a valid `config.json` back.

Check edits first with `python3 tools/validate_config.py 03_DREAMS_BENEATH_THE_SKIN/config.json` from the repo root.
