#!/usr/bin/env python3
"""scripts/lines.txt (Lotin subtitrlar = ovoz matni) + assets/voice/sNN.mp3 uzunliklari -> scripts/timings.json"""
import json, os, subprocess, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPS = [l.strip() for l in open(os.path.join(ROOT, "scripts", "lines.txt"), encoding="utf8") if l.strip()]
GAP, FIRST, TAIL, MAXC = 0.22, 0.35, 1.7, 24
EXTRA = {7: 0.5, 13: 0.2, 17: 0.3, 19: 0.65, 21: 0.12, 23: 0.75, 24: 0.45, 26: 0.6}
def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode().strip())
durs = [round(dur(os.path.join(ROOT, "assets", "voice", "s%02d.mp3" % (i + 1))), 3) for i in range(len(CAPS))]
starts, t = [], FIRST
for i, d in enumerate(durs, 1):
    starts.append(round(t, 2)); t += d + GAP + EXTRA.get(i, 0)
total = round(starts[-1] + durs[-1] + TAIL, 1)
def split(text):
    words = text.split(" "); n = max(1, math.ceil(len(text) / 21)); target = len(text) / n
    out, cur = [], ""
    for w in words:
        cand = (cur + " " + w).strip()
        if cur and len(out) < n - 1 and (len(cand) > target + 4 or len(cand) > MAXC): out.append(cur); cur = w
        else: cur = cand
    out.append(cur); return out
chunks = []
for i, text in enumerate(CAPS):
    parts = [text] if i == len(CAPS) - 1 else split(text)
    tot = sum(len(p) for p in parts)
    a, b = starts[i] + 0.03, starts[i] + durs[i] - 0.06; cum = 0
    for p in parts:
        s = a + (b - a) * cum / tot; cum += len(p); e = a + (b - a) * cum / tot
        chunks.append([round(s, 2), round(e, 2), p])
chunks[-1][1] = round(total - 0.72, 2)
json.dump({"starts": starts, "durs": durs, "total": total, "chunks": chunks}, open(os.path.join(ROOT, "scripts", "timings.json"), "w"), ensure_ascii=False, indent=1)
for i, (s, d) in enumerate(zip(starts, durs)): print(i + 1, s, round(s + d, 2))
print(total, len(chunks))
