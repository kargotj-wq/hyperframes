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
add("birds", "birds.wav", 0.3, 0.3, 2.4); add("crowd", "crowd.wav", 0.3, 0.3, 3.4)
for n, t in enumerate([3.1, 4.5, 5.9]): add(f"pan{n}", "whoosh.wav", t, 0.4, 0.5)
add("cutB", "whoosh.wav", 7.55, 0.4, 0.5)
add("q1", "pop.wav", 9.2, 0.5, 0.25); add("q2", "pop.wav", 10.2, 0.5, 0.25)
add("idea", "ding.wav", 11.4, 0.6, 0.8)
rep("kb", "key.wav", 14.7, 18.0, 0.18, 0.35, 0.12)
add("dots", "pop.wav", 17.7, 0.4, 0.25); add("airep", "ding.wav", 18.6, 0.6, 0.8)
add("ck1", "ding.wav", 22.6, 0.5, 0.8); add("tk1", "pop.wav", 21.5, 0.4, 0.25)
add("tk2", "pop.wav", 24.9, 0.4, 0.25); add("ck2", "ding.wav", 26.0, 0.5, 0.8)
add("tk3", "pop.wav", 26.6, 0.4, 0.25); add("prog", "sweep.wav", 26.9, 0.35, 1.8); add("ck3", "ding.wav", 28.7, 0.6, 0.8)
add("cutC", "whoosh.wav", 29.1, 0.4, 0.5)
rep("mstep", "step.wav", 29.9, 32.9, 0.3, 0.3, 0.18)
add("glitch", "glitch.wav", 31.05, 0.7); add("qC", "pop.wav", 33.1, 0.5, 0.25)
add("cutB2", "whoosh.wav", 34.3, 0.4, 0.5)
add("done", "poweron.wav", 36.3, 0.6); add("party", "party.wav", 36.5, 0.4, 3.0)
add("cutD", "whoosh.wav", 39.65, 0.4, 0.5); add("zoomD", "sweep.wav", 39.85, 0.3, 1.3)
add("sheet", "whoosh.wav", 45.1, 0.3, 0.5)
rep("vk", "key.wav", 45.6, 46.2, 0.12, 0.35, 0.1)
for n, t in enumerate([46.3, 47.0, 47.7]): add(f"cm{n}", "pop.wav", t, 0.5, 0.25)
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
