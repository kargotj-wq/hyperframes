"""Original synthwave/tech music bed for the 30 s AI reel. Deterministic (seeded)."""
import numpy as np, wave, sys

SR = 44100
DUR = 30.0
N = int(SR * DUR)
BPM = 120.0
BEAT = 60.0 / BPM          # 0.5 s
OFF = 0.12                 # grid offset so a downbeat lands on 27.62 (finale burst)
rng = np.random.default_rng(7)
t_all = np.arange(N) / SR

def beat_t(b):
    return OFF + b * BEAT

def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)

def lp(x, cutoff):
    """one-pole lowpass; cutoff scalar or per-sample array"""
    c = np.broadcast_to(np.asarray(cutoff, dtype=float), x.shape)
    a = 1 - np.exp(-2 * np.pi * c / SR)
    y = np.empty_like(x)
    s = 0.0
    for i in range(len(x)):
        s += a[i] * (x[i] - s)
        y[i] = s
    return y

def lp2(x, cutoff):
    return lp(lp(x, cutoff), cutoff)

def saw(f, n, phase=0.0):
    ph = (phase + np.cumsum(np.full(n, f) if np.isscalar(f) else f) / SR) % 1.0
    return 2 * ph - 1

def env_adsr(n, a=0.005, d=0.1, s=0.6, r=0.1):
    e = np.ones(n) * s
    na, nd, nr = int(a * SR), int(d * SR), int(r * SR)
    na = max(1, min(na, n)); e[:na] = np.linspace(0, 1, na)
    nd = max(1, min(nd, n - na)); e[na:na + nd] = np.linspace(1, s, nd)
    nr = max(1, min(nr, n)); e[-nr:] *= np.linspace(1, 0, nr)
    return e

L = np.zeros(N); R = np.zeros(N)

def add(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N: return
    sig = sig[: N - i]
    gl = gain * np.cos((pan + 1) * np.pi / 4); gr = gain * np.sin((pan + 1) * np.pi / 4)
    L[i:i + len(sig)] += sig * gl * np.sqrt(2)
    R[i:i + len(sig)] += sig * gr * np.sqrt(2)

# ---------- instruments ----------
def kick(gain=1.0):
    n = int(0.45 * SR); t = np.arange(n) / SR
    f = 48 + 110 * np.exp(-t * 30)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * 7.5)
    s += 0.25 * np.exp(-t * 300) * rng.standard_normal(n) * 0.3
    return np.tanh(s * 1.6) * gain

def clap():
    n = int(0.3 * SR); t = np.arange(n) / SR
    nz = rng.standard_normal(n)
    e = np.exp(-t * 18) + 0.6 * np.exp(-((t - 0.012) % 0.011) * 400) * (t < 0.035)
    s = nz * e
    s = s - lp(s, 900)          # highpass
    return s * 0.5

def hat(open_=False):
    n = int((0.22 if open_ else 0.06) * SR); t = np.arange(n) / SR
    s = rng.standard_normal(n)
    s = s - lp2(s, 7000)
    return s * np.exp(-t * (14 if open_ else 70)) * 0.35

def tick():
    n = int(0.03 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 220) * 0.4

def bass_note(m, dur, cutoff=600):
    n = int(dur * SR); f = mtof(m)
    s = saw(f, n) * 0.6 + np.sin(2 * np.pi * f / 2 * np.arange(n) / SR) * 0.7
    s = lp(s, cutoff)
    return np.tanh(s * 1.4) * env_adsr(n, 0.004, 0.12, 0.7, 0.04)

def pad_chord(notes, dur, cutoff=1800, det=0.0035):
    n = int(dur * SR); s = np.zeros(n)
    for m in notes:
        f = mtof(m)
        for d in (-det, 0, det):
            s += saw(f * (1 + d), n, rng.random())
    s /= len(notes) * 3
    s = lp2(s, cutoff)
    return s * env_adsr(n, 0.25, 0.3, 0.85, 0.35)

def pluck(m, dur=0.22, cutoff=3500):
    n = int(dur * SR); t = np.arange(n) / SR
    f = mtof(m)
    s = saw(f, n) * 0.5 + saw(f * 1.006, n, 0.3) * 0.5
    s = lp(s, cutoff * np.exp(-t * 9) + 300)
    return s * np.exp(-t * 11)

