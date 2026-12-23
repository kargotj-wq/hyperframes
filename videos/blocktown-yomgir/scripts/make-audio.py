#!/usr/bin/env python3
"""Blocktown — yomg'irli tun: partitura (numpy, deterministik).
   Yomg'ir + uzoq shahar guvillashi + sokin pianino. python3 -I scripts/make-audio.py"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261223)
TOTAL = 32.0
N = int(TOTAL * SR)

def t_(d): return np.arange(int(d * SR)) / SR
def hz(n): return 440.0 * 2 ** ((n - 69) / 12)
def lp(x, f, o=4): return signal.sosfilt(signal.butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return signal.sosfilt(signal.butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return signal.sosfilt(signal.butter(o, [a, b], "band", fs=SR, output="sos"), x)
def noise(d): return rng.standard_normal(int(d * SR))
def place(buf, x, at, g=1.0):
    i = int(at * SR)
    if i >= len(buf) or i < 0: return
    j = min(len(buf), i + len(x)); buf[i:j] += x[: j - i] * g
def save(p, x, peak=0.9):
    x = x / max(np.max(np.abs(x)), 1e-9) * peak
    wavfile.write(p, SR, (x * 32767).astype(np.int16))

# ---------------------------------------------------------------- asboblar
def keys(n, dur=3.2, g=0.11):
    """yumshoq pianino/chelesta"""
    tt = t_(dur); f = hz(n)
    y = (np.sin(2*np.pi*f*tt) * np.exp(-tt*1.5)
         + 0.42*np.sin(4*np.pi*f*tt) * np.exp(-tt*3.4)
         + 0.17*np.sin(6*np.pi*f*tt) * np.exp(-tt*5.6)
         + 0.08*np.sin(8*np.pi*f*tt) * np.exp(-tt*8.0))
    atk = np.minimum(1.0, tt / 0.012)
    return lp(y * atk, 5200) * g

def padv(ns, dur, g=0.055):
    """iliq pad — sekin kirib, sekin so'nadi"""
    tt = t_(dur); y = np.zeros_like(tt)
    for k, n in enumerate(ns):
        f = hz(n)
        y += np.sin(2*np.pi*f*tt + k*0.7) * (1.0 / (1 + k*0.5))
        y += 0.3 * np.sin(2*np.pi*f*1.005*tt + k*1.3) * (1.0 / (1 + k*0.5))
    env = np.minimum(1.0, tt / (dur*0.34)) * np.minimum(1.0, (dur - tt) / (dur*0.42))
    return lp(y * env, 1500) * g

def sub(n, dur, g=0.10):
    tt = t_(dur)
    env = np.minimum(1.0, tt/(dur*0.3)) * np.minimum(1.0, (dur-tt)/(dur*0.4))
    return np.sin(2*np.pi*hz(n)*tt) * env * g

def drip(g=0.05, p0=2400, p1=900, d=0.16):
    tt = t_(d)
    f = p1 + (p0 - p1) * np.exp(-tt*26)
    return np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-tt*22) * g

def splash(g=0.22, d=0.9):
    tt = t_(d)
    y = bp(noise(d), 500, 7000) * np.exp(-tt*7)
    y += lp(noise(d), 700) * np.exp(-tt*11) * 0.7
    return y * g

def thunder(g=0.14, d=3.4):
    tt = t_(d)
    y = lp(noise(d), 160, 6) * (np.minimum(1.0, tt/0.5) * np.exp(-tt*0.85))
    y += lp(noise(d), 60, 6) * (np.minimum(1.0, tt/0.8) * np.exp(-tt*0.6)) * 1.6
    return y * g

# ---------------------------------------------------------------- yomg'ir qatlami
def rainbed(d, lo, hi, g, o=2):
    y = bp(noise(d), lo, hi, o)
    # sekin jonli tebranish
    tt = t_(d)
    m = 1.0 + 0.16*np.sin(2*np.pi*0.11*tt) + 0.10*np.sin(2*np.pi*0.27*tt + 1.1)
    return y * m * g

