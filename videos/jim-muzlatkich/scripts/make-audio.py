#!/usr/bin/env python3
"""Jim muzlatkich: partitura (numpy, deterministik). python3 -I scripts/make-audio.py"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261223)
TOTAL = 42.0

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
def marim(n, dur=0.6, g=0.13):
    tt = t_(dur); f = hz(n)
    return (np.sin(2*np.pi*f*tt) + 0.35*np.sin(8*np.pi*f*tt)*np.exp(-tt*18)) * np.exp(-tt*5.5) * g
def box(n, dur=1.4, g=0.1):
    tt = t_(dur); f = hz(n)
    return (np.sin(2*np.pi*f*tt) + 0.5*np.sin(4.02*np.pi*f*tt) + 0.25*np.sin(8.1*np.pi*f*tt)) * np.exp(-tt*3.2) * g
def glass(n, dur=1.1, g=0.09):
    tt = t_(dur); f = hz(n)
    return (np.sin(2*np.pi*f*tt) + 0.45*np.sin(5.4*np.pi*f*tt)*np.exp(-tt*9) + 0.2*np.sin(11*np.pi*f*tt)*np.exp(-tt*14)) * np.exp(-tt*3.6) * g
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

BPM = 110
SPB = 60.0 / BPM
buf = np.zeros(int((TOTAL + 1) * SR))

def sect(t):
    if t < 1.40:  return "cozy"       # muzlatkichga boradi
    if t < 2.66:  return "open"       # eshik ochildi
    if t < 4.60:  return "melt"       # muzqaymoq erigan
    if t < 5.76:  return "worry"      # iliq
    if t < 7.30:  return "check"      # chiroq yonib turibdi
    if t < 8.84:  return "sad"
    if t < 11.20: return "idea"
    if t < 14.00: return "discover"   # chang topildi
    if t < 17.40: return "prep"       # shnur, cho'tka
    if t < 24.60: return "clean"      # tozalash — asosiy groove
    if t < 28.60: return "fanx"       # tiqilgan chang
    if t < 31.00: return "spin"
    if t < 33.60: return "power"
    if t < 36.00: return "wait"
    if t < 36.88: return "none"       # JIMLIK
    if t < 39.40: return "win"
    return "warm"

MAJ = [[60,64,67],[57,60,64],[62,65,69],[55,59,62]]
MIN = [[57,60,64],[53,57,60],[50,53,57],[52,56,59]]
BRI = [[60,64,67],[65,69,72],[62,66,69],[67,71,74]]

nb = int(TOTAL / SPB)
for b in range(nb):
    t = b * SPB
    s = sect(t)
    tbl = MIN if s in ("melt", "worry", "sad", "discover", "wait") else (BRI if s in ("clean", "spin", "power", "win") else MAJ)
    ch = tbl[(b // 4) % 4]
    root = ch[0] - 24

    if s == "cozy":
        if b % 2 == 0: place(buf, bass(root, 0.7, 0.16), t)
        place(buf, marim(ch[b % 3] + 12, 0.7, 0.12), t)
        for k in range(2): place(buf, shaker(0.042), t + k*SPB/2)
    elif s == "open":
        place(buf, bass(root, 0.5, 0.15), t)
        place(buf, glass(ch[b % 3] + 24, 1.0, 0.10), t)
        for k in range(2): place(buf, shaker(0.04), t + k*SPB/2)
    elif s == "melt":
        if b % 2 == 0: place(buf, bass(root, 1.0, 0.13), t)
        place(buf, box(ch[b % 3] + 12, 1.5, 0.10), t)
    elif s == "worry":
        place(buf, bass(root, 0.34, 0.16), t)
        for k in range(4): place(buf, shaker(0.028 + k*0.003), t + k*SPB/4)
        place(buf, pluck(ch[0] + 12, 0.24, 0.08), t)
    elif s == "check":
        place(buf, bass(root, 0.4, 0.14), t)
        place(buf, glass(ch[b % 3] + 24, 0.9, 0.09), t)
        place(buf, shaker(0.034), t + SPB*0.5)
    elif s == "sad":
        if b % 2 == 0: place(buf, bass(root, 0.9, 0.12), t)
        place(buf, box(ch[b % 3] + 12, 1.5, 0.09), t)
    elif s == "idea":
        place(buf, bass(root, 0.4, 0.16), t)
        place(buf, pluck(ch[b % 3] + 12 + (b % 4)*2, 0.3, 0.10), t)
        place(buf, pluck(ch[(b+1) % 3] + 19, 0.26, 0.075), t + SPB*0.5)
        place(buf, shaker(0.05), t + SPB*0.5)
        if b % 2 == 0: place(buf, kick(0.22), t)
    elif s == "discover":
        if b % 2 == 0: place(buf, bass(root, 0.8, 0.13), t)
        place(buf, box(ch[b % 3] + 24, 1.2, 0.08), t)
        place(buf, shaker(0.03), t + SPB*0.5)
        if b % 4 == 2: place(buf, wood(0.1), t)
    elif s == "prep":
        place(buf, kick(0.3), t)
        place(buf, bass(root, 0.34, 0.17), t)
        for k in range(2): place(buf, shaker(0.045), t + k*SPB/2)
        place(buf, marim(ch[b % 3] + 12, 0.5, 0.11), t)
    elif s == "clean":
        place(buf, kick(0.34), t)
        if b % 2 == 1: place(buf, wood(0.14), t + SPB*0.5)
        for k in range(4): place(buf, tick(0.06 if k % 2 else 0.082), t + k*SPB/4)
        place(buf, bass(root, 0.34, 0.19), t)
        place(buf, bass(root + 7, 0.3, 0.11), t + SPB*0.75)
        place(buf, marim(ch[b % 3] + 12, 0.5, 0.125), t)
        if b % 2 == 0: place(buf, pluck(ch[(b//2) % 3] + 24, 0.28, 0.075), t + SPB*0.5)
    elif s == "fanx":
        place(buf, kick(0.3), t)
        if b % 2 == 0: place(buf, bass(root, 0.6, 0.15), t)
        place(buf, box(ch[b % 3] + 24, 1.1, 0.085), t)
        for k in range(2): place(buf, shaker(0.04), t + k*SPB/2)
    elif s == "spin":
        place(buf, kick(0.36), t)
        place(buf, bass(root, 0.36, 0.2), t)
        place(buf, marim(ch[b % 3] + 12, 0.55, 0.13), t)
        for k in range(4): place(buf, shaker(0.05), t + k*SPB/4)
    elif s == "power":
        place(buf, kick(0.36), t)
        place(buf, bass(root, 0.36, 0.2), t)
        for k in range(3): place(buf, marim(ch[k] + 12, 0.6, 0.12), t + k*0.05)
        place(buf, wood(0.14), t + SPB*0.5)
    elif s == "wait":
        if b % 2 == 0: place(buf, bass(root, 1.0, 0.11), t)
        place(buf, shaker(0.026), t + SPB*0.5)
        place(buf, tick(0.05), t)
    elif s == "none":
        pass
    elif s == "win":
        place(buf, kick(0.4), t)
        place(buf, bass(root, 0.42, 0.22), t)
        for k in range(3): place(buf, marim(ch[k] + 12, 0.8, 0.15), t + k*0.055)
        place(buf, glass(ch[2] + 24, 1.2, 0.1), t + SPB*0.5)
        place(buf, shaker(0.064), t + SPB*0.5)
    else:
        if b % 2 == 0: place(buf, bass(root, 0.8, 0.15), t)
        place(buf, box(ch[b % 3] + 12, 1.3, 0.12), t)
        place(buf, shaker(0.04), t + SPB*0.5)

for (a, bnd, ns, g) in [(0, 2.66, [48,55,64], 0.055), (2.66, 7.30, [45,52,60], 0.055),
                        (7.30, 8.84, [45,52,60], 0.062), (8.84, 11.20, [48,55,64], 0.05),
                        (11.20, 14.00, [47,54,62], 0.058), (14.00, 24.60, [48,55,67], 0.042),
                        (24.60, 31.00, [48,55,67], 0.046), (31.00, 35.60, [48,55,64], 0.05),
                        (36.88, 42.0, [48,55,64], 0.072)]:
    place(buf, pad(ns, bnd - a, g), a)
place(buf, hum(33, 1.5, 0.08), 2.70)     # iliq muzlatkich — past gumburlash
place(buf, hum(33, 1.0, 0.05), 35.00)    # kutish zo'riqishi
place(buf, hum(40, 2.4, 0.06), 31.60)    # kompressor yurib ketdi

env = np.ones(len(buf))
def ramp(t0, t1, a, b):
    i, j = int(t0*SR), min(len(env), int(t1*SR))
    env[i:j] = np.linspace(a, b, j - i)
ramp(0, 0.8, 0.0, 0.95)
ramp(2.56, 2.82, 0.95, 0.42)      # nosozlik ko'rindi
ramp(4.50, 4.92, 0.42, 0.82)
ramp(7.20, 7.54, 0.82, 0.62)
ramp(8.74, 9.02, 0.62, 0.96)
ramp(11.10, 11.42, 0.96, 0.74)    # chang topildi — SFX ustun
ramp(13.90, 14.22, 0.74, 0.90)
ramp(17.30, 17.62, 0.90, 1.00)    # tozalash groove
ramp(24.50, 24.82, 1.00, 0.86)
ramp(28.50, 28.82, 0.86, 1.00)
ramp(33.50, 33.82, 1.00, 0.80)
ramp(35.40, 36.00, 0.80, 0.00)    # JIMLIK
ramp(36.00, 36.88, 0.00, 0.00)
ramp(36.88, 37.06, 0.00, 1.00)    # sovuq urildi
ramp(40.90, 41.14, 1.00, 0.94)
ramp(41.24, 42.00, 0.94, 0.00)
buf *= env

# yumshoq to'yinish: cho'qqilarni bosib, o'rtacha balandlikni ko'taradi
k = 2.1
buf = np.tanh(buf * k) / np.tanh(k)

os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)
save(os.path.join(ROOT, "assets", "music", "score.wav"), buf[: int(TOTAL * SR)], 0.92)
print("score.wav tayyor:", TOTAL, "s")
