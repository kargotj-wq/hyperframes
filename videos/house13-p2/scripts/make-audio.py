#!/usr/bin/env python3
"""13-uy siri, 2-qism: musiqa va maxsus SFX — numpy bilan sintez (deterministik, tarmoqsiz).
Ishga tushirish:  python3 -I scripts/make-audio.py
Natija: assets/music/score.wav (45 s) va assets/sfx/{poweron,beep,alarm,bell,powerdown,pop}.wav
"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261218)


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


TOTAL = 54.5
sfx_dir = os.path.join(ROOT, "assets", "sfx")
os.makedirs(sfx_dir, exist_ok=True)

# ---- SFX ----
# quvvat yoqilishi: ko'tarilayotgan sweep + elektr shovqini + "tak" zarbalar
t = t_(1.8)
f = 60 * 2 ** (t / 1.8 * 4.0)
po = np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / 1.8) ** 1.3 + 0.35 * bp(noise(1.8), 800, 6000) * (t / 1.8) ** 2
po += 0.5 * np.sin(2 * np.pi * 100 * t) * (np.sin(2 * np.pi * 50 * t) > 0) * np.minimum(1, t)
po *= np.minimum(1, (1.8 - t) * 6)
save(os.path.join(sfx_dir, "poweron.wav"), po, 0.85)
# monitor "bip"
t = t_(0.2)
save(os.path.join(sfx_dir, "beep.wav"), np.sin(2 * np.pi * 1320 * t) * np.exp(-t * 14) + 0.3 * np.sin(2 * np.pi * 1980 * t) * np.exp(-t * 20), 0.75)
# ogohlantirish signali (3 ta)
al = np.zeros(int(1.4 * SR))
for k in range(3):
    tt = t_(0.28)
    place(al, (np.sin(2 * np.pi * 740 * tt) * 0.8 + 0.4 * np.sin(2 * np.pi * 1110 * tt)) * np.minimum(1, (0.28 - tt) * 40), 0.02 + k * 0.42)
save(os.path.join(sfx_dir, "alarm.wav"), al, 0.8)
# qo'ng'iroq (obuna)
t = t_(1.6)
bell = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((880, 1), (1760, 0.5), (2640, 0.28), (3520, 0.12))) * np.exp(-t * 3.2)
save(os.path.join(sfx_dir, "bell.wav"), bell, 0.8)
# robot o'chishi (pasayuvchi sweep)
t = t_(1.2)
f = 900 * 2 ** (-t / 1.2 * 4.5)
pd = (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.7 + 0.3 * saw(110, 1.2) * np.exp(-t * 3)) * np.exp(-t * 2.2)
save(os.path.join(sfx_dir, "powerdown.wav"), pd, 0.8)
# bosish "pop"
t = t_(0.25)
save(os.path.join(sfx_dir, "pop.wav"), np.sin(2 * np.pi * (500 + 900 * np.exp(-t * 35)) * t) * np.exp(-t * 18), 0.8)

# ---- SCORE ----
N = int(TOTAL * SR)
m = np.zeros(N)
T = t_(TOTAL)
for f, g in ((hz(28), 0.55), (hz(34), 0.28), (hz(40), 0.18)):
    m += g * np.sin(2 * np.pi * f * T + 0.3 * np.sin(2 * np.pi * 0.07 * T)) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.11 * T))
level = np.interp(T, [0, 14.9, 15.3, 21.5, 22.5, 41, 43.0, 45.8, 46.5, TOTAL], [1, 1, 0.45, 0.45, 1, 1.15, 1.2, 1.2, 0.5, 0.35])
m *= level
# shamol / qorong'u atmosfera
wind = bp(noise(TOTAL), 160, 800) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.13 * T + 1.0) ** 2)
m += 0.55 * wind * np.interp(T, [0, 15, 16, 30, 46, TOTAL], [1, 1, 0.3, 0.4, 0.3, 0.1])
# yuqori "tarang"
m += 0.04 * np.sin(2 * np.pi * hz(88) * T) * np.interp(T, [21.6, 31, 42.9], [0, 0.6, 1.0]) * (T < 43.0)
# 1.0 lyuk zarbasi, keyin sukut (1.3–2.6)
place(m, thump(2.0, 40, 1) * 1.1, 1.0, 0.9)
# 8.0 ko'zlar: kuchayuvchi shamol ovozi, 10.7 zarba
te = t_(2.6)
sw = (np.sin(2 * np.pi * hz(40) * te) * 0.6 + 0.3 * np.sin(2 * np.pi * hz(52) * te)) * (te / 2.6) ** 1.5 + 0.25 * bp(noise(2.6), 200, 2500) * (te / 2.6) ** 2
place(m, sw, 8.0, 0.8)
place(m, thump(1.6, 46, 1), 10.7, 0.8)
# yengillik (15.3–21.5): yumshoq akkord pad
for dt0, ch in ((15.6, (62, 69, 74)), (18.6, (60, 67, 72))):
    tp = t_(3.0)
    pad = sum(np.sin(2 * np.pi * hz(n) * tp) for n in ch) / 3 * adsr(len(tp), 0.6, 0.3, 0.7, 1.2)
    place(m, lp(pad, 1800) * 0.16, dt0, 1.0)
# 21.6 -> 31.8 riser, yurak urishi tezlashadi
tr = t_(10.2)
f_r = 120 * 2 ** (tr / 10.2 * 3.0)
ris = np.sin(2 * np.pi * np.cumsum(f_r) / SR) * (tr / 10.2) ** 2 * 0.22 + 0.3 * bp(noise(10.2), 400, 5000) * (tr / 10.2) ** 3
place(m, ris, 21.6, 0.9)
t0, beat = 24.2, 1.0
while t0 < 42.8:
    amp = 0.35 + 0.35 * (t0 - 24) / 19
    place(m, thump(0.5, 50, 1.0), t0, amp)
    place(m, thump(0.4, 56, 1.0), t0 + 0.24, amp * 0.65)
    beat = max(0.5, beat - 0.025)
    t0 += beat
# 43.0 qo'l tegadi: katta zarb, 45.9 qora ekranda sukut
place(m, thump(2.4, 38, 1) * 1.3, 43.0, 1.0)
m[int(43.5 * SR) : int(45.9 * SR)] *= 0.25
# 46.0 dan keyin yumshoq "davomi bor" drone, 52.0 obuna "ding"
m *= np.minimum(1, (TOTAL - T) * 2)
m = reverb(m, 2.2, 0.18)
m = np.tanh(m / np.max(np.abs(m)) * 1.5) / 1.1
os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)
save(os.path.join(ROOT, "assets", "music", "score.wav"), m, 0.9)
print("ok")
