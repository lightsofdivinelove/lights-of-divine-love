"""Original soft background: a warm drone and a slow reed-flute (ney-like) line in a maqam scale. No samples, no rights issues."""
import numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
SR=24000
SC={"hijaz":[0,1,4,5,7,8,10,12],"nahawand":[0,2,3,5,7,8,10,12],"bayati":[0,1.5,3,5,7,8,10,12]}
def make(dur,seed=1,maqam="hijaz",root=146.83):
    r=np.random.default_rng(seed);n=int(dur*SR);t=np.arange(n)/SR;x=np.zeros(n)
    for f,a in ((root/2,.5),(root,.35),(root*1.4983,.22),(root*2,.10)):
        for d in (-.35,.3):
            x+=a*np.sin(2*np.pi*(f+d)*t+r.random()*6)*(1+.25*np.sin(2*np.pi*(.05+.04*r.random())*t+r.random()*6))
    x*=.16
    fl=np.zeros(n);p=1.2;deg=4;sc=SC[maqam]
    while p<dur-3:
        k=int(r.integers(3,6))
        for j in range(k):
            L=float(r.uniform(.9,1.9))*(1.6 if j==k-1 else 1)
            deg=int(np.clip(deg+r.choice([-2,-1,-1,1,1,2]),0,7))
            if j==k-1:deg=int(r.choice([0,4]))
            m=int((L+.25)*SR);i=int(p*SR)
            if i+m>=n:break
            tt=np.arange(m)/SR;f=root*2*2**(sc[deg]/12)
            vib=1+.006*np.sin(2*np.pi*4.8*tt)*np.clip((tt-.35)/.5,0,1);ph=2*np.pi*np.cumsum(f*vib*(1-.012*np.exp(-tt*14)))/SR
            env=np.clip(tt/.22,0,1)**1.5*np.clip((L+.25-tt)/.4,0,1)
            br=sosfilt(butter(2,[f*1.2,min(f*5,11000)],"band",fs=SR,output="sos"),r.normal(0,1,m))
            fl[i:i+m]+=env*(np.sin(ph)+.28*np.sin(2*ph)+.12*np.sin(3*ph)+.05*br)*.13
            p+=L
        p+=float(r.uniform(1.2,2.6))
    m=int(2.8*SR);ir=r.normal(0,1,m)*np.exp(-np.arange(m)/SR*2.2);ir=sosfilt(butter(2,3200,"low",fs=SR,output="sos"),ir);ir/=np.sqrt((ir**2).sum())
    y=x+fl*.6+fftconvolve(x*.3+fl,ir)[:n]*.55
    y*=np.clip(t/1.2,0,1)*np.clip((dur-t)/2,0,1)
    return y/np.sqrt((y**2).mean())
