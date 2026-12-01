"""Nola Drift EP-2350 sample generator.
Usage: python3 tools/make_samples.py .   (from the repo root)

Synthesize the 16 original Nola Drift samples (4 per pack), mono 16-bit 22.05 kHz.
Everything is generated from scratch: no library or recorded material.
"""
import numpy as np, os, sys, wave
from scipy import signal

SR = 22050
rng = np.random.default_rng(666)
ROOT = sys.argv[1]
D2, D3, D4 = 73.42, 146.83, 293.66
F = lambda semis, base=D3: base * 2 ** (semis / 12)

def t_(sec): return np.arange(int(sec * SR)) / SR
def noise(sec): return rng.standard_normal(int(sec * SR))
def bp(x, lo, hi, order=2): return signal.sosfilt(signal.butter(order, [lo, hi], "band", fs=SR, output="sos"), x)
def lp(x, f, order=2): return signal.sosfilt(signal.butter(order, f, "low", fs=SR, output="sos"), x)
def hp(x, f, order=2): return signal.sosfilt(signal.butter(order, f, "high", fs=SR, output="sos"), x)
def reso(x, f, q):
    b, a = signal.iirpeak(f, q, fs=SR); return signal.lfilter(b, a, x)
def expenv(sec, tau, attack=0.003):
    t = t_(sec); e = np.exp(-t / tau); a = int(attack * SR); e[:a] *= np.linspace(0, 1, a); return e
def adsr(sec, a, r):
    n = int(sec * SR); e = np.ones(n); ai, ri = int(a * SR), int(r * SR)
    e[:ai] = np.linspace(0, 1, ai); e[n - ri:] *= np.linspace(1, 0, ri); return e
def pad(x, sec):
    out = np.zeros(int(sec * SR)); out[:len(x)] = x[:len(out)]; return out
def place(dst, x, at):
    i = int(at * SR); n = min(len(x), len(dst) - i); dst[i:i + n] += x[:n]

def room(x, size=0.8, damp=0.4, mix=0.35, pre=0.02):
    """Small Schroeder reverb: 4 combs + 2 allpasses."""
    y = np.zeros(len(x))
    xin = np.concatenate([np.zeros(int(pre * SR)), x])[:len(x)]
    for d in (1116, 1188, 1277, 1356):
        d = int(d * SR / 44100 * (0.6 + size * 0.6)); g = 0.70 + size * 0.26
        b = [1 - damp]; a = np.zeros(d + 1); a[0] = 1; a[d] = -g
        c = signal.lfilter([1], a, xin); y += lp(c, 2500 + (1 - damp) * 5000, 1)
    for d, g in ((556, 0.5), (441, 0.5)):
        d = int(d * SR / 44100); b = np.zeros(d + 1); b[0] = -g; b[d] = 1
        a = np.zeros(d + 1); a[0] = 1; a[d] = -g; y = signal.lfilter(b, a, y)
    y /= max(np.max(np.abs(y)), 1e-9); y *= np.max(np.abs(x))
    return (1 - mix) * x + mix * y

def sat(x, drive): return np.tanh(x * drive) / np.tanh(drive)
def crush(x, bits, hold):
    y = np.repeat(x[::hold], hold)[:len(x)]; q = 2 ** (bits - 1); return np.round(y * q) / q

def glottal(freq, sec, vib=0.0, vibrate=5.0, jitter=0.002):
    t = t_(sec); f = freq * (1 + vib * np.sin(2 * np.pi * vibrate * t) + jitter * lp(rng.standard_normal(len(t)), 8))
    ph = np.cumsum(f) / SR; saw = 2 * (ph % 1) - 1
    return lp(saw, 4000, 1) + 0.03 * noise(sec)
def vowel(src, formants):
    return sum(g * reso(src, f, f / bw) for f, bw, g in formants)
AH = [(700, 110, 1.0), (1220, 120, 0.5), (2600, 160, 0.25)]
OO = [(300, 60, 1.0), (870, 90, 0.35), (2240, 150, 0.1)]
MM = [(250, 60, 1.0), (1000, 200, 0.08)]
OH = [(500, 80, 1.0), (900, 100, 0.5), (2600, 160, 0.15)]

def bell(freq, sec, tau=3.0, ratios=(0.5, 1.0, 1.183, 1.506, 2.0, 2.514, 2.662, 3.011, 4.166), beat=0.6):
    t = t_(sec); out = np.zeros(len(t))
    for i, r in enumerate(ratios):
        f = freq * r; amp = 1 / (1 + 0.35 * i); tt = tau / (1 + 0.45 * i)
        out += amp * np.exp(-t / tt) * (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * (f + beat * (i + 1) * 0.3) * t))
    strike = bp(noise(0.03), 1500, 6000) * expenv(0.03, 0.008)
    out[:len(strike)] += 0.3 * strike
    return out

