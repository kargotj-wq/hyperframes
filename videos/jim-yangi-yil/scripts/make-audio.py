#!/usr/bin/env python3
"""Jim yangi yil: partitura (numpy, deterministik). python3 -I scripts/make-audio.py"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261231)
TOTAL = 52.0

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
    return lp(hp(noise(0.09), 1400), 3200)*np.exp(-tt*55)*g + np.sin(2*np.pi*980*tt)*np.exp(-tt*60)*g*0.7
def shaker(g=0.045):
    tt = t_(0.07); return hp(noise(0.07), 7200) * np.exp(-tt*55) * g
def sleigh(g=0.07):
    tt = t_(0.15)
    y = hp(noise(0.15), 6200) * np.exp(-tt*20)
    for f in (3100, 4300, 5600, 7100):
        y = y + 0.26*np.sin(2*np.pi*f*tt)*np.exp(-tt*24)
    return y * g
def marim(n, dur=0.6, g=0.13):
    tt = t_(dur); f = hz(n)
    return (np.sin(2*np.pi*f*tt) + 0.35*np.sin(8*np.pi*f*tt)*np.exp(-tt*18)) * np.exp(-tt*5.5) * g
def box(n, dur=1.4, g=0.1):
    tt = t_(dur); f = hz(n)
    return (np.sin(2*np.pi*f*tt) + 0.5*np.sin(4.02*np.pi*f*tt) + 0.25*np.sin(8.1*np.pi*f*tt)) * np.exp(-tt*3.2) * g
def glass(n, dur=1.1, g=0.09):
    tt = t_(dur); f = hz(n)
    return (np.sin(2*np.pi*f*tt) + 0.45*np.sin(5.4*np.pi*f*tt)*np.exp(-tt*9) + 0.2*np.sin(11*np.pi*f*tt)*np.exp(-tt*14)) * np.exp(-tt*3.6) * g
def bellt(n, dur=2.6, g=0.12):
    tt = t_(dur); f = hz(n)
    y = (np.sin(2*np.pi*f*tt) + 0.6*np.sin(2*np.pi*f*2.76*tt)*np.exp(-tt*2.2)
         + 0.4*np.sin(2*np.pi*f*5.4*tt)*np.exp(-tt*4.2) + 0.2*np.sin(2*np.pi*f*8.9*tt)*np.exp(-tt*6))
    return y * np.exp(-tt*1.35) * g
def pad(ns, dur, g=0.05):
    tt = t_(dur); y = np.zeros_like(tt)
    for n in ns: y += np.sin(2*np.pi*hz(n)*tt) + 0.5*np.sin(2*np.pi*hz(n)*1.005*tt)
    env = np.minimum(1, tt/0.8) * np.minimum(1, (dur-tt)/0.8)
    return lp(y, 1700) * env * g / len(ns)
def tick(g=0.07):
    tt = t_(0.05); return hp(noise(0.05), 5200) * np.exp(-tt*90) * g
def hum(n, dur, g=0.05):
    tt = t_(dur)
    y = np.sin(2*np.pi*hz(n)*tt) + 0.45*np.sin(2*np.pi*hz(n)*1.004*tt) + 0.2*np.sin(2*np.pi*hz(n)*2*tt)
    env = np.minimum(1, tt/0.5) * np.minimum(1, (dur-tt)/0.6)
    return lp(y, 900) * env * g

BPM = 112
SPB = 60.0 / BPM
buf = np.zeros(int((TOTAL + 3) * SR))

def sect(t):
    if t < 2.00:  return "night"      # yalang'och archa, kech
    if t < 6.90:  return "decor"      # o'yinchoqlar
    if t < 8.30:  return "tinsel"
    if t < 9.70:  return "proud"
    if t < 13.30: return "garland"
    if t < 16.00: return "fail"       # yonmadi
    if t < 17.40: return "clock"      # 23:46
    if t < 18.80: return "scan"
    if t < 23.30: return "hunt"       # makro sayohat
    if t < 24.30: return "found"      # qora lampochka
    if t < 31.90: return "fix"        # asosiy groove
    if t < 33.20: return "hold"
    if t < 36.60: return "light"      # YONDI
    if t < 39.30: return "joy"
    if t < 41.30: return "reach"      # yetolmaydi
    if t < 44.20: return "star"
    if t < 46.40: return "count"      # 23:59
    if t < 47.10: return "none"       # JIMLIK
    if t < 48.50: return "burst"
    return "finale"

MAJ = [[60,64,67],[57,60,64],[62,65,69],[55,59,62]]
MIN = [[57,60,64],[53,57,60],[50,53,57],[52,56,59]]
BRI = [[60,64,67],[65,69,72],[62,66,69],[67,71,74]]
WRM = [[60,64,67],[62,66,69],[64,67,71],[65,69,72]]

nb = int(TOTAL / SPB)
for b in range(nb):
    t = b * SPB
    s = sect(t)
    if s in ("fail", "clock", "scan", "found", "count", "reach"):
        tbl = MIN
    elif s in ("light", "joy", "star", "finale", "burst"):
        tbl = BRI
    elif s in ("fix", "hold"):
        tbl = WRM
    else:
        tbl = MAJ
    ch = tbl[(b // 4) % 4]
    root = ch[0] - 24

    if s == "night":
        if b % 2 == 0: place(buf, bass(root, 1.0, 0.13), t)
        place(buf, box(ch[b % 3] + 12, 1.6, 0.10), t)
        place(buf, tick(0.04), t + SPB*0.5)
    elif s == "decor":
        if b % 2 == 0: place(buf, bass(root, 0.6, 0.16), t)
        place(buf, marim(ch[b % 3] + 12, 0.7, 0.125), t)
        for k in range(2): place(buf, shaker(0.042), t + k*SPB/2)
        if b % 4 == 2: place(buf, sleigh(0.05), t + SPB*0.5)
    elif s == "tinsel":
        place(buf, bass(root, 0.5, 0.15), t)
        place(buf, glass(ch[b % 3] + 24, 1.0, 0.105), t)
        for k in range(4): place(buf, shaker(0.034), t + k*SPB/4)
    elif s == "proud":
        place(buf, bass(root, 0.44, 0.17), t)
        for k in range(3): place(buf, marim(ch[k] + 12, 0.7, 0.115), t + k*0.05)
        place(buf, sleigh(0.06), t + SPB*0.5)
    elif s == "garland":
        place(buf, kick(0.26), t)
        place(buf, bass(root, 0.38, 0.17), t)
        place(buf, marim(ch[b % 3] + 12, 0.55, 0.115), t)
        for k in range(2): place(buf, shaker(0.044), t + k*SPB/2)
        if b % 2 == 0: place(buf, pluck(ch[(b//2) % 3] + 24, 0.3, 0.075), t + SPB*0.5)
    elif s == "fail":
        if b % 2 == 0: place(buf, bass(root, 1.0, 0.14), t)
        place(buf, box(ch[b % 3] + 12, 1.5, 0.10), t)
        place(buf, wood(0.08), t + SPB*0.5)
    elif s == "clock":
        place(buf, bass(root, 0.9, 0.12), t)
        for k in range(2): place(buf, tick(0.085), t + k*SPB/2)
    elif s == "scan":
        place(buf, bass(root, 0.34, 0.16), t)
        for k in range(4): place(buf, shaker(0.028 + k*0.003), t + k*SPB/4)
        place(buf, pluck(ch[0] + 12, 0.24, 0.085), t)
    elif s == "hunt":
        place(buf, kick(0.3), t)
        place(buf, bass(root, 0.34, 0.18), t)
        for k in range(4): place(buf, tick(0.058 if k % 2 else 0.08), t + k*SPB/4)
        place(buf, pluck(ch[b % 3] + 12, 0.3, 0.095), t)
        if b % 4 == 2: place(buf, wood(0.1), t + SPB*0.5)
    elif s == "found":
        place(buf, bass(root, 1.2, 0.17), t)
        place(buf, box(ch[0] + 12, 1.8, 0.11), t)
    elif s == "fix":
        place(buf, kick(0.34), t)
        if b % 2 == 1: place(buf, wood(0.14), t + SPB*0.5)
        for k in range(4): place(buf, tick(0.06 if k % 2 else 0.082), t + k*SPB/4)
        place(buf, bass(root, 0.34, 0.19), t)
        place(buf, bass(root + 7, 0.3, 0.11), t + SPB*0.75)
        place(buf, marim(ch[b % 3] + 12, 0.5, 0.125), t)
        if b % 2 == 0: place(buf, pluck(ch[(b//2) % 3] + 24, 0.28, 0.078), t + SPB*0.5)
        if b % 8 == 4: place(buf, sleigh(0.045), t)
    elif s == "hold":
        if b % 2 == 0: place(buf, bass(root, 0.9, 0.13), t)
        place(buf, pad([ch[0], ch[1], ch[2]], 1.2, 0.06), t)
        place(buf, shaker(0.03), t + SPB*0.5)
    elif s == "light":
        place(buf, kick(0.36), t)
        place(buf, bass(root, 0.36, 0.2), t)
        for k in range(4): place(buf, marim(ch[k % 3] + 12 + (k // 3) * 12, 0.6, 0.125), t + k*SPB/4)
        for k in range(2): place(buf, sleigh(0.058), t + k*SPB/2)
        place(buf, glass(ch[2] + 24, 1.1, 0.09), t + SPB*0.5)
    elif s == "joy":
        place(buf, kick(0.4), t)
        place(buf, bass(root, 0.42, 0.21), t)
        for k in range(3): place(buf, marim(ch[k] + 12, 0.8, 0.14), t + k*0.055)
        place(buf, sleigh(0.064), t + SPB*0.5)
        place(buf, glass(ch[1] + 24, 1.2, 0.095), t)
    elif s == "reach":
        place(buf, bass(root, 0.4, 0.15), t)
        place(buf, pluck(ch[b % 3] + 12, 0.3, 0.1), t)
        place(buf, wood(0.1), t + SPB*0.5)
        place(buf, shaker(0.034), t + SPB*0.75)
    elif s == "star":
        place(buf, kick(0.32), t)
        place(buf, bass(root, 0.38, 0.19), t)
        place(buf, marim(ch[b % 3] + 12, 0.6, 0.13), t)
        for k in range(2): place(buf, sleigh(0.055), t + k*SPB/2)
    elif s == "count":
        if b % 2 == 0: place(buf, bass(root, 1.0, 0.13), t)
        for k in range(2): place(buf, tick(0.095), t + k*SPB/2)
        place(buf, box(ch[0] + 12, 1.4, 0.075), t)
    elif s == "none":
        pass
    elif s == "burst":
        place(buf, kick(0.42), t)
        place(buf, bass(root, 0.5, 0.22), t)
        place(buf, glass(ch[2] + 24, 1.3, 0.11), t)
        for k in range(4): place(buf, sleigh(0.06), t + k*SPB/4)
    else:  # finale
        place(buf, kick(0.42), t)
        place(buf, bass(root, 0.44, 0.22), t)
        for k in range(3): place(buf, marim(ch[k] + 12, 0.9, 0.15), t + k*0.055)
        for k in range(2): place(buf, sleigh(0.07), t + k*SPB/2)
        if b % 2 == 0: place(buf, glass(ch[b % 3] + 24, 1.4, 0.1), t)
        if b % 4 == 0: place(buf, bellt(60, 2.6, 0.085), t)

for (a, bnd, ns, g) in [(0, 2.00, [45, 52, 60], 0.058), (2.00, 9.70, [48, 55, 64], 0.05),
                        (9.70, 13.30, [48, 55, 64], 0.048), (13.30, 17.40, [45, 52, 60], 0.062),
                        (17.40, 23.30, [47, 54, 62], 0.05), (23.30, 24.30, [45, 52, 60], 0.07),
                        (24.30, 33.20, [48, 55, 67], 0.044), (33.20, 39.30, [48, 55, 67], 0.05),
                        (39.30, 44.20, [48, 55, 64], 0.046), (44.20, 46.00, [45, 52, 60], 0.062),
                        (47.10, 52.0, [48, 55, 67], 0.075)]:
    place(buf, pad(ns, bnd - a, g), a)

place(buf, bellt(48, 3.4, 0.16), 45.82)   # yarim tun — katta qo'ng'iroq
place(buf, bellt(60, 3.0, 0.10), 45.90)
place(buf, hum(33, 1.4, 0.07), 14.00)     # nosozlik zo'riqishi
place(buf, hum(40, 2.2, 0.06), 33.30)     # girlyanda yondi

env = np.ones(len(buf))
def ramp(t0, t1, a, b):
    i, j = int(t0*SR), min(len(env), int(t1*SR))
    env[i:j] = np.linspace(a, b, j - i)
ramp(0, 0.9, 0.0, 0.90)
ramp(1.90, 2.16, 0.90, 0.98)
ramp(6.80, 7.04, 0.98, 0.92)
ramp(9.60, 9.86, 0.92, 1.00)
ramp(13.20, 13.52, 1.00, 0.62)      # yonmadi — SFX ustun
ramp(15.90, 16.16, 0.62, 0.48)      # soat
ramp(17.30, 17.60, 0.48, 0.80)
ramp(18.70, 19.00, 0.80, 0.94)
ramp(23.20, 23.50, 0.94, 0.72)      # topildi — sting
ramp(24.20, 24.52, 0.72, 1.00)      # ta'mir groove
ramp(31.80, 32.10, 1.00, 0.78)
ramp(33.10, 33.40, 0.78, 1.00)      # YONDI
ramp(39.20, 39.50, 1.00, 0.84)
ramp(41.20, 41.50, 0.84, 0.96)
ramp(44.10, 44.40, 0.96, 0.66)      # yarim tun yaqin
ramp(45.70, 46.40, 0.66, 0.00)      # JIMLIKKA tushadi
ramp(46.40, 47.10, 0.00, 0.00)      # JIMLIK
ramp(47.10, 47.34, 0.00, 1.00)      # mushak
ramp(51.30, 52.00, 1.00, 0.00)
buf *= env

# yumshoq to'yinish: cho'qqilarni bosib, o'rtacha balandlikni ko'taradi
k = 2.1
buf = np.tanh(buf * k) / np.tanh(k)

os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)
save(os.path.join(ROOT, "assets", "music", "score.wav"), buf[: int(TOTAL * SR)], 0.92)
print("score.wav tayyor:", TOTAL, "s")
