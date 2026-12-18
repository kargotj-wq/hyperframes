#!/usr/bin/env python3
"""13-uy siri, 3-qism: musiqa va maxsus SFX — numpy bilan sintez (deterministik, tarmoqsiz).
Ishga tushirish:  python3 -I scripts/make-audio.py
Natija: assets/music/score.wav (56 s) va assets/sfx/{poweron,beep,alarm,bell,powerdown,pop}.wav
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


TOTAL = 56.0
sfx_dir = os.path.join(ROOT, "assets", "sfx")
os.makedirs(sfx_dir, exist_ok=True)

# ---- yangi SFX (qolganlari: poweron, beep, alarm, bell, powerdown, pop, creak, rumble, thud, click, step, slam — 2-qismdan nusxa) ----
# oltin kalit jaranglashi
t = t_(1.2)
key = sum(np.sin(2 * np.pi * f * t) * a * np.exp(-t * d) for f, a, d in ((2093, 1, 5), (2637, 0.7, 6), (3136, 0.5, 8), (4186, 0.25, 10)))
key += 0.5 * np.sin(2 * np.pi * 3520 * np.maximum(t - 0.18, 0)) * np.exp(-np.maximum(t - 0.18, 0) * 9) * (t > 0.18)
save(os.path.join(sfx_dir, "key.wav"), key, 0.7)
# sirena (3.2 s: ko'tarilib-tushuvchi hushtak)
t = t_(3.2)
f = 620 + 360 * (0.5 - 0.5 * np.cos(2 * np.pi * t / 1.1))
sr = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.35 * np.sin(4 * np.pi * np.cumsum(f) / SR)
sr = lp(sr, 3200) * np.minimum(1, t * 8) * np.minimum(1, (3.2 - t) * 6)
save(os.path.join(sfx_dir, "siren.wav"), sr, 0.8)
# temir panjara "klank"
t = t_(1.0)
cl = sum(np.sin(2 * np.pi * f * t) * a * np.exp(-t * d) for f, a, d in ((180, 1, 7), (410, 0.7, 9), (730, 0.5, 12), (1210, 0.3, 16)))
cl += 0.8 * bp(noise(1.0), 900, 5000) * np.exp(-t * 28) + 0.9 * thump(1.0, 70, 1) * 0.6
save(os.path.join(sfx_dir, "clank.wav"), cl, 0.9)
# sudralib yurish (metall quvur)
t = t_(0.8)
cr = bp(noise(0.8), 250, 1800) * (0.5 + 0.5 * np.sin(2 * np.pi * 6 * t)) * np.exp(-t * 2.2) + 0.5 * thump(0.8, 60, 1) * np.exp(-np.abs(t - 0.4) * 9)
save(os.path.join(sfx_dir, "crawl.wav"), cr, 0.7)

# ---- SCORE ----
N = int(TOTAL * SR)
m = np.zeros(N)
T = t_(TOTAL)
for f, g in ((hz(28), 0.55), (hz(34), 0.28), (hz(40), 0.18)):
    m += g * np.sin(2 * np.pi * f * T + 0.3 * np.sin(2 * np.pi * 0.07 * T)) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.11 * T))
level = np.interp(T, [0, 7.8, 8.2, 22.0, 22.5, 28.8, 34.0, 37.3, 51.1, 51.4, TOTAL], [1, 1.1, 1.2, 0.9, 0.55, 0.9, 0.7, 1.2, 1.3, 0.4, 0.3])
m *= level
wind = bp(noise(TOTAL), 160, 800) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.13 * T + 1.0) ** 2)
m += 0.5 * wind * np.interp(T, [0, 22, 23, 51, 51.4, TOTAL], [1, 0.8, 0.35, 0.5, 0.1, 0.1])
# 0.85 qo'l yelkaga tegadi
place(m, thump(2.4, 40, 1) * 1.25, 0.85, 1.0)
# 6.0 -> 7.9 kuchayuvchi riser, 7.9 qora niqobli odam (zarba)
tr = t_(1.9)
ris = (np.sin(2 * np.pi * np.cumsum(140 * 2 ** (tr / 1.9 * 2.0)) / SR) * (tr / 1.9) ** 2 * 0.25 + 0.3 * bp(noise(1.9), 400, 5000) * (tr / 1.9) ** 3)
place(m, ris, 6.0, 0.9)
place(m, thump(2.2, 38, 1) * 1.3, 7.9, 1.0)
te = t_(1.0)
place(m, 0.35 * np.sin(2 * np.pi * hz(76) * te) * np.exp(-te * 3) + 0.3 * bp(noise(1.0), 1000, 6000) * np.exp(-te * 6), 7.9, 0.8)
# 8.5–22 past, tarang puls
t0 = 9.0
while t0 < 21.8:
    place(m, thump(0.5, 48, 1.0), t0, 0.28)
    t0 += 1.3
# 22.2 kalit — sirli arpedjio
for k, nn in enumerate((81, 84, 88, 91, 93)):
    tp = t_(1.6)
    place(m, np.sin(2 * np.pi * hz(nn) * tp) * np.exp(-tp * 3.0) * 0.12, 22.35 + k * 0.22, 1.0)
for dt0, ch in ((22.4, (57, 64, 69)), (25.4, (55, 62, 67))):
    tp = t_(3.2)
    pad = sum(np.sin(2 * np.pi * hz(n) * tp) for n in ch) / 3 * adsr(len(tp), 0.7, 0.3, 0.7, 1.4)
    place(m, lp(pad, 1700) * 0.17, dt0, 1.0)
# 29.0–34.0 tik-tak va riser (shoshilinch)
tr = t_(5.0)
ris = (np.sin(2 * np.pi * np.cumsum(110 * 2 ** (tr / 5.0 * 2.6)) / SR) * (tr / 5.0) ** 2 * 0.2 + 0.25 * bp(noise(5.0), 500, 6000) * (tr / 5.0) ** 3)
place(m, ris, 29.0, 0.8)
t0, gap = 29.0, 0.5
while t0 < 33.9:
    tt = t_(0.05)
    place(m, bp(noise(0.05), 2500, 7000) * np.exp(-tt * 80), t0, 0.5)
    gap = max(0.16, gap - 0.02)
    t0 += gap
# 34–37.3 yashirin emaklash — past drone, sekin yurak
t0 = 34.2
while t0 < 37.2:
    place(m, thump(0.5, 50, 1.0), t0, 0.35)
    place(m, thump(0.4, 56, 1.0), t0 + 0.26, 0.22)
    t0 += 1.1
# 37.3 sirena: keskin zarba va tez yurak
place(m, thump(1.6, 44, 1) * 1.2, 37.3, 0.9)
t0, beat = 37.8, 0.62
while t0 < 51.0:
    amp = 0.4 + 0.4 * (t0 - 37.8) / 13.2
    place(m, thump(0.5, 50, 1.0), t0, amp)
    place(m, thump(0.4, 56, 1.0), t0 + 0.24, amp * 0.65)
    beat = max(0.42, beat - 0.008)
    t0 += beat
tr = t_(8.0)
ris = (np.sin(2 * np.pi * np.cumsum(180 * 2 ** (tr / 8.0 * 1.6)) / SR) * (tr / 8.0) ** 2 * 0.2 + 0.3 * bp(noise(8.0), 600, 6000) * (tr / 8.0) ** 3)
place(m, ris, 42.8, 0.85)
# panjara zarbalari
for tc in (46.35, 47.85, 49.35, 50.55):
    place(m, thump(1.4, 42, 1) * 1.1, tc, 1.0)
# 51.1 keskin sukut, so'ng yumshoq drone
m[int(51.12 * SR) : int(51.5 * SR)] *= 0.06
m *= np.minimum(1, (TOTAL - T) * 2)
m = reverb(m, 2.2, 0.18)
m = np.tanh(m / np.max(np.abs(m)) * 1.5) / 1.1
os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)
save(os.path.join(ROOT, "assets", "music", "score.wav"), m, 0.9)
print("ok")
