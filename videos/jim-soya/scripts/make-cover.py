#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Muqova (thumbnail) yasaydi — videoning o'z CSS'i bilan, 1080x1920.
   covers/cover1.html .. cover3.html hosil bo'ladi."""
import io, pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent
OUT = HERE / "covers"
OUT.mkdir(exist_ok=True)

p1 = io.open(HERE / "scripts/parts/p1_css.txt", encoding="utf-8").read().splitlines()
p2 = io.open(HERE / "scripts/parts/p2_css_markup.txt", encoding="utf-8").read().splitlines()
CSS = "\n".join(p1[2:]) + "\n" + "\n".join(p2[:39])

EXTRA = """
  @font-face { font-family: Mont; font-weight: 900; font-style: normal; font-display: block;
    src: url("../assets/fonts/montserrat-latin-900-normal.woff2") format("woff2"); }
  html, body { margin: 0; padding: 0; background: #000; }
  body { width: 1080px; height: 1920px; overflow: hidden; position: relative; }
  #root { position: absolute; inset: 0; overflow: hidden; }
  #root div { position: absolute; }
  .tx { position: absolute; z-index: 52; font-family: Mont, system-ui, sans-serif; font-weight: 900;
    text-align: center; width: 100%; left: 0; letter-spacing: -3px; line-height: .90;
    -webkit-font-smoothing: antialiased; }
  .kick { position: absolute; z-index: 52; width: 100%; left: 0; text-align: center;
    font-family: Mont, system-ui, sans-serif; font-weight: 900; letter-spacing: 8px; }
  .qm { position: absolute; z-index: 50; font-family: Mont, system-ui, sans-serif; font-weight: 900;
    line-height: 1; -webkit-font-smoothing: antialiased; }
  .grad { position: absolute; left: 0; width: 100%; }
"""

FACEPARTS = [("br l","brl"),("br r","brr"),("ey l","eyl"),("ey r","eyr"),("eyw l","ewl"),
             ("eyw r","ewr"),("pu l","pul"),("pu r","pur"),("arc l","arl"),("arc r","arr"),
             ("sml","sml"),("frn","frn"),("flt","flt"),("oh","oh"),("grm","grm"),("tng","tng")]
