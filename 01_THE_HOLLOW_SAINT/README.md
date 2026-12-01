# The Hollow Saint

*Gothic / Ritual / Cathedral Vocals.* Ordinary vocals turned sacred, haunted, distant and enormous: a voice echoing through an abandoned medieval cathedral. Built for whispers, spoken word, incantations and slow sung lines.

Four effects (orange button) and four original sounds (white button), one made for each effect. Install it on its own; see the [main README](../README.md#install-a-pack).

## At a glance

| Slot | Preset | At rest | Handle (push) | Shake | LFO |
|---|---|---|---|---|---|
| 1 | **Cathedral Mouth** | Dark echo into a big stone hall, words still clear | The church grows into a cathedral, tail gets longer | Reverb floods in | — |
| 2 | **The Choir Below** | A ghost voice an octave under you in a dark hall | The under-voice glides up toward a fourth below | The hall floods | Slow drift on the choir pitch, like a tired choir |
| 3 | **Confessional** | Muffled whisper behind a wooden screen, small spring room | Filter opens, the full voice is revealed | Hidden grit bursts through | — |
| 4 | **Saint in Ruins** | Ping-pong echoes into a long dark tail | Echoes repeat longer and longer | Echo cascade | Slow swell in stereo width |

## Presets

### Slot 1: Cathedral Mouth
`SAMPLE → HIGHPASS → DELAY → REVERB`

Your voice steps into a vast stone nave. A dark, filtered echo sits just behind the words, then a huge hall swallows them. Enough dry signal stays on top that every word is still clear.

- **Handle:** REVERB time goes from 0.6 to 0.95. The church grows into a cathedral, tail gets longer.
- **Shake:** REVERB wet-level goes from 0.45 to 0.95. Reverb floods in.
- **No LFO.** The handle and shake carry the movement.
- **Use it for:** incantations, spoken intros, a single held note at the end of a phrase.
- **Its sound:** sample 1, *Vesper Toll*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `HIGHPASS` | cutoff 0.08 |
| 2 | `DELAY` | time 0.45, echo 0.35, lowpass-cutoff 0.4, highpass-cutoff 0.15, wet-level 0.25, dry-level 1 |
| 3 | `REVERB` | time 0.6, wet-level 0.45, dry-level 0.8, highpass-cutoff 0.2 |

</details>

### Slot 2: The Choir Below
`SAMPLE → HARMONY → LOWPASS → REVERB`

A second voice sings an octave beneath you, like a choir buried under the floor. A slow drift keeps it from sounding like a pitch shifter, and a dark hall glues both voices together.

- **Handle:** HARMONY pitch goes from 0.5 to 0.75. The under-voice glides up toward a fourth below.
- **Shake:** REVERB wet-level goes from 0.5 to 0.95. The hall floods.
- **LFO:** sine (speed 0.3) moves HARMONY pitch ±0.01. Slow drift on the choir pitch, like a tired choir.
- **Use it for:** sustained vowels, slow sung melodies, hummed drones.
- **Its sound:** sample 2, *Hollow Choir*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `HARMONY` | pitch 0.5, dry-level 0.8 |
| 2 | `LOWPASS` | cutoff 0.55 |
| 3 | `REVERB` | time 0.75, wet-level 0.5, dry-level 0.7, highpass-cutoff 0.2 |

</details>

### Slot 3: Confessional
`SAMPLE → DIST → LOWPASS → REVERB`

Whispering through the wooden screen. The voice starts muffled and close, with a little grit and a small, boxy spring reverb.

- **Handle:** LOWPASS cutoff goes from 0.15 to 0.85. Filter opens, the full voice is revealed.
- **Shake:** DIST mix goes from 0.2 to 0.8. Hidden grit bursts through.
- **No LFO.** The handle and shake carry the movement.
- **Use it for:** whispers, secrets, intimate spoken word, intros before a drop.
- **Its sound:** sample 3, *Rosary*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `DIST` | amount 4, mix 0.2 |
| 2 | `LOWPASS` | cutoff 0.15 |
| 3 | `REVERB` | time 0.25, wet-level 0.2, dry-level 0.9, spring-mix 0.6, highpass-cutoff 0.2 |

</details>

### Slot 4: Saint in Ruins
`SAMPLE → DELAY → REVERB`

Long ping-pong echoes bounce across the stereo field and decay into a long, dark reverb tail. Cinematic and slow.

- **Handle:** DELAY echo goes from 0.4 to 0.8. Echoes repeat longer and longer.
- **Shake:** DELAY wet-level goes from 0.35 to 0.95. Echo cascade.
- **LFO:** sine (speed 0.2) moves DELAY cross-feed ±0.2. Slow swell in stereo width.
- **Use it for:** cinematic interludes, final words of a track, single shouted words left to decay.
- **Its sound:** sample 4, *Ruin Drone*.

<details><summary>All parameter values</summary>

| Row | Effect | Settings |
|---|---|---|
| 0 | `SAMPLE` | (defaults) |
| 1 | `DELAY` | time 0.8, echo 0.4, lowpass-cutoff 0.35, highpass-cutoff 0.2, wet-level 0.35, dry-level 1, cross-feed 0.6 |
| 2 | `REVERB` | time 0.85, wet-level 0.4, dry-level 0.75, highpass-cutoff 0.25 |

</details>

## What the samples play (white button)

Press the **white button** to pick a sample, then the **grey button** to play it.

- **oneshot:** plays once, all the way through.
- **hold:** plays while you hold the grey button.
- **startstop:** press once to start it looping, press again to stop.

Every preset puts `SAMPLE` first in its chain, so each sound runs through whichever effect is active.

All are original, synthesized from scratch in D minor: mono, 16-bit, 22.05 kHz. The four total **887 KB**.

| Slot | File | Sound | What it is | Length | Mode | Made for |
|---|---|---|---|---|---|---|
| 1 | `samples/1.wav` | **Vesper Toll** | A low D cathedral bell with slow-beating partials. A second bell answers a semitone flat, like a reply from another tower. Opens with a reverse-reverb swell, has a screwed octave-down ghost underneath and a floor rumble. | 6.2 s | oneshot | Cathedral Mouth |
| 2 | `samples/2.wav` | **Hollow Choir** | A D-minor choir on "aah" and "oh" with an octave-down bass voice, each part detuned three ways. Swells in while held, fades on release. Plays while you hold the grey button. | 4.5 s | hold | The Choir Below |
| 3 | `samples/3.wav` | **Rosary** | Wooden rosary beads clicking through someone's fingers, then a kneeler creaking under their weight. Reverse swell in, ghost layer underneath. | 3.9 s | oneshot | Confessional |
| 4 | `samples/4.wav` | **Ruin Drone** | A broken pipe organ holding D minor across three octaves, with air hiss and a slow swell. Loops seamlessly: press once to start, press again to stop. | 6.0 s | startstop | Saint in Ruins |

**Your own sounds:** replace any `samples/N.wav` with your own WAV (mono or stereo, up to 96 kHz, ~1 MB total), and change its `playmode` in `config.json` if needed. More Nola Drift base samples: [WitchHouseFXforep2350](https://github.com/SammiBabe666/WitchHouseFXforep2350).

## Install

1. Connect the FX-MIC to your computer with USB-C while it's on. A disk called **fx-mic** appears.
2. Back up the `config.json` and `1.wav`–`4.wav` already on the disk if you want to keep them.
3. Copy these five files from **one** pack folder to the **root** of the disk, not into a subfolder:
   `config.json` plus `samples/1.wav`, `2.wav`, `3.wav`, `4.wav`
4. Eject the disk. The mic restarts and loads the pack.

If the mic won't start after a bad edit, hold the **white and grey buttons** while powering on with it connected to the computer, then copy a valid `config.json` back.

Check edits first with `python3 tools/validate_config.py 01_THE_HOLLOW_SAINT/config.json` from the repo root.
