#!/usr/bin/env python3
"""13-uy sirini uchun musiqa va maxsus SFX — numpy bilan sintez (deterministik, tarmoqsiz).
Ishga tushirish:  python3 -I scripts/make-audio.py
Natija: assets/music/score.wav (45 s) va assets/sfx/{phone,slam,click,stone,step}.wav
"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261217)


def t_(dur):
    return np.arange(int(dur * SR)) / SR


def hz(note):  # MIDI -> Hz
    return 440.0 * 2 ** ((note - 69) / 12)


def lp(x, f, order=4):
    return signal.sosfilt(signal.butter(order, f, "low", fs=SR, output="sos"), x)


def hp(x, f, order=2):
    return signal.sosfilt(signal.butter(order, f, "high", fs=SR, output="sos"), x)


def bp(x, f1, f2, order=2):
    return signal.sosfilt(signal.butter(order, [f1, f2], "band", fs=SR, output="sos"), x)


def saw(f, dur, detune=(0,)):
    t = t_(dur)
    y = np.zeros_like(t)
    for d in detune:
        ph = (t * f * 2 ** (d / 1200.0)) % 1.0
        y += 2 * ph - 1
    return y / len(detune)


def adsr(n, a=0.01, d=0.1, s=0.7, r=0.2):
    e = np.ones(n)
    na, nd, nr = int(a * SR), int(d * SR), int(r * SR)
    na = max(na, 1)
    e[:na] = np.linspace(0, 1, na)
    if nd > 0 and na + nd < n:
        e[na : na + nd] = np.linspace(1, s, nd)
        e[na + nd :] = s
    if nr > 0 and nr < n:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def place(buf, x, at, gain=1.0):
    i = int(at * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i] * gain


def reverb(x, secs=2.4, wet=0.35):
    n = int(secs * SR)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / (SR * secs / 4.5))
    ir = lp(ir, 5000)
    ir /= np.max(np.abs(ir))
    y = signal.fftconvolve(x, ir)[: len(x)]
    y /= max(np.max(np.abs(y)), 1e-9)
    return x * (1 - wet) + y * wet * np.max(np.abs(x))



def thump(dur=0.5, f0=52, amp=1.0):
    t = t_(dur)
    f = f0 + 60 * np.exp(-t * 30)
    return amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def noise(dur):
    return rng.standard_normal(int(dur * SR))


def save(path, x, peak=0.89):
    x = x / max(np.max(np.abs(x)), 1e-9) * peak
    wavfile.write(path, SR, (x * 32767).astype(np.int16))


# ---------------- SFX ----------------
sfx_dir = os.path.join(ROOT, "assets", "sfx")
os.makedirs(sfx_dir, exist_ok=True)
# telefon tebranishi (2 ta qisqa buzz)
t = t_(1.0)
buzz = np.sin(2 * np.pi * 160 * t) * (np.sin(2 * np.pi * 28 * t) > 0)
env = np.zeros_like(t)
for a, b in ((0.0, 0.32), (0.45, 0.77)):
    env[int(a * SR) : int(b * SR)] = 1
buzz = lp(buzz * env + 0.15 * bp(noise(1.0), 300, 1200) * env, 900)
save(os.path.join(sfx_dir, "phone.wav"), buzz, 0.8)
# lyuk qarsillashi
t = t_(1.4)
slam = thump(1.4, 48, 1.0) * 1.2 + 0.9 * lp(noise(1.4), 2500) * np.exp(-t * 14) + 0.4 * bp(noise(1.4), 800, 4000) * np.exp(-t * 40)
save(os.path.join(sfx_dir, "slam.wav"), reverb(slam, 1.2, 0.25), 0.95)
# tugma bosilishi (click)
t = t_(0.25)
click = (np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 90) + 0.6 * hp(noise(0.25), 3000) * np.exp(-t * 120)) + 0.5 * thump(0.25, 90, 1) * np.exp(-t * 20)
save(os.path.join(sfx_dir, "click.wav"), click, 0.85)
# tosh/polning surilishi
t = t_(3.5)
grind = lp(noise(3.5), 600) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t)) + 0.5 * thump(3.5, 38, 1) * np.exp(-t * 0.8)
grind *= np.minimum(1, t * 4) * np.minimum(1, (3.5 - t) * 3)
save(os.path.join(sfx_dir, "stone.wav"), reverb(grind, 1.8, 0.3), 0.9)
# qadam
t = t_(0.35)
step = thump(0.35, 70, 1) + 0.4 * lp(noise(0.35), 1400) * np.exp(-t * 35)
save(os.path.join(sfx_dir, "step.wav"), step, 0.85)

# ---------------- SCORE (45 s) ----------------
N = 45 * SR
m = np.zeros(N)
T = t_(45)
# qorong'u drone (E1 + Bb1 tritone) — sekin to'lqinlanadi
for f, g in ((hz(28), 0.55), (hz(34), 0.28), (hz(40), 0.18)):
    m += g * np.sin(2 * np.pi * f * T + 0.3 * np.sin(2 * np.pi * 0.07 * T)) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.11 * T))
# shamol (shovqin, past-chastotali, to'lqinsimon)
wind = bp(noise(45), 180, 900) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.13 * T + 1.0) ** 2)
wind *= np.interp(T, [0, 5, 16, 30, 40, 41.2], [0.55, 0.45, 0.25, 0.12, 0.08, 0.0])
m += 0.9 * wind
# baland "tarang" ovozi (xavf) — 16 s dan
hi = 0.04 * np.sin(2 * np.pi * hz(88) * T) * np.interp(T, [14, 20, 31, 40.9], [0, 0.4, 0.7, 1.0])
m += hi * (T < 41.3)
# past impuls (yurak urishi) 31 s dan tezlashadi
t0, beat = 31.0, 1.1
while t0 < 40.9:
    place(m, thump(0.5, 50, 1.0), t0, 0.55 + 0.3 * (t0 - 31) / 10)
    place(m, thump(0.4, 56, 1.0), t0 + 0.24, 0.35 + 0.25 * (t0 - 31) / 10)
    beat = max(0.55, beat - 0.06)
    t0 += beat
# riser 31 -> 40.9
tr = t_(9.9)
f_r = 120 * 2 ** (tr / 9.9 * 3.2)
ris = np.sin(2 * np.pi * np.cumsum(f_r) / SR) * (tr / 9.9) ** 2 * 0.28
ris += 0.4 * bp(noise(9.9), 400, 5000) * (tr / 9.9) ** 3
place(m, ris, 31.0, 0.9)
# eshik ochilishidagi past zarb (5.8)
place(m, thump(1.6, 44, 1) + 0.0, 5.7, 0.6)
# telefon xabari — kichik sting (1.6)
place(m, thump(1.2, 64, 1), 1.5, 0.35)
# hook yakunida past zarba (4.9)
place(m, thump(1.5, 42, 1), 4.9, 0.7)
# yashirin tugma → past gumburlash (19.8)
place(m, thump(2.0, 40, 1), 19.8, 0.8)
# lyuk qarsillashi zarbasi (40.62) va SUKUT (41.0 -> 42.4)
place(m, thump(2.0, 40, 1) * 1.1, 40.62, 1.0)
m[int(41.0 * SR) :] *= 0
# 42.4 dan qizil ko'zlar: past "nafas" va kuchayuvchi shovqin
te = t_(2.2)
sw = (np.sin(2 * np.pi * hz(40) * te) * 0.6 + 0.35 * np.sin(2 * np.pi * hz(52) * te)) * (te / 2.2) ** 1.5
sw += 0.25 * bp(noise(2.2), 200, 2500) * (te / 2.2) ** 2
place(m, sw, 42.4, 0.9)
# yakuniy sting (44.55) va kesilish 45 s
ts = t_(0.45)
sting = (np.sin(2 * np.pi * hz(52) * ts) + 0.6 * np.sin(2 * np.pi * hz(58) * ts)) * np.exp(-ts * 3) + 0.5 * hp(noise(0.45), 3000) * np.exp(-ts * 25)
place(m, sting, 44.55, 0.8)
m *= np.minimum(1, (45 - T) * 80)
m = reverb(m, 2.2, 0.18)
m[int(41.0 * SR) : int(42.4 * SR)] *= 0.02
m = np.tanh(m / np.max(np.abs(m)) * 1.5) / 1.1
os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)
save(os.path.join(ROOT, "assets", "music", "score.wav"), m, 0.9)
print("ok")
