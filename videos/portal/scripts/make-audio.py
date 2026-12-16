#!/usr/bin/env python3
"""Portal epizodi uchun musiqa va maxsus SFX — numpy bilan sintez (deterministik, tarmoqsiz).
Ishga tushirish:  python3 -I scripts/make-audio.py
Natija: assets/music/score.wav (45 s) va assets/sfx/{rumble,creak,thud,zap,hum}.wav
"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(20261216)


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


def kick(dur=0.5):
    t = t_(dur)
    f = 40 + 110 * np.exp(-t * 28)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    y += 0.25 * lp(rng.standard_normal(len(t)), 900) * np.exp(-t * 60)
    return y


def boom(dur=3.2):
    t = t_(dur)
    f = 32 + 70 * np.exp(-t * 6)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.3)
    n = lp(rng.standard_normal(len(t)), 700) * np.exp(-t * 2.2)
    return reverb(y + 0.5 * n, 2.0, 0.3)


def snare(dur=0.35):
    t = t_(dur)
    n = hp(rng.standard_normal(len(t)), 1500) * np.exp(-t * 18)
    return n + 0.4 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30)


def pluck(f, dur=0.9):
    t = t_(dur)
    y = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) + 0.12 * np.sin(2 * np.pi * 3 * f * t)) * np.exp(-t * 5)
    return y


def riser(dur, f0=200, f1=6000):
    t = t_(dur)
    n = rng.standard_normal(len(t))
    out = np.zeros_like(t)
    chunks = 40
    step = len(t) // chunks
    for i in range(chunks):
        c0 = f0 * (f1 / f0) ** (i / chunks)
        seg = n[i * step : (i + 1) * step]
        out[i * step : (i + 1) * step] = bp(seg, c0, min(c0 * 1.8, SR / 2 - 100))
    out *= (t / dur) ** 2.0
    return out / max(np.max(np.abs(out)), 1e-9)


def heartbeat():
    t = t_(0.5)
    a = np.sin(2 * np.pi * 52 * t) * np.exp(-t * 14)
    b = np.zeros_like(t)
    j = int(0.17 * SR)
    b[j:] = np.sin(2 * np.pi * 46 * t[: len(t) - j]) * np.exp(-t[: len(t) - j] * 16) * 0.7
    return a + b


# ---------------------------------------------------------------- SCORE
DUR = 45.0
N = int(DUR * SR)
mix = np.zeros(N)
BPM = 92
beat = 60.0 / BPM

# 1) Drone (D1 + A1 + D2), 0.0–42.4, sekin yorug'lik o'zgarishi bilan
drone = np.zeros(N)
for note, g in ((26, 1.0), (33, 0.55), (38, 0.4)):
    d = saw(hz(note), DUR, detune=(-7, 0, 6)) * g
    drone += d
drone = lp(drone, 380)
lfo = 0.75 + 0.25 * np.sin(2 * np.pi * t_(DUR) / 9.0)
swell = np.interp(t_(DUR), [0, 2, 12, 22, 35, 41.9, 42.4], [0, 0.55, 0.7, 0.85, 1.25, 1.4, 0.0])
drone *= lfo * swell
place(mix, drone, 0, 0.55)

# 2) Ochilish zarbasi (0.2 s yorug'lik) va 2.4 s ikkinchi chaqnash
place(mix, boom(), 0.2, 1.0)
place(mix, riser(2.2, 300, 5000), 0.2, 0.28)
place(mix, boom(2.6), 2.4, 0.8)

# 3) Bass puls 3–42 (har chorak), tonalligi D / Eb (frigiy)
bar = 4 * beat
pattern = [26, 26, 27, 26]  # D1 D1 Eb1 D1
t0 = 3.0
k = 0
while t0 < 42.2:
    note = pattern[k % 4] + 12
    dur = beat * 0.9
    x = lp(saw(hz(note), dur, (-6, 6)), 420 + 700 * min(1, (t0 - 3) / 30)) * adsr(int(dur * SR), 0.004, 0.08, 0.5, 0.12)
    g = 0.5 if t0 < 12 else 0.62
    if t0 > 22:
        g = 0.75
    place(mix, x, t0, g)
    t0 += beat
    k += 1

# 4) Kick / snare — 12 dan boshlab asta, 22–42 to'liq
kk = kick()
sn = snare()
t0 = 12.0
i = 0
while t0 < 42.0:
    if t0 < 22:
        if i % 4 == 0:
            place(mix, kk, t0, 0.35)
    else:
        place(mix, kk, t0, 0.55 if i % 2 == 0 else 0.0)
        if i % 4 == 2:
            place(mix, sn, t0, 0.35)
    t0 += beat
    i += 1
# 35 dan keyin sakkizlik kick
t0 = 35.0
while t0 < 41.9:
    place(mix, kk, t0 + beat / 2, 0.38)
    t0 += beat

# 5) Pad akkordlari (Dm – Bb – Gm – A), 12–42, ikki taktdan
chords = [(50, 53, 57), (46, 50, 53), (43, 46, 50), (45, 49, 52)]
t0 = 12.0
ci = 0
pad = np.zeros(N)
while t0 < 42.4:
    L = bar * 2
    x = np.zeros(int((L + 1.5) * SR))
    for n_ in chords[ci % 4]:
        x += saw(hz(n_ + 12), L + 1.5, (-9, 0, 8))
    x = lp(x, 1400 + 1800 * min(1, (t0 - 12) / 26))
    x *= adsr(len(x), 1.2, 0.2, 0.9, 1.5)
    place(pad, x, t0, 0.14)
    t0 += L
    ci += 1
pad = reverb(pad, 3.2, 0.45)
place(mix, pad, 0, 0.9)

# 6) Pluck arpeggio: 12–35 (g'alati, sehrli) — D F A Bb
arp = np.zeros(N)
notes = [62, 65, 69, 70, 69, 65, 62, 58]
t0 = 12.0
i = 0
while t0 < 35.0:
    f = hz(notes[i % len(notes)] + (12 if (t0 > 22 and i % 2) else 0))
    place(arp, pluck(f), t0, 0.22 if t0 < 22 else 0.3)
    t0 += beat / 2
    i += 1
arp = reverb(arp, 2.2, 0.4)
place(mix, arp, 0, 0.8)

# 7) 3–12: g'alati ikki notali motiv (D–Eb), uzoq
motif = np.zeros(N)
t0 = 3.0
while t0 < 12.0:
    place(motif, pluck(hz(74), 1.4), t0, 0.2)
    place(motif, pluck(hz(75), 1.4), t0 + beat * 1.5, 0.16)
    t0 += bar
motif = reverb(motif, 2.8, 0.5)
place(mix, motif, 0, 0.8)

# 8) Riser 22–35 va 35–42 (Shadow chiqishi)
place(mix, riser(13.0, 150, 7000), 22.0, 0.34)
place(mix, riser(6.9, 400, 9000), 35.0, 0.3)

# 9) Xor-pad (yuqori) 22–42: vibrato bilan
choir = np.zeros(N)
L = 20.4
x = np.zeros(int(L * SR))
tt = t_(L)
for n_, g in ((74, 1.0), (77, 0.7), (81, 0.6), (86, 0.4)):
    vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * tt + n_)
    ph = np.cumsum(hz(n_) * vib) / SR
    x += g * (np.sin(2 * np.pi * ph) + 0.4 * np.sin(4 * np.pi * ph))
x = lp(x, 3200) * adsr(len(x), 6.0, 0.1, 1.0, 0.1) * 0.12
place(choir, x, 22.0, 1.0)
choir = reverb(choir, 3.5, 0.5)
place(mix, choir, 0, 0.9)

# 10) 42.0 — Shadow zarbasi, 42.4 — SUKUT (ekran qorayadi)
place(mix, boom(2.4), 41.95, 1.1)
mix[int(42.4 * SR) : int(42.4 * SR) + int(0.06 * SR)] *= np.linspace(1, 0, int(0.06 * SR))
# zarba dumi 42.4 dan keyin kesiladi
mix[int(42.46 * SR) :] = 0

# 11) 42.5–45: yurak urishi + ko'zlar paydo bo'lganda yuqori shamol
hb = heartbeat()
for tb in (42.85, 43.55, 44.15, 44.65):
    place(mix, hb, tb, 0.95)
shim = riser(1.9, 800, 8000) * 0.0
eyes = np.zeros(N)
x = saw(hz(86), 1.9, (-15, 0, 12)) * adsr(int(1.9 * SR), 0.4, 0.2, 0.8, 0.05)
x = lp(x, 3000)
place(eyes, x, 43.05, 0.1)
x2 = (saw(hz(38), 2.0, (-8, 0, 8)) + saw(hz(45), 2.0, (-8, 8))) * adsr(int(2.0 * SR), 0.5, 0.2, 0.9, 0.04)
place(eyes, lp(x2, 500), 43.0, 0.55)
place(mix, reverb(eyes, 1.4, 0.35), 0, 1.0)
# yakuniy kesuvchi "sting" — oxirgi 0.35 s
st = np.zeros(int(0.5 * SR))
for n_ in (50, 51, 57, 63):
    st += saw(hz(n_), 0.5, (-12, 0, 12))
st = lp(st, 2500) * adsr(len(st), 0.01, 0.1, 0.8, 0.05)
place(mix, st, 44.62, 0.35)

# Master: yumshoq cheklash, 45.0 da keskin tugash (loop emas, cliffhanger)
mix = np.tanh(mix * 0.85) / np.tanh(0.85)
peak = np.max(np.abs(mix))
mix = mix / peak * 0.89
mix[-int(0.01 * SR) :] *= np.linspace(1, 0, int(0.01 * SR))
os.makedirs(f"{ROOT}/assets/music", exist_ok=True)
wavfile.write(f"{ROOT}/assets/music/score.wav", SR, (mix * 32767).astype(np.int16))

# ---------------------------------------------------------------- SFX
def save(name, x, gain=0.89):
    x = x / max(np.max(np.abs(x)), 1e-9) * gain
    x[-int(0.01 * SR) :] *= np.linspace(1, 0, int(0.01 * SR))
    wavfile.write(f"{ROOT}/assets/sfx/{name}.wav", SR, (x * 32767).astype(np.int16))


# rumble: yer qimirlashi, 6 s
t = t_(6.0)
r = lp(rng.standard_normal(len(t)), 120) * (0.6 + 0.4 * np.sin(2 * np.pi * 7.5 * t))
r += 0.5 * lp(rng.standard_normal(len(t)), 300) * (0.5 + 0.5 * np.sin(2 * np.pi * 3.1 * t))
r *= np.minimum(1, t / 0.6) * np.minimum(1, (6.0 - t) / 1.2)
save("rumble", r)

# creak: eshik g'ichirlashi, 3 s
t = t_(3.0)
f = 220 + 90 * np.sin(2 * np.pi * 0.7 * t) + 60 * np.sin(2 * np.pi * 5.0 * t) + 140 * t
c = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.6 * np.sin(4 * np.pi * np.cumsum(f * 1.003) / SR)
c = bp(c, 250, 2400) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * t) ** 2)
c *= np.minimum(1, t / 0.2) * np.minimum(1, (3.0 - t) / 0.5)
save("creak", c)

# thud: bitta yurak urishi / og'ir qadam
save("thud", heartbeat())

# zap: elektr chaqnashi
t = t_(1.0)
z = hp(rng.standard_normal(len(t)), 1800) * np.exp(-t * 5) * (rng.random(len(t)) > 0.55)
z += 0.6 * np.sin(2 * np.pi * (900 + 3500 * np.exp(-t * 9)) * t) * np.exp(-t * 7)
save("zap", z)

# hum: gologramma shovqini, 8 s halqa
t = t_(8.0)
h = np.sin(2 * np.pi * 110 * t) + 0.5 * np.sin(2 * np.pi * 220.7 * t) + 0.25 * np.sin(2 * np.pi * 441.9 * t)
h *= 0.6 + 0.4 * np.sin(2 * np.pi * 6 * t)
h *= np.minimum(1, t / 0.5) * np.minimum(1, (8.0 - t) / 0.5)
save("hum", lp(h, 2200), 0.6)
print("ok")
