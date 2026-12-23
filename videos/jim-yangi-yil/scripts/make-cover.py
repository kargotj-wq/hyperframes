#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Muqova (thumbnail) yasaydi — videoning o'z CSS'i bilan, 1080x1920.
   covers/cover1.html, cover2.html, cover3.html hosil bo'ladi."""
import io, os, pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent
OUT  = HERE / "covers"
OUT.mkdir(exist_ok=True)

p1 = io.open(HERE / "scripts/parts/p1_css.txt", encoding="utf-8").read().splitlines()
p2 = io.open(HERE / "scripts/parts/p2_css_markup.txt", encoding="utf-8").read().splitlines()
CSS = "\n".join(p1[2:]) + "\n" + "\n".join(p2[:137])

EXTRA = """
  @font-face { font-family: Mont; font-weight: 900; font-style: normal; font-display: block;
    src: url("../assets/fonts/montserrat-latin-900-normal.woff2") format("woff2"); }
  html, body { margin: 0; padding: 0; background: #000; }
  body { width: 1080px; height: 1920px; overflow: hidden; position: relative; }
  #root { position: absolute; inset: 0; overflow: hidden; }
  #root div { position: absolute; }
  .tx { position: absolute; font-family: Mont, system-ui, sans-serif; font-weight: 900;
    text-align: center; width: 100%; left: 0; letter-spacing: -2px; line-height: .92;
    -webkit-font-smoothing: antialiased; }
  .kick { position: absolute; width: 100%; left: 0; text-align: center;
    font-family: Mont, system-ui, sans-serif; font-weight: 900; letter-spacing: 9px; }
  .ring { position: absolute; border-radius: 50%; }
  .spk2 { position: absolute; border-radius: 50%; background: #fff6d2; }
  .grad { position: absolute; left: 0; width: 100%; }
"""

FACEPARTS = [("br l","brl"),("br r","brr"),("ey l","eyl"),("ey r","eyr"),("eyw l","ewl"),
             ("eyw r","ewr"),("pu l","pul"),("pu r","pur"),("arc l","arl"),("arc r","arr"),
             ("sml","sml"),("frn","frn"),("flt","flt"),("oh","oh"),("grm","grm"),("tng","tng")]
EXPR = {
    "worry": ("brl brr ewl ewr pul pur frn", -24, -4),
    "happy": ("eyl eyr sml",                   0,   0),
    "bliss": ("arl arr sml",                   0,   0),
    "shock": ("brl brr ewl ewr pul pur oh",  -17, -20),
    "proud": ("brl brr eyl eyr sml",         -14,  26),
}

def face(name):
    on, k, by = EXPR[name]
    on = set(on.split())
    out = ['<div class="fc">']
    for cls, key in FACEPARTS:
        if key not in on:
            out.append('<div class="%s" style="opacity:0"></div>' % cls); continue
        st = ""
        if key == "brl": st = "transform:rotate(%ddeg) translateY(%dpx)" % (k, by)
        if key == "brr": st = "transform:rotate(%ddeg) translateY(%dpx)" % (-k, by)
        out.append('<div class="%s" style="%s"></div>' % (cls, st))
    out.append("</div>")
    return "".join(out)

def noob(x, baseY, sc, expr, al=0, ar=0, z=20):
    """x = markaz, baseY = oyoq ostidagi chiziq."""
    return ('<div class="nb" style="left:%dpx;top:%dpx;width:340px;height:906px;z-index:%d;'
            'transform:scale(%s);transform-origin:50%% 100%%">'
            '<div class="shadow"></div>'
            '<div class="leg l pc gr"></div><div class="leg r pc gr"></div>'
            '<div class="arm l pc yl" style="transform:rotate(%ddeg)"></div>'
            '<div class="arm r pc yl" style="transform:rotate(%ddeg)"></div>'
            '<div class="torso pc bu"></div>'
            '<div class="head pc yl">%s</div></div>'
            % (x - 170, baseY - 906, z, sc, al, ar, face(expr)))

