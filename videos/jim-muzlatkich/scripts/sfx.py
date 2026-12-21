# jim-muzlatkich — tovushlar. Inson ovozi yo'q.
# add(id, fayl, start, volume, duration=None)

# --- 1: muzlatkichga boradi ---
add("st1", "step.wav", 0.34, 0.40, 0.30)
add("st2", "step.wav", 0.66, 0.40, 0.30)

# --- 2: eshik ochiladi ---
add("seal", "creak.wav", 1.40, 0.52, 0.42)
add("dop", "thud.wav", 1.48, 0.62, 0.40)
add("lon", "click.wav", 1.56, 0.34)
add("glow", "light.wav", 1.58, 0.40, 0.70)
add("warm", "chime.wav", 2.06, 0.42, 0.70)

# --- 3: muzqaymoq erigan ---
add("sag", "plop.wav", 3.12, 0.60)
for n, t in enumerate([3.60, 3.90, 4.20]): add(f"dr{n}", "plop.wav", t, 0.38, 0.30)
add("pud", "pour.wav", 3.42, 0.34, 0.90)
add("buz", "buzz.wav", 3.58, 0.26, 1.60)
add("shk1", "sting.wav", 4.14, 0.62, 0.60)
add("thd1", "thud.wav", 4.16, 0.46, 0.36)

# --- 4: tokcha iliq ---
add("tch", "thumb.wav", 4.92, 0.40, 0.26)
add("back", "whoosh.wav", 5.14, 0.36, 0.28)

# --- 5: chiroq yonyapti (tok bor) ---
for n, t in enumerate([5.94, 6.28, 6.62]): add(f"bl{n}", "tick.wav", t, 0.34, 0.14)
add("hmm", "beep.wav", 6.42, 0.26, 0.18)

# --- 6: eshik yopiladi, tushkunlik ---
add("dcl", "slam.wav", 7.34, 0.52, 0.44)
add("sad", "powerdown.wav", 7.88, 0.40, 1.20)

# --- 7: g'oya ---
add("idea", "ding.wav", 8.84, 0.80)
add("idea2", "light.wav", 8.86, 0.50, 0.60)

# --- 8: muzlatkichni tortadi ---
add("st3", "step.wav", 9.60, 0.38, 0.30)
add("st4", "step.wav", 9.86, 0.38, 0.30)
for n, t in enumerate([10.22, 10.64]):
    add(f"rb{n}", "rumble.wav", t, 0.56, 0.60)
    add(f"sc{n}", "crawl.wav", t + 0.04, 0.34, 0.44)

# --- 9: orqa tomon — chang ---
add("cut1", "sweep.wav", 11.18, 0.44, 0.34)
add("wnd1", "wind.wav", 11.30, 0.24, 1.70)
add("see", "beep.wav", 12.70, 0.28, 0.20)
add("sg1", "sting.wav", 13.04, 0.58, 0.60)
add("sg2", "sting.wav", 13.62, 0.42, 0.50)

# --- 10: shnurni sug'uradi ---
add("unp", "pop.wav", 14.58, 0.62)
add("zap", "buzz.wav", 14.62, 0.34, 0.24)

# --- 11: cho'tkani oladi ---
add("box", "clank.wav", 15.40, 0.58, 0.40)
add("lift", "whoosh.wav", 15.50, 0.32, 0.34)
add("rdy", "ping.wav", 16.14, 0.40, 0.34)
add("cut2", "sweep.wav", 16.84, 0.40, 0.32)

# --- 12: TOZALASH — beshta supurish ---
add("cut3", "sweep.wav", 17.38, 0.44, 0.34)
for i in range(5):
    t = 18.26 + i * 1.18
    add(f"sw{i}", "stir.wav", t - 0.02, 0.62, 0.82)
    add(f"sh{i}", "shake.wav", t + 0.06, 0.40, 0.70)
    add(f"pf{i}a", "poof.wav", t + 0.18, 0.46, 0.80)
    add(f"pf{i}b", "poof.wav", t + 0.52, 0.36, 0.70)
    add(f"tk{i}", "tick.wav", t + 0.76, 0.30, 0.14)
add("out1", "whoosh.wav", 24.16, 0.44, 0.36)
add("cln", "chime.wav", 24.32, 0.62, 0.80)
add("cln2", "bell.wav", 24.38, 0.36, 0.80)

# --- 13: ventilyator, tiqilgan chang ---
add("pan", "wind.wav", 24.90, 0.26, 1.50)
add("sg3", "sting.wav", 26.02, 0.56, 0.60)
add("sg4", "sting.wav", 26.54, 0.40, 0.50)
add("grab", "clank.wav", 27.06, 0.30, 0.26)
add("tug", "slurp.wav", 27.64, 0.56, 0.56)
add("pf6", "poof.wav", 27.70, 0.48, 0.80)
add("pf7", "poof.wav", 28.02, 0.34, 0.60)

# --- 14: parrak aylanadi ---
add("flk", "tick.wav", 28.64, 0.42, 0.16)
add("spn", "whoosh.wav", 28.88, 0.50, 0.46)
add("spn2", "wind.wav", 28.92, 0.44, 2.00)
add("air1", "hus.wav", 29.34, 0.34, 0.80)
add("air2", "hus.wav", 29.96, 0.28, 0.80)

# --- 15: qayta ulaydi ---
add("cut4", "sweep.wav", 30.98, 0.42, 0.34)
add("plg", "thud.wav", 31.20, 0.60, 0.40)
add("zp2", "buzz.wav", 31.24, 0.40, 0.30)
add("comp", "rumble.wav", 31.84, 0.46, 1.90)
add("fan1", "wind.wav", 31.96, 0.44, 2.20)
add("ok", "chime.wav", 33.02, 0.60, 0.80)
add("ok2", "bell.wav", 33.08, 0.34, 0.80)

# --- 16: kutish (soat) ---
add("cut5", "sweep.wav", 33.58, 0.40, 0.32)
for n, t in enumerate([34.06, 34.26, 34.46, 34.66, 34.86, 35.06, 35.26]):
    add(f"ck{n}", "tick.wav", t, 0.38, 0.16)
add("wah", "wah.wav", 34.10, 0.30, 1.20)

# --- 17: JIMLIK 36.00 – 36.88 ---

# --- 18: sovuq urildi ---
add("seal2", "creak.wav", 36.88, 0.46, 0.38)
add("cold", "poweron.wav", 36.96, 0.80)
add("cwd", "wind.wav", 37.00, 0.56, 2.20)
add("bel", "bell.wav", 37.04, 0.54, 1.10)
add("chm", "chime.wav", 37.10, 0.48, 0.80)
for n, t in enumerate([37.16, 37.44, 37.72]): add(f"fr{n}", "ping.wav", t, 0.36, 0.30)
add("jmp", "pop.wav", 37.36, 0.40)

# --- 19: muzqaymoqni oladi, yeydi ---
add("take", "pop.wav", 38.96, 0.44)
add("dcl2", "slam.wav", 39.90, 0.46, 0.40)
for n, t in enumerate([40.24, 40.50, 40.76, 41.02]):
    add(f"bt{n}", "crunch.wav", t, 0.40, 0.26)
add("slp", "slurp.wav", 40.30, 0.34, 0.50)
add("end", "chime.wav", 41.30, 0.50, 0.70)
