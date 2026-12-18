#!/usr/bin/env python3
"""Koreys tili reklamasi: quvnoq musiqa + yangi SFX (numpy, deterministik).  python3 -I scripts/make-audio.py
Natija: assets/music/score.wav (25.6 s), assets/sfx/{hus,wah,slurp}.wav"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261222)
TOTAL = 25.6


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

# "HUS!" — tez shamol + pop
t = t_(0.5)
h = bp(noise(0.5), 600, 6000) * np.sin(np.pi * np.clip(t / 0.5, 0, 1)) ** 1.5
h += 0.5 * np.sin(2 * np.pi * np.cumsum(300 + 900 * t / 0.5) / SR) * np.exp(-t * 6)
save(os.path.join(sfx, "hus.wav"), h, 0.8)
# wah-wah (kulgili "yo'q")
t = t_(0.9)
f = 330 * np.exp(-0.55 * t) * (1 + 0.04 * np.sin(2 * np.pi * 7 * t))
w = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * np.sin(4 * np.pi * np.cumsum(f) / SR)
w = lp(w, 1800) * np.exp(-t * 2.2) * np.minimum(1, t * 40)
save(os.path.join(sfx, "wah.wav"), w, 0.7)
# lapsha sipqirish
t = t_(0.9)
s = bp(noise(0.9), 500, 2800) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * t)) * np.sin(np.pi * np.clip(t / 0.9, 0, 1))
save(os.path.join(sfx, "slurp.wav"), s, 0.6)

# ---- musiqa: C major, 112 BPM, ukulele/pizzicato + bas + engil zarb ----
N = int(TOTAL * SR); T = t_(TOTAL); m = np.zeros(N)
beat = 60 / 112
def pluck(n, dur=0.5, g=0.16):
    tt = t_(dur); f = hz(n)
    y = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 14) + 0.25 * np.sin(6 * np.pi * f * tt) * np.exp(-tt * 20)) * np.exp(-tt * 7)
    return y * g
def bass(n, dur=0.45, g=0.2):
    tt = t_(dur); return np.sin(2 * np.pi * hz(n) * tt) * np.exp(-tt * 5) * g
def kick(g=0.35):
    tt = t_(0.3); f = 50 + 90 * np.exp(-tt * 30); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 12) * g
def hat(g=0.05):
    tt = t_(0.06); return hp(noise(0.06), 7000) * np.exp(-tt * 60) * g
def clap(g=0.12):
    tt = t_(0.18); return bp(noise(0.18), 900, 4500) * np.exp(-tt * 22) * g
chords = [(48, [60, 64, 67]), (53, [60, 65, 69]), (55, [59, 62, 67]), (48, [60, 64, 67])]  # C F G C
mel = [72, 74, 76, 79, 76, 74, 72, 67, 69, 72, 74, 72, 71, 74, 72, 67]
nbars = int(TOTAL / (beat * 4)) + 1
for bar in range(nbars):
    r, ch = chords[bar % 4]; t0 = bar * beat * 4
    for b in range(4):
        tb = t0 + b * beat
        place(m, bass(r if b % 2 == 0 else r + 7), tb, 1.0)
        place(m, kick(), tb, 1.0) if b % 2 == 0 else place(m, clap(), tb, 1.0)
        for h2 in range(2): place(m, hat(), tb + h2 * beat / 2, 1.0)
        for k, n in enumerate(ch): place(m, pluck(n, 0.45, 0.09), tb + beat / 2 + k * 0.012, 1.0)
    for q in range(8):
        n = mel[(bar * 4 + q) % len(mel)]
        if q % 2 == 0 or q == 7: place(m, pluck(n + (12 if bar % 2 else 0), 0.35, 0.11), t0 + q * beat / 2, 1.0)
env = np.interp(T, [0, 0.6, 17.9, 18.0, 21.0, 24.0, TOTAL], [0.0, 0.8, 0.8, 0.6, 0.7, 0.45, 0.0])
m *= env
m *= np.minimum(1, (TOTAL - T) * 1.2)
save(os.path.join(ROOT, "assets", "music", "score.wav"), m, 0.9)
print("ok")