def loopify(x, xf=0.25):
    """Seamless loop: crossfade the tail into the head."""
    n = int(xf * SR); head, tail = x[:n], x[-n:]
    w = np.linspace(0, 1, n); y = x[:-n].copy(); y[:n] = head * w + tail * (1 - w); return y

def finish(x, peak=0.89, fade_in=0.003, fade_out=0.03, loop=False):
    x = hp(np.concatenate([x, x]), 30, 2)[len(x):] if loop else hp(x, 30, 2)
    if not loop:
        fi, fo = int(fade_in * SR), int(fade_out * SR)
        x[:fi] *= np.linspace(0, 1, fi); x[-fo:] *= np.linspace(1, 0, fo)
    return x / np.max(np.abs(x)) * peak

def screw(x, ratio=0.5):
    """Chopped-and-screwed: slow down and pitch down together."""
    n = int(len(x) / ratio); return np.interp(np.arange(n) * ratio, np.arange(len(x)), x)

def haunt(x, ghost=0.3, swell=0.35, dark=5500, keep_len=True):
    """Witch house treatment: screwed octave-down ghost, reverse-reverb swell lead-in, darker top."""
    n = len(x)
    g = lp(screw(x, 0.5)[:n], 2500) * ghost
    tail = room(np.concatenate([x[:int(0.6 * SR)], np.zeros(int(0.8 * SR))]), 0.95, 0.4, 1.0)
    rev = tail[::-1] * np.linspace(0, 1, len(tail)) ** 2 * swell
    y = lp(x + g, dark, 2)
    if swell:
        lead = len(rev) // 2
        y = np.concatenate([np.zeros(lead), y]); y[:len(rev)] += rev[:len(y)]
        if keep_len: y = y[:n + lead]
    return y

def write(path, x):
    d = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())

# ---------------- PACK 01: THE HOLLOW SAINT ----------------
def vesper_toll():          # -> CATHEDRAL MOUTH
    x = bell(D3, 5.5, tau=2.6)
    answer = 0.35 * bell(F(-1, D3), 3.0, tau=1.6); place(x, answer, 2.4)
    x += 0.25 * lp(noise(5.5), 120) * expenv(5.5, 2.0)          # floor rumble
    return finish(haunt(room(x, 0.9, 0.5, 0.3), swell=0.4))

def hollow_choir():         # -> THE CHOIR BELOW  (hold)
    sec = 4.5; x = np.zeros(int(sec * SR))
    for semi, v, g in ((0, AH, 1.0), (3, OH, 0.7), (7, AH, 0.7), (-12, OO, 0.8)):
        for det in (-0.004, 0.0, 0.005):
            x += g * vowel(glottal(F(semi, D3) * (1 + det), sec, 0.006, 4.5 + det * 200), v)
    x += 0.04 * bp(noise(sec), 2000, 6000)                         # breath of the choir
    return finish(haunt(room(x * adsr(sec, 0.6, 0.8), 0.85, 0.5, 0.35), swell=0.0))

def rosary():               # -> CONFESSIONAL
    sec = 3.2; x = np.zeros(int(sec * SR)); tpos = 0.05
    while tpos < 2.4:
        click = reso(noise(0.04) * expenv(0.04, 0.004), rng.uniform(1800, 3200), 12)
        click += 0.4 * reso(noise(0.04) * expenv(0.04, 0.006), rng.uniform(700, 1100), 8)
        place(x, click * rng.uniform(0.4, 1.0), tpos); tpos += rng.uniform(0.03, 0.18)
    creak = glottal(38, 1.1, 0.08, 1.3, 0.03)                      # still drawn so the random stream (and every other sample) stays identical
    # the kneeler creak is no longer placed: it swelled in like a brass note
    return finish(haunt(room(x, 0.5, 0.6, 0.3), ghost=0.25, swell=0.3))

