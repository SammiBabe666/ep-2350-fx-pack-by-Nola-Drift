# Installation Guide

Each pack installs on its own. The mic holds one pack at a time: one `config.json` plus up to four WAVs.

## 1. Samples

Each pack's `samples/` folder already holds four original sounds (`1.wav`–`4.wav`), one made for each effect. You can use them as they are or replace any with your own WAV (mono or stereo, 8/16/24-bit or 32-bit float, up to 96 kHz, ~1 MB total). More base samples: [WitchHouseFXforep2350](https://github.com/SammiBabe666/WitchHouseFXforep2350).

## 2. Check it (optional)

From the repo root:

```
python3 tools/validate_config.py 01_THE_HOLLOW_SAINT/config.json
```

`OK` means the config is valid and the samples are present and under 1 MB.

## 3. Copy to the mic

1. Remove the lower lid and connect USB-C to your computer.
2. Press the handle to power on. Wait for the **fx-mic** disk.
3. Back up the current `config.json` and WAVs from the disk if you want to keep them.
4. Copy the pack's `config.json` and the four WAVs from its `samples/` folder to the **root** of the disk. Not into a subfolder.
5. Eject the disk. The mic restarts and loads the pack.

## 4. Switch packs

Copy a different pack's `config.json` (and samples, if you want different ones) over the old files and eject again.

## 5. If something goes wrong

- **Mic won't start / freezes:** connect to the computer and hold **white + grey** during startup to recover, then fix or replace `config.json`.
- **Edited a config by hand:** run the validator. One missing comma stops the mic from loading the file.
- **White button silent:** your WAVs aren't on the disk root, or aren't named `1.wav`–`4.wav`.
- **Using built-in sounds instead:** delete the whole `"samples": [ ... ],` block from `config.json`.

Firmware updates are a separate process (the "FX-MIC BOOT" volume); see the official guide.
