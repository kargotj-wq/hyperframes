# jim-soya — tovushlar. Inson ovozi yo'q.
# add(id, fayl, start, volume, duration=None)

# --- fon: quyoshli kun ---
add("amb0", "birds.wav", 0.00, 0.17)
add("amb1", "birds.wav", 6.20, 0.14)
add("amb2", "birds.wav", 21.20, 0.18)
add("amb3", "birds.wav", 27.40, 0.16)

# --- 1: salom beradi, soya javob bermaydi ---
add("w0", "hus.wav", 0.14, 0.17, 0.34)
add("w1", "hus.wav", 0.66, 0.14, 0.30)
add("lk", "hus.wav", 1.74, 0.20, 0.42)
add("sl", "hus.wav", 2.50, 0.16, 0.52)
add("sh1", "sting.wav", 3.44, 0.30, 0.70)

# --- 2: sakraydi ---
add("jmp", "hus.wav", 4.04, 0.26, 0.34)
add("lnd", "thud.wav", 4.38, 0.46, 0.50)

# --- 3: ikkiga ajraladi ---
for n, t in enumerate([5.42, 5.72, 6.02]): add(f"a{n}", "step.wav", t, 0.34, 0.28)
add("sh2", "click.wav", 6.62, 0.26, 0.30)
for n, t in enumerate([7.62, 7.81, 8.00, 8.19, 8.38]): add(f"b{n}", "step.wav", t, 0.40, 0.24)

# --- 4: soya tik turadi va ketadi ---
add("up1", "rumble.wav", 9.96, 0.42, 1.60)
add("up2", "whoosh.wav", 10.04, 0.34, 0.80)
add("sh3", "sting.wav", 10.32, 0.34, 0.80)
add("rec", "thud.wav", 10.62, 0.30, 0.42)
for n, t in enumerate([11.32, 11.60, 11.88, 12.16, 12.44, 12.72]):
    add(f"c{n}", "step.wav", t, 0.26 - n * 0.03, 0.26)
add("gone", "sweep.wav", 12.50, 0.26, 0.90)

# --- 5: yolg'iz ---
for n, t in enumerate([13.62, 13.96, 14.30, 14.64]): add(f"d{n}", "step.wav", t, 0.26, 0.28)
add("rch", "hus.wav", 15.44, 0.16, 0.44)
add("wnd", "wind.wav", 16.40, 0.26)
add("wnd2", "wind.wav", 19.60, 0.20)

# --- 6: soya qaytadi ---
for n, t in enumerate([20.72, 20.98, 21.24, 21.50, 21.76]): add(f"e{n}", "step.wav", t, 0.22, 0.26)
add("see", "pop.wav", 22.32, 0.30, 0.34)

# --- 7: sovg'a va rang ---
add("put", "pop.wav", 24.62, 0.38, 0.40)
add("bnd", "hus.wav", 25.54, 0.16, 0.50)
add("bloom", "chime.wav", 26.36, 0.52)
add("bl2", "poof.wav", 26.40, 0.28, 0.60)
add("lift", "hus.wav", 26.66, 0.18, 0.46)
add("joy", "ping.wav", 27.14, 0.26, 0.60)

# --- 8: birga salom (loop) ---
for n, t in enumerate([28.92, 29.20, 29.48]): add(f"f{n}", "step.wav", t, 0.28, 0.26)
add("wv1", "hus.wav", 30.14, 0.20, 0.36)
add("wv2", "hus.wav", 30.66, 0.16, 0.32)
