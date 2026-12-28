# ---- BIR YIL: tovush effektlari ----
# BAHOR
rep("sb", "birds.wav", 0.0, 8.00, 3.4, 0.20)
rep("sw", "wind.wav", 0.0, 8.00, 3.2, 0.11)
for k in range(9):
    add("st%d" % k, "step.wav", 0.14 + k * 0.24, 0.24)
for k in range(3):
    t = 3.40 + k * 0.46
    add("dg%d" % k, "thud.wav", t + 0.18, 0.30, 0.34)
    add("dp%d" % k, "poof.wav", t + 0.20, 0.22, 0.60)
add("sd1", "click.wav", 5.02, 0.26)
add("sd2", "poof.wav", 5.46, 0.30)
add("pt1", "thud.wav", 6.04, 0.18, 0.28)
add("pt2", "thud.wav", 6.44, 0.16, 0.28)

# YOMG'IR
add("th1", "rumble.wav", 8.10, 0.34, 2.0)
rep("rn", "wind.wav", 8.30, 12.10, 0.85, 0.34)
rep("rh", "hus.wav", 8.50, 11.90, 0.62, 0.13)
add("sp1", "chime.wav", 10.10, 0.34)
add("sp2", "ping.wav", 10.18, 0.24)

# YOZ
rep("ub", "birds.wav", 12.10, 22.20, 3.6, 0.22)
rep("uw", "wind.wav", 12.40, 22.20, 3.4, 0.10)
add("gr1", "sweep.wav", 13.10, 0.20, 1.6)
add("gr2", "sweep.wav", 15.00, 0.16, 1.6)
for k in range(7):
    add("s2%d" % k, "step.wav", 14.24 + k * 0.26, 0.24)
add("si1", "hus.wav", 17.62, 0.20)

# KUZ
rep("aw", "wind.wav", 22.30, 34.00, 1.9, 0.26)
add("ag1", "sweep.wav", 22.40, 0.28, 1.4)
add("ag2", "sweep.wav", 26.20, 0.24, 1.4)
add("ag3", "sweep.wav", 30.40, 0.26, 1.4)
for k in range(12):
    add("lv%d" % k, "hus.wav", 25.60 + k * 0.72, 0.10, 0.50)
add("ct1", "ping.wav", 31.66, 0.30)

# QISH — deyarli jimlik
rep("ww", "wind.wav", 34.00, 43.60, 2.6, 0.17)
add("wc1", "hus.wav", 36.40, 0.08)
add("wc2", "hus.wav", 39.80, 0.07)

# BAHOR QAYTADI — qushlar qaytadi
rep("fb", "birds.wav", 43.70, 51.60, 3.0, 0.26)
rep("fw", "wind.wav", 44.20, 51.40, 3.2, 0.10)
add("bl1", "chime.wav", 45.58, 0.40)
for k in range(8):
    add("bl%d" % (k + 2), "pop.wav", 45.64 + k * 0.26, 0.16)
add("blp", "ping.wav", 47.40, 0.22)
add("blq", "chime.wav", 50.20, 0.20)
