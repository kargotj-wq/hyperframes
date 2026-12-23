#!/usr/bin/env python3
"""Blocktown yomgir: scene.tpl.html -> compositions/scene.html + index.html (python3 -I scripts/build.py)"""
import os, wave
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUR = 32.0
tpl = open(os.path.join(ROOT, "scripts", "scene.tpl.html")).read()
open(os.path.join(ROOT, "compositions", "scene.html"), "w").write(tpl.replace("__DUR__", str(DUR)))
def wlen(f):
    w = wave.open(os.path.join(ROOT, "assets", "sfx", f)); return w.getnframes() / w.getframerate()
raw = []
def add(i, f, s, vol, d=None): raw.append((i, f, round(s, 2), d, vol))
def rep(prefix, f, t0, t1, gap, vol, d=None):
    t, k = t0, 0
    while t < t1:
        add(f"{prefix}{k}", f, t, vol, d); t += gap; k += 1
exec(open(os.path.join(ROOT, "scripts", "sfx.py")).read())
sfx, lanes = [], {}
for i, f, s, d, vol in sorted(raw, key=lambda r: r[2]):
    dd = round(min(d if d else wlen(f), wlen(f)), 2)
    if s + dd > DUR: dd = round(max(0.05, DUR - s), 2)
    tr = 3
    while lanes.get(tr, -1) > s: tr += 1
    lanes[tr] = s + dd + 0.01
    sfx.append((i, f, s, dd, tr, vol))
tracks = ['    <audio id="music" class="clip" src="assets/music/score.wav" data-start="0" data-duration="%s" data-track-index="1" data-volume="0.88"></audio>' % DUR]
for i, f, s, d, tr, v in sfx:
    tracks.append('    <audio id="%s" class="clip" src="assets/sfx/%s" data-start="%s" data-duration="%s" data-track-index="%d" data-volume="%s"></audio>' % (i, f, s, d, tr, v))
html = """<!doctype html>
<html lang="uz">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/js/gsap.min.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      #root { position: relative; width: 100%%; height: 100%%; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="%s" data-width="1080" data-height="1920">
      <div id="scene" data-composition-id="scene" data-composition-src="compositions/scene.html" data-start="0" data-duration="%s" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
%s
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
  </body>
</html>
""" % (DUR, DUR, "\n".join(tracks))
open(os.path.join(ROOT, "index.html"), "w").write(html)
print("OK", DUR, "s,", len(raw), "sfx, lanes:", max(lanes) if lanes else 0)