def ruin_drone():           # -> SAINT IN RUINS  (startstop loop)
    sec = 6.25; t = t_(sec); x = np.zeros(len(t))
    for semi, g in ((-12, 1.0), (0, 0.8), (7, 0.5), (12, 0.35), (15, 0.25)):
        f = F(semi, D3)
        for h, hg in ((1, 1), (2, 0.5), (3, 0.3), (4, 0.15)):       # organ pipe harmonics
            x += g * hg * np.sin(2 * np.pi * f * h * t + rng.uniform(0, 6))
    x *= 1 + 0.15 * np.sin(2 * np.pi * 0.16 * t)                    # 0.16 Hz fits 1 cycle per loop
    x += 0.2 * lp(noise(sec), 400) + 0.06 * bp(noise(sec), 3000, 7000)
    return finish(loopify(haunt(room(x, 0.8, 0.6, 0.3), swell=0.0)), loop=True)

# ---------------- PACK 02: DEAD FREQUENCY ----------------
def tuning_sweep():         # -> POSSESSED RECEIVER
    sec = 4.0; t = t_(sec)
    st = bp(noise(sec), 300, 5000) * (0.5 + 0.5 * np.abs(lp(noise(sec), 6)) * 3)
    whistle_f = 2400 * np.exp(-t * 0.9) + 300 + 120 * np.sin(2 * np.pi * 0.7 * t)
    whistle = np.sin(2 * np.pi * np.cumsum(whistle_f) / SR) * 0.4
    vox = sum(vowel(glottal(F(sm, D3), sec, 0.02, 3), AH) for sm in (0, 3, 7)) * ((t > 2.4) & (t < 3.6)) * 0.6   # a voice almost tuned in
    x = st * 0.6 + whistle + bp(vox, 300, 3000)
    x *= 1 - 0.7 * (np.sin(2 * np.pi * 9 * t) > 0.6) * (t > 1.2) * (t < 2.2)       # dropouts
    return finish(haunt(sat(x, 2.5), swell=0.2))

def seance_code():          # -> BROKEN TRANSMISSION
    sec = 4.2; x = np.zeros(int(sec * SR)); u = 0.09; pos = 0.15
    # "N O L A" in morse
    for ch in ("-.", "---", ".-..", ".-"):
        for s in ch:
            d = u if s == "." else 3 * u
            tone = (np.sin(2 * np.pi * F(8, D4) * t_(d)) + 0.5 * np.sin(2 * np.pi * F(8, D4) * 2.76 * t_(d))) * adsr(d, 0.004, 0.02)
            place(x, tone, pos); pos += d + u
        pos += 2 * u
    choir = sum(vowel(glottal(F(sm, D3), sec, 0.008, 4), OO) for sm in (-12, 0, 3)) * adsr(sec, 1.0, 1.0)
    x = bp(x, 400, 3500) + 0.12 * choir / np.max(np.abs(choir)) + 0.15 * bp(noise(sec), 500, 3500)
    return finish(haunt(room(x, 0.7, 0.5, 0.3)))

def demon_scream():          # -> DIGITAL EXORCISM  (hold)
    sec = 3.5; t = t_(sec)
    f0 = F(15, D3) * np.exp(-t * 0.35) * (1 + 0.03 * np.sin(2 * np.pi * 7 * t))
    ph = np.cumsum(f0) / SR; saw = 2 * (ph % 1) - 1
    scream = vowel(saw + 0.2 * noise(sec), AH) + 0.6 * vowel(saw, [(2900, 300, 1.0)])
    gate = (signal.square(2 * np.pi * 6 * t, duty=0.7) + 1) / 2
    x = crush(sat(scream, 3) * (0.6 + 0.4 * gate), 6, 2) + 0.5 * sat(np.sin(2 * np.pi * D2 * t), 3)
    return finish(haunt(lp(x, 6500) * adsr(sec, 0.02, 0.4), swell=0.25))

def dead_air():             # -> THE SIGNAL DIES  (startstop loop)
    sec = 6.0; t = t_(sec)
    hum = sum(np.sin(2 * np.pi * 60 * h * t) / h for h in (1, 2, 3, 5)) * 0.4
    st = bp(noise(sec), 800, 6000) * 0.25
    pips = np.zeros(len(t))
    for i, f in enumerate((F(5, D4), F(3, D4), F(0, D4))):        # descending three-note interval signal
        place(pips, np.sin(2 * np.pi * f * t_(0.35)) * adsr(0.35, 0.02, 0.1) * 0.5, 0.8 + i * 0.5)
    place(pips, np.sin(2 * np.pi * F(-2, D4) * t_(1.2)) * adsr(1.2, 0.02, 0.8) * 0.4, 3.0)
    choir = sum(vowel(glottal(F(sm, D3), sec, 0.01, 3.5), OO) for sm in (-12, 0, 3, 7)) * (0.5 + 0.5 * np.sin(2 * np.pi * t / sec))
    x = hum + st + bp(pips, 400, 3000) * (1 + 0.3 * np.sin(2 * np.pi * 3 * t)) + 0.2 * choir / np.max(np.abs(choir))
    return finish(loopify(haunt(room(x, 0.7, 0.5, 0.3), swell=0.0), 0.3), loop=True)

