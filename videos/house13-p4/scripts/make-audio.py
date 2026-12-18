#!/usr/bin/env python3
"""13-uy siri, 4-qism: musiqa va maxsus SFX — numpy bilan sintez (deterministik, tarmoqsiz).
Ishga tushirish:  python3 -I scripts/make-audio.py
Natija: assets/music/score.wav (52.8 s) va assets/sfx/{whoosh,ding,wind,vaultspin,vaultopen,light}.wav
"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261220)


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


TOTAL = 52.8
sfx_dir = os.path.join(ROOT, "assets", "sfx")
os.makedirs(sfx_dir, exist_ok=True)

# ---- yangi SFX (qolganlari 3-qismdan nusxa: key, clank, crawl, siren, bell, pop, click, creak, rumble, slam, step, thud ...) ----
# whoosh (sirpanish / kamera siljishi)
t = t_(0.8)
w = (bp(noise(0.8), 300, 1400) * np.exp(-((t - 0.28) / 0.17) ** 2) + 0.6 * bp(noise(0.8), 1500, 7000) * np.exp(-((t - 0.34) / 0.1) ** 2))
save(os.path.join(sfx_dir, "whoosh.wav"), w, 0.8)
# lift "ding"
t = t_(1.2)
dg = sum(np.sin(2 * np.pi * f * t) * a * np.exp(-t * d) for f, a, d in ((1318, 1, 4.5), (1760, 0.55, 6), (2637, 0.2, 9)))
save(os.path.join(sfx_dir, "ding.wav"), dg, 0.7)
# shamol (7 s, bo'g'iq uvillash)
t = t_(7.0)
wd = bp(noise(7.0), 180, 900) * (0.55 + 0.45 * np.sin(2 * np.pi * 0.31 * t) ** 2) + 0.25 * bp(noise(7.0), 900, 2600) * (0.4 + 0.6 * np.sin(2 * np.pi * 0.47 * t + 1.3) ** 2)
wd *= np.minimum(1, t * 3) * np.minimum(1, (7.0 - t) * 3)
save(os.path.join(sfx_dir, "wind.wav"), wd, 0.6)
# seyf g'ildiragi aylanishi (treshchotka) 1.3 s
vs = np.zeros(int(1.3 * SR))
tc, gap = 0.0, 0.12
while tc < 1.2:
    tt = t_(0.07)
    place(vs, (bp(noise(0.07), 700, 5000) * np.exp(-tt * 55) + 0.6 * np.sin(2 * np.pi * 240 * tt) * np.exp(-tt * 60)), tc, 1.0)
    tc += gap
    gap = max(0.05, gap * 0.93)
vs += 0.35 * lp(noise(1.3), 300) * np.minimum(1, t_(1.3) * 6)
save(os.path.join(sfx_dir, "vaultspin.wav"), vs, 0.8)
# seyf eshigi ochilishi: past zarba + metall g'ijirlash + bug' (2.6 s)
t = t_(2.6)
vo = thump(2.6, 38, 1.0) * 1.2 + 0.5 * bp(noise(2.6), 120, 700) * np.exp(-t * 1.2) + 0.5 * hp(noise(2.6), 3000) * np.exp(-t * 2.5)
vo += 0.35 * np.sin(2 * np.pi * (180 + 40 * np.sin(2 * np.pi * 3 * t)) * t) * np.exp(-t * 1.6)
save(os.path.join(sfx_dir, "vaultopen.wav"), vo, 0.9)
# sirli nur (3.6 s, sekin kirib keluvchi yorqin akkord)
t = t_(3.6)
li = sum(np.sin(2 * np.pi * hz(n) * t + 0.4 * np.sin(2 * np.pi * 5 * t)) for n in (72, 76, 79, 84, 88)) / 5
li *= adsr(len(t), 1.2, 0.3, 0.8, 1.5)
li += 0.15 * hp(noise(3.6), 4000) * adsr(len(t), 1.4, 0.2, 0.6, 1.4)
save(os.path.join(sfx_dir, "light.wav"), li, 0.7)

# ---- SCORE ----
N = int(TOTAL * SR)
m = np.zeros(N)
T = t_(TOTAL)
for f, g in ((hz(28), 0.55), (hz(34), 0.28), (hz(40), 0.18)):
    m += g * np.sin(2 * np.pi * f * T + 0.3 * np.sin(2 * np.pi * 0.07 * T)) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.11 * T))
level = np.interp(T, [0, 2.5, 3.0, 5.4, 19.5, 19.8, 25.3, 29.0, 31.2, 33.2, 35.3, 38.8, 41.0, 42.0, 48.0, 48.3, TOTAL],
                     [1.0, 1.3, 0.8, 0.7, 0.7, 0.55, 0.9, 0.9, 0.6, 0.8, 0.7, 1.2, 1.4, 0.8, 0.8, 0.35, 0.3])
m *= level
wind = bp(noise(TOTAL), 160, 800) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.13 * T + 1.0) ** 2)
m += 0.45 * wind * np.interp(T, [0, 5, 19.5, 25, 29, 42, 48, TOTAL], [0.6, 1, 1, 0.3, 0.2, 0.5, 0.4, 0.1])
# 0.3–2.5: gate descends — rising riser + ticks
tr = t_(2.3)
ris = (np.sin(2 * np.pi * np.cumsum(120 * 2 ** (tr / 2.3 * 2.2)) / SR) * (tr / 2.3) ** 2 * 0.22 + 0.3 * bp(noise(2.3), 500, 6000) * (tr / 2.3) ** 3)
place(m, ris, 0.3, 0.9)
place(m, thump(2.4, 40, 1) * 1.3, 2.55, 1.0)
# 5.5 — sukunat: sekin puls
t0 = 6.0
while t0 < 19.4:
    place(m, thump(0.55, 46, 1.0), t0, 0.26)
    t0 += 1.5
for dt0, ch in ((5.6, (45, 52, 57)), (14.1, (43, 50, 55))):
    tp = t_(5.0)
    pad = sum(np.sin(2 * np.pi * hz(n) * tp) for n in ch) / 3 * adsr(len(tp), 1.2, 0.3, 0.7, 1.8)
    place(m, lp(pad, 1500) * 0.18, dt0, 1.0)
# 19.8 kalit — sirli arpedjio
for k, nn in enumerate((81, 84, 88, 91, 93)):
    tp = t_(1.6)
    place(m, np.sin(2 * np.pi * hz(nn) * tp) * np.exp(-tp * 3.0) * 0.12, 19.95 + k * 0.22, 1.0)
tp = t_(4.0)
pad = sum(np.sin(2 * np.pi * hz(n) * tp) for n in (57, 64, 69)) / 3 * adsr(len(tp), 0.7, 0.3, 0.7, 1.6)
place(m, lp(pad, 1700) * 0.17, 20.0, 1.0)
# 23.5–25.4 riser (bankka)
tr = t_(1.9)
ris = (np.sin(2 * np.pi * np.cumsum(150 * 2 ** (tr / 1.9 * 2.0)) / SR) * (tr / 1.9) ** 2 * 0.2 + 0.3 * bp(noise(1.9), 400, 6000) * (tr / 1.9) ** 3)
place(m, ris, 23.5, 0.9)
place(m, thump(1.5, 42, 1) * 1.1, 25.4, 0.9)
# 25.4–31.2 yugurish: tez tik-tak
t0, gap = 25.6, 0.42
while t0 < 31.1:
    tt = t_(0.05)
    place(m, bp(noise(0.05), 2500, 7000) * np.exp(-tt * 80), t0, 0.42)
    gap = max(0.18, gap - 0.012)
    t0 += gap
# 31.3–33.2 lift pastga tushadi — past drone
td = t_(1.9)
place(m, 0.35 * np.sin(2 * np.pi * np.cumsum(220 * 2 ** (-td / 1.9 * 1.4)) / SR), 31.3, 0.8)
# 33.3–35.2 seyf xonasi: sekin yurak
t0 = 33.4
while t0 < 35.2:
    place(m, thump(0.5, 50, 1.0), t0, 0.35)
    place(m, thump(0.4, 56, 1.0), t0 + 0.26, 0.22)
    t0 += 0.9
# 35.3–38.5 qo'l qaltirashi: yurak tezlashadi
t0, beat = 35.3, 0.8
while t0 < 38.6:
    amp = 0.35 + 0.5 * (t0 - 35.3) / 3.3
    place(m, thump(0.5, 50, 1.0), t0, amp)
    place(m, thump(0.4, 56, 1.0), t0 + 0.22, amp * 0.65)
    beat = max(0.4, beat - 0.06)
    t0 += beat
# 38.8–41.0 katta riser, 41.0 nur
tr = t_(2.3)
ris = (np.sin(2 * np.pi * np.cumsum(140 * 2 ** (tr / 2.3 * 3.0)) / SR) * (tr / 2.3) ** 2 * 0.3 + 0.4 * bp(noise(2.3), 500, 8000) * (tr / 2.3) ** 3)
place(m, ris, 38.8, 1.0)
place(m, thump(3.0, 36, 1) * 1.5, 41.0, 1.0)
# 41.2–48 sirli akkord (nur ichidagi noma'lum)
tp = t_(7.4)
pad = sum(np.sin(2 * np.pi * hz(n) * tp + 0.3 * np.sin(2 * np.pi * 4.5 * tp)) for n in (60, 67, 72, 76, 79)) / 5 * adsr(len(tp), 1.0, 0.3, 0.75, 2.5)
place(m, pad * 0.28, 41.1, 1.0)
m[int(48.15 * SR) : int(48.5 * SR)] *= 0.25
m *= np.minimum(1, (TOTAL - T) * 2)
m = reverb(m, 2.2, 0.18)
m = np.tanh(m / np.max(np.abs(m)) * 1.5) / 1.1
os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)
save(os.path.join(ROOT, "assets", "music", "score.wav"), m, 0.9)
print("ok")
