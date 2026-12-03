import os, sys
sys.path.insert(0, os.getcwd())
import json, numpy as np, soundfile as sf
from scipy.signal import lfilter
SR=48000
voice,_=sf.read("voice.wav"); voice=np.interp(np.arange(len(voice)*2)/2, np.arange(len(voice)), voice)
T=json.load(open("timing.json")); END=T[-1]["end"]+3.0; N=int(END*SR); rng=np.random.default_rng(7)
at=lambda t:int(t*SR)
lp=lambda x,a: lfilter([a],[1,a-1],x)
def span(slide):
    ls=[l for l in T if l["slide"]==slide]; return ls[0]["start"]-0.6, ls[-1]["end"]+0.8
def fadeenv(n,fi=1.5,fo=1.5):
    t=np.arange(n)/SR; d=n/SR; return np.minimum(1,np.minimum(t/fi,(d-t)/fo)).clip(0,1)
v=np.zeros(N); v[:min(N,len(voice))]=voice[:N]; v=v/np.abs(v).max()*0.9
amb=np.zeros(N)
# soft "air" bed: slowly breathing brown noise
x=np.cumsum(rng.normal(0,1,N)); x-=lp(x,0.0003); x=lp(x,0.03); x/=np.abs(x).max()
swell=0.75+0.25*np.sin(2*np.pi*np.arange(N)/SR/11.0)
amb+=x*swell*0.035
def add(sig,t0,g):
    s=at(t0); e=min(N,s+len(sig)); amb[s:e]+=sig[:e-s]*g
def waves(d):
    n=at(d); w=lp(rng.normal(0,1,n),0.06); t=np.arange(n)/SR
    am=(0.55+0.45*np.sin(2*np.pi*t/6.5))**2; return w/np.abs(w).max()*am*fadeenv(n)
def rain(d):
    n=at(d); r=rng.normal(0,1,n); r=r-lp(r,0.2); r=lp(r,0.5)
    drops=np.zeros(n); idx=rng.integers(0,n,int(d*60)); drops[idx]=rng.uniform(0.3,1,len(idx))
    drops=lfilter([1],[1,-0.9],drops)
    return (r/np.abs(r).max()*0.7+drops/np.abs(drops).max()*0.3)*fadeenv(n)
def birds(d):
    out=np.zeros(at(d))
    for _ in range(int(d*1.2)):
        t0=rng.uniform(0.5,d-1); f0=rng.uniform(2600,4200)
        for k in range(rng.integers(2,5)):
            dd=rng.uniform(0.06,0.12); n=at(dd); tt=np.arange(n)/SR
            fr=f0*(1+0.3*np.sin(np.pi*tt/dd)); ph=2*np.pi*np.cumsum(fr)/SR
            s=at(t0+k*0.16); out[s:s+n]+=np.sin(ph)*np.sin(np.pi*tt/dd)**2*rng.uniform(0.3,1)
    return out*fadeenv(len(out))
from script import SLIDES
SOUND = {"ark": [("waves", 0.10), ("rain", 0.05)], "rain": [("rain", 0.08)], "dawn": [("birds", 0.035)],
         "mosque": [("birds", 0.02)], "tree": [("birds", 0.03)]}
GEN = {"waves": waves, "rain": rain, "birds": birds}
done = set()
for l in T:
    sp = SLIDES[l["slide"]]
    if sp["type"] == "art" and sp["art"] in SOUND and l["slide"] not in done:
        done.add(l["slide"]); a, b = span(l["slide"])
        for kind, g in SOUND[sp["art"]]: add(GEN[kind](b - a), a, g)
act=np.zeros(N)
for l in T: act[at(l["start"]):at(l["end"])]=1
k=int(0.4*SR); act=np.convolve(act,np.ones(k)/k,"same")
mix=v+amb*(1.0-0.35*act)
fo=at(2.5); mix[-fo:]*=np.linspace(1,0,fo)
mix/=max(1,np.abs(mix).max()/0.97)
sf.write("mix.wav",mix.astype(np.float32),SR); print("audio",round(END,1))
