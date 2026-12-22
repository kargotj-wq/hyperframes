# jim-yangi-yil — tovushlar. Inson ovozi yo'q.
# add(id, fayl, start, volume, duration=None)

# --- 1: xonaga kiradi ---
for n, t in enumerate([0.20, 0.50, 0.80, 1.10, 1.40]): add(f"st{n}", "step.wav", t, 0.40, 0.30)
add("look", "hus.wav", 1.76, 0.26, 0.40)

# --- 2: o'yinchoqlarni osadi ---
for n, t in enumerate([2.50, 3.40, 4.30, 5.20, 6.10]):
    add(f"bb{n}", "pop.wav", t, 0.50, 0.32)
    add(f"bp{n}", "ping.wav", t + 0.08, 0.30, 0.52)
    add(f"br{n}", "hus.wav", t - 0.28, 0.20, 0.26)

# --- 3: mishura ---
for n, t in enumerate([6.95, 7.37, 7.79]): add(f"tn{n}", "sweep.wav", t, 0.40, 0.44)
add("prd", "chime.wav", 9.06, 0.38, 0.80)

# --- 4: girlyandani osadi ---
for n, t in enumerate([10.60, 11.22, 11.84, 12.46]):
    add(f"gw{n}", "sweep.wav", t, 0.36, 0.46)
    add(f"gc{n}", "click.wav", t + 0.20, 0.24)
    add(f"gk{n}", "clank.wav", t + 0.30, 0.18, 0.30)

# --- 5: vilka — va hech narsa ---
add("pw", "whoosh.wav", 13.96, 0.32, 0.44)
add("pi1", "click.wav", 14.44, 0.52)
add("pk1", "clank.wav", 14.46, 0.34, 0.34)
add("nope", "thud.wav", 14.88, 0.30, 0.34)
add("po2", "click.wav", 14.98, 0.38)
add("pi2", "click.wav", 15.32, 0.50)
add("pk2", "clank.wav", 15.34, 0.32, 0.34)
add("shk", "hus.wav", 15.74, 0.26, 0.40)

# --- 6: soat 23:46 ---
for n, t in enumerate([16.42, 16.66, 16.90, 17.14]): add(f"tk{n}", "tick.wav", t, 0.46)

# --- 7: girlyandani ko'zdan kechiradi ---
add("lean", "hus.wav", 17.84, 0.24, 0.40)

# =============== B: MAKRO ===============
add("cut1", "whoosh.wav", 18.78, 0.42, 0.52)
for n, t in enumerate([19.90, 20.92, 21.94]): add(f"gl{n}", "ping.wav", t, 0.28, 0.52)
add("zm", "whoosh.wav", 23.30, 0.34, 0.46)
add("found", "sting.wav", 23.90, 0.60, 0.80)
add("fdt", "thud.wav", 23.92, 0.40, 0.36)

# qo'l keladi, buraydi
add("hin", "hus.wav", 24.34, 0.34, 0.50)
add("spin1", "vaultspin.wav", 25.10, 0.42, 1.30)
add("crk1", "creak.wav", 25.40, 0.24, 0.60)
add("out", "pop.wav", 26.52, 0.52, 0.34)
add("dead", "powerdown.wav", 27.20, 0.30, 0.90)
add("hout", "whoosh.wav", 28.22, 0.30, 0.44)

# yangi lampochka
add("hin2", "hus.wav", 29.04, 0.34, 0.50)
add("spin2", "vaultspin.wav", 30.00, 0.44, 1.26)
add("seat", "click.wav", 31.22, 0.56)
add("seak", "clank.wav", 31.24, 0.36, 0.34)
add("hout2", "whoosh.wav", 31.94, 0.30, 0.44)
add("pull", "hus.wav", 32.02, 0.26, 0.46)

# --- YECHIM: girlyanda yonadi ---
add("pon", "poweron.wav", 33.18, 0.46, 1.00)
add("lgt", "light.wav", 33.22, 0.42, 1.20)
for n in range(6): add(f"lb{n}", "ping.wav", 33.20 + n * 0.42, 0.44, 0.58)
for n in range(6): add(f"lk{n}", "click.wav", 33.20 + n * 0.42, 0.22)
add("lgs", "chime.wav", 35.60, 0.40, 0.90)

# =============== A: ARCHA YONDI ===============
add("cut2", "whoosh.wav", 36.58, 0.42, 0.52)
add("wow", "sting.wav", 36.72, 0.52, 0.70)
add("joy", "chime.wav", 37.26, 0.44, 0.90)
add("ding1", "ding.wav", 37.60, 0.34, 0.70)

# --- yulduz: yetolmaydi ---
add("stp1", "step.wav", 39.40, 0.36, 0.30)
add("stp2", "step.wav", 39.74, 0.36, 0.30)
add("rch", "hus.wav", 40.10, 0.28, 0.44)
add("jmp", "thud.wav", 40.78, 0.40, 0.36)

# --- qutini tortadi, ustiga chiqadi ---
add("drag", "sweep.wav", 41.38, 0.44, 0.74)
add("dgs", "stone.wav", 41.44, 0.24, 0.60)
add("up", "thud.wav", 42.44, 0.44, 0.40)

# --- yulduz ---
add("stx", "pop.wav", 42.94, 0.50, 0.34)
add("stl", "light.wav", 43.40, 0.44, 0.90)
add("stc", "chime.wav", 43.44, 0.46, 1.00)
add("std", "ding.wav", 43.52, 0.38, 0.80)
add("down", "thud.wav", 44.06, 0.40, 0.38)

# --- soat: 23:59 -> 00:00 ---
for n, t in enumerate([44.44, 44.70, 44.96, 45.22, 45.48]): add(f"tc{n}", "tick.wav", t, 0.50)
add("mid", "bell.wav", 45.84, 0.66)
add("midd", "ding.wav", 45.92, 0.42, 1.20)

# --- JIMLIK 46.40 - 47.10 (faqat qo'ng'iroq jarangi) ---

# --- derazada birinchi mushak ---
add("bm1", "thud.wav", 47.62, 0.56, 0.50)
add("pf1", "poof.wav", 47.64, 0.46, 0.80)

# =============== C: TASHQARIDAN ===============
add("cut3", "whoosh.wav", 48.46, 0.42, 0.56)
add("wnd", "wind.wav", 48.52, 0.18, 3.40)
for n, t in enumerate([48.70, 49.22, 49.84, 50.34, 50.78, 51.12]):
    add(f"fb{n}", "thud.wav", t, 0.48, 0.48)
    add(f"fp{n}", "poof.wav", t + 0.03, 0.42, 0.90)
    add(f"fd{n}", "ding.wav", t + 0.10, 0.22, 0.60)
add("fin", "chime.wav", 50.96, 0.38, 1.00)