def noise_riser(dur, f0=300, f1=9000):
    n = int(dur * SR); t = np.arange(n) / SR
    s = rng.standard_normal(n)
    cut = f0 * (f1 / f0) ** (t / dur)
    s = lp(s, cut) - lp(s, cut * 0.35)
    return s * (t / dur) ** 2

def sub_boom(dur=2.4):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 38 + 70 * np.exp(-t * 6)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.6)

# chord progression (A minor): Am  F  C  G   (one bar = 4 beats)
PROG = [
    (45, [57, 60, 64, 71]),   # Am(add9-ish: A C E B)
    (41, [57, 60, 65, 69]),   # F
    (48, [55, 60, 64, 67]),   # C
    (43, [55, 59, 62, 67]),   # G
]
def chord_at_beat(b):
    return PROG[int(b // 4) % 4]

# sidechain envelope (filled where kicks play)
duck = np.ones(N)
def add_duck(at, depth=0.65, rel=0.28):
    i = int(at * SR); n = int(rel * SR)
    if i >= N: return
    seg = 1 - depth * (1 - np.linspace(0, 1, min(n, N - i))) ** 2
    duck[i:i + len(seg)] = np.minimum(duck[i:i + len(seg)], seg)

# ================= ARRANGEMENT =================
# Hook 0 – 3.1 : tense pulse, glitch stutters
for k in range(0, 6):
    b = k * 1.0
    add(bass_note(33, 0.18, 380), beat_t(b) - OFF if k == 0 else beat_t(b), 0.55)
for k in range(12):
    add(tick(), beat_t(k * 0.5), 0.35, 0.3 if k % 2 else -0.3)
for at in (0.9, 1.55, 2.3):
    g = rng.standard_normal(int(0.09 * SR)); g = lp(g, 2500) * np.sign(np.sin(np.arange(len(g)) / SR * 2 * np.pi * 60))
    add(g * 0.25, at, 1.0, rng.uniform(-0.6, 0.6))
add(noise_riser(2.2, 400, 6000) * 0.35, 0.8)

# Problem 3.1 – 8.1 : half-time kick, clock ticks, dark drone
for b in range(6, 16):
    t0 = beat_t(b)
    if b % 2 == 0:
        add(kick(0.75), t0); add_duck(t0, 0.4)
    for s in range(4):
        add(tick(), t0 + s * BEAT / 4, 0.22 if s else 0.32, 0.4 if s % 2 else -0.4)
drone = pad_chord([45, 52, 57, 60], 5.2, 700)
add(drone * 0.55, 3.0)
for b in range(6, 16):
    add(bass_note(33, 0.42, 300), beat_t(b), 0.45)

# AI core 8.1 – 15.1 : pads open, arp enters, build
for bar in range(4, 7):           # beats 16..28  (8.12 – 14.12)
    b0 = bar * 4
    root, notes = chord_at_beat(b0)
    cut = 900 + (bar - 4) * 900
    add(pad_chord(notes, 4 * BEAT + 0.3, cut) * 0.6, beat_t(b0))
    add(bass_note(root - 12, 4 * BEAT - 0.05, 260) * 0.5, beat_t(b0))
ARP_PAT = [0, 2, 1, 3, 2, 1, 3, 2]
for s in range(16 * 2 * 3, 60 * 2):   # 16ths? use 8th-note arp from beat 24
    pass
for e in range(20 * 2, 30 * 2):   # 8th notes, beats 20–30
    b = e / 2
    _, notes = chord_at_beat(b)
    m = notes[ARP_PAT[e % 8]] + 12
    cut = 1200 + 3000 * (b - 20) / 10
    add(pluck(m, 0.2, cut), beat_t(b), 0.22, 0.35 if e % 2 else -0.35)
add(noise_riser(2.0, 300, 12000) * 0.5, beat_t(26))
# snare roll into the drop
for k in range(16):
    b = 26 + k * 0.25
    add(clap() * (0.15 + 0.5 * k / 16), beat_t(b), 1.0)

# DROP 15.12 – 23.12 : full groove (beats 30 – 46)
add(sub_boom(1.6) * 0.8, beat_t(30))
for b in range(30, 46):
    t0 = beat_t(b)
    add(kick(1.0), t0); add_duck(t0)
    if b % 2 == 1:
        add(clap(), t0, 0.9)
    add(hat(), t0 + BEAT / 2, 1.0, 0.25)
    add(hat(), t0 + BEAT / 4, 0.35, -0.25)
    add(hat(), t0 + 3 * BEAT / 4, 0.35, -0.25)
    root, notes = chord_at_beat(b)
    add(bass_note(root - 12, BEAT / 2 - 0.02, 900), t0 + BEAT / 2, 0.55)
    add(bass_note(root - 12, BEAT / 2 - 0.04, 500), t0, 0.35)
for bar in range(7, 12):
    b0 = bar * 4 + 2 if bar == 7 else bar * 4
    if b0 >= 46: break
    root, notes = chord_at_beat(b0)
    length = min(4 * BEAT, (46 - b0) * BEAT) + 0.25
    add(pad_chord([n + 12 for n in notes[1:]] + notes, length, 3200) * 0.55, beat_t(b0) if bar > 7 else beat_t(30))
for e in range(30 * 4, 46 * 4):   # 16th arp
    b = e / 4
    _, notes = chord_at_beat(b)
    m = notes[ARP_PAT[e % 8]] + 12 + (12 if (e // 8) % 2 else 0)
    add(pluck(m, 0.15, 4500), beat_t(b), 0.13, 0.5 if e % 2 else -0.5)

# Result 23.12 – 27.0 : lighter, bright (beats 46 – 54)
for bar_b0 in (46, 50):
    root, notes = chord_at_beat(bar_b0 + 2)   # C then G -> brighter
    add(pad_chord(notes + [notes[0] + 12], 4 * BEAT + 0.3, 2600) * 0.6, beat_t(bar_b0))
    add(bass_note(root - 12, 4 * BEAT - 0.1, 220) * 0.45, beat_t(bar_b0))
for e in range(46 * 2, 53 * 2):
    b = e / 2
    _, notes = chord_at_beat(b + 2)
    add(pluck(notes[ARP_PAT[e % 8]] + 24, 0.3, 5000), beat_t(b), 0.16, 0.4 if e % 2 else -0.4)
for b in range(46, 53):
    add(hat(), beat_t(b) + BEAT / 2, 0.6)
# swell into the finale
add(noise_riser(1.0, 500, 14000) * 0.45, 26.62)

# Finale 27.62 – 30 : big chord hit + long tail
FIN = [45, 52, 57, 60, 64, 71, 76]
fin = pad_chord(FIN, 2.38, 4200)
n = len(fin); fin *= np.linspace(1, 0.0, n) ** 1.4
add(fin * 0.9, 27.62)
add(sub_boom(2.38) * 0.9, 27.62)
add(kick(1.0), 27.62)
for k, m in enumerate([81, 76, 72, 69, 64]):
    add(pluck(m, 0.6, 6000), 27.62 + k * 0.125, 0.18, (-1) ** k * 0.5)

# ---------- mix ----------
L *= duck; R *= duck
# simple stereo reverb send (decaying noise IR via FFT convolution)
def reverb(x, secs=1.6, seed=1):
    r = np.random.default_rng(seed)
    n = int(secs * SR); t = np.arange(n) / SR
    ir = r.standard_normal(n) * np.exp(-t * 3.2)
    ir = lp(ir, 5000)
    m = len(x) + n
    nfft = 1 << (m - 1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)[: len(x)]
    return y
wetL = reverb(L, seed=1); wetR = reverb(R, seed=2)
L = L + 0.22 * wetL / (np.max(np.abs(wetL)) + 1e-9) * np.max(np.abs(L))
R = R + 0.22 * wetR / (np.max(np.abs(wetR)) + 1e-9) * np.max(np.abs(R))
# fade in/out
fi = int(0.02 * SR); L[:fi] *= np.linspace(0, 1, fi); R[:fi] *= np.linspace(0, 1, fi)
fo = int(0.6 * SR); L[-fo:] *= np.linspace(1, 0, fo); R[-fo:] *= np.linspace(1, 0, fo)
st = np.stack([L, R], 1)
st = np.tanh(st / (np.max(np.abs(st)) + 1e-9) * 1.3) / np.tanh(1.3) * 0.89
out = (st * 32767).astype(np.int16)
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
print("ok")
