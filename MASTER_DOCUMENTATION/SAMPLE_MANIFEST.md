# Sample Manifest

**16 original sounds, 4 per pack, one made for each effect.** All synthesized from scratch with `tools/make_samples.py` in D minor; mono, 16-bit, 22.05 kHz.

| Pack | Slot | File | Sound | Mode | Length | Size | Made for |
|---|---|---|---|---|---|---|---|
| THE HOLLOW SAINT | 0 | `1.wav` | Vesper Toll | `oneshot` | 6.2 s | 267 KB | CATHEDRAL MOUTH |
| THE HOLLOW SAINT | 1 | `2.wav` | Hollow Choir | `hold` | 4.5 s | 193 KB | THE CHOIR BELOW |
| THE HOLLOW SAINT | 2 | `3.wav` | Rosary | `oneshot` | 3.9 s | 168 KB | CONFESSIONAL |
| THE HOLLOW SAINT | 3 | `4.wav` | Ruin Drone | `startstop` | 6.0 s | 258 KB | SAINT IN RUINS |
| DEAD FREQUENCY | 0 | `1.wav` | Tuning Sweep | `oneshot` | 4.7 s | 202 KB | POSSESSED RECEIVER |
| DEAD FREQUENCY | 1 | `2.wav` | Séance Code | `oneshot` | 4.9 s | 211 KB | BROKEN TRANSMISSION |
| DEAD FREQUENCY | 2 | `3.wav` | Demon Scream | `hold` | 4.2 s | 180 KB | DIGITAL EXORCISM |
| DEAD FREQUENCY | 3 | `4.wav` | Dead Air | `startstop` | 5.7 s | 245 KB | THE SIGNAL DIES |
| DREAMS BENEATH THE SKIN | 0 | `1.wav` | Velvet Breath | `oneshot` | 4.5 s | 193 KB | VELVET GHOST |
| DREAMS BENEATH THE SKIN | 1 | `2.wav` | Twin Hum | `hold` | 4.5 s | 193 KB | OTHER SELF |
| DREAMS BENEATH THE SKIN | 2 | `3.wav` | Music Box | `hold` | 6.2 s | 267 KB | SLEEPWALKING |
| DREAMS BENEATH THE SKIN | 3 | `4.wav` | Night Water | `startstop` | 5.6 s | 241 KB | MOONWATER |
| THE BLACK ALTAR | 0 | `1.wav` | Iron Kick | `oneshot` | 1.6 s | 68 KB | IRON TONGUE |
| THE BLACK ALTAR | 1 | `2.wav` | Altar Chant | `oneshot` | 3.1 s | 133 KB | RITUAL STUTTER |
| THE BLACK ALTAR | 2 | `3.wav` | Coffin Nails | `oneshot` | 3.0 s | 129 KB | FLESH MACHINE |
| THE BLACK ALTAR | 3 | `4.wav` | Invocation Loop | `startstop` | 3.4 s | 147 KB | FINAL INVOCATION |

| Pack | Total |
|---|---|
| THE HOLLOW SAINT | 887 KB |
| DEAD FREQUENCY | 839 KB |
| DREAMS BENEATH THE SKIN | 895 KB |
| THE BLACK ALTAR | 479 KB |

All four packs are under the ~1 MB device limit.

## Sound palette

- **Key:** D minor throughout, so sounds from different packs layer together.
- **Screwed ghost:** a slowed octave-down copy under most sounds.
- **Reverse swell:** one-shots open with a reverse-reverb lead-in (about 0.7 s). Iron Kick and Coffin Nails start on the hit instead, so they can be played in time.
- **Loops** (`startstop`): Ruin Drone, Dead Air, Night Water and Invocation Loop are crossfaded or phase-matched so they repeat without clicks.
- **Invocation Loop** is exactly 8 beats at 140 BPM (felt at 70 BPM half-time), so it syncs with OP-XY or EP-1320 projects at 70/140 BPM.

## Regenerating or changing sounds

`python3 tools/make_samples.py .` from the repo root rebuilds all 16 WAVs (needs numpy and scipy). The output is the same every time.

## Using your own sounds

Replace any `samples/N.wav` with your own WAV. Rules: WAV only, mono or stereo, 8/16/24-bit or 32-bit float, up to 96 kHz, ~1 MB total per pack. Change `playmode` in `config.json` if the new sound suits a different mode.

More Nola Drift base samples: [WitchHouseFXforep2350](https://github.com/SammiBabe666/WitchHouseFXforep2350) ([Vol. I](https://github.com/SammiBabe666/WitchHouseFXforep2350/tree/main/vol-1-witch-house), 785 KB · [Vol. II](https://github.com/SammiBabe666/WitchHouseFXforep2350/tree/main/vol-2-nola-drift), 807 KB). Both drop in as they are.

| Format | Per second | Seconds in 1 MB |
|---|---|---|
| mono 16-bit 22.05 kHz | ~44 KB | ~22 s |
| mono 16-bit 44.1 kHz | ~88 KB | ~11 s |
| stereo 16-bit 44.1 kHz | ~176 KB | ~5.6 s |

SoX example: `sox in.wav -c 1 -b 16 -r 22050 out.wav trim 0 4.0 fade 0.005 0 0.02`
