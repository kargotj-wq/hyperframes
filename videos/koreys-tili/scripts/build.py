#!/usr/bin/env python3
"""scene.tpl.html + timings.json -> compositions/scene.html va index.html (python3 -I scripts/build.py)"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(os.path.join(ROOT, "scripts", "timings.json")))
tpl = open(os.path.join(ROOT, "scripts", "scene.tpl.html")).read()
open(os.path.join(ROOT, "compositions", "scene.html"), "w").write(tpl.replace("__CAPS__", json.dumps(T["chunks"], ensure_ascii=False)).replace("__DUR__", str(T["total"])).replace("__CTAV__", str(T["starts"][-1])))

DUR = T["total"]
sfx = []
def add(i, f, s, d, tr, v): sfx.append((i, f, round(s, 2), d, tr, v))
def steps(t0, t1, gap, tr, vol):
    t, k = t0, 0
    while t < t1:
        add(f"st{tr}-{k}-{int(t*10)}", "step.wav", t, round(min(0.35, gap - 0.02), 2), tr, vol); t += gap; k += 1
import wave
def wlen(f):
    w = wave.open(os.path.join(ROOT, "assets", "sfx", f)); return w.getnframes() / w.getframerate()
V = T["starts"][-1]
add("birds", "birds.wav", 0.3, 2.4, 3, 0.35)
add("crowd", "crowd.wav", 0.3, 3.4, 4, 0.22)
add("hello-pop", "pop.wav", 0.5, 0.25, 5, 0.5)
add("hi-pop", "pop.wav", 1.15, 0.25, 6, 0.5)
add("cam1", "whoosh.wav", 3.45, 0.6, 7, 0.4)
add("book", "thumb.wav", 5.7, 0.7, 8, 0.4)
add("cut1", "whoosh.wav", 7.7, 0.7, 9, 0.45)
add("hus1", "hus.wav", 7.95, 0.5, 10, 0.7)
for k, t in enumerate([8.0 + 0.3 * n for n in range(8)]):
    add(f"scr{k}", "click.wav", t, 0.2, 11, 0.25)
add("cam2", "whoosh.wav", 10.6, 0.6, 3, 0.35)
add("ticket", "ding.wav", 10.85, 0.8, 4, 0.5)
add("hus2", "hus.wav", 12.2, 0.5, 5, 0.7)
add("card", "ding.wav", 12.25, 0.8, 6, 0.5)
add("cam3", "whoosh.wav", 13.35, 0.5, 7, 0.35)
add("cam4", "whoosh.wav", 14.4, 0.5, 8, 0.3)
add("wah", "wah.wav", 16.8, 0.9, 9, 0.7)
add("hus3", "hus.wav", 17.95, 0.5, 10, 0.7)
add("ramen-pop", "pop.wav", 17.95, 0.25, 11, 0.5)
for k, (t, tr) in enumerate([(18.85, 3), (19.6, 4), (20.35, 5)]):
    add(f"slurp{k}", "slurp.wav", t, 0.73, tr, 0.6)
add("thumb", "thumb.wav", 20.45, 0.7, 6, 0.5)
add("cut2", "whoosh.wav", V - 0.12, 0.6, 7, 0.4)
add("sub-click", "pop.wav", round(V + 1.67, 2), 0.25, 8, 0.8)
add("sub-bell", "bell.wav", round(V + 1.92, 2), 1.6, 9, 0.8)
sfx = [(i, f, s, round(min(d, wlen(f)), 2), tr, v) for i, f, s, d, tr, v in sfx]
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

      <!-- Hikoyachi: AnyToSpeech Gemini "Fenrir" (uz-UZ) — serial ovozi o'zgarmaydi -->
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
print("built")
