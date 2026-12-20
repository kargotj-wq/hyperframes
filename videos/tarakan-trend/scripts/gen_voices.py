#!/usr/bin/env python3
"""lines.txt + speakers.txt -> assets/voice/sNN.mp3 (har personaj uchun o'z MMS ovozi: pitch/tempo/effekt).
MMS_DIR=<mms papka>/ python3 -I scripts/gen_voices.py"""
import os, re, subprocess, sys, tempfile
import numpy as np
from scipy.io import wavfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "..", "tools"))
import mms_tts
PROF = {  # (pitch, tempo, qo'shimcha filtr, loudnorm I)
    "N": (1.03, 1.10, "", -16),                                   # hikoyachi (Oybek)
    "G": (1.36, 0.84, "tremolo=f=6:d=0.33", -16),                 # buvi
    "P": (0.84, 1.30, "", -16),                                   # Patrik
    "W": (1.30, 0.90, "aecho=0.8:0.62:150:0.3,lowpass=f=3600", -20),  # uzoqdagi ayol
    "C": (1.75, 0.72, "", -16),                                   # tarakan
    "S": (1.58, 0.80, "vibrato=f=7:d=0.6,acompressor=threshold=0.05:ratio=6", -14),  # qichqiriq
}
LAYER = {"R": [(0.93, 1.06), (1.21, 1.06)]}  # robot-olomon: ikki ovoz qo'shiladi
FX_R = "tremolo=f=16:d=0.35,aecho=0.85:0.7:24:0.35"


def build(src, dst, s):
    if s in LAYER:
        a, b = LAYER[s]
        fc = ("[0:a]asplit=2[x][y];"
              "[x]asetrate=16000*%s,aresample=44100,atempo=%s[a];"
              "[y]asetrate=16000*%s,aresample=44100,atempo=%s[b];"
              "[a][b]amix=inputs=2:normalize=0,%s,highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=7[o]"
              % (a[0], a[1], b[0], b[1], FX_R))
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-filter_complex", fc, "-map", "[o]"]
    else:
        pi, te, fx, ln = PROF[s]
        af = "asetrate=16000*%s,aresample=44100,atempo=%s,highpass=f=70%s,loudnorm=I=%s:TP=-1.5:LRA=7" % (
            pi, te, ("," + fx) if fx else "", ln)
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", af]
    subprocess.run(cmd + ["-ar", "44100", "-ac", "1", "-b:a", "128k", dst], check=True)


lines = [l.strip() for l in open(os.path.join(ROOT, "scripts", "lines.txt"), encoding="utf8") if l.strip()]
spk = [l.strip() for l in open(os.path.join(ROOT, "scripts", "speakers.txt")) if l.strip()]
assert len(lines) == len(spk), (len(lines), len(spk))
out = os.path.join(ROOT, "assets", "voice"); os.makedirs(out, exist_ok=True)
tmp = tempfile.mkdtemp()
ONLY = {int(x) for x in sys.argv[1:]}
for n, (txt, s) in enumerate(zip(lines, spk), 1):
    txt = re.sub(r"[«»]", "", txt)
    parts = [p.strip() for p in re.split(r"(?<=[.!?:])\s+", txt) if p.strip()]
    chunks = []
    for p in parts:
        mms_tts.tts(p, tmp + "/p.wav"); sr, w = wavfile.read(tmp + "/p.wav"); chunks.append(w.astype(np.float32))
        chunks.append(np.zeros(int(sr * (0.3 if p[-1] in ".!?" else 0.18)), np.float32))
    wavfile.write(tmp + "/r.wav", 16000, np.concatenate(chunks[:-1]).astype(np.int16))
    dst = os.path.join(out, "s%02d.mp3" % n)
    if ONLY and n not in ONLY: continue
    build(tmp + "/r.wav", dst, s)
    print(n, s, dst)
