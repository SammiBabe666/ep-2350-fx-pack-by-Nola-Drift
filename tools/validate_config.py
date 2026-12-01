#!/usr/bin/env python3
"""Validate an EP-2350 FX-MIC config.json against the documented format.

Usage:
    python3 tools/validate_config.py 01_THE_HOLLOW_SAINT/config.json [...]
    python3 tools/validate_config.py            # checks every pack in the repo

Checks JSON syntax, effect names, parameter names and ranges, single-instance
effects, preset positions, modulation rows/params, and (if present) that the
referenced WAV files exist next to the config and fit in ~1 MB.
"""
import json, os, sys, glob

RANGES = {
    "DELAY": {"time": (0.0, 1.1), "lowpass-cutoff": (0, 1), "highpass-cutoff": (0, 1),
              "wet-level": (0, 1), "dry-level": (0, 1), "echo": (0, 1), "cross-feed": (0, 1)},
    "DIST": {"amount": (0.0, 40.0), "mix": (0, 1)},
    "EQUALISER": {"CUTOFF": (0, 1), "Q": (0, 1), "GAIN": (-1, 1)},
    "HARMONY": {"pitch": (0.5, 2.0), "dry-level": (0, 1)},
    "LOWPASS": {"cutoff": (0, 1)},
    "HIGHPASS": {"cutoff": (0, 1)},
    "SAMPLE": {"speed": (0.0, 4.0), "pitch": (-24.0, 24.0), "level": (0, 1), "balance": (0, 1)},
    "REVERB": {"time": (0, 1), "wet-level": (0, 1), "dry-level": (0, 1),
               "spring-mix": (0, 1), "highpass-cutoff": (0, 1)},
    "RING": {"frequency": (0.0, 20000.0), "mix": (0, 1)},
    "SSB": {"frequency": (-20000.0, 20000.0)},
}
SINGLE = {"DELAY", "HARMONY", "REVERB", "SSB"}
SHAPES = {"sine", "square", "sawtooth", "random"}
PLAYMODES = {"oneshot", "hold", "startstop"}
LIMIT = 1_000_000


def check(path):
    errs, warns = [], []
    try:
        cfg = json.load(open(path))
    except Exception as e:
        return [f"JSON syntax error: {e}"], []
    base = os.path.dirname(path)
    presets = cfg.get("presets", [])
    if len(presets) != 4:
        errs.append(f"expected 4 presets, found {len(presets)}")
    if sorted(p.get("pos") for p in presets) != [0, 1, 2, 3]:
        errs.append("preset positions must be exactly 0,1,2,3")
    for p in presets:
        tag = f"preset {p.get('pos')} '{p.get('name')}'"
        chain = p.get("list", [])
        seen = set()
        for i, fx in enumerate(chain):
            name = fx.get("effect")
            if name not in RANGES:
                errs.append(f"{tag} row {i}: unknown effect {name!r}")
                continue
            if name in SINGLE and name in seen:
                errs.append(f"{tag}: {name} used more than once")
            seen.add(name)
            for k, v in fx.items():
                if k == "effect":
                    continue
                if k not in RANGES[name]:
                    errs.append(f"{tag} row {i}: {name} has no param {k!r}")
                    continue
                lo, hi = RANGES[name][k]
                if not lo <= v <= hi:
                    errs.append(f"{tag} row {i}: {name}.{k}={v} outside {lo}..{hi}")
        lfo = p.get("lfo")
        for kind in ("handle", "shake", "lfo"):
            m = p.get(kind)
            if not m:
                continue
            if m.get("target") == "lfo":
                if not lfo:
                    errs.append(f"{tag} {kind}: targets lfo but preset has no lfo")
                continue
            r = m.get("row")
            if not isinstance(r, int) or not 0 <= r < len(chain):
                errs.append(f"{tag} {kind}: row {r} out of range")
                continue
            fx = chain[r]["effect"]
            prm = m.get("param")
            if prm not in RANGES.get(fx, {}):
                errs.append(f"{tag} {kind}: {fx} has no param {prm!r}")
                continue
            lo, hi = RANGES[fx][prm]
            start = chain[r].get(prm)
            if start is None:
                warns.append(f"{tag} {kind}: {fx}.{prm} has no explicit start value")
            elif kind != "lfo":
                end = start + m.get("depth", 0)
                if not lo <= end <= hi:
                    warns.append(f"{tag} {kind}: {fx}.{prm} reaches {end:g} (range {lo}..{hi}, device will clamp)")
        if lfo and lfo.get("shape") not in SHAPES:
            errs.append(f"{tag} lfo: shape must be one of {sorted(SHAPES)}")
    total = 0
    slots = set()
    for s in cfg.get("samples", []):
        if s.get("playmode") not in PLAYMODES:
            errs.append(f"sample {s.get('file')}: bad playmode {s.get('playmode')!r}")
        if s.get("pos") in slots:
            errs.append(f"sample slot {s.get('pos')} used twice")
        slots.add(s.get("pos"))
        found = [f for f in (os.path.join(base, s.get("file", "")),
                             os.path.join(base, "samples", s.get("file", ""))) if os.path.exists(f)]
        if found:
            total += os.path.getsize(found[0])
        else:
            warns.append(f"sample {s.get('file')} not found in pack or samples/ (add your own WAV)")
    if total > LIMIT:
        errs.append(f"samples total {total} bytes, over ~1 MB")
    return errs, warns


def main():
    paths = sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(__file__), "..", "0*", "config.json")))
    bad = 0
    for p in paths:
        errs, warns = check(p)
        print(("FAIL " if errs else "OK   ") + os.path.relpath(p))
        for e in errs:
            print("   error:", e)
        for w in warns:
            print("   note: ", w)
        bad += bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
