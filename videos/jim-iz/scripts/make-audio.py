#!/usr/bin/env python3
"""Jim uchish: partitura (numpy, deterministik). python3 -I scripts/make-audio.py"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(31071842)
TOTAL = 46.0

def t_(d): return np.arange(int(d * SR)) / SR
def hz(n): return 440.0 * 2 ** ((n - 69) / 12)
def lp(x, f, o=4): return signal.sosfilt(signal.butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return signal.sosfilt(signal.butter(o, f, "high", fs=SR, output="sos"), x)
def noise(d): return rng.standard_normal(int(d * SR))
def place(buf, x, at, g=1.0):
    i = int(at * SR)
    if i >= len(buf) or i < 0: return
    j = min(len(buf), i + len(x)); buf[i:j] += x[: j - i] * g
def save(p, x, peak=0.9):
    x = x / max(np.max(np.abs(x)), 1e-9) * peak
    wavfile.write(p, SR, (x * 32767).astype(np.int16))

# ---------------- cholg'ular ----------------
def mar(n, dur=0.52, g=0.17):                      # marimba
    tt = t_(dur); f = hz(n)
    y = (np.sin(2*np.pi*f*tt) + 0.42*np.sin(4*np.pi*f*tt)*np.exp(-tt*14)
         + 0.17*np.sin(8*np.pi*f*tt)*np.exp(-tt*26)) * np.exp(-tt*7.5)
    return y * g
def pno(n, dur=1.5, g=0.15):                       # yumshoq pianino
    tt = t_(dur); f = hz(n)
    y = (np.sin(2*np.pi*f*tt) + 0.34*np.sin(4*np.pi*f*tt)*np.exp(-tt*5)
         + 0.12*np.sin(6*np.pi*f*tt)*np.exp(-tt*9)) * np.exp(-tt*2.1)
    return y * g
def pad(ns, dur, g=0.055):
    tt = t_(dur); y = np.zeros_like(tt)
    for k, n in enumerate(ns):
        f = hz(n)
        y += np.sin(2*np.pi*f*tt + 0.6*k) * (1 + 0.012*np.sin(2*np.pi*(0.21+0.05*k)*tt))
        y += 0.3 * np.sin(2*np.pi*f*1.004*tt)
    env = np.clip(tt/0.9, 0, 1) * np.clip((dur-tt)/1.1, 0, 1)
    return lp(y, 1900) * env * g / max(1, len(ns))
def sub(n, dur, g=0.11):
    tt = t_(dur)
    env = np.clip(tt/0.3, 0, 1) * np.clip((dur-tt)/0.6, 0, 1)
    return np.sin(2*np.pi*hz(n)*tt) * env * g
def drone(f, dur, g=0.10):
    tt = t_(dur)
    y = np.sin(2*np.pi*f*tt) + 0.5*np.sin(2*np.pi*f*1.5*tt) + 0.3*np.sin(2*np.pi*f*0.5*tt)
    y += 0.5 * lp(noise(dur), 160)
    env = np.clip(tt/0.5, 0, 1) * np.clip((dur-tt)/1.0, 0, 1)
    return lp(y, 380) * env * g
def hit(g=0.30):
    tt = t_(1.4); f = 70 + 120*np.exp(-tt*22)
    y = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-tt*3.2)
    y += 0.5 * lp(noise(1.4), 220) * np.exp(-tt*4.0)
    return y * g
def shim(g=0.10):                                   # yorqin kashfiyot
    tt = t_(2.4); y = np.zeros_like(tt)
    for f in (1046, 1318, 1568, 2093, 2637):
        y += np.sin(2*np.pi*f*tt) * np.exp(-tt*1.5)
    return hp(y, 700) * np.clip(tt/0.05, 0, 1) * g / 5
def wood(g=0.085):
    tt = t_(0.09); return lp(hp(noise(0.09), 1500), 3300) * np.exp(-tt*55) * g
def shk(g=0.030):
    tt = t_(0.07); return hp(noise(0.07), 7000) * np.exp(-tt*55) * g
def box(n, dur=1.1, g=0.13):                        # musiqa qutisi (barg sahnasi)
    tt = t_(dur); f = hz(n)
    y = (np.sin(2*np.pi*f*tt) + 0.55*np.sin(4*np.pi*f*tt)*np.exp(-tt*4.0)
         + 0.30*np.sin(6.2*np.pi*f*tt)*np.exp(-tt*8.0)
         + 0.14*np.sin(9.1*np.pi*f*tt)*np.exp(-tt*14.0)) * np.exp(-tt*3.0)
    return hp(y, 400) * g
def strg(ns, dur, g=0.062):                         # torlar (umid / parvoz)
    tt = t_(dur); y = np.zeros_like(tt)
    for k, n in enumerate(ns):
        f = hz(n)
        vib = 1 + 0.004 * np.sin(2*np.pi*(4.6 + 0.4*k)*tt)
        saw = signal.sawtooth(2*np.pi*f*tt*vib + 0.7*k)
        y += saw + 0.6 * signal.sawtooth(2*np.pi*f*1.003*tt)
    env = np.clip(tt/1.30, 0, 1) * np.clip((dur-tt)/1.50, 0, 1)
    return lp(y, 2300) * env * g / max(1, len(ns))
def horn(ns, dur, g=0.070):                         # cholg'u: g'alaba
    tt = t_(dur); y = np.zeros_like(tt)
    for k, n in enumerate(ns):
        f = hz(n)
        y += (np.sin(2*np.pi*f*tt) + 0.5*np.sin(4*np.pi*f*tt)
              + 0.26*np.sin(6*np.pi*f*tt) + 0.12*np.sin(8*np.pi*f*tt))
    env = np.clip(tt/0.28, 0, 1) * np.clip((dur-tt)/0.9, 0, 1)
    return lp(y, 2600) * env * g / max(1, len(ns))
def riser(dur=1.6, g=0.075):                        # ko'tariluvchi shovqin
    tt = t_(dur)
    sw = np.cumsum(240 + 2600 * (tt/dur)**2) / SR
    y = np.sin(2*np.pi*sw) * 0.5 + hp(noise(dur), 900) * (tt/dur)**2
    return y * np.clip(tt/0.2, 0, 1) * (tt/dur) * g
def dim_hit(g=0.26):                                # dissonans: shamol zarbasi
    tt = t_(2.0); y = np.zeros_like(tt)
    for n in (56, 59, 62, 65):
        y += np.sin(2*np.pi*hz(n)*tt) * np.exp(-tt*1.8)
    y += 0.8 * lp(noise(2.0), 300) * np.exp(-tt*2.4)
    return y * g / 4


# ======================= IZ: partitura =======================
buf = np.zeros(int(TOTAL * SR))

Dm, Bb, F_, C_, Gm = [38,50,57,65], [34,46,53,62], [41,53,57,65], [36,48,55,64], [31,43,50,58]
Bbm, Gdim, D_ = [34,46,53,61], [31,43,49,58], [38,50,57,66]
CH = [
    (0.0,  Dm), (3.4,  Dm), (5.0,  Bb), (6.6,  Dm),          # yolg'izlik, umid
    (9.0,  F_), (11.4, C_), (13.4, Dm), (15.6, Bb),          # quvish
    (17.6, F_), (19.6, C_), (21.4, Dm),                      # qizilni ko'radi
    (24.0, Bbm), (26.4, Gdim), (28.0, Dm),                   # noto'g'ri narsa
    (30.0, Dm), (32.2, Bb),                                  # HAQIQAT
    (34.4, Dm), (37.0, Gm),                                  # tushkunlik
    (38.6, Bb), (40.4, F_), (42.0, D_), (43.8, Bb), (44.8, [41,53,60,69]),
]
for i, (t, ns) in enumerate(CH):
    d = (CH[i + 1][0] if i + 1 < len(CH) else TOTAL) - t
    g = 0.046
    if 13.4 <= t < 21.4: g = 0.060           # eng baland umid
    if 28.0 <= t < 34.4: g = 0.052
    if 34.4 <= t < 38.6: g = 0.018           # deyarli jimlik
    if t >= 42.0:        g = 0.068
    place(buf, pad(ns, d + 1.0, g), t)

# mavzu: ko'tariladi va BOSHLANGAN JOYIGA QAYTADI — doira
MOTIF = [(0.00, 69), (0.40, 72), (0.82, 74), (1.26, 77), (1.72, 74), (2.20, 69)]
# oxirgi marta: qaytmaydi, yuqoriga ketadi — doira uziladi
FINAL = [(0.00, 69), (0.40, 72), (0.82, 74), (1.26, 77), (1.74, 79), (2.26, 81)]

def play(ph, at, inst, g, oct=0, st=1.0, upto=None, semi=0):
    for dt, n in ph:
        if upto is not None and dt > upto: break
        place(buf, inst(n + 12 * oct + semi), at + dt * st, g)

# ---------- yolg'izlik ----------
place(buf, drone(hz(38), 6.0, 0.085), 0.0)
place(buf, box(69, 2.8), 1.10, 0.17)
place(buf, shk(0.016), 2.30)

# ---------- izlarni ko'radi: umid ----------
place(buf, shim(0.070), 3.72)
play(MOTIF, 3.90, lambda n: box(n, 2.0), 0.24, upto=0.82)
place(buf, strg([38, 50, 57, 65], 3.0, 0.052), 4.70)
play(MOTIF, 5.70, lambda n: box(n, 2.0), 0.26, upto=1.26)

# ---------- quvish: puls tezlashadi ----------
play(MOTIF, 6.40, lambda n: mar(n, 0.56), 0.19, st=1.10)
for k in range(13):                                   # yurak urishi
    place(buf, sub(38, 0.30), 6.60 + k * 0.52, 0.090)
place(buf, strg([41, 53, 60, 65], 3.6, 0.056), 9.00)
play(MOTIF, 9.30, lambda n: mar(n, 0.56), 0.21, st=1.0)
for k in range(16):
    place(buf, sub(36, 0.26), 9.60 + k * 0.40, 0.095)
    if k % 4 == 2: place(buf, wood(0.034), 9.60 + k * 0.40)
place(buf, shim(0.085), 12.60)
place(buf, strg([38, 50, 57, 65], 4.2, 0.068), 12.70)
play(MOTIF, 12.90, lambda n: box(n, 2.2), 0.32, oct=1, st=0.94)
play(MOTIF, 12.90, lambda n: mar(n, 0.56), 0.20, st=0.94)
for k in range(26):                                   # eng tez puls
    place(buf, sub(34 if k % 2 else 38, 0.22), 13.20 + k * 0.30, 0.100)
place(buf, horn([41, 53, 57, 65], 3.2, 0.058), 17.60)
play(MOTIF, 17.80, lambda n: box(n, 2.2), 0.34, oct=1, st=0.90)
place(buf, strg([36, 48, 55, 64], 3.0, 0.062), 19.60)

# ---------- qizilni ko'radi ----------
place(buf, riser(1.4, 0.046), 20.00)
place(buf, strg([38, 50, 57, 65], 4.4, 0.060), 21.40)
play(MOTIF, 21.80, lambda n: pno(n, 2.4), 0.19, oct=-1, st=1.30, upto=1.26)

# ---------- noto'g'ri narsa ----------
place(buf, box(68, 2.6), 24.76, 0.26)                 # ro'molchani oladi
place(buf, strg([34, 46, 53, 61], 4.0, 0.058), 24.00)
play(MOTIF, 25.20, lambda n: box(n, 2.2), 0.26, semi=-1, st=1.26, upto=1.72)
place(buf, strg([31, 43, 49, 58], 3.2, 0.056), 26.40)
place(buf, pno(38, 3.0), 28.20, 0.10)
place(buf, wood(0.052), 28.30)
place(buf, hit(0.13), 29.32)                          # taniydi
place(buf, riser(1.6, 0.052), 29.00)

# ---------- HAQIQAT: tepadan ----------
place(buf, drone(hz(26), 5.0, 0.095), 29.95)
place(buf, strg([38, 50, 57, 65], 5.6, 0.082), 30.10)
play(MOTIF, 30.40, lambda n: strg([n], 2.0, 0.050), 1.0, oct=-1, st=1.70)   # juda sekin
place(buf, horn([34, 46, 53, 62], 4.0, 0.060), 32.20)
play(MOTIF, 32.40, lambda n: box(n, 2.6), 0.22, st=1.60, upto=1.26)

# ---------- tushkunlik: jimlik ----------
place(buf, drone(hz(29), 7.0, 0.060), 34.40)
place(buf, box(62, 2.8), 35.00, 0.16)
place(buf, box(65, 2.6), 36.90, 0.14)
place(buf, pno(38, 3.0), 38.00, 0.08)

# ---------- boshini ko'taradi ----------
place(buf, shim(0.080), 38.44)
place(buf, strg([34, 46, 53, 62], 3.4, 0.060), 38.60)
play(MOTIF, 38.80, lambda n: box(n, 2.2), 0.28, st=1.10, upto=1.26)
place(buf, horn([41, 53, 57, 65], 3.0, 0.058), 40.40)
play(MOTIF, 40.60, lambda n: mar(n, 0.58), 0.21, st=1.0, upto=1.72)

# ---------- DOIRADAN CHIQADI: mavzu qaytmaydi ----------
place(buf, shim(0.150), 41.90)
place(buf, hit(0.12), 41.94)
place(buf, horn([38, 50, 57, 66], 4.6, 0.084), 42.00)
place(buf, strg([50, 57, 62, 69], 4.6, 0.086), 42.02)
place(buf, drone(hz(38), 4.4, 0.070), 42.00)
play(FINAL, 42.20, lambda n: box(n, 2.6), 0.44, oct=1, st=1.0)
play(FINAL, 42.20, lambda n: mar(n, 0.60), 0.23, st=1.0)
play(FINAL, 42.20, lambda n: pno(n, 2.8), 0.17, oct=-1, st=1.0)
place(buf, horn([34, 46, 53, 62], 3.0, 0.070), 43.80)
place(buf, strg([53, 60, 65, 72], 3.2, 0.080), 44.80)
place(buf, box(81, 3.0), 44.90, 0.30)
place(buf, box(86, 2.8), 45.50, 0.22)

# ======================= dinamika =======================
tt = np.arange(len(buf)) / SR
env = np.ones_like(buf)

def dip(a, b, lo, ramp=0.5):
    e = np.ones_like(buf)
    m = (tt >= a) & (tt <= b); e[m] = lo
    r = int(ramp * SR); i0, i1 = int(a * SR), int(b * SR)
    if i0 - r > 0: e[i0 - r:i0] = np.linspace(1, lo, r)
    if i1 + r < len(e): e[i1:i1 + r] = np.linspace(lo, 1, r)
    return e

env *= dip(34.80, 38.20, 0.42)
env *= np.clip(tt / 1.4, 0, 1)
env *= np.clip((TOTAL - tt) / 1.8, 0, 1)
buf *= env

k = 3.2
buf = np.tanh(buf * k) / np.tanh(k)
save(os.path.join(ROOT, "assets", "music", "score.wav"), buf, 0.93)
