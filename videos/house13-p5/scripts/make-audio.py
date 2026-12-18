#!/usr/bin/env python3
"""13-uy siri, 5-qism (final): musiqa va maxsus SFX — numpy bilan sintez (deterministik, tarmoqsiz).
Ishga tushirish:  python3 -I scripts/make-audio.py
Natija: assets/music/score.wav (49.5 s) va assets/sfx/{glitch,crowd,honk,birds,buzz,ping,sting,sweep,thumb}.wav
"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261221)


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


TOTAL = 49.5
sfx_dir = os.path.join(ROOT, "assets", "sfx")
os.makedirs(sfx_dir, exist_ok=True)

# ---- yangi SFX (qolganlari avvalgi qismlardan: whoosh, ding, wind, vaultopen, light, key, bell, pop, click, clank, thud, slam, step, rumble ...) ----
# glitch (ekran ulanishi)
t = t_(0.6)
g = np.zeros_like(t)
for k in range(9):
    a0 = k * 0.06 + rng.random() * 0.02
    seg = t_(0.04)
    place(g, bp(noise(0.04), 400 + k * 250, 4000 + k * 400) * np.exp(-seg * 40), a0, 1.0)
g += 0.4 * np.sin(2 * np.pi * 120 * t) * np.exp(-t * 6)
save(os.path.join(sfx_dir, "glitch.wav"), g, 0.75)
# olomon shovqini (6 s, past gumburlagan)
t = t_(6.0)
cr = bp(noise(6.0), 250, 1500) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t + 0.4) ** 2)
for k in range(14):
    at = rng.random() * 5.5
    seg = t_(0.5)
    place(cr, 0.7 * np.sin(2 * np.pi * (260 + rng.random() * 200) * seg * (1 + 0.3 * np.sin(2 * np.pi * 5 * seg))) * np.exp(-seg * 7) * 0.2, at, 1.0)
cr *= np.minimum(1, t * 2) * np.minimum(1, (6.0 - t) * 2)
save(os.path.join(sfx_dir, "crowd.wav"), cr, 0.55)
# mashina signali
t = t_(0.7)
hk = (np.sin(2 * np.pi * 420 * t) + 0.6 * np.sin(2 * np.pi * 530 * t) + 0.3 * np.sign(np.sin(2 * np.pi * 420 * t))) * adsr(len(t), 0.01, 0.05, 0.9, 0.08)
save(os.path.join(sfx_dir, "honk.wav"), lp(hk, 3000), 0.6)
# qushlar (2.4 s)
t = t_(2.4)
bd = np.zeros_like(t)
for k in range(9):
    at = 0.1 + k * 0.24 + rng.random() * 0.08
    seg = t_(0.12)
    f0 = 3200 + rng.random() * 1200
    place(bd, np.sin(2 * np.pi * np.cumsum(f0 + 1400 * (seg / 0.12) * (-1) ** k) / SR) * np.exp(-seg * 22), at, 0.6)
save(os.path.join(sfx_dir, "birds.wav"), bd, 0.5)
# telefon tebranishi
t = t_(0.9)
bz = np.sin(2 * np.pi * 160 * t) * ((np.sin(2 * np.pi * 9 * t) > 0) * 1.0) * np.minimum(1, (0.9 - t) * 8)
save(os.path.join(sfx_dir, "buzz.wav"), lp(bz, 800) + 0.2 * bp(noise(0.9), 200, 900) * (bz != 0), 0.7)
# bildirishnoma "ping"
t = t_(0.9)
pg = np.sin(2 * np.pi * 988 * t) * np.exp(-t * 7) + np.sin(2 * np.pi * 1319 * np.maximum(t - 0.12, 0)) * np.exp(-np.maximum(t - 0.12, 0) * 7) * (t > 0.12)
save(os.path.join(sfx_dir, "ping.wav"), pg, 0.7)
# xavfli "sting" (3 s)
t = t_(3.0)
st = (np.sin(2 * np.pi * 55 * t) + 0.8 * np.sin(2 * np.pi * 58.3 * t) + 0.4 * np.sin(2 * np.pi * hz(66) * t) + 0.3 * np.sin(2 * np.pi * hz(72) * t)) * np.exp(-t * 1.1)
st += 0.5 * thump(3.0, 40, 1)
save(os.path.join(sfx_dir, "sting.wav"), st, 0.85)
# ko'tarilgan "sweep" (yashil to'lqin, 1.8 s)
t = t_(1.8)
sw = np.sin(2 * np.pi * np.cumsum(220 * 2 ** (t / 1.8 * 3.2)) / SR) * (t / 1.8) ** 1.5 + 0.4 * bp(noise(1.8), 800, 8000) * (t / 1.8) ** 2
sw *= np.minimum(1, (1.8 - t) * 6)
save(os.path.join(sfx_dir, "sweep.wav"), sw, 0.75)
# "layk" qutichasi: yengil pop-chime
t = t_(0.8)
th = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((1568, 6), (2093, 7), (2637, 9)))
save(os.path.join(sfx_dir, "thumb.wav"), th, 0.7)

# ---- SCORE ----
N = int(TOTAL * SR)
m = np.zeros(N)
T = t_(TOTAL)


def pad(notes, dur, a=0.6, r=1.5, cut=1800, gain=0.18):
    tp = t_(dur)
    p = sum(np.sin(2 * np.pi * hz(n) * tp + 0.25 * np.sin(2 * np.pi * 4.6 * tp)) for n in notes) / len(notes) * adsr(len(tp), a, 0.3, 0.75, r)
    return lp(p, cut) * gain


def pluck(n, dur=0.7, gain=0.12):
    tp = t_(dur)
    return (np.sin(2 * np.pi * hz(n) * tp) + 0.4 * np.sin(4 * np.pi * hz(n) * tp)) * np.exp(-tp * 6) * gain


# 0–7: yorug'lik so'nadi — iliq, yengillashish
for f, g in ((hz(36), 0.5), (hz(43), 0.25)):
    m += g * np.sin(2 * np.pi * f * T) * np.interp(T, [0, 7, 12, 22, 25.4, 25.5, 30, 34.3, 36, 38, 45, TOTAL], [0.9, 0.7, 0.5, 0.8, 0.2, 0.6, 0.4, 0.2, 0.9, 0.5, 0.5, 0.2])
place(m, pad((57, 64, 69, 72), 6.5, 1.2, 2.0), 0.3, 1.0)
place(m, thump(2.4, 40, 1) * 0.8, 0.3, 0.6)
# 7.3–12.3: sirli (tugma va ekran)
t0 = 7.4
while t0 < 12.2:
    place(m, thump(0.5, 48, 1.0), t0, 0.3)
    t0 += 1.2
place(m, pad((50, 57, 62, 65), 5.0, 0.8, 1.8), 7.4, 1.0)
for k, nn in enumerate((81, 84, 88, 93)):
    place(m, pluck(nn, 1.2, 0.1), 10.8 + k * 0.18, 1.0)
# 12.3–22.2: xaker tushuntiradi — o'ynoqi, ritmik
chords = ((57, 60, 64), (53, 57, 60), (55, 59, 62), (52, 55, 59))
t0, k = 12.3, 0
while t0 < 22.0:
    ch = chords[k % 4]
    for j, n in enumerate(ch):
        place(m, pluck(n + 12, 0.6, 0.1), t0 + j * 0.2, 1.0)
    place(m, thump(0.35, 55, 1.0), t0, 0.35)
    t0 += 1.2
    k += 1
# 22.3–25.3: riser to tugma bosilishigacha
tr = t_(1.9)
ris = (np.sin(2 * np.pi * np.cumsum(140 * 2 ** (tr / 1.9 * 2.4)) / SR) * (tr / 1.9) ** 2 * 0.3 + 0.35 * bp(noise(1.9), 600, 8000) * (tr / 1.9) ** 3)
place(m, ris, 22.5, 0.9)
t0 = 22.5
while t0 < 24.2:
    place(m, thump(0.4, 55, 1.0), t0, 0.35)
    t0 += 0.55
place(m, thump(2.2, 42, 1) * 1.3, 24.1, 1.0)
# 25.4–30.5: g'alaba — yorqin akkord va arpedjio
place(m, pad((60, 64, 67, 72), 5.0, 0.15, 1.6, 3500, 0.28), 25.4, 1.0)
for k, nn in enumerate((72, 76, 79, 84, 88, 91, 96)):
    place(m, pluck(nn, 1.0, 0.13), 25.5 + k * 0.11, 1.0)
t0, k = 26.2, 0
while t0 < 30.4:
    for j, nn in enumerate((72, 76, 79, 76)):
        place(m, pluck(nn, 0.5, 0.08), t0 + j * 0.15, 1.0)
    place(m, thump(0.3, 60, 1.0), t0, 0.3)
    t0 += 0.6
# 30.9–34.3: xursandchilik (bank oldida)
t0, k = 30.9, 0
while t0 < 34.2:
    for j, nn in enumerate((67, 72, 76, 79)):
        place(m, pluck(nn, 0.5, 0.09), t0 + j * 0.15, 1.0)
    t0 += 0.6
# 34.3: bo'g'iq tebranish — keskin tush
m[int(34.3 * SR) : int(37.9 * SR)] *= 0.55
t0 = 34.4
while t0 < 35.6:
    place(m, thump(0.4, 46, 1.0), t0, 0.35)
    t0 += 0.55
place(m, thump(2.4, 38, 1) * 1.2, 35.75, 1.0)
place(m, pad((45, 51, 52, 58), 2.4, 0.2, 1.4, 1200, 0.25), 35.7, 1.0)
# 37.9–45: "sarguzashtlar boshlanyapti" — qahramonlik+sir
place(m, pad((52, 59, 64, 67), 7.0, 0.8, 2.0, 2200, 0.24), 37.9, 1.0)
t0, k = 38.4, 0
while t0 < 44.8:
    place(m, thump(0.45, 50, 1.0), t0, 0.22 + 0.015 * k)
    t0 += 0.8
    k += 1
for k, nn in enumerate((64, 67, 71, 76)):
    place(m, pluck(nn, 1.4, 0.1), 41.3 + k * 0.25, 1.0)
# CTA: yumshoq
m[int(44.95 * SR) : int(45.4 * SR)] *= 0.3
m *= np.minimum(1, (TOTAL - T) * 2)
m = reverb(m, 2.2, 0.2)
m = np.tanh(m / np.max(np.abs(m)) * 1.5) / 1.1
os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)
save(os.path.join(ROOT, "assets", "music", "score.wav"), m, 0.9)
print("ok")
