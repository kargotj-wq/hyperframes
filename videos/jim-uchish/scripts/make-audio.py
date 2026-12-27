#!/usr/bin/env python3
"""Jim uchish: partitura (numpy, deterministik). python3 -I scripts/make-audio.py"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20270127)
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

buf = np.zeros(int(TOTAL * SR))

# ===================== GARMONIYA =====================
# [boshlanish, davomiylik, akkord, bas]
CH = [
    (0.00, 3.20, [60, 67, 72],      36),   # C  — ochiq kvinta, havoda
    (3.20, 2.20, [65, 69, 72],      41),   # F  — urinish
    (5.40, 1.60, [57, 60, 64],      33),   # Am — qulash
    (7.00, 1.60, [59, 62, 67],      35),   # Em — g'amgin
    (8.60, 1.90, [62, 65, 69],      38),   # Dm — qaytadan
    (10.50, 1.90, [65, 69, 72],     41),   # F
    (12.40, 2.10, [67, 71, 74],     43),   # G  — tayyor
    (14.50, 1.40, [60, 64, 67],     36),   # C  — umid
    (15.90, 1.30, [67, 71, 74],     43),   # G
    (17.20, 1.80, [56, 59, 62, 65], 32),   # dim — shamol
    (19.00, 2.40, [57, 60, 64],     33),   # Am — tubi
    (21.40, 2.40, [65, 69, 72],     41),   # F  — barg
    (23.80, 2.20, [60, 64, 67],     36),   # C
    (26.00, 1.40, [67, 71, 74],     43),   # G  — fikr!
    (27.40, 1.60, [60, 64, 67],     36),   # C
    (29.00, 1.60, [65, 69, 72],     41),   # F
    (30.60, 2.40, [60, 64, 67, 72], 36),   # C  — PARVOZ
    (33.00, 2.40, [67, 71, 74, 79], 43),   # G
    (35.40, 2.40, [57, 60, 64, 69], 33),   # Am
    (37.80, 2.40, [65, 69, 72, 77], 41),   # F
    (40.20, 2.60, [60, 64, 67, 72], 36),   # C
    (42.80, 2.20, [65, 69, 72, 77], 41),   # F
    (45.00, 3.00, [60, 64, 67, 72], 36),   # C — yechim
]
for st, d, ns, b in CH:
    if st >= TOTAL: continue
    d = min(d, TOTAL - st)
    place(buf, pad(ns, d + 0.5), st)
    place(buf, sub(b, d + 0.3, 0.090), st)

# ===================== ASOSIY MAVZU =====================
# 6 nota: ko'tariladi va yechiladi. Boshida yolg'iz, oxirida to'liq.
MOTIF = [(0.00, 72), (0.42, 76), (0.84, 79), (1.32, 81), (1.80, 79), (2.34, 76)]
def motif(at, inst, g, oct=0, stretch=1.0):
    for dt, n in MOTIF:
        place(buf, inst(n + 12 * oct), at + dt * stretch, g)

# 0.0–3.2  OCHILISH: yolg'iz marimba, shamolda
motif(0.30, lambda n: mar(n, 0.70), 1.00)
place(buf, drone(58, 3.4, 0.055), 0.0)

# 3.2–5.3  1-URINISH: pizzicato puls tezlashadi
for k, t in enumerate([3.30, 3.62, 3.90, 4.14, 4.36, 4.56, 4.74, 4.90, 5.04, 5.16]):
    place(buf, mar([65, 69, 72, 74][k % 4] - 12, 0.30, 0.13), t)
    place(buf, wood(0.075), t)
place(buf, riser(1.5, 0.060), 3.80)

# 5.32  QULASH — hammasi to'xtaydi
place(buf, hit(0.34), 5.30)
place(buf, pno(45, 2.2, 0.10), 5.46)
for t, n in [(6.30, 64), (6.95, 62), (7.70, 59)]:
    place(buf, pno(n, 1.8, 0.12), t)

# 8.6–14.4  QAYTA QURISH: qat'iy ritm, asta kuchayadi
t = 8.70
k = 0
while t < 14.30:
    place(buf, wood(0.060 + 0.030 * (t - 8.7) / 5.6), t)
    if k % 2 == 0: place(buf, shk(0.026), t + 0.115)
    if k % 4 == 0: place(buf, mar([62, 65, 69, 67][(k // 4) % 4], 0.34, 0.115), t)
    t += 0.23; k += 1
for t, n in [(12.50, 67), (12.86, 71), (13.22, 74), (13.60, 79)]:
    place(buf, mar(n, 0.46, 0.14), t)
place(buf, riser(1.1, 0.055), 13.30)

# 14.5–17.1  UMID: torlar ochiladi, mavzu yarmi
place(buf, strg([60, 64, 67, 72], 2.70, 0.082), 14.46)
motif(14.70, lambda n: mar(n, 0.60), 0.92)
place(buf, horn([60, 67], 1.60, 0.052), 15.60)

# 17.2  SHAMOL ZARBASI — dissonans, hammasi uziladi
place(buf, dim_hit(0.30), 17.18)
place(buf, riser(1.3, 0.050)[::-1], 17.30)

# 18.64  QULASH
place(buf, hit(0.40), 18.62)

# 19.0–21.3  TUB: deyarli jimlik
place(buf, drone(55, 2.6, 0.075), 19.10)
place(buf, pno(52, 2.6, 0.11), 19.40)
place(buf, pno(57, 2.4, 0.085), 20.60)

# 21.4–25.9  BARG: musiqa qutisi, nozik
for t, n in [(21.60, 77), (22.10, 81), (22.70, 84), (23.30, 81),
             (23.95, 77), (24.60, 76), (25.20, 72), (25.60, 69)]:
    place(buf, box(n, 1.3, 0.125), t)
place(buf, strg([57, 60, 65], 3.2, 0.040), 22.60)

# 26.0  FIKR!
place(buf, shim(0.17), 25.98)
for k, n in enumerate([67, 71, 74, 79, 83]):
    place(buf, mar(n, 0.40, 0.14), 26.00 + k * 0.095)

# 27.0–30.4  QURISH: ishonchli, tez
t = 27.10; k = 0
while t < 30.30:
    place(buf, wood(0.085), t)
    place(buf, shk(0.030), t + 0.095)
    if k % 2 == 0: place(buf, mar([60, 65, 67, 72][(k // 2) % 4], 0.32, 0.125), t)
    t += 0.19; k += 1
place(buf, riser(1.5, 0.085), 29.10)

# 30.4–42  PARVOZ: MAVZU TO'LIQ QAYTADI
place(buf, hit(0.22), 30.44)
place(buf, strg([60, 64, 67, 72], 6.0, 0.090), 30.50)
motif(30.80, lambda n: horn([n], 0.80, 0.085), 1.00)
motif(30.84, lambda n: mar(n, 0.70), 0.80, 1)
place(buf, strg([67, 71, 74, 79], 5.0, 0.082), 33.10)
motif(33.40, lambda n: horn([n, n - 5], 0.90, 0.070), 1.00)
place(buf, strg([57, 60, 64, 69], 4.4, 0.078), 35.50)
motif(35.80, lambda n: mar(n, 0.62), 0.92, 1)
place(buf, strg([65, 69, 72, 77], 4.4, 0.082), 37.90)
motif(38.10, lambda n: horn([n], 0.86, 0.078), 1.00)
t = 30.60; k = 0
while t < 41.60:
    place(buf, wood(0.055), t)
    if k % 2 == 1: place(buf, shk(0.024), t)
    t += 0.30; k += 1

# 42–48  YECHIM: keng, iliq, sekin
place(buf, strg([60, 64, 67, 72, 79], 5.8, 0.092), 42.10)
motif(42.40, lambda n: horn([n], 1.10, 0.072), 1.00, 0, 1.30)
place(buf, strg([65, 69, 72, 77], 3.0, 0.070), 42.90)
for t, n in [(45.10, 72), (45.90, 76), (46.80, 79)]:
    place(buf, box(n, 1.6, 0.110), t)
place(buf, horn([48, 55, 60, 64, 67], 2.9, 0.062), 45.00)
place(buf, pad([60, 64, 67, 72, 76], 3.0, 0.070), 45.00)

# ===================== DINAMIKA =====================
env = np.ones_like(buf)
tt = np.arange(len(buf)) / SR
def dip(a, b, lo, ramp=0.5):
    m = (tt > a - ramp) & (tt < b + ramp)
    v = np.ones_like(tt)
    v = np.where((tt >= a) & (tt <= b), lo, v)
    v = np.where((tt > a - ramp) & (tt < a), 1 + (lo - 1) * (tt - (a - ramp)) / ramp, v)
    v = np.where((tt > b) & (tt < b + ramp), lo + (1 - lo) * (tt - b) / ramp, v)
    return np.where(m, v, 1.0)
env *= dip(5.45, 6.20, 0.30)          # qulashdan keyin jimlik
env *= dip(17.60, 19.20, 0.34)        # ikkinchi qulash
env *= dip(19.30, 21.30, 0.52)        # tub
env *= np.clip(tt / 0.6, 0, 1)
env *= np.clip((TOTAL - tt) / 1.6, 0, 1)
buf *= env

k = 1.9
buf = np.tanh(buf * k) / np.tanh(k)
save(os.path.join(ROOT, "assets", "music", "score.wav"), buf, 0.92)
print("score.wav OK  %.1f s" % TOTAL)
