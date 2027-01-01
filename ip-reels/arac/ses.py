"""python3 ses.py cikti.wav : filme oturan ses efektleri (tamamen sentez)."""
import numpy as np,sys
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
S=48000; D=24.6; N=int(S*D); r=np.random.default_rng(3); X=np.zeros((N+S*3,2))
f=lambda x,c,k,o=2: sosfilt(butter(o,c,k,fs=S,output='sos'),x)
def ek(x,t,g=1,p0=0,p1=None):
    i=int(t*S); p=np.linspace(p0,p0 if p1 is None else p1,len(x)); X[i:i+len(x),0]+=x*g*np.cos((p+1)*np.pi/4); X[i:i+len(x),1]+=x*g*np.sin((p+1)*np.pi/4)
def vus(d,lo=250,hi=2600,tepe=.55):
    n=int(d*S); t=np.linspace(0,1,n); w=r.standard_normal(n); a=f(w,[lo,lo*2.6],'band'); b=f(w,[hi*.5,hi],'band'); e=np.where(t<tepe,(t/tepe)**2.6,((1-t)/(1-tepe))**1.8); return (a*(1-e*.6)+b*e*1.3)*e
def tik(c=2600,d=.03): n=int(d*S); t=np.arange(n)/S; return (f(r.standard_normal(n),[c*.6,c*1.6],'band')*.9+.25*np.sin(2*np.pi*c*.35*t))*np.exp(-t*190)
def vur(f0=46,d=.9,k=5): t=np.arange(int(d*S))/S; return np.sin(2*np.pi*(f0*t+55/28*(1-np.exp(-t*28))))*np.exp(-t*k)*np.minimum(1,t/.003)
def ip(d,hiz=34): # gerilen ip sürtünmesi
    n=int(d*S); t=np.arange(n)/S; g=np.abs(np.sin(np.pi*hiz*t+2*np.sin(t*9)))**6; return f(r.standard_normal(n)*g,[700,3800],'band')*np.sin(np.pi*t/d)**.6
t=np.arange(N)/S; oda=f(r.standard_normal(N),180,'low')*.05+.012*np.sin(2*np.pi*55*t)*(1+.3*np.sin(t*.7)); ek(oda*np.minimum(1,t/.6)*np.clip((D-t)/1.2,0,1),0)
ek(ip(1.6,18),.05,.10,-.5,.4); ek(vur(40),.06,.45); ek(vus(1.2),1.6,.34,.5,-.3)
for i in range(15): ek(tik(r.uniform(2100,3200)),2.79+i*1.25/15,r.uniform(.28,.42),r.uniform(-.2,.2))
ek(tik(1500,.05),4.33,.7,.4); ek(vur(70,.25,16),4.33,.25)
for i,a in enumerate((4.5,5.0,6.15,7.25,8.35)):
    if i: ek(vus(.62),a,.42,(-1)**i*.6,-(-1)**i*.6); ek(vur(50,.5,8),a+.42,.38)
ek(vus(1.25,180,1800,.75),9.12,.40); ek(vur(42,.8,6),10.15,.35); ek(ip(1.2,40),9.9,.20,.5,-.3); ek(vur(44,1.3,4),11.40,.62); ek(tik(1200,.08),11.40,.4)
ek(vus(.6),11.95,.42,.7,-.7)
for i in range(15): ek(tik(1700+i*60,.04),12.62+i*.045,.34,-.7+i*.1); ek(vur(95,.10,38),12.62+i*.045,.10)
ek(vus(.55),13.95,.45,0); ek(vur(48,.9,6),14.28,.5)
for i in range(26): ek(tik(r.uniform(2500,4200),.02),14.35+1.1*(i/26)**1.5,.16,r.uniform(-.8,.8))
ek(vus(.75),15.75,.42,.3,-.2)
for i in range(15): ek(tik(r.uniform(2100,3200)),16.38+i*.65/15,r.uniform(.26,.38),r.uniform(-.2,.2))
ek(ip(.9,36),17.1,.16,-.5,.4); ek(vus(.8,200,2200,.6),17.45,.48); ek(ip(2.1,26),18.0,.22,-.6,.5); ek(vus(.85),20.7,.45,.2,-.1); ek(vur(40,1.2,5),21.42,.45)
for i in range(4): ek(vus(.6,500,3800,.8),21.3+i*.11,.20,.8,.1); ek(tik(1400+i*150,.05),21.95+i*.11,.42,.1+i*.15)
ek(vur(36,2.4,2.1),22.3,.75)
m=X[:N]; k=np.exp(-np.arange(int(.9*S))/S*6)*r.standard_normal((2,int(.9*S)))
from scipy.signal import fftconvolve
w=np.stack([fftconvolve(m[:,c],f(k[c],3500,'low'))[:N] for c in(0,1)],1); m=m+.16*w/np.abs(w).max()*np.abs(m).max(); m*=np.clip((D-t)/.5,0,1)[:,None]; m=np.tanh(m/np.abs(m).max()*1.5)*.85; wavfile.write(sys.argv[1],S,(m*32767).astype('i2'))
