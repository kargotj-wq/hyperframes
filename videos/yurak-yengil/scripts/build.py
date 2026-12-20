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
rep("rain", "wind.wav", 0.3, 36, 3.0, 0.2)
for n, t in enumerate([10.3, 10.7, 11.1]): add(f"knock{n}", "thud.wav", t, 0.7, 0.35)
add("creak", "creak.wav", 11.55, 0.5, 1.2)
for n, t in enumerate([12.7, 13.05, 13.4, 13.75, 14.1]): add(f"step{n}", "step.wav", t, 0.3, 0.3)
for k in range(4):
    add(f"hb{k}a", "thud.wav", 14.8 + k * 0.85, 0.55, 0.25); add(f"hb{k}b", "thud.wav", 15.05 + k * 0.85, 0.35, 0.2)
add("cutB", "whoosh.wav", 18.3, 0.35, 0.5); add("stingB", "sting.wav", 18.6, 0.3, 1.2)
for k in range(7): add(f"orb{k}", "pop.wav", 19.3 + k * 0.45, 0.4, 0.25)
add("sw1", "sweep.wav", 24.2, 0.4, 2.0); add("sw2", "sweep.wav", 25.6, 0.35, 2.0)
add("light", "ding.wav", 27.3, 0.5, 0.8); add("yeng", "bell.wav", 29.3, 0.6, 1.6)
add("cutA", "whoosh.wav", 30.8, 0.3, 0.5)
add("hug", "thumb.wav", 32.1, 0.4, 0.4)
add("heart", "pop.wav", 34.0, 0.6, 0.25); add("heart2", "ding.wav", 34.1, 0.5, 0.8)
add("birds", "birds.wav", 36.3, 0.3, 3.5)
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

      <!-- Hikoyachi ovozi: MMS-TTS (o'zbek, mahalliy), yumshoq variant: VOICE_PITCH=1.14 VOICE_TEMPO=0.93 -->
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