# ---------------- PACK 03: DREAMS BENEATH THE SKIN ----------------
def velvet_breath():        # -> VELVET GHOST
    sec = 3.8; t = t_(sec)
    env = np.concatenate([np.linspace(0, 1, int(1.4 * SR)) ** 1.5, np.linspace(1, 0, len(t)) ** 2])[:len(t)]
    inhale = bp(noise(sec), 900, 4200) * 0.6
    tone = vowel(glottal(D4, sec, 0.004, 4, 0.01), OO) * 0.08          # a hint of voice in the breath
    x = (inhale + tone) * env
    return finish(haunt(room(x, 0.7, 0.6, 0.35), swell=0.3), fade_out=0.3)

def twin_hum():             # -> OTHER SELF  (hold)
    sec = 4.5
    x = vowel(glottal(D4, sec, 0.007, 5.2), MM) + 0.6 * vowel(glottal(F(3, D4), sec, 0.007, 4.8), MM)
    x = lp(x, 3000) * adsr(sec, 0.3, 0.6)
    return finish(haunt(room(x, 0.6, 0.6, 0.3), swell=0.0))

def music_box():            # -> SLEEPWALKING  (hold; plays half speed, octave down)
    sec = 5.5; x = np.zeros(int(sec * SR))
    melody = [(0, 0.0), (3, 0.4), (7, 0.8), (10, 1.2), (8, 1.8), (7, 2.2), (3, 2.6), (5, 3.2), (2, 3.6), (0, 4.2)]
    for semi, at in melody:
        f = F(semi + 12, D4); n = t_(1.3)
        f = f * (1 + 0.012 * np.sin(2 * np.pi * 0.6 * (at + n)))
        tine = (np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.25 * np.sin(2 * np.pi * np.cumsum(f) / SR * 4.08) * np.exp(-n * 12)) * np.exp(-n * 2.8)
        place(x, tine * 0.6, at)
    x += 0.02 * bp(noise(sec), 2000, 8000)                              # mechanism hiss
    return finish(haunt(room(x, 0.6, 0.5, 0.3), ghost=0.35), fade_out=0.2)

def night_water():          # -> MOONWATER  (startstop loop)
    sec = 6.0; t = t_(sec); x = np.zeros(len(t))
    for semi, g in ((0, 1), (7, 0.6), (10, 0.45), (14, 0.35), (19, 0.2)):   # Dm9-ish glass pad
        f = F(semi, D3)
        for det in (-0.003, 0.003):
            x += g * np.sin(2 * np.pi * f * (1 + det) * t) * (0.7 + 0.3 * np.sin(2 * np.pi * (1 / 6) * t + semi))
    for _ in range(9):                                               # drips
        f0 = rng.uniform(900, 1800); n = t_(0.12)
        drip = np.sin(2 * np.pi * np.cumsum(f0 * (1 + 2.5 * n / 0.12)) / SR) * np.exp(-n * 40)
        place(x, drip * 0.5, rng.uniform(0.2, 5.6))
    x += 0.05 * lp(noise(sec), 600)
    return finish(loopify(haunt(room(x, 0.85, 0.5, 0.35), swell=0.0), 0.4), loop=True)

