#!/usr/bin/env python3
"""assets/voice/sNN.mp3 uzunliklari + kirill subtitrlar -> scripts/timings.json  (python3 -I scripts/make-timings.py)"""
import json, os, subprocess, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPS = [
 "Кеча ёпилаётган темир панжара остидан сўнгги сонияда чиқиб олишга улгурдим.",
 "Лекин ташқарига чиқиб, даҳшатга тушдим!",
 "Бутун Brookhaven шаҳри бир зумда бўм-бўш бўлиб қолган эди.",
 "На машиналар, на одамлар бор — худди ҳамма ғойиб бўлгандек!",
 "Хакер берган калитга яхшилаб қарасам, унда шаҳар банкининг белгиси бор экан.",
 "Ҳамма сирнинг жавоби ўша ерда яширинган!",
 "Мен югуриб банкка кирдим ва асосий сейфни топдим.",
 "Қўлим қалтираб, калитни қулфга солиб бурадим...",
 "...ва сейф очилганида ичида турган нарсани кўриб қотиб қолдим!",
 "У ерда нима бор эди?",
 "Эртага 5-қисмда кўрамиз!",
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
