# DREAMS BENEATH THE SKIN
*Ethereal / Ambient / Emotional Vocals*  ·  part of the Nola Drift EP-2350 FX Collection

Moonlight, dark flowers and a voice from another version of yourself. The softest pack, for whispers, breaths, sustained vowels and close spoken word.

Includes **four original sounds**, one made for each effect (895 KB, under the ~1 MB limit). Swap in your own WAVs any time; see [Samples](#samples).

## 0 · VELVET GHOST

Warm and close, like someone whispering beside you in the dark. Top end is softened and a gentle room surrounds the voice. A slow LFO makes the tone breathe.

**Play it:** Pushing the handle opens the filter, bringing the voice from velvet-dark to clear. Shake blooms the reverb.

**Best for:** Whispers, breaths, intimate spoken word.

**Its sound: Velvet Breath** (`1.wav`, white button slot 0, `oneshot`, 4.5 s). A slow, haunted inhale and exhale with a faint sung tone hidden inside the air, a screwed ghost underneath and a reverse swell.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `LOWPASS` (cutoff 0.25) → `REVERB` (time 0.55, wet-level 0.35, dry-level 0.85, highpass-cutoff 0.15) |
| **Handle** | row 1 LOWPASS `cutoff` +0.6 (0.25 → 0.85) |
| **Shake** | row 2 REVERB `wet-level` +0.5 (0.35 → 0.85) |
| **LFO** | sine on row 1 `cutoff`, depth 0.04, speed 0.15 |

</details>

## 1 · OTHER SELF

A second you, slightly detuned and spread across the stereo field by ping-pong echoes. It feels like singing alongside your own reflection.

**Play it:** Pushing the handle pulls the double from unison up to a fifth above, a harmony appearing out of nowhere. Shake lets the echoes run. A tiny LFO keeps the double drifting.

**Best for:** Sustained vowels, sung lines, hummed melodies.

**Its sound: Twin Hum** (`2.wav`, white button slot 1, `hold`, 4.5 s). Two closed-mouth hums a minor third apart, D and F, gently wavering. Plays while held.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `HARMONY` (pitch 1, dry-level 0.85) → `DELAY` (time 0.35, echo 0.3, lowpass-cutoff 0.5, highpass-cutoff 0.2, wet-level 0.3, dry-level 1, cross-feed 0.8) |
| **Handle** | row 1 HARMONY `pitch` +0.5 (1 → 1.5) |
| **Shake** | row 2 DELAY `echo` +0.45 (0.3 → 0.75) |
| **LFO** | sine on row 1 `pitch`, depth 0.006, speed 0.4 |

</details>

## 2 · SLEEPWALKING

This preset is about the samples. They play at half speed and an octave down with a slow tape warble, like a memory replaying wrong. The mic gets a soft filter and reverb.

**Play it:** Pushing the handle bends the sample pitch from an octave down back up to normal. Shake washes everything in reverb.

**Best for:** Playing the samples, especially the music box; dreamy transitions.

**Its sound: Music Box** (`3.wav`, white button slot 2, `hold`, 6.2 s). A warped, detuned music box playing a D-minor lullaby with mechanism hiss and a screwed ghost underneath. Through this preset it plays at half speed. Plays while held.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` (speed 0.5, pitch -12, level 0.8) → `LOWPASS` (cutoff 0.55) → `REVERB` (time 0.7, wet-level 0.4, dry-level 0.8, highpass-cutoff 0.2) |
| **Handle** | row 0 SAMPLE `pitch` +12 (-12 → 0) |
| **Shake** | row 2 REVERB `wet-level` +0.5 (0.4 → 0.9) |
| **LFO** | sine on row 0 `pitch`, depth 0.3, speed 0.25 |

</details>

## 3 · MOONWATER

Wide, drifting echoes melt into a soft hall: smooth, evolving and moonlit.

**Play it:** Pushing the handle stretches the delay time, which smears the pitch of the echoes like light on water. Shake opens a huge wash. A slow LFO moves the stereo width.

**Best for:** Ambient beds, long vowels, background textures under a track.

**Its sound: Night Water** (`4.wav`, white button slot 3, `startstop`, 5.6 s). A glassy D-minor pad with water drips in a dark room. Loops seamlessly: press once to start, again to stop.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `DELAY` (time 0.6, echo 0.5, lowpass-cutoff 0.45, highpass-cutoff 0.2, wet-level 0.35, dry-level 1, cross-feed 0.7) → `REVERB` (time 0.8, wet-level 0.35, dry-level 0.8, highpass-cutoff 0.2) |
| **Handle** | row 1 DELAY `time` +0.4 (0.6 → 1) |
| **Shake** | row 2 REVERB `wet-level` +0.55 (0.35 → 0.9) |
| **LFO** | sine on row 1 `cross-feed`, depth 0.2, speed 0.1 |

</details>

## Samples

| Slot | File | Sound | Mode | Length | Made for |
|---|---|---|---|---|---|
| 0 | `samples/1.wav` | Velvet Breath | `oneshot` | 4.5 s | VELVET GHOST |
| 1 | `samples/2.wav` | Twin Hum | `hold` | 4.5 s | OTHER SELF |
| 2 | `samples/3.wav` | Music Box | `hold` | 6.2 s | SLEEPWALKING |
| 3 | `samples/4.wav` | Night Water | `startstop` | 5.6 s | MOONWATER |

Every sound is original and synthesized from scratch in D minor: mono, 16-bit, 22.05 kHz. They were made with [`tools/make_samples.py`](../tools/make_samples.py). Each preset starts with `SAMPLE`, so every slot plays through whichever effect is active. Try each sound through all four presets, not only its own.

**Using your own sounds:** replace any of `1.wav`–`4.wav` with your own WAV (mono or stereo, up to 96 kHz, ~1 MB total for all four). More Nola Drift base samples: [WitchHouseFXforep2350](https://github.com/SammiBabe666/WitchHouseFXforep2350) ([Vol. I](https://github.com/SammiBabe666/WitchHouseFXforep2350/tree/main/vol-1-witch-house) · [Vol. II](https://github.com/SammiBabe666/WitchHouseFXforep2350/tree/main/vol-2-nola-drift)). If a new sound suits a different play mode, change its `playmode` in `config.json`.

## Install

1. Connect the EP-2350 by USB-C and power it on with the handle. The **fx-mic** disk appears.
2. Copy `config.json` and the four WAVs from `samples/` to the **root** of the disk (not into a folder).
3. Eject. The mic restarts with the pack loaded.

Optional check before copying: `python3 tools/validate_config.py 03_DREAMS_BENEATH_THE_SKIN/config.json` from the repo root.
