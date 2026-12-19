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
add("birds", "birds.wav", 0.3, 0.3, 2.4); add("crowd", "crowd.wav", 0.3, 0.2, 3.4)
rep("c1p", "pop.wav", 1.3, 3.4, 1.0, 0.3, 0.25)
for n, t in enumerate([4.0, 12.4, 17.4, 25.85, 32.9, 36.6, 46.1, 54.6, 66.7, 73.3, 76.6, 82.4, V - 0.2]): add(f"cut{n}", "whoosh.wav", t, 0.35, 0.5)
add("wind1", "wind.wav", 4.2, 0.25, 7.0)
rep("vst", "step.wav", 4.3, 6.7, 0.48, 0.25, 0.3)
add("g1", "growl.wav", 6.5, 0.8); rep("mt", "thud.wav", 7.0, 8.4, 0.6, 0.4, 0.4)
add("grab1", "whoosh.wav", 8.6, 0.4, 0.5); add("st1", "sting.wav", 8.7, 0.5, 2.0); rep("mt2", "thud.wav", 9.3, 11.7, 0.6, 0.4, 0.4)
add("name", "pop.wav", 13.0, 0.5, 0.25)
add("creak1", "creak.wav", 18.0, 0.35, 1.5); rep("mt3", "thud.wav", 18.5, 19.8, 0.6, 0.35, 0.4)
add("st2", "sting.wav", 19.95, 0.5, 1.8); add("grab2", "whoosh.wav", 20.3, 0.4, 0.5)
add("birds2", "birds.wav", 22.0, 0.3, 2.4)
add("shoe1", "thud.wav", 22.2, 0.5, 0.4); add("shoe2", "thud.wav", 22.35, 0.5, 0.4)
add("q1", "pop.wav", 23.2, 0.5, 0.25); add("q2", "pop.wav", 24.5, 0.5, 0.25)
for n, t in enumerate([27.4, 28.4, 29.4]): add(f"ph{n}", "thumb.wav", t, 0.5, 0.7)
add("ph3", "thumb.wav", 30.8, 0.6, 0.7); add("st3", "sting.wav", 30.9, 0.5, 2.0)
add("crowd2", "crowd.wav", 33.1, 0.25, 3.4); rep("c7p", "pop.wav", 33.2, 36.4, 0.8, 0.3, 0.25)
add("party1", "party.wav", 36.8, 0.4, 8.0)
rep("rec", "click.wav", 42.2, 45.6, 0.3, 0.25, 0.2); add("ding9", "ding.wav", 42.1, 0.5, 0.8); add("conf", "pop.wav", 42.3, 0.5, 0.25)
add("wah1", "wah.wav", 47.0, 0.6)
for n, t in enumerate([50.2, 51.7, 53.3]): add(f"old{n}", "pop.wav", t, 0.45, 0.25)
add("st4", "sting.wav", 55.7, 0.7, 3.0); add("siren1", "siren.wav", 55.7, 0.3, 3.0)
for n, t in enumerate([59.4, 60.15, 60.9, 61.65]): add(f"row{n}", "pop.wav", t, 0.4, 0.25)
add("st5", "sting.wav", 60.9, 0.5, 2.0)
rep("tk", "tick.wav", 63.4, 66.8, 0.5, 0.6, 0.12)
rep("run", "step.wav", 66.95, 69.85, 0.2, 0.3, 0.18)
add("party2", "party.wav", 70.2, 0.3, 3.3)
for n, t in enumerate([73.9, 74.6, 75.3, 76.0]): add(f"oink{n}", "oink.wav", t, 0.6)
add("slurp1", "slurp.wav", 74.0, 0.4); add("slurp2", "slurp.wav", 75.0, 0.4)
add("crowd3", "crowd.wav", 76.8, 0.35, 3.0); add("laugh1", "pop.wav", 77.2, 0.5, 0.25)
add("wah2", "wah.wav", 80.5, 0.6)
add("wind2", "wind.wav", 82.6, 0.3, 7.0)
for n, t in enumerate([84.4, 84.8, 85.2]): rep(f"fl{n}", "step.wav", t + 0.04 * n, t + 1.2, 0.2, 0.3, 0.18)
for n, t in enumerate([85.65, 86.05, 86.45]): add(f"slam{n}", "slam.wav", t, 0.6, 1.0)
add("rumble1", "rumble.wav", 91.2, 0.8, 4.0)
add("stone1", "stone.wav", 91.5, 0.5, 2.0); add("stone2", "stone.wav", 92.2, 0.4, 2.0)
add("st6", "sting.wav", 93.8, 0.6, 2.0); add("roar1", "roar.wav", 94.4, 0.85)
rep("mt4", "thud.wav", 96.5, 98.4, 0.6, 0.6, 0.4)
add("grab3", "whoosh.wav", 100.1, 0.4, 0.5); rep("mt5", "thud.wav", 100.9, 104.4, 0.6, 0.5, 0.4)
add("eyes", "light.wav", 104.8, 0.4, 1.5); add("creak2", "creak.wav", 106.8, 0.3, 1.5)
add("g2", "growl.wav", 112.6, 0.8); rep("mt6", "thud.wav", 112.8, 114.3, 0.6, 0.4, 0.4)
add("grab4", "whoosh.wav", 114.55, 0.4, 0.5); rep("mt7", "thud.wav", 114.9, 115.9, 0.5, 0.4, 0.4)
add("bed", "thud.wav", 116.6, 0.5, 0.4); add("paper", "thumb.wav", 117.6, 0.5, 0.7)
add("st7", "sting.wav", 123.2, 0.6, 2.0); add("hit", "thud.wav", 123.25, 0.7, 0.4)
add("st8", "sting.wav", 126.6, 0.6, 2.0); add("p25a", "pop.wav", 127.3, 0.4, 0.25); add("p25b", "pop.wav", 128.9, 0.4, 0.25)
for n, t in enumerate([132.1, 132.9, 133.6]): add(f"qq{n}", "pop.wav", t, 0.35, 0.25)
add("wind3", "wind.wav", 132.0, 0.25, 4.0)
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
