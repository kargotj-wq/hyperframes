#!/usr/bin/env python3
"""Jim uchish: partitura (numpy, deterministik). python3 -I scripts/make-audio.py"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20450701)
TOTAL = 52.0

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


# ======================= BIR YIL: partitura =======================
buf = np.zeros(int(TOTAL * SR))

CH = [
    (0.0,  [36, 48, 55, 64]),   # C   bahor
    (3.0,  [41, 48, 53, 60]),   # F
    (5.4,  [36, 48, 55, 64]),   # C
    (8.0,  [45, 52, 57, 64]),   # Am  yomg'ir
    (10.2, [41, 48, 53, 60]),   # F
    (12.0, [36, 48, 55, 64]),   # C   yoz
    (14.6, [43, 50, 55, 62]),   # G
    (17.2, [41, 48, 53, 60]),   # F
    (19.8, [36, 48, 55, 64]),   # C
    (22.4, [45, 52, 57, 64]),   # Am  kuz
    (25.0, [41, 48, 53, 60]),   # F
    (27.6, [40, 47, 52, 59]),   # Em
    (30.2, [45, 52, 57, 64]),   # Am
    (32.6, [43, 50, 55, 62]),   # G
    (34.0, [45, 52, 57, 60]),   # Am  qish
    (37.2, [41, 48, 53, 57]),   # Fmaj
    (40.0, [45, 52, 57, 60]),   # Am
    (43.6, [41, 48, 53, 60]),   # F   bahor qaytadi
    (45.6, [43, 50, 55, 62]),   # G
    (47.4, [36, 48, 55, 64]),   # C   GULLAYDI
    (49.8, [41, 48, 60, 65]),   # F
    (51.0, [36, 48, 55, 64]),   # C
]
for i, (t, ns) in enumerate(CH):
    d = (CH[i + 1][0] if i + 1 < len(CH) else TOTAL) - t
    g = 0.044
    if 12.0 <= t < 22.4: g = 0.056          # yoz to'liq
    if 34.0 <= t < 43.6: g = 0.020          # QISH — deyarli jimlik
    if t >= 47.4:        g = 0.070          # gullash
    place(buf, pad(ns, d + 1.0, g), t)

# mavzu: oddiy, xalq kuyiga o'xshash
MOTIF = [(0.00, 72), (0.44, 74), (0.88, 76), (1.32, 79), (1.86, 76), (2.34, 72), (2.86, 74)]

def motif(at, inst, g, oct=0, stretch=1.0, upto=None, semi=0):
    for dt, n in MOTIF:
        if upto is not None and dt > upto: break
        place(buf, inst(n + 12 * oct + semi), at + dt * stretch, g)

# ---------- BAHOR: ekish ----------
place(buf, drone(hz(36), 5.0, 0.060), 0.0)
motif(0.40, lambda n: mar(n, 0.58), 0.19, oct=0, stretch=1.0, upto=1.32)
for k in range(3):                                   # qazish ritmi
    place(buf, wood(0.075), 3.56 + k * 0.46)
place(buf, box(72, 1.4), 5.04, 0.24)                 # urug'
place(buf, wood(0.060), 5.48)
motif(5.60, lambda n: box(n, 1.5), 0.26, oct=0, stretch=1.05, upto=1.86)
place(buf, shk(0.020), 6.60)

# ---------- YOMG'IR ----------
place(buf, riser(1.8, 0.050), 8.00)
place(buf, drone(hz(33), 4.4, 0.080), 8.20)
for k in range(26):                                  # tomchilar ritmi
    place(buf, shk(0.026), 8.60 + k * 0.145)
motif(9.10, lambda n: pno(n, 1.9), 0.17, oct=-1, stretch=1.20)
place(buf, shim(0.090), 10.14)                       # NIHOL
place(buf, box(84, 1.8), 10.18, 0.30)
place(buf, box(88, 1.6), 10.72, 0.22)

# ---------- YOZ ----------
place(buf, shim(0.110), 12.00)
place(buf, strg([48, 60, 64, 67], 4.6, 0.066), 12.10)
motif(12.60, lambda n: mar(n, 0.58), 0.22, oct=0, stretch=1.0)
for k in range(26):                                  # yoz pulsi
    t = 13.20 + k * 0.33
    place(buf, mar(48 if k % 4 == 0 else 60, 0.38), t, 0.085)
    if k % 4 == 2: place(buf, wood(0.030), t)
place(buf, strg([53, 60, 65, 69], 4.2, 0.062), 17.20)
motif(17.60, lambda n: box(n, 1.9), 0.30, oct=1, stretch=1.10)
place(buf, horn([36, 48, 55, 64], 3.4, 0.050), 19.90)
motif(20.10, lambda n: mar(n, 0.58), 0.20, oct=0, stretch=1.0)

# ---------- KUZ ----------
place(buf, riser(2.2, 0.050), 22.20)
place(buf, strg([45, 57, 60, 64], 5.0, 0.064), 22.50)
motif(23.00, lambda n: pno(n, 2.2), 0.21, oct=0, stretch=1.25, semi=-1)   # minorga og'ish
for k in range(16):                                  # barg tushishi
    place(buf, shk(0.020), 25.40 + k * 0.52)
place(buf, strg([40, 52, 55, 59], 4.4, 0.058), 27.60)
motif(28.00, lambda n: box(n, 2.0), 0.24, oct=0, stretch=1.30, semi=-1)
place(buf, box(76, 1.8), 31.70, 0.26)                # bargni ushlaydi
place(buf, shim(0.075), 31.74)
place(buf, strg([43, 55, 59, 62], 3.4, 0.054), 32.60)

# ---------- QISH: jimlik ----------
place(buf, drone(hz(27), 9.4, 0.075), 34.00)
place(buf, drone(hz(41), 6.0, 0.038), 35.40)
place(buf, box(69, 2.6), 35.60, 0.20)
place(buf, box(64, 2.6), 38.10, 0.17)
place(buf, box(67, 2.4), 40.40, 0.15)
place(buf, pno(45, 3.2), 41.60, 0.09)
for k in range(7):
    place(buf, shk(0.011), 36.20 + k * 1.15)

# ---------- BAHOR QAYTADI ----------
place(buf, riser(3.0, 0.060), 43.40)
place(buf, shim(0.100), 44.00)
place(buf, strg([41, 53, 57, 60], 3.6, 0.066), 43.80)
motif(44.10, lambda n: box(n, 2.0), 0.28, oct=0, stretch=1.15, upto=1.86)
place(buf, strg([43, 55, 59, 62], 2.6, 0.070), 45.70)

# GULLAYDI — mavzu to'liq orkestrda
place(buf, shim(0.175), 45.60)
place(buf, hit(0.16), 45.62)
place(buf, horn([36, 48, 55, 64], 5.0, 0.086), 47.30)
place(buf, strg([48, 60, 64, 67], 5.0, 0.090), 47.32)
motif(47.50, lambda n: box(n, 2.4), 0.46, oct=1, stretch=1.00)
motif(47.50, lambda n: mar(n, 0.60), 0.24, oct=0, stretch=1.00)
motif(47.50, lambda n: pno(n, 2.6), 0.18, oct=-1, stretch=1.00)
place(buf, horn([41, 53, 60, 69], 3.0, 0.074), 49.90)
place(buf, strg([53, 60, 65, 72], 3.0, 0.078), 49.92)
place(buf, box(84, 2.8), 50.20, 0.28)
place(buf, box(88, 2.6), 50.90, 0.22)
place(buf, drone(hz(36), 4.0, 0.072), 48.80)

# ======================= dinamika =======================
tt = np.arange(len(buf)) / SR
env = np.ones_like(buf)

def dip(a, b, lo, ramp=0.5):
    e = np.ones_like(buf)
    m = (tt >= a) & (tt <= b); e[m] = lo
    r = int(ramp * SR)
    i0, i1 = int(a * SR), int(b * SR)
    if i0 - r > 0: e[i0 - r:i0] = np.linspace(1, lo, r)
    if i1 + r < len(e): e[i1:i1 + r] = np.linspace(lo, 1, r)
    return e

env *= dip(34.60, 43.20, 0.44)     # QISH — eng muhim pauza
env *= np.clip(tt / 1.2, 0, 1)
env *= np.clip((TOTAL - tt) / 1.8, 0, 1)
buf *= env

k = 3.4
buf = np.tanh(buf * k) / np.tanh(k)
save(os.path.join(ROOT, "assets", "music", "score.wav"), buf, 0.92)
