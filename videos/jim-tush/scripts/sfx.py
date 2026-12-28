# ---- TUSH: tovush effektlari ----
# A: xona, kecha
rep("rm", "wind.wav", 0.0, 3.2, 1.6, 0.13)
add("br1", "hus.wav", 0.60, 0.09); add("br2", "hus.wav", 2.10, 0.08)

# pol suvga aylanadi
add("wtp", "poof.wav", 2.95, 0.26, 1.2)
for k in range(7):
    add("rp%d" % k, "sweep.wav", 3.10 + k * 0.52, 0.13, 0.60)
rep("wt", "wind.wav", 3.20, 6.40, 1.6, 0.17)
add("wk1", "hus.wav", 4.58, 0.26)
add("wk2", "ping.wav", 4.64, 0.20)
add("ck1", "click.wav", 5.30, 0.18)

# devorlar ochiladi
for k in range(5):
    add("op%d" % k, "sweep.wav", 6.32 + k * 0.12, 0.26, 0.55)
add("op5", "whoosh.wav", 6.90, 0.38)
add("fl1", "whoosh.wav", 7.10, 0.26, 1.4)
add("cu1", "whoosh.wav", 8.52, 0.46)

# B: tush o'rmoni
add("ld1", "thud.wav", 9.64, 0.38)
add("ld2", "poof.wav", 9.66, 0.34)
add("lk1", "click.wav", 10.24, 0.20)
add("lk2", "click.wav", 11.00, 0.18)
for i in range(1, 9):
    add("bp%d" % i, "pop.wav", 11.60 + (i - 1) * 0.52, 0.30)
for k in range(11):
    add("s1%d" % k, "step.wav", 11.84 + k * 0.232, 0.24)

# AG'DARILISH
add("fr1", "rumble.wav", 14.28, 0.40, 4.2)
for k in range(6):
    add("fs%d" % k, "sweep.wav", 14.40 + k * 0.66, 0.18, 0.90)
rep("fw", "wind.wav", 14.40, 18.20, 1.5, 0.21)
add("fe1", "sting.wav", 18.34, 0.22)

# shiftda yurish
for k in range(10):
    add("s2%d" % k, "step.wav", 18.56 + k * 0.232, 0.24)

# chekka
add("ed1", "sting.wav", 20.82, 0.30)
add("ed2", "hus.wav", 21.26, 0.22)
add("ed3", "whoosh.wav", 21.54, 0.44)
add("cu2", "whoosh.wav", 22.12, 0.52)
add("cu3", "rumble.wav", 22.14, 0.30, 1.4)

# tunnel
for k in range(13):
    add("tn%d" % k, "sweep.wav", 22.26 + k * 0.17, 0.22, 0.34)
rep("tw", "wind.wav", 22.30, 24.40, 1.0, 0.22)

# fonarlar maydoni
add("lg1", "chime.wav", 24.58, 0.40)
add("lg2", "ping.wav", 24.72, 0.24)
rep("lw", "wind.wav", 25.40, 31.60, 2.6, 0.12)
add("lg3", "ping.wav", 27.60, 0.16)
add("lg4", "ping.wav", 29.90, 0.14)
add("rh1", "hus.wav", 32.00, 0.20)
add("tc1", "chime.wav", 34.86, 0.52)
add("tc2", "ping.wav", 34.92, 0.30)

# orqaga uchadi
for k in range(3):
    add("rb%d" % k, "whoosh.wav", 35.70 + k * 0.52, 0.34)
add("rb3", "rumble.wav", 36.10, 0.34, 1.3)
add("rb4", "thud.wav", 37.40, 0.44)

# A: tong
rep("mb", "birds.wav", 37.56, 47.00, 4.4, 0.19)
add("up1", "hus.wav", 38.28, 0.28)
add("up2", "thud.wav", 38.32, 0.20, 0.34)
add("lk3", "click.wav", 39.90, 0.17)
add("lk4", "click.wav", 41.00, 0.15)
add("nh1", "click.wav", 42.34, 0.20)
add("op6", "chime.wav", 44.08, 0.46)
add("op7", "ping.wav", 44.14, 0.28)
add("en1", "chime.wav", 46.40, 0.22)
