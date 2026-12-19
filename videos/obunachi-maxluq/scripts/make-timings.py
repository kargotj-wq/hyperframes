#!/usr/bin/env python3
"""assets/voice/sNN.mp3 uzunliklari + LOTIN subtitrlar -> scripts/timings.json  (python3 -I scripts/make-timings.py)"""
import json, os, subprocess, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPS = [
 "Bu shaharda hamma obunachisini ko'paytirishga harakat qilardi.",
 "Chunki obunachisi kam bo'lgan odamlarni har kecha bir maxluq kelib, qorong'i o'rmonga olib ketardi.",
 "Mening ismim Oybek. Men bu shaharda anchadan beri yashayman.",
 "Kecha tunda eng yaqin do'stim Maksimni ham maxluq olib ketibdi.",
 "Ertalab uning uyidan faqat oyoq kiyimlari topildi.",
 "Har hafta shahar aholisi yig'ilib, yo'qolgan odamlarning suratlarini katta devorga ilib qo'yardi.",
 "Hamma o'z obunachisini ko'paytirish bilan band edi.",
 "Kecha maktabdagi qizlar chiqindixonadagi bir ziyofatga borgani haqida video olishdi.",
 "Va bu video ularga yuz ming obunachi olib keldi!",
 "Menda esa atigi o'nta obunachi bor edi.",
 "Shahardagi ayrim qariyalarning ham olti yuz yoki ming tadan obunachisi bor edi.",
 "Bir kuni shahar televizorida mening ismim e'lon qilindi.",
 "Men shahardagi eng kam obunachisi bor odamlardan biri edim.",
 "Maxluq kelishiga atigi uch soat vaqt qolgandi.",
 "Men obunachi yig'ish uchun hamma narsani qilib ko'rdim.",
 "Ko'chada raqsga tushdim, cho'chqalar bilan birga cho'mildim, hatto odamlar ustimdan kuladigan videolar ham oldim.",
 "Lekin bitta ham obunachi ortmadi.",
 "Vaqt tugadi, kech tushdi. Hamma uyiga qochib kirib, eshiklarini qulfladi. Men esa ko'chada yolg'iz qoldim.",
 "Birdan yer titray boshladi.",
 "Qarshimda oyoqlari uzun, boshi juda katta bo'lgan ulkan maxluq paydo bo'ldi.",
 "U meni ko'tarib, qorong'i o'rmon tomon yugurib ketdi.",
 "Ko'zimni ochganimda, katta g'or ichida edim. Qarshimda esa do'stim Maksim turardi.",
 "Maxluq g'orga kirib keldi. U Maksimni karavotga yotqizdi va menga bir parcha qog'oz uzatdi.",
 "Qog'ozda shunday yozilgan edi: «Bu yerdan qutulish uchun mingta obunachi yig'ishing kerak!»",
 "Men dahshatga tushdim, chunki menda atigi o'nta obunachi bor edi.",
 "Endi nima qilaman? Bu o'rmondan qanday qutulaman?",
 "Davomini bilish uchun obuna bo'ling!",
]
GAP, FIRST, TAIL, MAXC = 0.3, 0.3, 1.1, 34
def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode().strip())
durs = [round(dur(os.path.join(ROOT, "assets", "voice", "s%02d.mp3" % (i + 1))), 3) for i in range(len(CAPS))]
starts, t = [], FIRST
for d in durs:
    starts.append(round(t, 2)); t += d + GAP
total = round(starts[-1] + durs[-1] + TAIL + 3.2, 1)  # CTA: ovozdan keyin tugma+qo'ng'iroq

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
for i,(s,d) in enumerate(zip(starts,durs)): print(i+1, s, round(s+d,2))
print(total, len(chunks))
