# THE HOLLOW SAINT
*Gothic / Ritual / Cathedral Vocals*  ·  part of the Nola Drift EP-2350 FX Collection

Ordinary vocals turned sacred, haunted, distant and enormous: a voice echoing through an abandoned medieval cathedral. Built for whispers, spoken word, incantations and slow sung lines.

Includes **four original sounds**, one made for each effect (887 KB, under the ~1 MB limit). Swap in your own WAVs any time; see [Samples](#samples).

## 0 · CATHEDRAL MOUTH

Your voice steps into a vast stone nave. A dark, filtered echo sits just behind the words, then a huge hall swallows them. Enough dry signal stays on top that every word is still clear.

**Play it:** Rest is a large church; pushing the handle grows it into a cathedral with a much longer tail. Shake to throw the whole phrase into a wash of reverb, perfect on the last word of a line.

**Best for:** Incantations, spoken intros, a single held note at the end of a phrase.

**Its sound: Vesper Toll** (`1.wav`, white button slot 0, `oneshot`, 6.2 s). A low D cathedral bell with slow-beating partials. A second bell answers a semitone flat, like a reply from another tower. Opens with a reverse-reverb swell, has a screwed octave-down ghost underneath and a floor rumble.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `HIGHPASS` (cutoff 0.08) → `DELAY` (time 0.45, echo 0.35, lowpass-cutoff 0.4, highpass-cutoff 0.15, wet-level 0.25, dry-level 1) → `REVERB` (time 0.6, wet-level 0.45, dry-level 0.8, highpass-cutoff 0.2) |
| **Handle** | row 3 REVERB `time` +0.35 (0.6 → 0.95) |
| **Shake** | row 3 REVERB `wet-level` +0.5 (0.45 → 0.95) |
| **LFO** | none |

</details>

## 1 · THE CHOIR BELOW

A second voice sings an octave beneath you, like a choir buried under the floor. A slow drift keeps it from sounding like a pitch shifter, and a dark hall glues both voices together.

**Play it:** Pushing the handle slowly bends the under-voice up from an octave below toward a fourth below: a ghostly glide. Shake to flood the hall.

**Best for:** Sustained vowels, slow sung melodies, hummed drones.

**Its sound: Hollow Choir** (`2.wav`, white button slot 1, `hold`, 4.5 s). A D-minor choir on "aah" and "oh" with an octave-down bass voice, each part detuned three ways. Swells in while held, fades on release. Plays while you hold the grey button.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `HARMONY` (pitch 0.5, dry-level 0.8) → `LOWPASS` (cutoff 0.55) → `REVERB` (time 0.75, wet-level 0.5, dry-level 0.7, highpass-cutoff 0.2) |
| **Handle** | row 1 HARMONY `pitch` +0.25 (0.5 → 0.75) |
| **Shake** | row 3 REVERB `wet-level` +0.45 (0.5 → 0.95) |
| **LFO** | sine on row 1 `pitch`, depth 0.01, speed 0.3 |

</details>

## 2 · CONFESSIONAL

Whispering through the wooden screen. The voice starts muffled and close, with a little grit and a small, boxy spring reverb.

**Play it:** Pushing the handle slowly opens the filter until the full voice is revealed. Shake lets the hidden distortion through for a moment: a sin slipping out.

**Best for:** Whispers, secrets, intimate spoken word, intros before a drop.

**Its sound: Rosary** (`3.wav`, white button slot 2, `oneshot`, 3.9 s). Wooden rosary beads clicking through someone's fingers, then a kneeler creaking under their weight. Reverse swell in, ghost layer underneath.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `DIST` (amount 4, mix 0.2) → `LOWPASS` (cutoff 0.15) → `REVERB` (time 0.25, wet-level 0.2, dry-level 0.9, spring-mix 0.6, highpass-cutoff 0.2) |
| **Handle** | row 2 LOWPASS `cutoff` +0.7 (0.15 → 0.85) |
| **Shake** | row 1 DIST `mix` +0.6 (0.2 → 0.8) |
| **LFO** | none |

</details>

## 3 · SAINT IN RUINS

Long ping-pong echoes bounce across the stereo field and decay into a long, dark reverb tail. Cinematic and slow.

**Play it:** Pushing the handle raises the echo feedback, so repeats keep going longer and longer. Shake throws the echoes forward for a dramatic echo cascade. A slow LFO makes the stereo width breathe.

**Best for:** Cinematic interludes, final words of a track, single shouted words left to decay.

**Its sound: Ruin Drone** (`4.wav`, white button slot 3, `startstop`, 6.0 s). A broken pipe organ holding D minor across three octaves, with air hiss and a slow swell. Loops seamlessly: press once to start, press again to stop.

<details><summary>Technical: chain and modulation</summary>

| | |
|---|---|
| **Chain** | `SAMPLE` → `DELAY` (time 0.8, echo 0.4, lowpass-cutoff 0.35, highpass-cutoff 0.2, wet-level 0.35, dry-level 1, cross-feed 0.6) → `REVERB` (time 0.85, wet-level 0.4, dry-level 0.75, highpass-cutoff 0.25) |
| **Handle** | row 1 DELAY `echo` +0.4 (0.4 → 0.8) |
| **Shake** | row 1 DELAY `wet-level` +0.6 (0.35 → 0.95) |
| **LFO** | sine on row 1 `cross-feed`, depth 0.2, speed 0.2 |

</details>

## Samples

| Slot | File | Sound | Mode | Length | Made for |
|---|---|---|---|---|---|
| 0 | `samples/1.wav` | Vesper Toll | `oneshot` | 6.2 s | CATHEDRAL MOUTH |
| 1 | `samples/2.wav` | Hollow Choir | `hold` | 4.5 s | THE CHOIR BELOW |
| 2 | `samples/3.wav` | Rosary | `oneshot` | 3.9 s | CONFESSIONAL |
| 3 | `samples/4.wav` | Ruin Drone | `startstop` | 6.0 s | SAINT IN RUINS |

Every sound is original and synthesized from scratch in D minor: mono, 16-bit, 22.05 kHz. They were made with [`tools/make_samples.py`](../tools/make_samples.py). Each preset starts with `SAMPLE`, so every slot plays through whichever effect is active. Try each sound through all four presets, not only its own.

**Using your own sounds:** replace any of `1.wav`–`4.wav` with your own WAV (mono or stereo, up to 96 kHz, ~1 MB total for all four). More Nola Drift base samples: [WitchHouseFXforep2350](https://github.com/SammiBabe666/WitchHouseFXforep2350) ([Vol. I](https://github.com/SammiBabe666/WitchHouseFXforep2350/tree/main/vol-1-witch-house) · [Vol. II](https://github.com/SammiBabe666/WitchHouseFXforep2350/tree/main/vol-2-nola-drift)). If a new sound suits a different play mode, change its `playmode` in `config.json`.

## Install

1. Connect the EP-2350 by USB-C and power it on with the handle. The **fx-mic** disk appears.
2. Copy `config.json` and the four WAVs from `samples/` to the **root** of the disk (not into a folder).
3. Eject. The mic restarts with the pack loaded.

Optional check before copying: `python3 tools/validate_config.py 01_THE_HOLLOW_SAINT/config.json` from the repo root.
