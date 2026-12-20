# jim-tovuq — tovushlar. Inson ovozi yo'q.
# add(id, fayl, start, volume, duration=None)

# --- 1: o'ynab o'tiribdi ---
for n, t in enumerate([0.35, 1.02, 1.55, 2.08]): add(f"cl{n}", "click.wav", t, 0.16)
add("grab1", "pop.wav", 2.44, 0.22)
for n, t in enumerate([2.98, 3.22, 3.46, 3.70]): add(f"ch1{n}", "crunch.wav", t, 0.5 - n * 0.06)
add("cut1", "sweep.wav", 4.10, 0.26)
add("cut2", "sweep.wav", 5.85, 0.26)
for n, t in enumerate([6.20, 6.62, 6.98, 7.26]): add(f"cl2{n}", "click.wav", t, 0.16)
add("crash", "thud.wav", 7.32, 0.4)
add("crash2", "glitch.wav", 7.34, 0.26)
add("grab2", "pop.wav", 8.52, 0.22)
for n, t in enumerate([9.02, 9.25, 9.48, 9.71, 9.94]): add(f"ch2{n}", "crunch.wav", t, 0.5 - n * 0.05)
# paypaslash — bo'sh tovoq
for n, t in enumerate([11.48, 11.76, 12.04]): add(f"sc{n}", "crawl.wav", t, 0.3, 0.38)
add("shock", "sting.wav", 12.12, 0.4)
add("bone", "stone.wav", 13.06, 0.34)
add("sad", "powerdown.wav", 13.00, 0.26, 1.0)
add("mad", "growl.wav", 13.92, 0.34, 0.9)
add("idea", "ding.wav", 14.50, 0.5)
add("idea2", "light.wav", 14.52, 0.32)
add("rise", "whoosh.wav", 14.92, 0.3)

# --- 2: oshxona ---
add("cut3", "sweep.wav", 15.36, 0.3)
add("pour1", "pour.wav", 16.44, 0.46)
add("puff1", "poof.wav", 17.04, 0.26)
add("pour2", "pour.wav", 18.88, 0.5)
for n, t in enumerate([20.74, 21.08, 21.42, 21.76]): add(f"st{n}", "stir.wav", t, 0.34, 0.34)
add("lift1", "plop.wav", 22.88, 0.3)
add("drop1", "plop.wav", 24.28, 0.38)
for n, t in enumerate([24.72, 25.02, 25.32]): add(f"sh{n}", "shake.wav", t, 0.3, 0.3)
add("puff2", "poof.wav", 24.62, 0.3)
add("lift2", "clank.wav", 25.96, 0.24)

# --- 3: o'choq ---
add("cut4", "sweep.wav", 26.41, 0.3)
add("fire", "poweron.wav", 26.52, 0.26)
rep("szl", "sizzle.wav", 26.70, 33.30, 3.80, 0.34, 3.9)
for n, t in enumerate([27.58, 28.20, 28.80]): add(f"dp{n}", "plop.wav", t, 0.46)
for n, t in enumerate([27.62, 28.24, 28.84]): add(f"bz{n}", "buzz.wav", t, 0.18, 0.5)
add("skim", "clank.wav", 32.94, 0.3)
add("shine", "chime.wav", 33.60, 0.42)
add("shine2", "ping.wav", 33.64, 0.3)

# --- 4: xonaga qaytish ---
add("cut5", "sweep.wav", 34.56, 0.3)
add("grab3", "pop.wav", 35.76, 0.24)
for n, t in enumerate([36.28, 36.51, 36.74, 36.97, 37.20]): add(f"ch3{n}", "crunch.wav", t, 0.52 - n * 0.05)
add("yum", "chime.wav", 37.48, 0.3)
for n, t in enumerate([38.96, 39.38, 39.80]): add(f"cl3{n}", "click.wav", t, 0.15)
