#!/usr/bin/env python3
"""scene.tpl.html + timings.json -> compositions/scene.html va index.html (python3 -I scripts/build.py)"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(os.path.join(ROOT, "scripts", "timings.json")))
tpl = open(os.path.join(ROOT, "scripts", "scene.tpl.html")).read()
open(os.path.join(ROOT, "compositions", "scene.html"), "w").write(tpl.replace("__CAPS__", json.dumps(T["chunks"], ensure_ascii=False)).replace("__DUR__", str(T["total"])))

DUR = T["total"]
sfx = []
def add(i, f, s, d, tr, v): sfx.append((i, f, round(s, 2), d, tr, v))
add("hand-slam", "slam.wav", 0.85, 1.4, 3, 1.0)
add("hand-thud", "thud.wav", 0.87, 0.5, 4, 0.9)
add("turn-creak", "creak.wav", 6.2, 1.2, 4, 0.4)
add("reveal-rumble", "rumble.wav", 7.7, 2.2, 3, 0.55)
add("reveal-thud", "thud.wav", 7.9, 0.5, 4, 1.0)
for k in range(5): add(f"hero-back{k}", "step.wav", 12.4 + k * 0.5, 0.35, 5, 0.3)
for k in range(5): add(f"hack-step{k}", "step.wav", 13.2 + k * 0.46, 0.35, 6, 0.3)
add("news-beep", "beep.wav", 16.05, 0.2, 3, 0.6)
add("news-beep2", "beep.wav", 16.4, 0.2, 4, 0.6)
add("stamp", "slam.wav", 19.6, 1.4, 3, 0.7)
add("key-jingle", "key.wav", 22.4, 1.2, 3, 0.85)
add("key-click", "click.wav", 23.9, 0.25, 4, 0.6)
for k in range(5): add(f"hack-walk{k}", "step.wav", 29.1 + k * 0.45, 0.35, 5, 0.3)
for k in range(4): add(f"hero-walk{k}", "step.wav", 29.5 + k * 0.45, 0.35, 6, 0.3)
add("lock-click", "click.wav", 30.95, 0.25, 3, 0.9)
add("vent-creak", "creak.wav", 31.35, 2.0, 4, 0.8)
add("vent-clank", "clank.wav", 31.4, 1.0, 5, 0.5)
t = 34.1
k = 0
while t < 50.9:
    add(f"crawl{k}", "crawl.wav", t, 0.8, 6 + (k % 2), 0.22)
    t += 0.85; k += 1
t = 37.3
k = 0
while t < 51.0:
    add(f"siren{k}", "siren.wav", t, round(min(3.2, 51.1 - t), 2), 3, 0.28 if k else 0.34)
    t += 3.25; k += 1
add("alarm-cut", "alarm.wav", 40.6, 1.4, 4, 0.4)
add("gate-rumble", "rumble.wav", 42.8, 6.0, 8, 0.4)
add("gate-creak", "creak.wav", 43.4, 3.0, 9, 0.4)
for k, tc in enumerate((46.35, 47.85, 49.35, 50.55)): add(f"gate-clank{k}", "clank.wav", tc, 1.0, 10, 0.75)
add("sub-click", "pop.wav", 53.1, 0.25, 3, 0.8)
add("sub-bell", "bell.wav", 53.35, 1.6, 4, 0.8)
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
