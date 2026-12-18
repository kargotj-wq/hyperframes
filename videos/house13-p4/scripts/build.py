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
# 0.3-5.3: ilgak
add("gate-rumble", "rumble.wav", 0.3, 2.3, 3, 0.4)
add("gate-creak", "creak.wav", 0.5, 1.8, 4, 0.35)
steps(0.4, 1.9, 0.26, 5, 0.3)
add("slide", "whoosh.wav", 1.95, 0.8, 6, 0.8)
add("slide-scrape", "crawl.wav", 2.1, 0.8, 7, 0.4)
add("gate-slam", "slam.wav", 2.68, 1.4, 8, 1.0)
add("gate-clank", "clank.wav", 2.7, 1.0, 9, 0.7)
add("gate-thud", "thud.wav", 2.72, 0.5, 10, 0.8)
# 5.4-19.4: bo'm-bo'sh shahar
add("wind-a", "wind.wav", 5.35, 7.0, 3, 0.55)
add("wind-b", "wind.wav", 12.4, 7.0, 4, 0.5)
steps(9.0, 17.2, 0.48, 5, 0.26)
steps(9.24, 17.2, 0.48, 6, 0.22)
t = 5.6; k = 0
while t < 19.2:
    add(f"hz{k}", "click.wav", t, 0.25, 7, 0.14); t += 0.84; k += 1
add("car-alarm", "alarm.wav", 14.9, 1.4, 8, 0.16)
# 19.45-25.3: kalit
add("key-jingle", "key.wav", 19.7, 1.2, 3, 0.85)
add("key-jingle2", "key.wav", 22.0, 1.2, 4, 0.5)
add("emblem-ping", "bell.wav", 23.7, 1.6, 5, 0.5)
add("pan-whoosh", "whoosh.wav", 25.1, 0.8, 6, 0.9)
# 25.35-28.95: bank oldida
steps(25.7, 28.5, 0.32, 5, 0.3)
add("door-thud", "thud.wav", 28.85, 0.5, 6, 0.8)
# 28.95-31.15: lobbi
steps(29.1, 31.0, 0.26, 5, 0.3)
add("lift-ding", "ding.wav", 31.1, 1.2, 6, 0.7)
add("lift-rumble", "rumble.wav", 31.3, 1.9, 3, 0.45)
add("lift-ding2", "ding.wav", 32.95, 1.2, 4, 0.7)
add("lift-open", "clank.wav", 33.0, 1.0, 7, 0.4)
steps(33.4, 35.1, 0.32, 5, 0.3)
# 35.25-38.75: kalit qulfda
add("key-tremble", "key.wav", 35.5, 1.2, 3, 0.35)
add("key-insert", "click.wav", 36.7, 0.25, 4, 0.9)
add("lock-creak", "creak.wav", 37.4, 1.0, 5, 0.7)
add("lock-click", "clank.wav", 38.25, 1.0, 6, 0.6)
add("lock-click2", "click.wav", 38.27, 0.25, 7, 1.0)
# 38.75-48.15: seyf ochiladi
add("wheel-spin", "vaultspin.wav", 38.85, 1.3, 3, 0.9)
add("vault-open", "vaultopen.wav", 39.95, 2.6, 4, 1.0)
add("light-swell", "light.wav", 40.5, 3.6, 5, 0.8)
add("fall-thud", "thud.wav", 41.4, 0.5, 6, 1.0)
add("fall-slam", "slam.wav", 41.45, 1.4, 7, 0.5)
add("sub-click", "pop.wav", 50.1, 0.25, 3, 0.8)
add("sub-bell", "bell.wav", 50.35, 1.6, 4, 0.8)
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
