#!/usr/bin/env python3
"""scene.tpl.html + timings.json -> compositions/scene.html va index.html (python3 -I scripts/build.py)"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(os.path.join(ROOT, "scripts", "timings.json")))
tpl = open(os.path.join(ROOT, "scripts", "scene.tpl.html")).read()
open(os.path.join(ROOT, "compositions", "scene.html"), "w").write(tpl.replace("__CAPS__", json.dumps(T["chunks"], ensure_ascii=False)))

DUR = 54.5
sfx = []
def add(i, f, s, d, tr, v): sfx.append((i, f, round(s, 2), d, tr, v))
add("hatch-slam", "slam.wav", 1.0, 1.4, 3, 1.0)
add("shock-thud", "thud.wav", 10.75, 0.5, 3, 0.8)
add("torch-click", "click.wav", 13.2, 0.25, 4, 0.8)
add("toy-off", "powerdown.wav", 15.2, 1.2, 3, 0.7)
for k in range(20): add(f"step{k}", "step.wav", 22.2 + k * 0.47, 0.35, 5, 0.3)
add("poweron", "poweron.wav", 24.0, 1.8, 3, 0.8)
for k, t in enumerate((24.1, 24.4, 24.8)): add(f"lampclick{k}", "click.wav", t, 0.25, 4, 0.5)
add("beep1", "beep.wav", 34.5, 0.2, 3, 0.6)
add("beep2", "beep.wav", 34.85, 0.2, 4, 0.6)
add("card-beep", "beep.wav", 35.3, 0.2, 3, 0.7)
add("alarm", "alarm.wav", 36.8, 1.4, 3, 0.7)
add("alarm2", "alarm.wav", 38.3, 1.4, 4, 0.5)
add("hand-slam", "slam.wav", 43.0, 1.4, 3, 1.0)
add("hand-thud", "thud.wav", 43.02, 0.5, 4, 0.9)
add("sub-click", "pop.wav", 51.6, 0.25, 3, 0.8)
add("sub-bell", "bell.wav", 51.85, 1.6, 4, 0.8)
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

      <audio id="score" class="clip" src="assets/music/score.wav" data-start="0" data-duration="{DUR}" data-track-index="1" data-volume="0.55"></audio>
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
