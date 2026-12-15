# Review: 15 s motion-design showreel

## Creative calls

- One medium, Swiss poster / cut paper: three flat inks (paper #F1F1EF, ink #0B0B0B, one accent #FF4D17), League Gothic display, no gradients, glow or particles.
- Eight techniques in 15 s, each handing off through an object on screen: slit-scan type, zoom through a letter, shape morph with elastic squash, tile cascade into a full-frame flood, an ease curve drawn with a dot riding it on a constant clock, beat-cut kinetic type with a slot-machine roll, a CSS-3D cube orbit and dive into a face, a generative halftone sphere, an accelerating montage, and an iris impact into the end card.
- Sound: every effect is synthesised in `assets/sfx/build_sfx.py` (numpy, seeded) and placed one frame after its picture. This goes against the skill's "no synthesised tones" default because the brief asked for sound made in code.
- Not built: a music bed (the brief asked for effects); a storyline with a narrator.

## Measured

- `check --safe-zone reels`: 0 errors.
- Render: 1080x1920, 30 fps, h264 + aac, 15.0 s, 5.9 MB.
- Audio: −15.1 LUFS integrated, −1.0 dBTP. It was measured, not heard.
- Seams: checked in the rendered MP4 at ±0.05 s around all seven cuts. No flash, no blank frame.

## Warnings kept on purpose

- `line_unread` on the montage and beat words (TIME, SPACE, FEEL, MOVE): these are 0.1–0.5 s flashes cut on the beat by design. Each word is a picture, not a line to read.
- `outside_safe_zone` for the slot-machine roll at 7.5 s: the rolled-away words are clipped by their window and never visible.
- `content_overlap` M/O/V at 1.25–1.5 s: the letters fall past the zooming O on purpose.

## Weakest shot / with more time

- 1.45 s: the zoom through the O leaves a thin paper strip at the left edge for about 2 frames before the orange world. Starting the zoom 2 frames earlier would close it.
- The SHAPE tile flood shows hairline orange seams for about 1 frame at 3.5 s.
