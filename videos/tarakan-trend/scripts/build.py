#!/usr/bin/env python3
"""scene.tpl.html + timings.json -> compositions/scene.html va index.html (python3 -I scripts/build.py)"""
import json, os, wave
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(os.path.join(ROOT, "scripts", "timings.json")))
tpl = open(os.path.join(ROOT, "scripts", "scene.tpl.html")).read()
open(os.path.join(ROOT, "compositions", "scene.html"), "w").write(tpl.replace("__CAPS__", json.dumps(T["chunks"], ensure_ascii=False)).replace("__DUR__", str(T["total"])).replace("__CTAV__", str(T["starts"][-1])))
DUR = T["total"]; V = T["starts"][-1]
def wlen(f):
    w = wave.open(os.path.join(ROOT, "assets", "sfx", f)); return w.getnframes() / w.getframerate()
raw = []
def add(i, f, s, vol, d=None): raw.append((i, f, round(s, 2), d, vol))
def rep(prefix, f, t0, t1, gap, vol, d=None):
    t, k = t0, 0
    while t < t1:
        add(f"{prefix}{k}", f, t, vol, d); t += gap; k += 1
V = T["starts"][-1]
add("ph0", "glitch.wav", 0.3, 0.35, 1.4); rep("cr1", "crawl.wav", 0.3, 1.9, 0.5, 0.45, 0.5)
add("cut1", "whoosh.wav", 1.9, 0.3, 0.5)
add("cut2", "whoosh.wav", 4.02, 0.35, 0.5); add("bus", "honk.wav", 4.5, 0.4, 0.8)
add("cut3", "whoosh.wav", 5.42, 0.3, 0.5); add("crowd", "crowd.wav", 5.5, 0.25, 1.4)
add("cut4", "whoosh.wav", 6.77, 0.3, 0.5)
add("ding1", "ding.wav", 8.4, 0.4, 0.8)
add("cut5", "whoosh.wav", 9.92, 0.3, 0.5); add("birds", "birds.wav", 10.0, 0.3, 1.2)
add("night", "wind.wav", 11.1, 0.3, 1.2); rep("cr2", "crawl.wav", 11.2, 12.2, 0.5, 0.4, 0.5)
add("cut6", "whoosh.wav", 12.32, 0.3, 0.5)
rep("tick", "tick.wav", 12.6, 15.5, 0.75, 0.18, 0.1)
for n, t in enumerate([13.6, 14.0, 14.4]): add(f"day{n}", "pop.wav", t, 0.4, 0.25)
add("thud1", "thud.wav", 18.78, 0.6, 0.5); add("sting", "sting.wav", 18.85, 0.5, 1.2)
add("drop", "slam.wav", 19.78, 0.45, 0.6)
add("cut7", "whoosh.wav", 23.22, 0.35, 0.5)
rep("key", "key.wav", 23.9, 25.35, 0.13, 0.3, 0.12)
add("send", "ping.wav", 26.2, 0.5, 0.8)
for n, t in enumerate([27.0, 28.45, 29.95]): add(f"cnt{n}", "ding.wav", t, 0.5, 0.8)
rep("pops", "pop.wav", 29.95, 30.6, 0.09, 0.3, 0.2)
add("cut8", "whoosh.wav", 31.67, 0.3, 0.5)
add("cut9", "whoosh.wav", 33.22, 0.3, 0.5)
add("cut10", "whoosh.wav", 34.82, 0.3, 0.5); add("ding2", "ding.wav", 36.3, 0.4, 0.8)
add("cut11", "whoosh.wav", 37.62, 0.3, 0.5)
add("rise", "sweep.wav", 38.1, 0.35, 1.6)
add("lunge", "sting.wav", 40.28, 0.5, 1.2); add("thud2", "thud.wav", 40.26, 0.5, 0.4)
add("cut12", "whoosh.wav", 41.67, 0.3, 0.5)
add("wah", "wah.wav", 42.1, 0.45)
add("cry", "sting.wav", 44.2, 0.45, 1.2)
add("cut13", "whoosh.wav", 45.82, 0.3, 0.5)
add("party", "party.wav", 48.0, 0.5, 2.4); rep("conf", "pop.wav", 48.0, 48.5, 0.12, 0.3, 0.2)
add("cut14", "whoosh.wav", 49.92, 0.35, 0.5)
for n, t in enumerate([50.2, 51.04, 51.88]): add(f"rb{n}", "poweron.wav", t, 0.35, 0.5)
add("cut15", "sweep.wav", 53.5, 0.35, 1.6); add("wind2", "wind.wav", 53.6, 0.22, 4.0)
add("creak", "creak.wav", 54.6, 0.3, 1.2)
add("ph1", "poweron.wav", 56.9, 0.5, 0.7); add("hb1", "thud.wav", 57.6, 0.3, 0.4)
add("slam", "slam.wav", 59.3, 0.75, 0.8); add("sting2", "sting.wav", 59.35, 0.6, 1.2)
add("scream", "glitch.wav", 61.5, 0.4, 0.5)
add("shut", "clank.wav", 62.42, 0.6, 0.5); add("door2", "creak.wav", 62.75, 0.4, 1.2)
add("sigh", "hus.wav", 64.1, 0.35)
add("ph2", "poweron.wav", 66.85, 0.45, 0.7); add("ding3", "ding.wav", 68.0, 0.4, 0.8)
add("cut16", "whoosh.wav", 68.86, 0.35, 0.5)
rep("cr3", "crawl.wav", 69.0, 72.3, 0.6, 0.3, 0.6)
add("turn", "stone.wav", 70.75, 0.4, 0.8)
add("stare", "sting.wav", 71.6, 0.35, 1.2)
add("end1", "glitch.wav", 73.2, 0.45, 0.6)
for n, t in enumerate([74.25, 74.62, 74.99]): add(f"hus{n}", "hus.wav", t, 0.5 + n * 0.12)
add("final", "slam.wav", 75.45, 0.8, 0.8)
sfx = []; tracks = {}
for i, f, s, d, vol in sorted(raw, key=lambda r: r[2]):
    dd = round(min(d if d else wlen(f), wlen(f)), 2)
    tr = 3
    while tracks.get(tr, -1) > s: tr += 1
    tracks[tr] = s + dd + 0.01
    sfx.append((i, f, s, dd, tr, vol))
a = "\n".join(f'      <audio id="{i}" class="clip" src="assets/sfx/{f}" data-start="{s}" data-duration="{d}" data-track-index="{tr}" data-volume="{v}"></audio>' for i, f, s, d, tr, v in sfx)
dur = [round(x - 0.06, 2) for x in T["durs"]]
v = "\n".join(f'      <audio id="vo{n+1:02d}" class="clip" src="assets/voice/s{n+1:02d}.mp3" data-start="{s}" data-duration="{dur[n]}" data-track-index="2" data-volume="1"></audio>' for n, s in enumerate(T["starts"]))
html = f'''<!doctype html>
<html lang="uz">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/js/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <div id="scene" data-composition-id="scene" data-composition-src="compositions/scene.html" data-start="0" data-duration="{DUR}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>

      <!-- Ovozlar: MMS-TTS (o'zbek) + har personaj uchun alohida pitch/tempo/effekt (scripts/gen_voices.py); robot chaqirig'i numpy bilan sintez qilingan -->
{v}

      <audio id="score" class="clip" src="assets/music/score.wav" data-start="0" data-duration="{DUR}" data-track-index="1" data-volume="0.42"></audio>
{a}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
open(os.path.join(ROOT, "index.html"), "w").write(html)
print("built", len(sfx), "sfx, tracks max", max(s[4] for s in sfx))
