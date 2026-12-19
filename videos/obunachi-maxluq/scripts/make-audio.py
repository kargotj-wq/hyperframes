#!/usr/bin/env python3
"""Obunachi va maxluq: sirli musiqa + yangi SFX (numpy, deterministik).  python3 -I scripts/make-audio.py
Natija: assets/music/score.wav, assets/sfx/{growl,oink,tick,roar}.wav"""
import os, json
import numpy as np
from scipy import signal
from scipy.io import wavfile
SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261219)
TOTAL = json.load(open(os.path.join(ROOT, "scripts", "timings.json")))["total"]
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
# maxluq g'ukillashi (past, qo'pol)
t = t_(1.4)
f = 70 + 25 * np.sin(2 * np.pi * 5 * t) + 20 * np.exp(-t * 2)
g = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.6 * np.sign(np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR))
g = lp(g, 700) * (0.6 + 0.4 * np.sin(2 * np.pi * 14 * t)) * np.sin(np.pi * np.clip(t / 1.4, 0, 1)) ** 0.7
save(os.path.join(sfx, "growl.wav"), g + 0.15 * lp(noise(1.4), 400), 0.85)
# katta bo'kirish
t = t_(2.0)
f = 110 * np.exp(-0.35 * t) + 12 * np.sin(2 * np.pi * 8 * t)
r = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.8 * np.sign(np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR)) * 0.4
r = lp(r + 0.5 * bp(noise(2.0), 150, 1800), 1500) * np.minimum(1, t * 12) * np.exp(-t * 1.1)
save(os.path.join(sfx, "roar.wav"), r, 0.9)
# cho'chqa ma'lashi
t = t_(0.5)
f = 260 + 140 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 3) - 120 * t
o = lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + np.sin(2 * np.pi * np.cumsum(f) / SR), 1800) * np.sin(np.pi * np.clip(t / 0.5, 0, 1))
save(os.path.join(sfx, "oink.wav"), o, 0.7)
# soat tik-tak
t = t_(0.12)
tk = (bp(noise(0.12), 1500, 5000) * np.exp(-t * 70) + np.sin(2 * np.pi * 900 * t) * np.exp(-t * 60))
save(os.path.join(sfx, "tick.wav"), tk, 0.7)

# ---- musiqa: A minor, 84 BPM, qorong'i pad + puls bas + siyrak pluck; g'orda va oxirda o'zgaradi ----
N = int(TOTAL * SR); T = t_(TOTAL); m = np.zeros(N); beat = 60 / 84
def pad(n, dur, g=0.05):
    tt = t_(dur); f = hz(n)
    y = sum(np.sin(2 * np.pi * f * k * tt + p) / k for k, p in ((1, 0), (2, 1.3), (3, 2.1)))
    y += 0.5 * np.sin(2 * np.pi * f * 1.005 * tt)
    return lp(y, 1400) * np.minimum(1, tt * 2) * np.minimum(1, (dur - tt) * 2) * g
def bass(n, dur=0.5, g=0.2):
    tt = t_(dur); return np.sin(2 * np.pi * hz(n) * tt) * np.exp(-tt * 4) * g
def pluck(n, dur=0.6, g=0.1):
    tt = t_(dur); f = hz(n)
    return (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 10)) * np.exp(-tt * 6) * g
def kick(g=0.3):
    tt = t_(0.3); f = 48 + 80 * np.exp(-tt * 28); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 11) * g
def hat(g=0.035):
    tt = t_(0.05); return hp(noise(0.05), 7500) * np.exp(-tt * 70) * g
prog = [(45, [57, 60, 64]), (41, [57, 60, 65]), (43, [55, 59, 62]), (40, [56, 59, 64])]  # Am F G E
mel = [76, 74, 72, 71, 72, 69, 71, 67]
bars = int(TOTAL / (beat * 4)) + 1
for bar in range(bars):
    r, ch = prog[bar % 4]; t0 = bar * beat * 4
    for n in ch: place(m, pad(n, beat * 4 + 0.3, 0.05), t0, 1.0)
    for b in range(4):
        tb = t0 + b * beat
        place(m, bass(r if b % 2 == 0 else r + 12, 0.5, 0.2), tb, 1.0)
        if b in (0, 2): place(m, kick(0.28), tb, 1.0)
        place(m, hat(), tb + beat / 2, 1.0)
    for q in (0, 3, 5):
        place(m, pluck(mel[(bar * 3 + q) % 8], 0.6, 0.09), t0 + q * beat / 2 * 1.0 + beat * 0.0, 1.0)
# dinamika: boshlanishi yengil, yer qimirlashi (~91) da kuchayadi, g'orda past drone, oxirida (CTA) ochiladi
tm = json.load(open(os.path.join(ROOT, "scripts", "timings.json")))
V = tm["starts"][-1]
env = np.interp(T, [0, 1.0, 82, 91, 100, 104.5, 120, V - 0.5, V + 0.4, TOTAL - 1.5, TOTAL], [0.0, 0.6, 0.65, 0.95, 0.85, 0.5, 0.6, 0.6, 0.75, 0.5, 0.0])
m *= env
m *= np.minimum(1, (TOTAL - T) * 1.2)
save(os.path.join(ROOT, "assets", "music", "score.wav"), m, 0.9)
print("ok", TOTAL)

# ziyofat musiqasi (4/4, 124 BPM, 8 s) — chiqindixonadagi party va raqs
P = 8.0; pb = 60 / 124; pm = np.zeros(int(P * SR))
for b in range(int(P / pb)):
    tb = b * pb
    place(pm, kick(0.5), tb, 1.0)
    place(pm, hat(0.08), tb + pb / 2, 1.0)
    place(pm, bass([45, 45, 48, 43][(b // 4) % 4] + (12 if b % 2 else 0), 0.3, 0.22), tb + pb / 2, 1.0)
    for k, n in enumerate([69, 72, 76, 72]): place(pm, pluck(n, 0.25, 0.1), tb + k * pb / 4, 1.0)
pm *= np.minimum(1, (P - t_(P)) * 8)
save(os.path.join(sfx, "party.wav"), pm, 0.8)
print("party ok")