buf = np.zeros(N)

# 1) yomg'irning asosiy shitirlashi
place(buf, rainbed(TOTAL, 1800, 11000, 0.052), 0.0)
# 2) o'rta qatlam — tomchilar devorda
place(buf, rainbed(TOTAL, 600, 2600, 0.040), 0.0)
# 3) past gumburlash — shahar va yomg'ir ostidagi bosim
place(buf, rainbed(TOTAL, 45, 260, 0.055, 3), 0.0)
# 4) juda uzoq shahar guvillashi
place(buf, lp(noise(TOTAL), 300, 3) * 0.022, 0.0)

# ---------------------------------------------------------------- garmoniya
CH = [(0.0, [33, 45, 57, 60, 64]), (4.0, [29, 41, 53, 57, 60]), (8.0, [36, 48, 55, 60, 64]),
      (12.0, [31, 43, 55, 59, 62]), (16.0, [33, 45, 57, 60, 64]), (20.0, [29, 41, 53, 57, 60]),
      (24.0, [33, 45, 57, 60, 64]), (28.0, [33, 45, 57, 60, 64])]
for at, ns in CH:
    place(buf, padv(ns[1:], 5.2, 0.052), at)
    place(buf, sub(ns[0], 4.6, 0.085), at)

# ---------------------------------------------------------------- kuy
MEL = [(1.40, 69, 3.4), (3.60, 72, 2.6), (5.20, 76, 4.2), (9.00, 72, 3.0),
       (10.80, 69, 3.6), (14.20, 67, 3.2), (17.20, 69, 2.8), (19.00, 72, 3.4),
       (21.40, 76, 3.8), (23.60, 74, 2.6), (25.40, 72, 3.2), (27.60, 69, 3.4),
       (29.40, 67, 2.8), (30.60, 64, 4.0)]
for at, n, d in MEL:
    place(buf, keys(n, d, 0.105), at)
    place(buf, keys(n - 12, d*0.8, 0.034), at + 0.03)

# ---------------------------------------------------------------- detallar
# uzoq momaqaldiroq
place(buf, thunder(0.13, 3.6), 4.60)
place(buf, thunder(0.10, 3.2), 23.10)
# tomchilar — ayniqsa ko'lmak kadrida yaqinroq
for k, at in enumerate([1.9, 3.1, 6.4, 8.8, 11.6, 20.6, 22.4, 26.1, 28.9, 31.0]):
    place(buf, drip(0.030, 2100 + (k % 3) * 500, 820, 0.17), at)
for k in range(16):
    place(buf, drip(0.052, 1700 + (k % 4) * 620, 700, 0.19), 13.2 + k * 0.37)
# etik suvga tushadi
place(buf, splash(0.26, 1.1), 16.62)
place(buf, lp(noise(0.5), 900) * np.exp(-t_(0.5)*9) * 0.10, 16.64)

# ---------------------------------------------------------------- konvert
env = np.ones(N)
def ramp(a, b, v0, v1):
    i, j = int(a*SR), int(b*SR)
    if j > i: env[i:j] = np.linspace(v0, v1, j - i)
ramp(0.00, 1.60, 0.00, 1.00)      # ochilish
ramp(12.70, 13.00, 1.00, 0.76)    # ko'lmak kadriga o'tish — yomg'ir uzoqlashadi
ramp(13.00, 13.30, 0.76, 0.86)
ramp(19.00, 19.20, 0.86, 1.00)    # ko'chaga qaytish
ramp(29.60, 32.00, 1.00, 0.00)    # yakun
buf *= env

k = 1.9
buf = np.tanh(buf * k) / np.tanh(k)
os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)
save(os.path.join(ROOT, "assets", "music", "score.wav"), buf, 0.92)
print("score.wav tayyor:", round(len(buf)/SR, 2), "s")
