"""Code-generated sound effects for the 15 s showreel.

Every sound is synthesised here from noise and simple oscillators (seeded), then placed on the
film's actions and mixed into one stereo track: assets/sfx/sfx.wav.
Run: python3 assets/sfx/build_sfx.py   (numpy only)
"""
import sys, wave, pathlib
import numpy as np

SR = 48000
DUR = 15.0
N = int(SR * DUR)
rng = np.random.default_rng(2026)
L = np.zeros(N)
R = np.zeros(N)


def tt(d):
    return np.arange(int(d * SR)) / SR


def lp(x, cut):
    """one-pole lowpass, cut may be scalar or per-sample"""
    c = np.broadcast_to(np.asarray(cut, float), x.shape)
    a = 1 - np.exp(-2 * np.pi * c / SR)
    y = np.empty_like(x)
    s = 0.0
    for i in range(len(x)):
        s += a[i] * (x[i] - s)
        y[i] = s
    return y


def bp(x, lo, hi):
    return lp(x, hi) - lp(x, lo)


def place(sig, at, gain=1.0, pan=0.0):
    i = int(round(at * SR))
    sig = sig[: max(0, N - i)]
    gl, gr = np.cos((pan + 1) * np.pi / 4) * np.sqrt(2), np.sin((pan + 1) * np.pi / 4) * np.sqrt(2)
    L[i : i + len(sig)] += sig * gain * gl
    R[i : i + len(sig)] += sig * gain * gr


# ---------------- the sound palette ----------------
def thump(f0=150, f1=45, d=0.45, decay=9):
    t = tt(d)
    f = f1 + (f0 - f1) * np.exp(-t * 28)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * decay)
    return np.tanh(s * 1.8)


def click(d=0.02, tone=5200):
    t = tt(d)
    n = rng.standard_normal(len(t))
    return bp(n, tone * 0.5, tone * 1.6) * np.exp(-t * 260) * 2.2


def tick(f=2600, d=0.035):
    t = tt(d)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 180) * 0.8


def swish(d=0.32, f0=600, f1=5000, shape=1.0):
    """air moving: band of noise sweeping, amplitude arch"""
    t = tt(d)
    n = rng.standard_normal(len(t))
    cut = f0 * (f1 / f0) ** ((t / d) ** shape)
    s = lp(n, cut) - lp(n, cut * 0.3)
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.6
    return s * env * 2.4


def whoosh_in(d=0.45, f0=300, f1=7000):
    """accelerating zoom-through: rises and cuts off at its end"""
    t = tt(d)
    n = rng.standard_normal(len(t))
    k = t / d
    s = bp(n, f0 * (f1 / f0) ** (k ** 2) * 0.35, f0 * (f1 / f0) ** (k ** 2))
    env = k ** 2.4 * (1 - np.clip((k - 0.96) / 0.04, 0, 1))
    return s * env * 3.2


def pop(f0=900, f1=260, d=0.12):
    t = tt(d)
    f = f1 + (f0 - f1) * np.exp(-t * 60)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 34) * 0.9


def boing(d=0.5):
    """the squash: a low body that wobbles like the elastic ease"""
    t = tt(d)
    f = 120 + 70 * np.exp(-t * 6) * np.cos(2 * np.pi * 7.5 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6) * 0.9


def scribble(d=0.6):
    """a pen drawing the curve: grainy band noise with stroke-rate flutter"""
    t = tt(d)
    n = rng.standard_normal(len(t))
    s = bp(n, 1800, 6500)
    flutter = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 13 * t))
    env = np.sin(np.pi * t / d) ** 0.7
    return s * flutter * env * 1.1


def rumble(d=1.5):
    t = tt(d)
    n = rng.standard_normal(len(t))
    s = lp(lp(n, 140), 140) * 14
    env = np.sin(np.pi * t / d) ** 1.2
    return s * env


def shimmer(d=1.5):
    t = tt(d)
    n = rng.standard_normal(len(t))
    s = bp(n, 6000, 12000)
    am = 0.5 + 0.5 * np.sin(2 * np.pi * (9 + 6 * t) * t)
    env = np.minimum(1, t / 0.2) * np.minimum(1, (d - t) / 0.3)
    return s * am * env * 0.8


def riser(d=1.45):
    t = tt(d)
    n = rng.standard_normal(len(t))
    k = t / d
    cut = 400 * (14000 / 400) ** k
    s = lp(n, cut) - lp(n, cut * 0.4)
    return s * (k ** 2.2) * 2.2


def kick(d=0.32):
    return thump(120, 48, d, 12) * 0.8


def snap(d=0.18):
    t = tt(d)
    n = rng.standard_normal(len(t))
    s = bp(n, 1200, 7000) * (np.exp(-t * 30) + 0.5 * np.exp(-((t - 0.01) ** 2) / 1e-5))
    return s * 1.5


def impact(d=2.0):
    t = tt(d)
    body = thump(110, 34, d, 2.2) * 1.1
    n = rng.standard_normal(len(t))
    crack = bp(n, 900, 9000) * np.exp(-t * 26) * 2.2
    air = lp(n, 2500) * np.exp(-t * 3.5) * 0.6
    return np.tanh((body + crack + air) * 1.2)


# sounds of different lengths layer by padding the shorter one
class Sig(np.ndarray):
    def __add__(self, o):
        a, b = np.asarray(self), np.asarray(o)
        if a.shape == b.shape or b.ndim == 0:
            return (a + b).view(Sig)
        out = np.zeros(max(len(a), len(b)))
        out[: len(a)] += a
        out[: len(b)] += b
        return out.view(Sig)

    __radd__ = __add__


