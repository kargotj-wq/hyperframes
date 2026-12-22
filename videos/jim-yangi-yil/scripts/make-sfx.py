#!/usr/bin/env python3
"""Oshxona tovushlari (numpy). python3 -I scripts/make-sfx.py"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile
SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "sfx")
rng = np.random.default_rng(777)
def t_(d): return np.arange(int(d*SR))/SR
def nz(d): return rng.standard_normal(int(d*SR))
def bp(x,a,b,o=3): return signal.sosfilt(signal.butter(o,[a,b],"band",fs=SR,output="sos"),x)
def lp(x,f,o=4): return signal.sosfilt(signal.butter(o,f,"low",fs=SR,output="sos"),x)
def hp(x,f,o=3): return signal.sosfilt(signal.butter(o,f,"high",fs=SR,output="sos"),x)
def save(n,x,peak=0.85):
    x = x/max(np.max(np.abs(x)),1e-9)*peak
    wavfile.write(os.path.join(OUT,n), SR, (x*32767).astype(np.int16)); print(" ", n, round(len(x)/SR,2),"s")

# CRUNCH — qisqa, quruq, bir necha mikro-yoriq
d=0.34; tt=t_(d); y=np.zeros_like(tt)
for k in range(9):
    s=int((0.004+0.03*k**1.4)*SR)
    if s>=len(tt): break
    seg=bp(nz(d-s/SR),900,6500)*np.exp(-t_(d-s/SR)*(40+k*9))*(0.95**k)
    y[s:s+len(seg)]+=seg
y+=bp(nz(d),200,1200)*np.exp(-tt*26)*0.5
save("crunch.wav", y)

# SIZZLE — uzun, chirsillash (4 s, takror qo'yiladi)
d=4.0; tt=t_(d)
y=hp(nz(d),1800)*(0.35+0.2*np.sin(2*np.pi*3.1*tt)+0.12*np.sin(2*np.pi*7.7*tt))
pops=np.zeros_like(tt)
for k in range(150):
    s=int(rng.uniform(0,d-0.05)*SR); seg=bp(nz(0.04),2000,9000)*np.exp(-t_(0.04)*90)
    pops[s:s+len(seg)]+=seg*rng.uniform(0.3,1.0)
y=y*0.55+pops*0.9
y*=np.minimum(1,tt/0.25)*np.minimum(1,(d-tt)/0.25)
save("sizzle.wav", y, 0.7)

# POUR — suyuqlik quyilishi
d=1.3; tt=t_(d)
y=bp(nz(d),400,3000)*(0.5+0.5*np.sin(2*np.pi*9*tt))
bl=np.zeros_like(tt)
for k in range(40):
    s=int(rng.uniform(0.05,d-0.1)*SR); f=rng.uniform(380,1300); dd=0.09
    seg=np.sin(2*np.pi*f*np.exp(t_(dd)*2.2)*t_(dd))*np.exp(-t_(dd)*30)
    bl[s:s+len(seg)]+=seg*rng.uniform(0.2,0.7)
y=y*0.6+bl*0.5
y*=np.minimum(1,tt/0.12)*np.minimum(1,(d-tt)/0.3)
save("pour.wav", y, 0.75)

# POOF — un portlashi
d=1.5; tt=t_(d)
y=lp(nz(d),1100)*np.exp(-tt*4.2)+bp(nz(d),120,500)*np.exp(-tt*8)*0.8
y[:int(0.05*SR)]*=np.linspace(0,1,int(0.05*SR))
save("poof.wav", y, 0.8)

# STIR — kosada aralashtirish
d=1.8; tt=t_(d); y=np.zeros_like(tt)
for k in range(14):
    s=int((0.05+k*0.125)*SR); dd=0.16
    if s+int(dd*SR)>=len(tt): break
    seg=bp(nz(dd),600,4200)*np.exp(-t_(dd)*14)*(0.6+0.4*np.sin(np.pi*t_(dd)/dd))
    y[s:s+len(seg)]+=seg*(0.8+0.2*np.sin(k))
save("stir.wav", y, 0.6)

# SHAKE — ziravor/un qopini silkitish
d=1.2; tt=t_(d); y=np.zeros_like(tt)
for k in range(26):
    s=int(rng.uniform(0.02,d-0.05)*SR); dd=0.045
    seg=hp(nz(dd),3500)*np.exp(-t_(dd)*70)
    y[s:s+len(seg)]+=seg*rng.uniform(0.4,1.0)
y+=lp(nz(d),700)*np.exp(-tt*3)*0.25
save("shake.wav", y, 0.7)

# PLOP — xom tovuq tushishi (ho'l)
d=0.5; tt=t_(d)
y=lp(nz(d),900)*np.exp(-tt*18)+np.sin(2*np.pi*(260-160*np.exp(-tt*14))*tt)*np.exp(-tt*16)*0.6
save("plop.wav", y, 0.8)

# CHIME — tayyor bo'ldi (sehrli)
d=2.2; tt=t_(d); y=np.zeros_like(tt)
for i,n in enumerate([72,76,79,84]):
    f=440*2**((n-69)/12); s=int(i*0.07*SR)
    seg=(np.sin(2*np.pi*f*t_(d-s/SR))+0.4*np.sin(4*np.pi*f*t_(d-s/SR)))*np.exp(-t_(d-s/SR)*1.8)
    y[s:s+len(seg)]+=seg*(0.9-i*0.12)
save("chime.wav", y, 0.75)
