GOAL: In 15 s the viewer sees one designer move through eight motion techniques without a single dead frame, and ends on "MAKE IT MOVE."
OUTPUT: HyperFrames, 1080 x 1920, 30 fps
TIME: 15 s x 30 = 450 frames; grid 120 BPM = 15 frames per beat; every layout change lands on a beat (0.5 s)
LOOK: Swiss poster / cut-paper planes. Three flat inks and nothing else:
paper #F1F1EF, ink #0B0B0B, ONE accent "signal orange" #FF4D17 (one focal thing per frame, or the whole ground as a flood).
No gradients, no glow, no shadows except one flat contact shadow under the cube (18% ink).
Display: League Gothic 400, 200-620 px, tracking 0; small line: Inter 700, 40 px.
Grain 3% static noise over everything; no vignette.
OBJECTS: the word MOVE; a square that becomes a circle; a 4x7 tile grid; an ease curve with a riding dot;
a solid cube with one orange face; a halftone sphere lit from a turning light.
MOTION: enter expo.out / power4.out (long tail), camera + morph power2.inOut, exits and zoom-through power3.in,
springs back.out(1.6) / elastic.out(1, 0.55) on position & scale only, never on colour or opacity.
Exits 40-50% of entrances. Letters 0.04-0.06 s apart, tiles 0.03 s.
SHOTS: 0.00-1.55 TYPE frame 0 = "MOVE" filling the width. Slit-scan: 6 strips shear apart and snap back; M V E drop, the O turns orange and the camera zooms through its stroke -> orange world.
1.50-3.60 SHAPE "SHAPE." A black square springs in, squashes into a circle, shatters into a 4x7 tile grid, tiles turn 90 deg, then fly out to tile the whole frame -> black world.
3.55-5.50 EASE "EASE". A white power4 curve draws itself; an orange dot rides it at constant clock so the ease is visible, with a 4-ghost trail, then whips off top-right.
5.50-7.55 RHYTHM Hard cuts on four beats: TIME (white, orange bar) / SPACE (black, letters spread) / RHY THM (orange, lines whip in) / slot-machine word landing on FEEL, which collapses to a line.
7.55-9.60 DEPTH A solid cube grows out of that line, orbits on one power2.inOut move until its orange face fronts the camera, then the camera dives into the face -> orange world.
9.55-11.55 SYSTEMS A halftone sphere: 20x36 dot grid, dot size = shading under a turning light; then a ripple wipes every dot away from the centre.
11.55-12.7 MONTAGE 8 hard cuts accelerating 0.18 -> 0.08 s through the film's own objects, then 0.2 s of near silence on one orange point.
12.7-15.0 END Impact: the point irises open into orange; "MAKE IT / MOVE." slams word by word and holds dead still 1.6 s.
SOUND: all effects synthesised in code (assets/sfx/build_sfx.py, seeded): thumps, swishes, ticks, scribble, rumble, shimmer, riser, impact;
a soft kick on every beat 5.5-11.5 keeps the grid; silence before the impact.
BANNED: dark void with small floating things; glow, bloom, neon, particles as decoration; purple/blue gradients; glass cards;
serif display, mono caps labels, numbered 01/02 labels; everything fading + sliding up; titles moving after they land;
HUD/corner brackets; logo in a corner; a second accent colour.
QA: t=0 (thumbnail reads MOVE), 1.45 (zoom fills orange), 2.6 (tile grid), 4.4 (dot on curve), 6.2 / 6.7 / 7.2 (beat layouts),
8.6 (cube in 3D), 10.4 (halftone sphere reads as a sphere), 12.0 (montage frame), 14.5 (end card, inside the Reels safe zone).
