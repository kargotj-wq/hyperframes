#!/usr/bin/env python3
"""Tarakan trend: sahnalarga mos partitura (numpy, deterministik). python3 -I scripts/make-audio.py"""
import json, os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261220)
TOTAL = json.load(open(os.path.join(ROOT, "scripts", "timings.json")))["total"]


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


def pluck(n, dur=0.42, g=0.16):
    tt = t_(dur); f = hz(n)
    y = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 15)
         + 0.22 * np.sin(6 * np.pi * f * tt) * np.exp(-tt * 22)) * np.exp(-tt * 9)
    return y * g


def bass(n, dur=0.4, g=0.2):
    tt = t_(dur)
    return (np.sin(2 * np.pi * hz(n) * tt) + 0.3 * np.sin(4 * np.pi * hz(n) * tt) * np.exp(-tt * 8)) * np.exp(-tt * 5) * g


def kick(g=0.34):
    tt = t_(0.3); f = 52 + 95 * np.exp(-tt * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 12) * g


def wood(g=0.14):
    tt = t_(0.09)
    return bp(noise(0.09), 1400, 3200) * np.exp(-tt * 55) * g + np.sin(2 * np.pi * 980 * tt) * np.exp(-tt * 60) * g * 0.7


def shaker(g=0.05):
    tt = t_(0.07); return hp(noise(0.07), 7200) * np.exp(-tt * 55) * g


def blip(n, dur=0.13, g=0.1):
    tt = t_(dur)
    return np.sign(np.sin(2 * np.pi * hz(n) * tt)) * np.exp(-tt * 10) * g * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 38 * tt)))


def box(n, dur=1.5, g=0.1):   # musiqa qutisi (kecha uchun)
    tt = t_(dur); f = hz(n)
    y = (np.sin(2 * np.pi * f * tt) + 0.42 * np.sin(2 * np.pi * f * 2 * tt) * np.exp(-tt * 5)
         + 0.16 * np.sin(2 * np.pi * f * 4.02 * tt) * np.exp(-tt * 9)) * np.exp(-tt * 2.6)
    return y * np.minimum(1, tt * 120) * g


def pad(notes, dur, g=0.05):
    tt = t_(dur); y = np.zeros_like(tt)
    for n in notes:
        for dt in (-0.5, 0.5): y += np.sin(2 * np.pi * (hz(n) + dt) * tt)
    env = np.minimum(1, tt / 1.4) * np.minimum(1, (dur - tt) / 1.4)
    return lp(y, 1500, 2) * env * g


N = int(TOTAL * SR); T = t_(TOTAL); m = np.zeros(N)
BPM = 112; beat = 60 / BPM; bar = beat * 4
MIN = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]   # Am F C G
MAJ = [(48, [60, 64, 67]), (43, [59, 62, 67]), (41, [57, 60, 65]), (43, [55, 59, 62])]   # C G F G
MEL = [72, 74, 76, 79, 76, 74, 72, 69, 71, 72, 76, 74, 72, 71, 69, 67]
NIGHT_MEL = [76, 72, 74, 69, 71, 67, 69, 64]


def sect(t):
    if t < 18.2: return "quirk"
    if t < 33.0: return "drive"
    if t < 50.0: return "triumph"
    if t < 53.5: return "robot"
    if t < 68.9: return "night"
    return "end"


nb = int(TOTAL / bar) + 1
nmi = 0
for k in range(nb):
    t0 = k * bar; s = sect(t0)
    if s == "night":
        if k % 2 == 0:
            r, ch = MIN[k % 4]
            place(m, pad([ch[0], ch[1], r + 12], bar * 2 + 0.5, 0.030), t0)
        for q in (0, 2, 5):
            place(m, box(NIGHT_MEL[nmi % len(NIGHT_MEL)], 1.7, 0.055), t0 + q * beat / 2); nmi += 1
        continue
    if s == "end":
        r, ch = MAJ[k % 4]
        place(m, pad(ch + [r + 12], bar + 0.6, 0.042), t0)
        for q in (0, 2, 4, 6):
            place(m, box(MEL[(k * 4 + q) % len(MEL)], 1.6, 0.085), t0 + q * beat / 2)
        place(m, bass(r, 0.8, 0.16), t0)
        continue
    r, ch = (MAJ if s == "triumph" else MIN)[k % 4]
    for b in range(4):
        tb = t0 + b * beat
        if s == "robot":
            place(m, blip(ch[b % 3] + 12, 0.14, 0.12), tb)
            place(m, blip(ch[(b + 1) % 3], 0.1, 0.08), tb + beat / 2)
            place(m, kick(0.3), tb)
            continue
        place(m, bass(r if b % 2 == 0 else r + 7, 0.4, 0.18 if s == "quirk" else 0.24), tb)
        if s != "quirk" or b % 2 == 0: place(m, kick(0.3 if s == "quirk" else 0.36), tb)
        if b % 2 == 1: place(m, wood(0.13 if s == "quirk" else 0.17), tb)
        for h in range(2): place(m, shaker(0.045), tb + h * beat / 2)
        if s == "triumph":
            for ci, n in enumerate(ch): place(m, pluck(n, 0.4, 0.085), tb + ci * 0.012)
        elif b % 2 == 0:
            for ci, n in enumerate(ch): place(m, pluck(n, 0.36, 0.06), tb + beat / 2 + ci * 0.012)
    for q in range(8):
        n = MEL[(k * 4 + q) % len(MEL)]
        if s == "quirk" and q % 4 != 0: continue
        if s == "drive" and q % 2 != 0: continue
        if s == "robot": continue
        place(m, pluck(n + (12 if s == "triumph" and k % 2 else 0), 0.3, 0.1 if s == "triumph" else 0.075), t0 + q * beat / 2)

# dinamika: kechasi deyarli jim, oxirida iliq
env = np.ones(N)
def ramp(a, b, v0, v1):
    i, j = int(a * SR), min(N, int(b * SR))
    if j > i: env[i:j] = np.linspace(v0, v1, j - i)
ramp(0, 1.2, 0.0, 0.85)
ramp(1.2, 17.8, 0.85, 0.85)
ramp(17.8, 18.6, 0.85, 1.0)
ramp(18.6, 49.9, 1.0, 1.0)
ramp(49.9, 53.3, 0.95, 0.95)
ramp(53.3, 54.6, 0.95, 0.5)
ramp(54.6, 68.6, 0.5, 0.5)
ramp(68.6, 70.0, 0.5, 0.78)
ramp(70.0, TOTAL - 1.4, 0.78, 0.78)
ramp(TOTAL - 1.4, TOTAL, 0.78, 0.0)
m *= env
save(os.path.join(ROOT, "assets", "music", "score.wav"), m, 0.88)
print("score ok", round(TOTAL, 2))
