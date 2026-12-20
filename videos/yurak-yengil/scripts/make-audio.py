#!/usr/bin/env python3
"""Yurak yengil: yumshoq, hissiy musiqa (numpy, deterministik).  python3 -I scripts/make-audio.py
Natija: assets/music/score.wav (25.6 s), assets/sfx/{hus,wah,slurp}.wav"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261222)
import json
TOTAL = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts", "timings.json")))["total"]


def t_(d): return np.arange(int(d * SR)) / SR
def hz(n): return 440.0 * 2 ** ((n - 69) / 12)
def lp(x, f, o=4): return signal.sosfilt(signal.butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return signal.sosfilt(signal.butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return signal.sosfilt(signal.butter(o, [a, b], "band", fs=SR, output="sos"), x)
def noise(d): return rng.standard_normal(int(d * SR))
def place(buf, x, at, g=1.0):
    i = int(at * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(x)); buf[i:j] += x[: j - i] * g
def save(p, x, peak=0.89):
    x = x / max(np.max(np.abs(x)), 1e-9) * peak
    wavfile.write(p, SR, (x * 32767).astype(np.int16))

sfx = os.path.join(ROOT, "assets", "sfx"); os.makedirs(sfx, exist_ok=True)
os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)

# ---- musiqa: 72 BPM, yumshoq pad + zvon (Am F C G -> C G Am F: 27-soniyadan yorug'lik) ----
N = int(TOTAL * SR); T = t_(TOTAL); m = np.zeros(N)
beat = 60 / 72
def bell_(n, dur=1.6, g=0.12):
    tt = t_(dur); f = hz(n)
    y = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 2.0 * tt) * np.exp(-tt * 4) + 0.12 * np.sin(2 * np.pi * f * 3.01 * tt) * np.exp(-tt * 7)) * np.exp(-tt * 2.2)
    return y * np.minimum(1, tt * 90) * g
def pad(notes, dur, g=0.05):
    tt = t_(dur); y = np.zeros_like(tt)
    for n in notes:
        for dt in (-0.4, 0.4): y += np.sin(2 * np.pi * (hz(n) + dt) * tt)
    env = np.minimum(1, tt / 1.2) * np.minimum(1, (dur - tt) / 1.2)
    return lp(y, 1800, 2) * env * g
def sub(n, dur, g=0.14):
    tt = t_(dur); return np.sin(2 * np.pi * hz(n) * tt) * np.minimum(1, tt / 0.3) * np.minimum(1, (dur - tt) / 0.5) * g
dark = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]   # Am F C G
bright = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [57, 60, 64]), (41, [57, 60, 65])]  # C G Am F
bar = beat * 4; nb = int(TOTAL / bar) + 1; SW = 27.0
for k in range(nb):
    t0 = k * bar; r, ch = (dark if t0 < SW else bright)[k % 4]
    place(m, pad(ch + [r + 12], bar + 0.6), t0, 1.0); place(m, sub(r, bar + 0.2), t0, 1.0)
    arp = ch + [ch[1] + 12, ch[2] + 12, ch[1] + 12, ch[0] + 12] if t0 >= SW else ch + [ch[1] + 12]
    for q in range(len(arp)):
        step = bar / (len(arp) if t0 >= SW else 6)
        place(m, bell_(arp[q] + 12, 1.8, 0.10 if t0 < SW else 0.13), t0 + q * step, 1.0)
env = np.interp(T, [0, 1.5, TOTAL-5, TOTAL], [0.0, 0.85, 0.85, 0.0])
m *= env
save(os.path.join(ROOT, "assets", "music", "score.wav"), m, 0.9)
print("ok")
