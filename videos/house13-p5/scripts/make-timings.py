#!/usr/bin/env python3
"""assets/voice/sNN.mp3 uzunliklari + kirill subtitrlar -> scripts/timings.json  (python3 -I scripts/make-timings.py)"""
import json, os, subprocess, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPS = [
 "Ниҳоят, беш кун давом этган 13-уй сирининг охирига етдим.",
 "Сейф ичида катта яшил тугма ва экран бор эди!",
 "Экранда ўша хакер пайдо бўлди ва ҳаммасини тушунтирди:",
 "бу шаҳарни қутқариш учун ўтказилган махсус синов экан ва мен ундан ўтдим!",
 "Мен ўйлаб ўтирмай яшил тугмани босдим.",
 "Шу заҳоти қизил осмон йўқолиб, бутун Brookhaven яна ўз ҳолига қайтди!",
 "Ҳаммаси тугади деб хурсанд бўлгандим, лекин телефонимга яна бир сирли хабар келди...",
 "Кўринишидан, саргузаштлар энди бошланяпти!",
 "Агар 2-мавсумни хоҳласангиз, лайк босинг ва изоҳда ёзинг!",
 "Кейинги қисмини кўрмоқчи бўлсангиз, менга обуна бўлинг!",
]
GAP, FIRST, TAIL, MAXC = 0.35, 0.3, 1.1, 34
def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode().strip())
durs = [round(dur(os.path.join(ROOT, "assets", "voice", "s%02d.mp3" % (i + 1))), 3) for i in range(len(CAPS))]
starts, t = [], FIRST
for d in durs:
    starts.append(round(t, 2)); t += d + GAP
total = round(starts[-1] + durs[-1] + TAIL, 1)

def split(text):
    words = text.split(" ")
    n = max(1, math.ceil(len(text) / 30))
    target = len(text) / n
    out, cur = [], ""
    for w in words:
        cand = (cur + " " + w).strip()
        if cur and len(out) < n - 1 and (len(cand) > target + 4 or len(cand) > MAXC):
            out.append(cur); cur = w
        else:
            cur = cand
    out.append(cur)
    return out

chunks = []
for i, text in enumerate(CAPS):
    parts = split(text)
    tot = sum(len(p) for p in parts)
    a, b = starts[i] + 0.03, starts[i] + durs[i] - 0.06
    cum = 0
    for p in parts:
        s = a + (b - a) * cum / tot
        cum += len(p)
        e = a + (b - a) * cum / tot
        chunks.append([round(s, 2), round(e, 2), p])
json.dump({"starts": starts, "durs": durs, "total": total, "chunks": chunks}, open(os.path.join(ROOT, "scripts", "timings.json"), "w"), ensure_ascii=False, indent=1)
print(starts, total, len(chunks))