def clock(cx, cy, d, hh_deg, mh_deg, z=20):
    hh_h, mh_h = round(d * .23), round(d * .39)
    return ('<div class="clk" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;z-index:%d">'
            '<div style="position:absolute;left:%dpx;top:%dpx;width:22px;height:%dpx;'
            'background:#2b2f35;border-radius:11px;transform-origin:50%% 100%%;'
            'transform:rotate(%sdeg)"></div>'
            '<div style="position:absolute;left:%dpx;top:%dpx;width:12px;height:%dpx;'
            'background:#2b2f35;border-radius:6px;transform-origin:50%% 100%%;'
            'transform:rotate(%sdeg)"></div><u></u></div>'
            % (cx - d // 2, cy - d // 2, d, d, z,
               d // 2 - 11, d // 2 - hh_h, hh_h, hh_deg,
               d // 2 - 6,  d // 2 - mh_h, mh_h, mh_deg))

def page(body, title):
    return ("<!doctype html><html><head><meta charset=\"utf-8\"><title>%s</title>"
            "<style>%s%s</style></head><body><div id=\"root\">%s"
            "<div id=\"vig\"></div></div></body></html>" % (title, CSS, EXTRA, body))

# ============================================================ 1 — QAYSI BIRI?
b = ['<div class="behind" style="position:absolute;inset:0"></div>']
for x, y, w, h in [(-120, 1180, 760, 700), (520, 1280, 820, 760), (-60, 180, 640, 620),
                   (640, 60, 700, 640), (240, 700, 620, 560)]:
    b.append('<div class="foli" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"></div>' % (x, y, w, h))
b.append('<div class="mwire" style="left:-24px;top:806px;width:1128px;height:38px;z-index:5"></div>')
for i in range(5):
    cls = "mbulb dead" if i == 2 else "mbulb on"
    b.append('<div class="%s" style="left:%dpx;top:830px;width:184px;height:276px;z-index:%d">'
             '<div class="bs"></div><div class="gl"></div><div class="fl"></div></div>'
             % (cls, 18 + i * 212, 6 if i == 2 else 7))
b.append('<div class="kick" style="top:236px;font-size:40px;color:#ffd86a">6 TADAN BITTASI KUYGAN</div>')
b.append('<div class="tx" style="top:296px;font-size:172px;color:#fff;'
         'text-shadow:0 0 50px rgba(0,0,0,.9),0 14px 0 rgba(0,0,0,.42)">QAYSI BIRI?</div>')
b.append('<div class="grad" style="bottom:0;height:620px;z-index:14;'
         'background:linear-gradient(rgba(5,4,10,0),rgba(5,4,10,.86) 46%,rgba(5,4,10,.96))"></div>')
b.append(noob(286, 2372, 1.22, "worry", 0, 0, 16))
b.append(clock(846, 1512, 272, 353, 276, 16))
io.open(OUT / "cover1.html", "w", encoding="utf-8").write(page("".join(b), "QAYSI BIRI?"))

# ============================================================ xona (2 va 3 uchun)
def room():
    r = ['<div class="wallny" style="position:absolute;left:0;top:0;width:1080px;height:1420px">'
         '<div class="wallpat"></div></div>',
         '<div class="skirt" style="position:absolute;left:0;top:1392px;width:1080px;height:34px;z-index:3"></div>',
         '<div class="floorny" style="position:absolute;left:0;top:1420px;width:1080px;height:500px"></div>',
         '<div class="floorsh" style="position:absolute;left:0;top:1420px;width:1080px;height:190px;z-index:2"></div>']
    return r

TIERS = [(280, 1200, 520, 180), (320, 1055, 440, 170), (360, 920, 360, 160),
         (400, 795, 280, 150), (440, 680, 200, 140)]
# har bosqich ustidagi lampochkalar: (y, [x...])
GARL = [(1206, [320, 420, 520, 620, 710]), (1062, [352, 442, 532, 622, 702]),
        (928,  [388, 468, 548, 628]),      (804,  [424, 500, 576, 648]),
        (690,  [462, 534, 606])]

def tree(lit, z=6):
    t = ['<div class="pot" style="left:400px;top:1420px;width:280px;height:140px;z-index:%d">'
         '<div class="potrim"></div></div>' % (z + 22),
         '<div class="trunk" style="left:505px;top:1368px;width:70px;height:72px;z-index:%d"></div>' % z]
    for i, (x, y, w, h) in enumerate(TIERS):
        t.append('<div class="tier" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;z-index:%d">'
                 '<div class="tiertop"></div></div>' % (x, y, w, h, z + 2 + (4 - i) * 2))
    for y, xs in GARL:
        for x in xs:
            t.append('<div class="gb2%s" style="position:absolute;left:%dpx;top:%dpx;width:34px;'
                     'height:42px;z-index:%d"></div>' % (" on" if lit else "", x, y, z + 16))
    for x, y, d, c in [(372, 1268, 64, "r1"), (628, 1272, 60, "b1"), (430, 1120, 58, "g1"),
                       (640, 1116, 56, "r1"), (470, 982, 54, "b1"), (598, 856, 50, "g1")]:
        t.append('<div class="bbl %s" style="position:absolute;left:%dpx;top:%dpx;width:%dpx;'
                 'height:%dpx;z-index:%d"><i></i></div>' % (c, x, y, d, d, z + 18))
    t.append('<div class="str%s" style="position:absolute;left:450px;top:542px;width:180px;'
             'height:180px;z-index:%d"></div>' % (" on" if lit else "", z + 20))
    return t

# ============================================================ 2 — YONMAYDI
b = room()
b += tree(False)
b.append(clock(182, 616, 234, 353, 276, 8))
b.append(noob(900, 1600, 1.00, "worry", 0, 0, 24))
b.append('<div class="grad" style="top:0;height:560px;z-index:30;'
         'background:linear-gradient(rgba(6,4,12,.92),rgba(6,4,12,.55) 62%,rgba(6,4,12,0))"></div>')
b.append('<div class="kick" style="top:176px;font-size:42px;color:#ff8d7a;z-index:32">'
         'YANGI YILGACHA 14 DAQIQA</div>')
b.append('<div class="tx" style="top:238px;font-size:158px;color:#fff;z-index:32;'
         'text-shadow:0 0 60px rgba(255,60,40,.5),0 16px 0 rgba(0,0,0,.45)">YONMAYDI</div>')
io.open(OUT / "cover2.html", "w", encoding="utf-8").write(page("".join(b), "YONMAYDI"))

# ============================================================ 3 — YANGI YIL
b = room()
b.append('<div class="treeglow" style="position:absolute;left:100px;top:420px;width:880px;'
         'height:1240px;z-index:4"></div>')
b += tree(True)
b.append(noob(900, 1600, 1.00, "bliss", 0, 0, 24))
for x, y, d in [(318, 470, 15), (742, 418, 19), (210, 760, 13), (862, 712, 16), (404, 356, 12),
                (660, 300, 17), (158, 1010, 12), (916, 980, 14), (540, 300, 13), (268, 290, 11),
                (800, 560, 12), (120, 560, 14)]:
    b.append('<div class="spk2" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;z-index:34;'
             'box-shadow:0 0 %dpx %dpx rgba(255,228,150,.9)' % (x, y, d, d, d * 2, d // 2) + '"></div>')
b.append('<div class="grad" style="top:0;height:520px;z-index:30;'
         'background:linear-gradient(rgba(10,6,20,.9),rgba(10,6,20,.5) 62%,rgba(10,6,20,0))"></div>')
b.append('<div class="kick" style="top:142px;font-size:40px;color:#ffd86a;z-index:32">00:00 '
         '&middot; JIM SERIYA</div>')
b.append('<div class="tx" style="top:196px;font-size:176px;color:#fff;z-index:32;line-height:.88;'
         'text-shadow:0 0 70px rgba(255,190,70,.6),0 16px 0 rgba(0,0,0,.42)">YANGI<br>YIL</div>')
io.open(OUT / "cover3.html", "w", encoding="utf-8").write(page("".join(b), "YANGI YIL"))

print("tayyor:", ", ".join(sorted(p.name for p in OUT.glob("*.html"))))
