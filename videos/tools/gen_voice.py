#!/usr/bin/env python3
"""lines.txt (har qatorda bitta gap, Lotin) -> assets/voice/sNN.mp3 (bitta doimiy MMS ovozi, pitch 0.90, tempo 1.2).
python3 -I tools/gen_voice.py scripts/lines.txt assets/voice"""
import os, re, subprocess, sys, tempfile
PITCH = os.environ.get("VOICE_PITCH", "0.90"); TEMPO = os.environ.get("VOICE_TEMPO", "1.2")  # standart ovoz: 0.90 / 1.2; yumshoq ovoz: VOICE_PITCH=1.14 VOICE_TEMPO=0.93
import numpy as np
from scipy.io import wavfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mms_tts
lines = [l.strip() for l in open(sys.argv[1], encoding="utf8") if l.strip()]
out = sys.argv[2]; os.makedirs(out, exist_ok=True)
tmp = tempfile.mkdtemp()
for n, txt in enumerate(lines, 1):
    txt = re.sub(r"[«»]", "", txt)
    parts = [p.strip() for p in re.split(r"(?<=[.!?:])\s+", txt) if p.strip()]
    chunks = []
    for p in parts:
        mms_tts.tts(p, tmp + "/p.wav"); sr, w = wavfile.read(tmp + "/p.wav"); chunks.append(w.astype(np.float32))
        chunks.append(np.zeros(int(sr * (0.35 if p[-1] in ".!?" else 0.2)), np.float32))
    wavfile.write(tmp + "/r.wav", 16000, np.concatenate(chunks[:-1]).astype(np.int16))
    dst = os.path.join(out, "s%02d.mp3" % n)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp + "/r.wav", "-af", "asetrate=16000*%s,aresample=44100,atempo=%s,highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=7" % (PITCH, TEMPO), "-ar", "44100", "-ac", "1", "-b:a", "128k", dst], check=True)
    print(n, dst)
