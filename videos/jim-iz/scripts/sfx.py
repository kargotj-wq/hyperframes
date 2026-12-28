# ---- IZ: tovush effektlari ----
# sovuq shamol butun film davomida
rep("w1", "wind.wav", 0.0,  22.0, 2.4, 0.26)
rep("w2", "wind.wav", 22.0, 34.4, 2.2, 0.30)
rep("w3", "wind.wav", 34.4, 42.0, 2.8, 0.20)
rep("w4", "wind.wav", 42.0, 45.6, 3.0, 0.22)

# shamol ro'molchani uchiradi
add("g1", "sweep.wav", 2.26, 0.36, 1.5)
add("g2", "whoosh.wav", 2.34, 0.30)
add("g3", "hus.wav", 3.84, 0.22)

# izlarni ko'radi
add("n1", "ping.wav", 3.72, 0.20)

# quvish — qadamlar tezlashadi
for k in range(11):
    add("a%d" % k, "step.wav", 6.30 + k * 0.27, 0.26)
for k in range(16):
    add("b%d" % k, "step.wav", 9.28 + k * 0.205, 0.28)
for k in range(22):
    add("c%d" % k, "step.wav", 12.68 + k * 0.168, 0.30)
for k in range(17):
    add("d%d" % k, "step.wav", 16.48 + k * 0.20, 0.27)

# qizilni ko'radi — to'xtaydi
add("st1", "sting.wav", 20.26, 0.22, 1.4)
for k in range(5):
    add("e%d" % k, "step.wav", 22.08 + k * 0.30, 0.22)

# oladi
add("pk1", "hus.wav", 24.70, 0.26)
add("pk2", "pop.wav", 24.78, 0.14)

# oyog'ini iz yoniga qo'yadi
add("ft1", "step.wav", 28.26, 0.30)
add("ft2", "poof.wav", 29.08, 0.30, 0.70)
add("ft3", "thud.wav", 29.30, 0.26, 0.40)

# HAQIQAT
add("rv1", "sweep.wav", 29.84, 0.34, 1.8)
add("rv2", "rumble.wav", 29.96, 0.40, 3.0)
add("rv3", "sting.wav", 30.08, 0.26, 2.0)

# o'tiradi — deyarli jimlik
add("si1", "thud.wav", 34.90, 0.20, 0.50)
add("si2", "hus.wav", 35.10, 0.12)

# ro'molchani o'raydi, turadi
add("up1", "hus.wav", 40.02, 0.22)
add("up2", "thud.wav", 41.10, 0.20, 0.40)

# doiradan chiqadi — qat'iy qadamlar
for k in range(7):
    add("f%d" % k, "step.wav", 42.18 + k * 0.26, 0.34)
add("ex1", "sweep.wav", 43.46, 0.32, 1.6)
add("ex2", "chime.wav", 44.86, 0.26)
