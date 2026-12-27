"""python3 muzik.py <ürün no> cikti.wav : 10 sn özgün altyapı (örneksiz, tamamen sentez). Numara ton, tempo, akor ve ritmi değiştirir."""
import numpy as np,sys
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
no=int(sys.argv[1]); r=np.random.default_rng(no*7919); S=44100; D=10.0; N=int(S*D)
bpm=[72,96,84,78,90][no%5]; b=60/bpm; kok=45+[0,3,-2,5,1,-4,2][no%7]
PR=[[(0,[0,3,7,10,14]),(-4,[0,4,7,11,14]),(3,[0,4,7,11,14]),(-2,[0,4,7,9,14])],[(5,[0,3,7,10,14]),(-2,[0,4,7,10,14]),(3,[0,4,7,11,14]),(0,[0,3,7,10,14])],[(0,[0,3,7,10,14]),(5,[0,3,7,10,14]),(-4,[0,4,7,11,14]),(-5,[0,3,7,10,12])]][no%3]
f=lambda m:440*2**((m-69)/12)
def flt(x,c,k='low',o=2): return sosfilt(butter(o,c,k,fs=S,output='sos'),x)
L=np.zeros(N+S*4); R=L.copy()
def ekle(x,t,g=1,pan=0):
    i=int(t*S)
    if i>=N: return
    x=x[:len(L)-i]; L[i:i+len(x)]+=x*g*np.cos((pan+1)*np.pi/4); R[i:i+len(x)]+=x*g*np.sin((pan+1)*np.pi/4)
def ep(m,d,v):
    t=np.arange(int(S*(d+1.2)))/S; w=2*np.pi*f(m); trem=1+.08*np.sin(2*np.pi*4.3*t)
    x=np.sin(w*t+1.1*np.exp(-t*3.2)*np.sin(w*t)+.22*np.exp(-t*14)*np.sin(7*w*t))
    return x*np.exp(-t*1.15)*np.minimum(1,t/.006)*np.clip((d+1.2-t)/1.2,0,1)*trem*v
def pad(m,d):
    t=np.arange(int(S*(d+1)))/S; x=sum(np.sin(2*np.pi*f(m)*(1+c)*t*k+p)/k**1.8 for c,p in((-.0018,0),(.0021,2)) for k in range(1,6))
    return flt(x,900)*np.minimum(1,t/.7)*np.clip((d+1-t),0,1)
def bas(m,d):
    t=np.arange(int(S*d))/S; return np.tanh(1.3*np.sin(2*np.pi*f(m)*t)+.18*np.sin(4*np.pi*f(m)*t))*np.minimum(1,t/.012)*np.minimum(1,(d-t)/.08)*np.exp(-t*.6)
def kick():
    t=np.arange(int(S*.32))/S; return np.sin(2*np.pi*(46*t+34*(1-np.exp(-t*30))/30*3))*np.exp(-t*13)*np.minimum(1,t/.002)
def clap():
    t=np.arange(int(S*.25))/S; n=flt(flt(r.standard_normal(len(t)),900,'high'),4200); return n*np.exp(-t*24)*np.minimum(1,t/.003)+.35*np.sin(2*np.pi*185*t)*np.exp(-t*30)
def hat(k=60):
    t=np.arange(int(S*.12))/S; return flt(flt(r.standard_normal(len(t)),6000,'high'),10500)*np.exp(-t*k)
bar=4*b; n=int(D/bar)+1; sw=.06*b
for i in range(n):
    k0,ak=PR[i%4]; T=i*bar
    for j,a in enumerate(ak):
        m=kok+12+k0+a; m+=12 if m<52 else 0
        for t0,v in((0,1),(2.5*b,.55)): ekle(ep(m,1.6*b,v),T+t0+j*.014+r.uniform(0,.006),.085,(j-2)*.22)
        ekle(pad(m,bar),T,.017,(2-j)*.3)
    ekle(bas(kok+k0-12 if kok+k0>43 else kok+k0,1.6*b),T,.13); ekle(bas(kok+k0-12 if kok+k0>43 else kok+k0,.8*b),T+2.5*b,.10)
    for p in [(0,2.5),(0,1.75,2.5)][i%2]: ekle(kick(),T+p*b,.26)
    for p in(1,3): ekle(clap(),T+p*b,.16)
    for p in range(8): ekle(hat(35 if p==7 else 65),T+p*b/2+(sw if p%2 else 0),(.10,.06)[p%2]*r.uniform(.8,1.1),.25)
x=np.stack([L,R]); t=np.arange(int(S*1.4))/S
for c in(0,1):
    ir=flt(r.standard_normal(len(t))*np.exp(-t*4.5),3800); ir/=np.sqrt((ir**2).sum()); x[c]=x[c]+.16*fftconvolve(flt(x[c],250,'high'),ir)[:x.shape[1]]
x=flt(x,28,'high')[:,:N]; x=np.tanh(x*1.2/np.abs(x).max()*1.1); e=np.arange(N)/S
x*=np.minimum(1,e/.04)*np.clip((D-e)/.9,0,1); x*=.8/np.abs(x).max(); wavfile.write(sys.argv[2],S,(x.T*32767).astype('int16'))
