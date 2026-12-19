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
add("crowd", "crowd.wav", 0.3, 0.2, 3.4)
add("whoosh0", "whoosh.wav", 3.6, 0.4, 0.5)
for n, t in enumerate([5.95, 12.0, 16.3, 21.05, 24.5, 29.8, 34.6]): add(f"hud{n}", "pop.wav", t, 0.5, 0.25)
add("hud7", "ding.wav", 38.85, 0.7, 0.8)
add("wah1", "wah.wav", 10.9, 0.6)
add("ping4", "ping.wav", 17.6, 0.5, 0.8)
add("slurp", "slurp.wav", 22.6, 0.4)
add("beg", "pop.wav", 25.7, 0.4, 0.25)
add("sign", "thumb.wav", 31.0, 0.5, 0.7)
add("bill", "thumb.wav", 36.0, 0.5, 0.7)
add("party", "party.wav", 39.0, 0.5, 4.0)
rep("hstep", "step.wav", 41.0, 42.0, 0.25, 0.3, 0.18)
for n, t in enumerate([42.3, 43.0, 43.7]): add(f"hrt{n}", "pop.wav", t, 0.4, 0.25)
add("cmw", "whoosh.wav", 46.9, 0.3, 0.5)
for n, t in enumerate([47.0, 47.8, 48.6]): add(f"cm{n}", "pop.wav", t, 0.5, 0.25)
add("ctaw", "whoosh.wav", V - 0.2, 0.4, 0.5)
add("sub-click", "pop.wav", V + 1.67, 0.8, 0.25); add("sub-bell", "bell.wav", V + 1.92, 0.8, 1.6)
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

      <!-- Hikoyachi ovozi: MMS-TTS (o'zbek, mahalliy) — AnyToSpeech kreditlari tugagani uchun; assets/voice_fenrir ichida s01-s08 Fenrir saqlangan -->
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