EXPR = {
    "happy": ("eyl eyr sml",                   0,   0),
    "bliss": ("arl arr sml",                   0,   0),
    "shock": ("brl brr ewl ewr pul pur oh",  -17, -20),
    "sad":   ("brl brr eyl eyr frn",         -21,  -8),
    "flat":  ("brl brr eyl eyr flt",           0,  12),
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

def parts(al, ar, fc):
    return ('<div class="shadow"></div>'
            '<div class="leg l pc gr"></div><div class="leg r pc gr"></div>'
            '<div class="arm l pc yl" style="transform:rotate(%ddeg)"></div>'
            '<div class="arm r pc yl" style="transform:rotate(%ddeg)"></div>'
            '<div class="torso pc bu"></div>'
            '<div class="head pc yl">%s</div>' % (al, ar, fc))

def noob(x, baseY, sc, expr, al=0, ar=0, z=20):
    """x = markaz, baseY = oyoq ostidagi chiziq."""
    return ('<div class="nb" style="left:%dpx;top:%dpx;width:340px;height:906px;z-index:%d;'
            'transform:scale(%s);transform-origin:50%% 100%%">%s</div>'
            % (x - 170, baseY - 906, z, sc, parts(al, ar, face(expr))))

def shadow(x, baseY, sc, al=0, ar=0, z=14, squash=0.86):
    """Soya — qahramonning qora nusxasi. x = markaz, baseY = oyoq chizig'i."""
    return ('<div class="sw" style="left:%dpx;top:%dpx;z-index:%d;'
            'transform:scale(%s,%s);transform-origin:50%% 100%%">'
            '<div class="nb" style="left:-170px;top:-906px;width:340px;height:906px;z-index:10">'
            '%s</div></div>'
            % (x, baseY, z, sc, round(sc * squash, 3), parts(al, ar, "")))

def flower(x, baseY, sc, z=30, dark=False):
    w, h = 150 * sc, 300 * sc
    pet = "".join('<div class="fpt" style="left:%s%%;top:%s%%"></div>' % (q[0], q[1])
                  for q in [(33, 0), (8, 18), (58, 18), (17, 44), (49, 44)])
    return ('<div class="fl%s" style="left:%spx;top:%spx;width:%spx;height:%spx;z-index:%d">'
            '<div class="flf l"></div><div class="flf r"></div><div class="fstm"></div>'
            '%s<div class="fcr"></div></div>'
            % (" dk" if dark else "", round(x - w / 2), round(baseY - h), round(w), round(h), z, pet))

def scene(gloom=0.0, horizon=1020, plazaTop=1400):
    b = ['<div class="sky2" style="left:0;top:0;width:1080px;height:1920px;z-index:1"></div>',
         '<div class="sun" style="left:60px;top:170px;width:230px;height:230px;z-index:2"></div>']
    for x, y, w in [(80, 712, 300), (812, 648, 250)]:
        h = round(w * 0.34)
        b.append('<div class="cld" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;z-index:3">'
                 '<i style="left:14%%;top:-58%%;width:46%%;height:150%%"></i>'
                 '<b style="left:50%%;top:-30%%;width:34%%;height:116%%"></b></div>' % (x, y, w, h))
    b.append('<div class="hill" style="left:0;top:%dpx;width:1080px;height:420px;z-index:4"></div>'
             % (horizon - 230))
    b.append('<div class="grnd" style="left:0;top:%dpx;width:1080px;height:%dpx;z-index:6"></div>'
             % (horizon, 1920 - horizon))
    b.append('<div class="plaza" style="left:0;top:%dpx;width:1080px;height:520px;z-index:7"></div>'
             % plazaTop)
    for i in range(4):
        b.append('<div class="tile" style="left:%dpx;top:%dpx;width:5px;height:520px;z-index:8"></div>'
                 % (i * 340 - 60, plazaTop))
    for x, s in [(90, 150), (960, 120)]:
        b.append('<div class="bsh" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;z-index:9"></div>'
                 % (x, plazaTop - round(s * 0.6) - 16, s, round(s * 0.6)))
    if gloom:
        b.append('<div style="inset:0;z-index:11;background:linear-gradient('
                 'rgba(30,46,76,%s),rgba(20,32,58,%s))"></div>' % (gloom, gloom + 0.1))
    return b

def page(body, title):
    return ('<!doctype html><html><head><meta charset="utf-8"><title>%s</title>'
            '<style>%s%s</style></head><body><div id="root">%s'
            '<div id="vig"></div></div></body></html>' % (title, CSS, EXTRA, body))

TOPGRAD = ('<div class="grad" style="top:0;height:700px;z-index:12;'
           'background:linear-gradient(rgba(4,16,30,.50),rgba(4,16,30,.20) 58%,rgba(4,16,30,0))"></div>')
SHA = "text-shadow:0 0 56px rgba(0,0,0,.95),0 16px 0 rgba(0,0,0,.40)"

# ======================================================= 1 — SOYAM QIMIRLAMADI
b = scene(horizon=1030, plazaTop=1410)
b.append(TOPGRAD)
b.append(shadow(784, 1836, 1.10, 0, 0, 14))
b.append(noob(372, 1832, 1.12, "happy", 0, 164, 20))
b.append('<div class="qm" style="left:826px;top:678px;font-size:304px;color:#fff5a0;%s">?</div>' % SHA)
b.append('<div class="kick" style="top:166px;font-size:44px;color:#ffe08a;%s">I WAVED AT IT</div>' % SHA)
b.append('<div class="tx" style="top:232px;font-size:130px;color:#fff;%s">MY SHADOW<br>DIDN\'T<br>WAVE BACK</div>' % SHA)
io.open(OUT / "cover1.html", "w", encoding="utf-8").write(page("".join(b), "MY SHADOW DIDN'T WAVE BACK"))

# ======================================================= 2 — U KETIB QOLDI
b = scene(gloom=0.18, horizon=1030, plazaTop=1410)
b.append(TOPGRAD)
b.append(shadow(722, 1856, 1.05, -8, 8, 14, squash=1.0))
b.append(noob(368, 1840, 1.04, "shock", 10, -14, 20))
b.append('<div class="kick" style="top:174px;font-size:42px;color:#9fd2ff;%s">MY SHADOW STOOD UP</div>' % SHA)
b.append('<div class="tx" style="top:242px;font-size:178px;color:#fff;%s">THEN IT<br>LEFT</div>' % SHA)
io.open(OUT / "cover2.html", "w", encoding="utf-8").write(page("".join(b), "THEN IT LEFT"))

# ======================================================= 3 — KEYIN QAYTDI
b = scene(horizon=1030, plazaTop=1410)
b.append(TOPGRAD)
b.append(shadow(668, 1832, 1.15, 0, -10, 14))
b.append(noob(396, 1832, 1.15, "bliss", 0, -26, 20))
b.append(flower(648, 1452, 1.42, 30))
b.append('<div class="kick" style="top:174px;font-size:42px;color:#ffc2c8;%s">THEN IT CAME BACK</div>' % SHA)
b.append('<div class="tx" style="top:244px;font-size:126px;color:#fff;%s">LOOK WHAT<br>IT BROUGHT</div>' % SHA)
io.open(OUT / "cover3.html", "w", encoding="utf-8").write(page("".join(b), "LOOK WHAT IT BROUGHT"))

print("3 ta muqova tayyor:", ", ".join(p.name for p in sorted(OUT.glob("*.html"))))