def _wrap(fn):
    return lambda *a, **k: np.asarray(fn(*a, **k)).view(Sig)


for _n in ["thump", "click", "tick", "swish", "whoosh_in", "pop", "boing", "scribble", "rumble", "shimmer", "riser", "kick", "snap", "impact"]:
    globals()[_n] = _wrap(globals()[_n])

# ---------------- placement (seconds, on the picture) ----------------
F = 1 / 30  # sound lands one frame after its picture

# TYPE
place(thump(170, 50, 0.5, 8) + click(), 0.0, 0.9)
for i, at in enumerate([0.18, 0.205, 0.23]):
    place(swish(0.3, 900 + 300 * i, 6000), at + F, 0.35, (-0.6, 0.6, 0.0)[i])
place(swish(0.22, 4000, 900, 0.7), 0.62 + F, 0.4)
place(swish(0.42, 2500, 300), 0.92 + F, 0.45, 0.2)          # letters drop
place(whoosh_in(0.42, 250, 6000), 1.1, 0.7)                   # dive through the O
place(thump(140, 40, 0.5, 7), 1.52, 0.85)                     # orange world

# SHAPE
place(pop(1100, 300), 1.55 + F, 0.8)
place(boing(), 2.05 + F, 0.8)
ticks = sorted(set(round(1.5 + 1.06 + d * 0.045, 3) for d in [0, 0.5, 1.12, 1.5, 1.8, 2.06, 2.5, 2.92, 3.04, 3.35]))
for k, at in enumerate(ticks):
    place(tick(2200 + 180 * (k % 4)), at + F, 0.35, -0.5 + k * 0.1)
for r in range(7):
    place(click(0.02, 3800), 1.5 + 1.42 + r * 0.03 + F, 0.4, (r - 3) * 0.12)
place(whoosh_in(0.38, 300, 5000), 1.5 + 1.68, 0.6)
place(thump(120, 38, 0.45, 9), 3.56, 0.8)                     # black world

# EASE
place(scribble(0.6), 3.55 + 0.18 + F, 0.5, -0.2)
place(pop(1400, 500, 0.09), 3.55 + 0.55 + F, 0.5)
place(swish(0.8, 500, 3000, 0.4), 3.55 + 0.7, 0.25, 0.3)     # dot ride: fast then settling
place(whoosh_in(0.32, 500, 9000), 3.55 + 1.55, 0.65, 0.5)    # whip off right

# RHYTHM  (cut on every beat)
place(kick() + snap() * 0.6, 5.5 + F, 0.95)
place(swish(0.25, 1500, 5000), 5.5 + 0.08, 0.25, -0.4)
place(kick() + click(0.03, 3000), 6.0 + F, 0.9)
place(swish(0.3, 600, 4000), 6.0, 0.25)
place(kick() + snap() * 0.8, 6.5 + F, 0.95)
place(swish(0.26, 4000, 800), 6.5, 0.35, -0.6)
place(swish(0.26, 4000, 800), 6.55, 0.35, 0.6)
place(kick(), 7.0 + F, 0.9)
for k, at in enumerate([7.06, 7.15, 7.24]):
    place(tick(1800 + 400 * k, 0.03), at + F, 0.5)
place(pop(500, 160, 0.15), 7.24 + 0.06, 0.6)
place(swish(0.2, 6000, 1500, 0.6), 7.36, 0.4)                # FEEL collapses

# DEPTH
place(thump(90, 40, 0.55, 6), 7.55 + F, 0.7)
place(rumble(1.5), 7.62, 0.7)
place(swish(1.5, 300, 1600, 0.5), 7.62, 0.18, 0.3)
place(whoosh_in(0.42, 200, 5000), 7.55 + 1.6, 0.7)
place(thump(130, 42, 0.45, 8), 9.57, 0.8)                     # orange world

# SYSTEMS
place(shimmer(1.4), 9.6, 0.4, 0.2)
place(swish(0.55, 3000, 400), 9.55 + 1.3, 0.5)               # ripple wipe

# a soft kick keeps the grid from 7.5 to 11.5
for b in range(15, 23):
    place(kick(0.25), b * 0.5 + F, 0.35)

# MONTAGE: one hit per cut, alternating, then silence and a riser into the impact
cuts = [0, 0.18, 0.34, 0.48, 0.6, 0.7, 0.79, 0.87]
for k, c in enumerate(cuts):
    s = (kick(0.2) * 0.8 + click(0.02, 4500)) if k % 2 == 0 else (snap(0.12) + tick(3000, 0.03))
    place(s, 11.55 + c + F, 0.75, (-0.3, 0.3)[k % 2])
place(riser(1.15), 11.55, 0.55)

# END
E = 12.7
place(impact(2.3), E + F, 1.0)
place(thump(160, 60, 0.3, 14), E + 0.05 + F, 0.5)
place(thump(170, 60, 0.3, 14), E + 0.11 + F, 0.5)
place(thump(120, 40, 0.5, 9) + click(0.03, 2500), E + 0.18 + F, 0.75)
place(tick(2400, 0.05), E + 0.3 + F, 0.3)

# ---------------- master ----------------
st = np.stack([L, R], 1)
fo = int(0.3 * SR)
st[-fo:] *= np.linspace(1, 0, fo)[:, None]
st = np.tanh(st * 0.9) / np.tanh(0.9)
st *= 0.89 / max(1e-9, np.max(np.abs(st)))
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).with_name("sfx.wav"))
with wave.open(str(out), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print("wrote", out)
