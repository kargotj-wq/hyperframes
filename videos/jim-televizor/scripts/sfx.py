# jim-televizor — tovushlar. Inson ovozi yo'q.
# add(id, fayl, start, volume, duration=None)

# --- 1: baxtli o'yin ---
for n, t in enumerate([0.35, 1.02, 1.55, 2.08]): add(f"g{n}", "click.wav", t, 0.28)

# --- 2: televizor o'ladi ---
add("gl1", "glitch.wav", 3.32, 0.62, 0.30)
add("gl2", "glitch.wav", 3.60, 0.56, 0.26)
add("down", "powerdown.wav", 3.82, 0.80, 1.30)
add("thud1", "thud.wav", 3.88, 0.60, 0.40)

# --- 3: pultni bosadi ---
for n, t in enumerate([4.56, 4.90, 5.24]): add(f"tp{n}", "click.wav", t, 0.40)
add("shk", "shake.wav", 5.52, 0.44, 0.40)

# --- 4: turadi, tugmani bosadi ---
add("up", "hus.wav", 5.86, 0.34, 0.45)
add("cut1", "sweep.wav", 6.84, 0.40, 0.34)
for n, t in enumerate([7.12, 7.48, 7.84]): add(f"pb{n}", "beep.wav", t, 0.30, 0.16)

# --- 5: shnur ---
add("unp", "pop.wav", 8.56, 0.46)
add("inp", "thud.wav", 9.02, 0.50, 0.34)
add("spk1", "buzz.wav", 9.20, 0.40, 0.26)
add("spk2", "ping.wav", 9.22, 0.36, 0.30)

# --- 6: umidsizlik va fikr ---
add("sad", "powerdown.wav", 9.74, 0.34, 1.10)
add("idea", "ding.wav", 12.00, 0.76)
add("idea2", "light.wav", 12.02, 0.46, 0.60)

# --- 7: asbob qutisi ---
add("stp", "step.wav", 12.78, 0.34, 0.30)
add("drag", "rumble.wav", 13.46, 0.40, 0.66)
add("box", "clank.wav", 14.06, 0.56, 0.40)

# --- 8: vintlarni ochadi ---
add("cut2", "sweep.wav", 14.28, 0.42, 0.34)
for i, t0 in enumerate([16.10, 17.22, 18.34, 19.46]):
    for k in range(5): add(f"tk{i}{k}", "tick.wav", t0 + k * 0.13, 0.30, 0.12)
    add(f"out{i}", "ping.wav", t0 + 0.62, 0.34, 0.30)
    add(f"flr{i}", "click.wav", t0 + 1.04, 0.26)
add("creak", "creak.wav", 21.18, 0.44, 0.60)
add("panel", "clank.wav", 21.52, 0.58, 0.44)

# --- 9: plata ---
add("cut3", "sweep.wav", 22.38, 0.42, 0.34)
add("wind", "wind.wav", 22.50, 0.22, 1.60)
add("wow", "chime.wav", 22.72, 0.50, 0.70)
add("smk", "hus.wav", 23.10, 0.24, 0.50)
add("find", "sting.wav", 25.28, 0.56, 0.60)
add("find2", "sting.wav", 25.90, 0.40, 0.50)
add("oh", "beep.wav", 26.80, 0.26, 0.18)

# --- 10: eski kondensatorni oladi ---
add("sz1", "sizzle.wav", 28.62, 0.46, 0.46)
add("pf1", "poof.wav", 28.70, 0.36, 0.34)
add("sz2", "sizzle.wav", 29.14, 0.46, 0.46)
add("pf2", "poof.wav", 29.22, 0.36, 0.34)
add("twz", "clank.wav", 29.94, 0.26, 0.24)
add("pull", "pop.wav", 30.44, 0.46)

# --- 11: yangi kondensator ---
add("pick", "click.wav", 31.58, 0.36)
add("set", "plop.wav", 32.64, 0.44)
add("sz3", "sizzle.wav", 33.60, 0.48, 0.44)
add("sp1", "ping.wav", 33.66, 0.40, 0.32)
add("sz4", "sizzle.wav", 34.12, 0.48, 0.44)
add("sp2", "ping.wav", 34.18, 0.40, 0.32)
add("ok", "chime.wav", 35.06, 0.60, 0.80)
add("ok2", "bell.wav", 35.12, 0.34, 0.80)

# --- 12: yig'adi ---
add("cut4", "sweep.wav", 35.88, 0.42, 0.34)
for n, t in enumerate([36.48, 36.64, 36.80, 36.96]): add(f"sb{n}", "tick.wav", t, 0.34, 0.14)
add("shut", "clank.wav", 37.10, 0.50, 0.36)

# --- 13: yoqadi (38.0–38.85 — JIMLIK) ---
add("cut5", "sweep.wav", 37.48, 0.42, 0.34)
add("press", "click.wav", 37.96, 0.44)
add("on", "poweron.wav", 38.86, 0.82)
add("on2", "bell.wav", 38.92, 0.52, 1.10)
add("on3", "chime.wav", 38.98, 0.46, 0.80)
add("jmp1", "pop.wav", 39.40, 0.34)
add("jmp2", "pop.wav", 39.94, 0.30)

# --- 14: divanga qaytadi ---
add("cut6", "sweep.wav", 40.58, 0.36, 0.30)
for n, t in enumerate([40.70, 41.06, 41.42]): add(f"e{n}", "click.wav", t, 0.26)
