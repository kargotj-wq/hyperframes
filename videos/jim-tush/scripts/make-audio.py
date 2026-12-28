#!/usr/bin/env python3
"""Jim uchish: partitura (numpy, deterministik). python3 -I scripts/make-audio.py"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(19981203)
TOTAL = 48.0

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


# ======================= TUSH: partitura =======================
buf = np.zeros(int(TOTAL * SR))

# --- garmoniya: har 2 soniya ---
# Am - F - C - G oilasi, ag'darilishda butun tonli (noaniq) akkordlar
CH = [
    (0.0,  [45, 52, 57, 60]),   # Am  uyqu
    (3.0,  [41, 48, 53, 57]),   # F
    (6.0,  [43, 50, 55, 59]),   # G   devorlar ochiladi
    (8.6,  [45, 52, 57, 64]),   # Am  tush olami
    (11.7, [41, 48, 53, 60]),   # F
    (14.3, [44, 50, 56, 62]),   # butun tonli — ag'darilish
    (16.3, [46, 52, 58, 64]),   # butun tonli (bir pog'ona yuqori)
    (18.4, [43, 50, 55, 62]),   # G   shiftda
    (20.8, [40, 47, 52, 59]),   # E   chekka
    (22.2, [45, 52, 57, 64]),   # Am  tunnel
    (24.6, [41, 48, 53, 60]),   # F   fonarlar
    (27.4, [36, 48, 55, 60]),   # C
    (30.2, [43, 50, 55, 62]),   # G
    (31.9, [41, 48, 53, 60]),   # F   qo'l cho'zadi
    (34.6, [36, 48, 55, 64]),   # C   tegadi
    (36.2, [43, 50, 59, 62]),   # G   orqaga uchadi
    (37.5, [45, 52, 57, 60]),   # Am  tong — bo'sh
    (40.2, [41, 48, 53, 57]),   # F
    (42.3, [40, 47, 52, 56]),   # E   kuchlanish
    (44.1, [36, 48, 55, 64]),   # C   YORUG'LIK
    (46.0, [41, 48, 60, 65]),   # F
    (47.2, [36, 48, 55, 64]),   # C   yakun
]
for i, (t, ns) in enumerate(CH):
    d = (CH[i + 1][0] if i + 1 < len(CH) else TOTAL) - t
    g = 0.040
    if 14.3 <= t < 18.4: g = 0.052          # ag'darilish quyuqroq
    if 24.6 <= t < 36.2: g = 0.056          # fonarlar
    if 37.5 <= t < 42.3: g = 0.022          # tong — deyarli jimlik
    if t >= 44.1:        g = 0.064          # yakun
    place(buf, pad(ns, d + 1.0, g), t)

# --- MAVZU: beshik allasi, tushib keyin ko'tariladi ---
MOTIF = [(0.00, 83), (0.46, 81), (0.92, 79), (1.46, 76), (2.04, 72), (2.62, 74)]

def motif(at, inst, g, oct=0, stretch=1.0, upto=None):
    for dt, n in MOTIF:
        if upto is not None and dt > upto: break
        place(buf, inst(n + 12 * oct), at + dt * stretch, g)

# ---------- 0.0-3.0  UYQU ----------
place(buf, drone(hz(33), 4.2, 0.085), 0.0)
motif(0.30, lambda n: box(n, 1.5), 0.42, oct=0, stretch=1.15, upto=1.46)
place(buf, shk(0.018), 1.10)

# ---------- 3.0-6.6  POL SUVGA AYLANADI ----------
place(buf, riser(2.0, 0.040), 3.00)
for i, n in enumerate([72, 76, 79, 84]):
    place(buf, box(n, 1.8), 3.30 + i * 0.44, 0.26)
place(buf, shim(0.070), 3.30)
place(buf, drone(hz(29), 4.0, 0.070), 3.60)
motif(4.70, lambda n: box(n, 1.6), 0.30, oct=0, stretch=1.05)

# ---------- 6.6-8.6  DEVORLAR OCHILADI ----------
place(buf, riser(1.9, 0.085), 6.70)
place(buf, shim(0.120), 7.10)
place(buf, strg([55, 62, 67, 71], 2.6, 0.050), 6.90)
place(buf, hit(0.22), 8.56)
place(buf, shim(0.150), 8.58)

# ---------- 8.6-11.7  TUSH OLAMI: hayrat ----------
place(buf, strg([57, 64, 69, 76], 3.4, 0.058), 8.70)
motif(9.00, lambda n: box(n, 1.9), 0.40, oct=0, stretch=1.10)
place(buf, wood(0.060), 9.66)
place(buf, shim(0.080), 9.70)
for i, n in enumerate([84, 88, 91]):
    place(buf, box(n, 1.3), 10.40 + i * 0.52, 0.17)

# ---------- 11.7-14.3  YURISH: puls ----------
for k in range(11):
    t = 11.80 + k * 0.232
    place(buf, mar(60 if k % 4 else 48, 0.40), t, 0.16)
    if k % 2 == 0: place(buf, wood(0.034), t)
motif(11.90, lambda n: mar(n, 0.52), 0.21, oct=0, stretch=0.78)

# ---------- 14.3-18.4  AG'DARILISH ----------
place(buf, riser(3.6, 0.075), 14.30)
place(buf, drone(hz(31), 4.4, 0.095), 14.40)
# mavzu teskari va cho'zilgan — olam ag'dariladi
for dt, n in MOTIF[::-1]:
    place(buf, box(n + 12, 2.4), 14.80 + (2.62 - dt) * 1.22, 0.24)
place(buf, strg([50, 56, 62, 68], 4.0, 0.050), 15.00)   # butun tonli
place(buf, shim(0.075), 16.30)
place(buf, strg([52, 58, 64, 70], 3.2, 0.048), 16.60)
place(buf, hit(0.16), 18.38)

# ---------- 18.4-20.8  SHIFTDA YURISH ----------
for k in range(10):
    t = 18.52 + k * 0.232
    place(buf, mar(62 if k % 4 else 50, 0.40), t, 0.17)
    if k % 2 == 0: place(buf, wood(0.034), t)
motif(18.60, lambda n: mar(n, 0.52), 0.21, oct=0, stretch=0.78)

# ---------- 20.8-22.2  CHEKKA ----------
place(buf, dim_hit(0.17), 20.84)
place(buf, drone(hz(27), 1.8, 0.085), 20.90)
place(buf, riser(1.5, 0.090), 21.40)
place(buf, hit(0.30), 22.16)

# ---------- 22.2-24.6  TUNNEL ----------
place(buf, riser(2.5, 0.105), 22.20)
place(buf, drone(hz(41), 2.6, 0.065), 22.30)
for k in range(13):
    place(buf, shk(0.045), 22.26 + k * 0.17)
    place(buf, box(72 + (k % 5) * 3, 0.9), 22.26 + k * 0.17, 0.11)

# ---------- 24.6-31.9  FONARLAR MAYDONI: cho'qqi ----------
place(buf, shim(0.130), 24.60)
place(buf, strg([48, 60, 64, 67], 4.4, 0.070), 24.70)
motif(25.20, lambda n: box(n, 2.2), 0.46, oct=0, stretch=1.30)
place(buf, strg([53, 60, 65, 69], 4.2, 0.068), 27.50)
motif(28.00, lambda n: pno(n, 2.4), 0.26, oct=-1, stretch=1.30)
for i, n in enumerate([88, 91, 95, 96]):
    place(buf, box(n, 1.6), 28.20 + i * 0.66, 0.15)
place(buf, horn([48, 55, 60, 64], 3.0, 0.052), 30.20)

# ---------- 31.9-35.0  QO'L CHO'ZADI ----------
place(buf, riser(2.4, 0.060), 32.00)
motif(32.10, lambda n: box(n, 1.8), 0.34, oct=1, stretch=0.92)
place(buf, shim(0.170), 34.86)
place(buf, hit(0.20), 34.90)
place(buf, horn([48, 60, 64, 67], 2.4, 0.082), 34.92)
place(buf, strg([48, 60, 67, 72], 2.6, 0.078), 34.94)

# ---------- 35.0-37.5  HAMMASI ORQAGA UCHADI ----------
place(buf, riser(1.9, 0.115), 35.60)
for k in range(9):
    place(buf, shk(0.040), 36.10 + k * 0.14)
place(buf, hit(0.34), 37.42)
place(buf, shim(0.170), 37.44)

# ---------- 37.5-42.0  TONG: bo'shliq ----------
place(buf, drone(hz(33), 4.6, 0.045), 37.60)
place(buf, pno(60, 3.0), 38.30, 0.11)
place(buf, pno(53, 3.0), 40.30, 0.09)
place(buf, shk(0.016), 39.80)

# ---------- 42.0-44.1  QO'LINI SEZADI ----------
place(buf, drone(hz(41), 2.2, 0.060), 42.20)
place(buf, pno(64, 2.4), 42.40, 0.10)
place(buf, box(76, 1.4), 43.60, 0.16)

# ---------- 44.1-48.0  YORUG'LIK: mavzu to'liq qaytadi ----------
place(buf, shim(0.175), 44.10)
place(buf, hit(0.16), 44.12)
place(buf, strg([48, 60, 64, 67], 4.4, 0.086), 44.14)
place(buf, horn([36, 48, 55, 64], 4.2, 0.080), 44.20)
motif(44.40, lambda n: box(n, 2.4), 0.50, oct=0, stretch=1.00)
motif(44.40, lambda n: pno(n, 2.6), 0.20, oct=-1, stretch=1.00)
place(buf, strg([53, 60, 65, 72], 3.0, 0.074), 46.10)
place(buf, horn([41, 53, 60, 69], 2.8, 0.070), 46.10)
place(buf, box(84, 2.6), 46.40, 0.26)
place(buf, box(88, 2.4), 47.00, 0.20)
place(buf, drone(hz(36), 3.4, 0.070), 45.60)

# ======================= dinamika =======================
tt = np.arange(len(buf)) / SR
env = np.ones_like(buf)

def dip(a, b, lo, ramp=0.45):
    e = np.ones_like(buf)
    m = (tt >= a) & (tt <= b); e[m] = lo
    r = int(ramp * SR)
    i0, i1 = int(a * SR), int(b * SR)
    if i0 - r > 0: e[i0 - r:i0] = np.linspace(1, lo, r)
    if i1 + r < len(e): e[i1:i1 + r] = np.linspace(lo, 1, r)
    return e

env *= dip(20.90, 22.10, 0.58)     # chekkada jimlik
env *= dip(37.60, 42.00, 0.46)     # tongdagi bo'shliq — eng muhim pauza
env *= np.clip(tt / 1.2, 0, 1)
env *= np.clip((TOTAL - tt) / 1.8, 0, 1)
buf *= env

k = 3.0
buf = np.tanh(buf * k) / np.tanh(k)
save(os.path.join(ROOT, "assets", "music", "score.wav"), buf, 0.92)
