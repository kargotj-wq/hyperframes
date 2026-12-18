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
def steps(t0, t1, gap, tr, vol):
    t, k = t0, 0
    while t < t1:
        add(f"st{tr}-{k}-{int(t*10)}", "step.wav", t, round(min(0.35, gap - 0.02), 2), tr, vol); t += gap; k += 1
# 0.3-7.1: yorug'lik so'nadi
add("lights-down", "powerdown.wav", 0.3, 1.2, 3, 0.55)
add("stand-thud", "thud.wav", 2.8, 0.5, 4, 0.4)
add("push-hum", "poweron.wav", 4.0, 1.8, 5, 0.3)
# 7.15-22.3: seyf ichi
add("cut-whoosh", "whoosh.wav", 7.05, 0.8, 3, 0.5)
steps(7.4, 9.6, 0.3, 4, 0.25)
add("pan-whoosh", "whoosh.wav", 9.3, 0.8, 5, 0.45)
add("static", "glitch.wav", 10.8, 0.6, 6, 0.8)
add("screen-on", "glitch.wav", 12.3, 0.6, 7, 0.9)
add("screen-hum", "poweron.wav", 12.35, 1.8, 8, 0.4)
add("haha-pop", "pop.wav", 13.0, 0.25, 9, 0.5)
add("haha-pop2", "pop.wav", 13.8, 0.25, 10, 0.4)
add("stamp1", "slam.wav", 19.0, 1.4, 3, 0.6)
add("stamp2", "slam.wav", 21.0, 1.4, 4, 0.7)
add("pass-chime", "bell.wav", 21.1, 1.6, 5, 0.6)
# 22.3-25.3: tugma
add("press-rumble", "rumble.wav", 22.5, 2.0, 6, 0.35)
add("press-click", "click.wav", 24.12, 0.25, 7, 1.0)
add("press-clank", "clank.wav", 24.14, 1.0, 8, 0.6)
add("press-sweep", "sweep.wav", 23.8, 1.8, 9, 0.9)
# 25.35-30.5: shahar tiklanadi
add("restore-light", "light.wav", 25.4, 3.6, 3, 0.8)
add("crowd1", "crowd.wav", 25.9, 6.0, 4, 0.45)
add("birds1", "birds.wav", 26.4, 2.4, 5, 0.5)
add("honk1", "honk.wav", 26.2, 0.7, 6, 0.5)
add("honk2", "honk.wav", 27.5, 0.7, 7, 0.4)
add("car-away", "whoosh.wav", 27.0, 0.8, 8, 0.4)
add("car-away2", "whoosh.wav", 28.4, 0.8, 9, 0.35)
# 30.55-34.2: bank oldida
add("crowd2", "crowd.wav", 31.95, 2.3, 3, 0.35)
add("birds2", "birds.wav", 31.0, 2.4, 10, 0.4)
add("pop-out", "pop.wav", 31.0, 0.25, 11, 0.6)
add("land1", "thud.wav", 32.2, 0.5, 5, 0.35)
add("land2", "thud.wav", 32.7, 0.5, 6, 0.35)
# 34.2-37.85: telefon
add("buzz1", "buzz.wav", 34.5, 0.9, 7, 0.9)
add("buzz2", "buzz.wav", 35.2, 0.9, 8, 0.9)
add("notif-ping", "ping.wav", 35.25, 0.9, 9, 0.8)
add("alert-sting", "sting.wav", 35.95, 3.0, 10, 1.0)
# 37.85-44.9: final
add("final-wind", "wind.wav", 37.9, 7.0, 3, 0.4)
add("title-slam", "slam.wav", 39.8, 1.4, 4, 0.7)
add("title-boom", "vaultopen.wav", 39.8, 2.6, 5, 0.4)
add("like-pop", "thumb.wav", 41.45, 0.8, 6, 0.9)
add("plus1", "ping.wav", 41.85, 0.9, 7, 0.4)
add("cmt-pop", "thumb.wav", 42.95, 0.8, 8, 0.9)
add("plus2", "ping.wav", 43.4, 0.9, 9, 0.4)
add("sub-click", "pop.wav", 46.83, 0.25, 3, 0.8)
add("sub-bell", "bell.wav", 47.08, 1.6, 4, 0.8)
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