# ---------------- PACK 04: THE BLACK ALTAR ----------------
def kick(sec=0.6, f0=150, f1=45):
    n = t_(sec); f = f1 + (f0 - f1) * np.exp(-n * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * expenv(sec, 0.22, 0.001)
def clank(sec=0.5, f=420):
    n = t_(sec); x = sum(np.sin(2 * np.pi * f * r * n) * np.exp(-n * (6 + 3 * i)) for i, r in enumerate((1, 1.47, 2.09, 2.76, 3.9)))
    return x + bp(noise(sec), 2000, 8000) * expenv(sec, 0.01)
def snare(sec=0.35):
    return bp(noise(sec), 900, 7000) * expenv(sec, 0.07, 0.001) + 0.5 * np.sin(2 * np.pi * 190 * t_(sec)) * expenv(sec, 0.04)

def iron_kick():            # -> IRON TONGUE
    sec = 1.6; x = np.zeros(int(sec * SR))
    place(x, sat(kick(1.2) * 1.2, 3), 0); place(x, 0.45 * clank(0.9, 380), 0.004); place(x, 0.3 * bell(D4, 1.6, tau=0.7), 0.004)
    return finish(haunt(room(x, 0.6, 0.5, 0.25), ghost=0.2, swell=0.0))

def altar_chant():          # -> RITUAL STUTTER
    sec = 2.4
    src = sum(vowel(glottal(F(s, D3), sec, 0.0, 5, 0.004), AH) for s in (-12, 0, 3, 7))
    env = expenv(sec, 0.9, 0.01)
    return finish(haunt(room(sat(src * env, 1.8), 0.7, 0.5, 0.3), swell=0.3), fade_out=0.15)

def coffin_nails():               # -> FLESH MACHINE
    sec = 3.0; x = np.zeros(int(sec * SR))
    for i, at in enumerate((0.0, 0.75, 1.5, 2.25)):
        wood = reso(noise(0.3) * expenv(0.3, 0.03, 0.001), 180, 4) + 0.5 * reso(noise(0.3) * expenv(0.3, 0.02, 0.001), 620, 6)
        place(x, 0.8 * wood + 0.35 * clank(0.3, 900 + 40 * i), at)          # nail into coffin lid
        chain = sum(reso(noise(0.05) * expenv(0.05, 0.01), rng.uniform(2500, 5000), 20) for _ in range(3))
        for k in range(5): place(x, 0.25 * chain, at + 0.32 + k * 0.05)
    t = t_(sec)
    moan = vowel(glottal(D3, sec, 0.02, 0.4), OO) * adsr(sec, 1.2, 0.8)
    x += 0.25 * moan / np.max(np.abs(moan)) + 0.15 * sat(np.sin(2 * np.pi * D2 * t), 2)
    return finish(haunt(room(x, 0.5, 0.5, 0.25), swell=0.0))

def invocation_loop():      # -> FINAL INVOCATION  (startstop loop, 70 BPM half-time = 140 BPM grid)
    bpm = 140; beat = 60 / bpm; sec = 8 * beat; x = np.zeros(int(sec * SR))
    for b in (0, 3, 4.5):           place(x, sat(kick(0.6) * 1.3, 2.5), b * beat)
    for b in (2, 6):                place(x, 0.8 * snare(), b * beat)
    for b in (1.5, 5, 7.5):         place(x, 0.35 * clank(0.4, 520), b * beat)
    for k in range(24):             place(x, 0.1 * hp(noise(0.05), 6000) * expenv(0.05, 0.012), k * beat / 3)
    stab = sum(vowel(glottal(F(sm, D3), 1.2, 0.0, 5, 0.004), AH) for sm in (-12, 0, 3, 7)) * expenv(1.2, 0.35, 0.005)
    place(x, 0.5 * stab / np.max(np.abs(stab)), 0); place(x, 0.4 * stab / np.max(np.abs(stab)), 4 * beat)
    sub = np.sin(2 * np.pi * np.cumsum(D2 * (1 - 0.06 * t_(3 * beat) / (3 * beat))) / SR) * adsr(3 * beat, 0.005, 0.3)
    place(x, 0.6 * sub, 0); place(x, 0.6 * sub, 4.5 * beat)
    n = len(x); t = t_(sec)
    fd = round(D2 * sec) / sec                                       # whole cycles per loop, no click
    drone = sat(np.sin(2 * np.pi * fd * t) + 0.5 * np.sin(2 * np.pi * round(fd * 1.5 * sec) / sec * t), 2) * 0.3
    wet = room(np.concatenate([x, x]), 0.5, 0.5, 0.18)                # play twice, keep 2nd pass: tail wraps into the start
    x = wet[n:2 * n] + lp(drone, 500)
    return finish(x, loop=True)

PACKS = {
    "01_THE_HOLLOW_SAINT": [vesper_toll, hollow_choir, rosary, ruin_drone],
    "02_DEAD_FREQUENCY": [tuning_sweep, seance_code, demon_scream, dead_air],
    "03_DREAMS_BENEATH_THE_SKIN": [velvet_breath, twin_hum, music_box, night_water],
    "04_THE_BLACK_ALTAR": [iron_kick, altar_chant, coffin_nails, invocation_loop],
}
for folder, fns in PACKS.items():
    total = 0
    for i, fn in enumerate(fns):
        p = os.path.join(ROOT, folder, "samples", f"{i + 1}.wav")
        x = fn(); write(p, x); total += os.path.getsize(p)
        print(f"{folder} {i + 1}.wav {fn.__name__:16s} {len(x) / SR:5.2f}s {os.path.getsize(p) // 1024} KB")
    print(f"  total {total // 1024} KB")
