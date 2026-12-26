#!/usr/bin/env python3
"""Jim soya: partitura (numpy, deterministik). python3 -I scripts/make-audio.py"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20270104)
TOTAL = 32.0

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
def shim(g=0.10):                                   # rangli gul paydo bo'lganda
    tt = t_(2.4); y = np.zeros_like(tt)
    for f in (1046, 1318, 1568, 2093, 2637):
        y += np.sin(2*np.pi*f*tt) * np.exp(-tt*1.5)
    env = np.clip(tt/0.05, 0, 1)
    return hp(y, 700) * env * g / 5
def wood(g=0.085):
    tt = t_(0.09)
    return lp(hp(noise(0.09), 1500), 3300)*np.exp(-tt*55)*g
def shk(g=0.030):
    tt = t_(0.07); return hp(noise(0.07), 7000) * np.exp(-tt*55) * g

buf = np.zeros(int(TOTAL * SR))

# ---------------- garmoniya ----------------
# [boshlanish, davomiylik, akkord, bas]
CH = [
    (0.00, 2.60, [60, 64, 67], 36), (2.60, 2.60, [57, 60, 65], 33),   # C  / F
    (5.20, 2.30, [57, 60, 64], 33), (7.50, 2.30, [59, 62, 67], 35),   # Am / Em
    (9.80, 3.60, [56, 59, 63], 32),                                    # qorong'i
    (13.40, 3.20, [57, 60, 64], 33), (16.60, 4.00, [53, 57, 60], 29),  # Am / Dm
    (20.60, 2.40, [57, 60, 65], 33), (23.00, 3.40, [60, 64, 67], 36),  # F  / C
    (26.40, 2.20, [55, 59, 62], 31), (28.60, 3.40, [60, 64, 67], 36),  # G  / C
]
for s, d, ns, b in CH:
    place(buf, pad(ns, d, 0.060 if s < 9.8 or s >= 20.6 else 0.044), s)
    place(buf, sub(b, d, 0.085 if s >= 20.6 else 0.070), s)
place(buf, drone(49.0, 4.4, 0.13), 9.70)

# ---------------- asosiy motiv (boshida va oxirida = loop) ----------------
MOTIF = [(0.00, 72), (0.34, 74), (0.68, 76), (1.10, 74), (1.52, 72), (2.00, 69)]
for off, g in ((0.18, 1.00), (2.74, 0.92)):
    for dt, n in MOTIF: place(buf, mar(n, 0.52, 0.165 * g), off + dt)
# tarang variant (5.2-9.8) — bir pog'ona past, tezroq
for off in (5.30, 7.60):
    for dt, n in [(0.0, 69), (0.26, 71), (0.52, 72), (0.80, 71), (1.06, 69), (1.34, 68)]:
        place(buf, mar(n, 0.40, 0.145), off + dt)
# yolg'izlik — siyrak pianino
for at, n in [(13.70, 69), (14.90, 65), (16.20, 64), (17.80, 60), (19.50, 62), (20.10, 57)]:
    place(buf, pno(n, 2.2, 0.125), at)
# umid qaytadi
for at, n in [(21.00, 65), (21.70, 69), (22.50, 72), (23.40, 76), (24.40, 74), (25.30, 72)]:
    place(buf, mar(n, 0.70, 0.150), at)
# gul ochilgan payt
place(buf, shim(0.115), 26.36)
place(buf, hit(0.16), 26.40)
# yakuniy motiv = boshlang'ich motiv (loop tuyg'usi)
for off, g in ((26.70, 1.00), (29.30, 1.00)):
    for dt, n in MOTIF: place(buf, mar(n, 0.56, 0.175 * g), off + dt)

# ---------------- ritm ----------------
t = 0.30
while t < 9.60:
    place(buf, wood(0.075 if int(t/0.30) % 4 else 0.105), t)
    place(buf, shk(0.026), t + 0.15); t += 0.30
t = 20.90
while t < 31.90:
    place(buf, wood(0.072 if int((t-20.9)/0.30) % 4 else 0.102), t)
    place(buf, shk(0.026), t + 0.15); t += 0.30
place(buf, hit(0.34), 9.95)

# ---------------- konvert ----------------
tt = np.arange(len(buf)) / SR
env = np.ones_like(tt)
env *= np.clip(tt / 1.2, 0, 1)
env *= np.where(tt < 13.0, 1.0, np.where(tt < 13.6, 1.0 - 0.45*(tt-13.0)/0.6, 1.0))
env *= np.where((tt >= 13.6) & (tt < 20.2), 0.55,
       np.where((tt >= 20.2) & (tt < 21.2), 0.55 + 0.45*(tt-20.2)/1.0, 1.0))
env *= np.clip((TOTAL - tt) / 1.3, 0, 1)
buf *= env

k = 2.6
buf = np.tanh(buf * k) / np.tanh(k)
os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)
save(os.path.join(ROOT, "assets", "music", "score.wav"), buf, 0.92)
print("score.wav tayyor: %.1f s" % TOTAL)
