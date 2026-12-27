# ---- UCHISH: tovush effektlari ----
# A SAHNA — tabiat foni
rep("amb", "birds.wav", 0.0, 30.0, 6.0, 0.17)
rep("wnd", "wind.wav", 0.0, 4.2, 2.1, 0.30)
add("w1", "hus.wav", 0.25, 0.14); add("w2", "hus.wav", 1.05, 0.12); add("w3", "hus.wav", 1.95, 0.13)

# 1-urinish
add("cr1", "hus.wav", 3.42, 0.22)
add("jm1", "whoosh.wav", 3.76, 0.46)
for k in range(6):
    add("fl%d" % k, "sweep.wav", 3.86 + k * 0.21, 0.17, 0.20)
rep("fw", "wind.wav", 4.20, 5.30, 0.55, 0.40)
add("td1", "thud.wav", 5.31, 0.80)
add("pf1", "poof.wav", 5.33, 0.52)
add("rm1", "rumble.wav", 5.32, 0.34, 1.0)
add("st1", "sting.wav", 5.40, 0.20)
add("up1", "hus.wav", 5.92, 0.18)
add("ck1", "click.wav", 6.66, 0.26)

# qayta qurish
for k in range(8):
    add("sp%d" % k, "step.wav", 8.70 + k * 0.25, 0.26)
for k in range(5):
    t = 11.10 + k * 0.38
    add("hm%d" % k, "thud.wav", t + 0.30, 0.34, 0.34)
    add("hc%d" % k, "click.wav", t + 0.31, 0.22)
add("nw1", "pop.wav", 13.11, 0.46)
add("nw2", "chime.wav", 13.14, 0.34)

# 2-urinish
for k in range(4):
    add("rn%d" % k, "step.wav", 14.02 + k * 0.19, 0.28)
add("cut1", "whoosh.wav", 14.86, 0.34, 0.5)
add("jm2", "whoosh.wav", 15.44, 0.52)
rep("gl", "wind.wav", 15.60, 17.10, 0.75, 0.34)
add("gst", "sting.wav", 17.18, 0.52)
add("gr2", "rumble.wav", 17.20, 0.46, 1.4)
for k in range(3):
    add("tb%d" % k, "sweep.wav", 17.40 + k * 0.42, 0.26, 0.38)
add("td2", "thud.wav", 18.63, 0.95)
add("pf2", "poof.wav", 18.65, 0.62)
add("rm2", "rumble.wav", 18.64, 0.42, 1.2)
add("up2", "hus.wav", 19.20, 0.20)

# barg
rep("lw", "wind.wav", 20.80, 24.60, 1.9, 0.20)
add("lf1", "sweep.wav", 21.45, 0.12, 0.6)
add("lnd", "ping.wav", 24.80, 0.30)
add("id1", "chime.wav", 25.98, 0.52)
add("id2", "pop.wav", 26.00, 0.38)

# egri qanot
for k in range(4):
    t = 27.42 + k * 0.26
    add("bd%d" % k, "click.wav", t + 0.20, 0.26)
    add("be%d" % k, "thud.wav", t + 0.21, 0.22, 0.26)
add("nw3", "pop.wav", 28.51, 0.48)
add("nw4", "chime.wav", 28.54, 0.40)
for k in range(4):
    add("rr%d" % k, "step.wav", 29.12 + k * 0.16, 0.30)

# SAKRASH va PARVOZ
add("jm3", "whoosh.wav", 30.40, 0.72)
add("ri3", "sweep.wav", 30.48, 0.34)
add("cut2", "whoosh.wav", 31.42, 0.60)
rep("fly", "wind.wav", 31.60, 38.60, 1.6, 0.30)
add("cld", "hus.wav", 39.40, 0.36)
add("cld2", "sweep.wav", 39.60, 0.22, 0.9)
rep("hi", "wind.wav", 39.00, 46.80, 2.4, 0.19)
rep("bf", "birds.wav", 41.40, 46.00, 3.0, 0.20)
add("fin", "chime.wav", 45.00, 0.22)
