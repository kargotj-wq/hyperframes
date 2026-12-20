#!/usr/bin/env python3
"""Jim tovuq: oshxona-komediya partiturasi (numpy, deterministik). python3 -I scripts/make-audio.py"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261221)
TOTAL = 40.5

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
    y = (np.sin(2*np.pi*f*tt) + 0.5*np.sin(4*np.pi*f*tt)*np.exp(-tt*15) + 0.22*np.sin(6*np.pi*f*tt)*np.exp(-tt*22)) * np.exp(-tt*9)
    return y * g
def bass(n, dur=0.4, g=0.2):
    tt = t_(dur)
    return (np.sin(2*np.pi*hz(n)*tt) + 0.3*np.sin(4*np.pi*hz(n)*tt)*np.exp(-tt*8)) * np.exp(-tt*5) * g
def kick(g=0.32):
    tt = t_(0.3); f = 52 + 95*np.exp(-tt*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-tt*12) * g
def wood(g=0.13):
    tt = t_(0.09)
    return bp(noise(0.09), 1400, 3200)*np.exp(-tt*55)*g + np.sin(2*np.pi*980*tt)*np.exp(-tt*60)*g*0.7
def shaker(g=0.045):
    tt = t_(0.07); return hp(noise(0.07), 7200) * np.exp(-tt*55) * g
def marim(n, dur=0.6, g=0.13):
    tt = t_(dur); f = hz(n)
    return (np.sin(2*np.pi*f*tt) + 0.35*np.sin(8*np.pi*f*tt)*np.exp(-tt*18)) * np.exp(-tt*5.5) * g
def box(n, dur=1.4, g=0.1):
    tt = t_(dur); f = hz(n)
    return (np.sin(2*np.pi*f*tt) + 0.5*np.sin(4.02*np.pi*f*tt) + 0.25*np.sin(8.1*np.pi*f*tt)) * np.exp(-tt*3.2) * g
def pad(ns, dur, g=0.05):
    tt = t_(dur); y = np.zeros_like(tt)
    for n in ns: y += np.sin(2*np.pi*hz(n)*tt) + 0.5*np.sin(2*np.pi*hz(n)*1.005*tt)
    env = np.minimum(1, tt/0.8) * np.minimum(1, (dur-tt)/0.8)
    return lp(y, 1700) * env * g / len(ns)

BPM = 108
SPB = 60.0 / BPM
buf = np.zeros(int((TOTAL + 1) * SR))

# bo'limlar: cozy(0-11.4) curious(11.4-15.4) cook(15.4-26.4) tense(26.4-33.4) win(33.4-36.6) warm(36.6-40.5)
def sect(t):
    if t < 11.4: return "cozy"
    if t < 15.4: return "curious"
    if t < 26.4: return "cook"
    if t < 33.4: return "tense"
    if t < 36.6: return "win"
    return "warm"

MAJ = [[60,64,67],[57,60,64],[62,65,69],[55,59,62]]   # C Am Dm G
BRI = [[60,64,67],[65,69,72],[62,66,69],[67,71,74]]   # C F D G

nb = int(TOTAL / SPB)
for b in range(nb):
    t = b * SPB
    s = sect(t)
    ch = (BRI if s in ("cook", "win") else MAJ)[(b // 4) % 4]
    root = ch[0] - 24

    if s == "cozy":
        if b % 2 == 0: place(buf, bass(root, 0.7, 0.14), t)
        if b % 4 in (0, 2): place(buf, marim(ch[(b//2) % 3] + 12, 0.8, 0.10), t)
        if b % 8 == 4: place(buf, pluck(ch[2] + 12, 0.5, 0.07), t + SPB*0.5)
    elif s == "curious":
        place(buf, bass(root, 0.4, 0.15), t)
        place(buf, pluck(ch[b % 3] + 12 + (b % 4)*2, 0.3, 0.09), t)
        place(buf, pluck(ch[(b+1) % 3] + 19, 0.25, 0.07), t + SPB*0.5)
        place(buf, shaker(0.05), t + SPB*0.5)
    elif s == "cook":
        place(buf, kick(0.3), t)
        if b % 2 == 1: place(buf, wood(0.12), t)
        for k in range(2): place(buf, shaker(0.042), t + k*SPB/2)
        place(buf, bass(root, 0.34, 0.17), t)
        place(buf, bass(root + 7, 0.3, 0.1), t + SPB*0.75)
        place(buf, marim(ch[b % 3] + 12, 0.5, 0.11), t)
        if b % 2 == 0: place(buf, pluck(ch[(b//2) % 3] + 24, 0.28, 0.07), t + SPB*0.5)
    elif s == "tense":
        place(buf, bass(root, 0.3, 0.16), t)
        for k in range(4): place(buf, shaker(0.035 + k*0.004), t + k*SPB/4)
        if b % 2 == 0: place(buf, kick(0.26), t)
        place(buf, pluck(ch[0] + 12 + (b % 6), 0.22, 0.08), t)
        place(buf, pluck(ch[0] + 19 + (b % 6), 0.2, 0.06), t + SPB*0.5)
    elif s == "win":
        place(buf, kick(0.36), t)
        place(buf, bass(root, 0.4, 0.2), t)
        for k in range(3): place(buf, marim(ch[k] + 12, 0.7, 0.14), t + k*0.06)
        place(buf, wood(0.15), t + SPB*0.5)
        place(buf, shaker(0.06), t + SPB*0.5)
    else:
        if b % 2 == 0: place(buf, bass(root, 0.8, 0.13), t)
        place(buf, box(ch[b % 3] + 12, 1.3, 0.11), t)
        if b % 4 == 2: place(buf, box(ch[2] + 24, 1.0, 0.06), t + SPB*0.5)

# yostiq (pad) qatlami
for (a, bnd, ns, g) in [(0, 11.4, [48,55,64], 0.055), (15.4, 26.4, [48,55,67], 0.04),
                        (26.4, 33.4, [47,54,62], 0.05), (33.4, 36.6, [48,55,64], 0.06),
                        (36.6, 40.5, [48,55,64], 0.07)]:
    place(buf, pad(ns, bnd - a, g), a)

# ovoz balandligi avtomatikasi
env = np.ones(len(buf))
def ramp(t0, t1, a, b):
    i, j = int(t0*SR), min(len(env), int(t1*SR))
    env[i:j] = np.linspace(a, b, j - i)
ramp(0, 0.8, 0.0, 0.95)
ramp(11.2, 11.6, 0.95, 1.0)
ramp(15.2, 15.6, 1.0, 0.86)          # oshxonada SFX ustun
ramp(26.2, 26.6, 0.86, 0.76)         # qovurish paytida jimroq
ramp(33.2, 33.6, 0.76, 1.0)
ramp(36.4, 36.8, 1.0, 0.94)
ramp(39.4, 40.5, 0.94, 0.0)
buf *= env

os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)
save(os.path.join(ROOT, "assets", "music", "score.wav"), buf[: int(TOTAL * SR)], 0.82)
print("score.wav tayyor:", TOTAL, "s")
