# Sound effects bed for the AC reel v3, made in code (no ElevenLabs). Writes v3/sfx-v3.wav (48 kHz stereo).
# Event times follow the scene timings in v3/reel.html.
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=48000; END=35.0
out=np.zeros(int(SR*END))
rng=np.random.default_rng(7)
def add(sig,t,gain):
    i=int(t*SR); n=min(len(sig),len(out)-i); out[i:i+n]+=sig[:n]*gain
def env(n,a,d):  # attack / exponential decay
    x=np.arange(n)/SR; e=np.exp(-x/d); k=int(a*SR)
    if k>0: e[:k]*=np.linspace(0,1,k)
    return e
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,btype='low',fs=SR,output='sos'),x)
def tick(f=2400):
    n=int(0.05*SR); x=np.arange(n)/SR
    return np.sin(2*np.pi*f*x)*env(n,0.001,0.008)+0.3*bp(rng.standard_normal(n),3000,8000)*env(n,0,0.004)
def click():
    n=int(0.04*SR); return bp(rng.standard_normal(n),1200,5000)*env(n,0.0005,0.006)
def pop(f=660,d=0.12):
    n=int(0.35*SR); x=np.arange(n)/SR; ff=f*(1+0.15*np.exp(-x/0.02))
    return np.sin(2*np.pi*np.cumsum(ff)/SR)*env(n,0.003,d)
def whoosh(dur=0.6,up=True):
    n=int(dur*SR); x=np.linspace(0,1,n); w=rng.standard_normal(n)
    a=bp(w,300,1400); b=bp(w,1200,4000); m=x if up else 1-x
    return (a*(1-m)+b*m)*np.sin(np.pi*x)**2
def air(dur=0.8):
    n=int(dur*SR); x=np.linspace(0,1,n); return lp(bp(rng.standard_normal(n),200,3000),1800)*np.sin(np.pi*x)**1.5
def swell(dur=2.4,f=110):
    n=int(dur*SR); x=np.arange(n)/SR; e=np.sin(np.pi*np.linspace(0,1,n))**2
    return (np.sin(2*np.pi*f*x)+0.5*np.sin(2*np.pi*f*1.5*x)+0.25*np.sin(2*np.pi*f*2*x))*e

io=lambda x: (4*x**3 if x<.5 else 1-(-2*x+2)**3/2) if 0<x<1 else (0 if x<=0 else 1)
S1,S2,S3,S4,S5,S6,S7,SE=0,3.8,8.0,12.2,17.2,20.8,24.6,29.0
# hook
add(click(),0.70,0.5); add(air(0.9),0.72,0.10); add(tick(2600),0.75,0.22)
# day
add(whoosh(0.5,True),S2-0.15,0.10); add(tick(2600),S2+0.30,0.22)
# night
add(whoosh(0.9,False),S3-0.1,0.12); add(tick(2200),S3+0.45,0.2); add(tick(2600),S3+0.50,0.2); add(pop(520,0.18),S3+0.9,0.22)
# load scene: icons switch on, rising pitch, then the hours land on the node
add(whoosh(0.6,True),S4-0.1,0.10)
for k,t in enumerate([S4+0.8,S4+1.05,S4+1.3,S4+1.55,S4+1.8]): add(tick(1800+150*k),t,0.18)
add(click(),S4+2.2,0.5); add(air(0.7),S4+2.22,0.08)
add(pop(440,0.25),S4+2.75,0.28); add(tick(3200),S4+3.05,0.15)
# counter rolls: one tick per number change
def rolls(v0,v1,a,b):
    ts=[]; prev=v0
    for t in np.arange(a,b,0.001):
        v=v0-(v0-v1)*io((t-a)/(b-a)); c=int(np.ceil(v-1e-6))
        if c<prev: ts.append(t); prev=c
    return ts
add(click(),S5+0.3,0.5); add(air(0.6),S5+0.32,0.08)
for t in rolls(6,3,S5+0.45,S5+1.5): add(tick(2000),t,0.2)
add(click(),S6+0.3,0.5); add(air(0.6),S6+0.32,0.08)
for t in rolls(3,2,S6+0.45,S6+1.2): add(tick(2000),t,0.2)
add(tick(2600),S6+2.0,0.22)   # CEB ON chip
# bigger or second battery
add(whoosh(0.7,True),S7+0.1,0.10); add(whoosh(0.6,True),S7+0.7,0.08); add(pop(587,0.15),S7+1.05,0.2)
# end card
add(swell(3.0,110),SE,0.10); add(pop(392,0.4),SE+2.1,0.16)
# limit and write
out=np.tanh(out*1.2)/1.2
fade=int(0.4*SR); out[-fade:]*=np.linspace(1,0,fade)
st=np.stack([out,out],1)
wavfile.write('v3/sfx-v3.wav',SR,(st*32767*0.9).astype(np.int16))
print('ok')
