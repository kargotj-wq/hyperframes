#!/usr/bin/env python3
"""Jim televizor: ta'mirlash partiturasi (numpy, deterministik). python3 -I scripts/make-audio.py"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261222)
TOTAL = 42.0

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

def tick(g=0.07):
    tt = t_(0.05); return hp(noise(0.05), 5200) * np.exp(-tt*90) * g
def drone(n, dur, g=0.05):
    tt = t_(dur)
    y = np.sin(2*np.pi*hz(n)*tt) + 0.5*np.sin(2*np.pi*hz(n)*1.003*tt) + 0.2*np.sin(2*np.pi*hz(n)*2*tt)
    env = np.minimum(1, tt/0.5) * np.minimum(1, (dur-tt)/0.6)
    return lp(y, 900) * env * g

BPM = 112
SPB = 60.0 / BPM
buf = np.zeros(int((TOTAL + 1) * SR))

# bo'limlar
def sect(t):
    if t < 3.80:  return "cozy"      # baxtli o'yin
    if t < 5.60:  return "dead"      # televizor o'ldi — jimlik
    if t < 9.90:  return "worry"     # urinishlar
    if t < 11.90: return "sad"       # umidsizlik
    if t < 14.30: return "idea"      # fikr
    if t < 22.40: return "work"      # vintlarni ochadi
    if t < 27.50: return "wonder"    # plata, nosozlik topildi
    if t < 35.20: return "fix"       # ta'mirlaydi
    if t < 38.90: return "hold"      # kutish
    if t < 40.80: return "win"       # yondi
    return "warm"

MAJ = [[60,64,67],[57,60,64],[62,65,69],[55,59,62]]   # C Am Dm G
MIN = [[57,60,64],[53,57,60],[50,53,57],[52,56,59]]   # Am F Dm E
BRI = [[60,64,67],[65,69,72],[62,66,69],[67,71,74]]   # C F D G

nb = int(TOTAL / SPB)
for b in range(nb):
    t = b * SPB
    s = sect(t)
    tbl = MIN if s in ("worry", "sad", "hold") else (BRI if s in ("fix", "win") else MAJ)
    ch = tbl[(b // 4) % 4]
    root = ch[0] - 24

    if s == "cozy":
        if b % 2 == 0: place(buf, bass(root, 0.7, 0.15), t)
        place(buf, marim(ch[b % 3] + 12, 0.7, 0.11), t)
        for k in range(2): place(buf, shaker(0.04), t + k*SPB/2)
    elif s == "dead":
        pass                                              # faqat drone (pastda)
    elif s == "worry":
        place(buf, bass(root, 0.34, 0.16), t)
        for k in range(4): place(buf, shaker(0.028 + k*0.003), t + k*SPB/4)
        if b % 2 == 0: place(buf, kick(0.24), t)
        place(buf, pluck(ch[0] + 12, 0.24, 0.075), t)
        place(buf, pluck(ch[1] + 12, 0.2, 0.055), t + SPB*0.5)
    elif s == "sad":
        if b % 2 == 0: place(buf, bass(root, 0.9, 0.12), t)
        place(buf, box(ch[b % 3] + 12, 1.5, 0.085), t)
    elif s == "idea":
        place(buf, bass(root, 0.4, 0.15), t)
        place(buf, pluck(ch[b % 3] + 12 + (b % 4)*2, 0.3, 0.095), t)
        place(buf, pluck(ch[(b+1) % 3] + 19, 0.26, 0.07), t + SPB*0.5)
        place(buf, shaker(0.05), t + SPB*0.5)
    elif s == "work":
        place(buf, kick(0.3), t)
        if b % 2 == 1: place(buf, wood(0.125), t)
        for k in range(4): place(buf, tick(0.055 if k % 2 else 0.075), t + k*SPB/4)
        place(buf, bass(root, 0.34, 0.17), t)
        place(buf, bass(root + 7, 0.3, 0.1), t + SPB*0.75)
        place(buf, marim(ch[b % 3] + 12, 0.5, 0.105), t)
        if b % 2 == 0: place(buf, pluck(ch[(b//2) % 3] + 24, 0.28, 0.065), t + SPB*0.5)
    elif s == "wonder":
        if b % 2 == 0: place(buf, bass(root, 0.8, 0.12), t)
        place(buf, box(ch[b % 3] + 24, 1.2, 0.075), t)
        if b % 4 == 1: place(buf, marim(ch[2] + 24, 0.9, 0.08), t + SPB*0.5)
        place(buf, shaker(0.03), t + SPB*0.5)
    elif s == "fix":
        place(buf, kick(0.32), t)
        for k in range(2): place(buf, shaker(0.045), t + k*SPB/2)
        if b % 2 == 1: place(buf, wood(0.13), t + SPB*0.5)
        place(buf, bass(root, 0.34, 0.18), t)
        place(buf, marim(ch[b % 3] + 12, 0.5, 0.115), t)
        place(buf, pluck(ch[(b+2) % 3] + 24, 0.26, 0.07), t + SPB*0.5)
    elif s == "hold":
        if b % 4 == 0: place(buf, bass(root, 1.0, 0.11), t)
        place(buf, shaker(0.024), t + SPB*0.5)
    elif s == "win":
        place(buf, kick(0.38), t)
        place(buf, bass(root, 0.42, 0.21), t)
        for k in range(3): place(buf, marim(ch[k] + 12, 0.75, 0.145), t + k*0.055)
        place(buf, wood(0.15), t + SPB*0.5)
        place(buf, shaker(0.062), t + SPB*0.5)
    else:
        if b % 2 == 0: place(buf, bass(root, 0.8, 0.14), t)
        place(buf, box(ch[b % 3] + 12, 1.3, 0.115), t)

# yostiq (pad) va drone qatlamlari
for (a, bnd, ns, g) in [(0, 3.8, [48,55,64], 0.055), (5.6, 9.9, [45,52,60], 0.05),
                        (9.9, 11.9, [45,52,60], 0.062), (11.9, 14.3, [48,55,64], 0.05),
                        (14.3, 22.4, [48,55,67], 0.04), (22.4, 27.5, [47,54,62], 0.055),
                        (27.5, 35.2, [48,55,67], 0.045), (38.9, 42.0, [48,55,64], 0.07)]:
    place(buf, pad(ns, bnd - a, g), a)
place(buf, drone(33, 1.9, 0.075), 3.80)      # televizor o'lgandagi past gumburlash
place(buf, drone(33, 1.1, 0.05), 37.70)      # kutish paytidagi zo'riqish

# ovoz balandligi avtomatikasi
env = np.ones(len(buf))
def ramp(t0, t1, a, b):
    i, j = int(t0*SR), min(len(env), int(t1*SR))
    env[i:j] = np.linspace(a, b, j - i)
ramp(0, 0.8, 0.0, 0.95)
ramp(3.72, 3.86, 0.95, 0.30)      # televizor o'ldi — musiqa yiqiladi
ramp(5.40, 5.80, 0.30, 0.86)
ramp(9.80, 10.10, 0.86, 0.70)
ramp(11.80, 12.10, 0.70, 0.92)
ramp(14.20, 14.50, 0.92, 0.88)
ramp(22.30, 22.60, 0.88, 0.72)    # kashfiyot — SFX ustun
ramp(27.40, 27.70, 0.72, 0.84)
ramp(35.00, 35.30, 0.84, 1.00)
ramp(37.60, 38.30, 1.00, 0.00)    # JIMLIK — eng kuchli zarba shu
ramp(38.30, 38.86, 0.00, 0.00)
ramp(38.86, 39.02, 0.00, 1.00)    # yondi!
ramp(40.90, 41.10, 1.00, 0.92)
ramp(41.20, 42.00, 0.92, 0.00)
buf *= env

os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)
save(os.path.join(ROOT, "assets", "music", "score.wav"), buf[: int(TOTAL * SR)], 0.88)
print("score.wav tayyor:", TOTAL, "s")
