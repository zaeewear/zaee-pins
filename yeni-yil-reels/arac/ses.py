"""python3 ses.py cikti.wav : 8 sn efekt (ampul tıkı, sub vuruş, cızırtı, tabela yanışı)"""
import numpy as np,sys,wave
R=48000; N=int((15.6 if len(sys.argv)>2 else 8)*R); o=np.zeros((N,2)); r=np.random.default_rng(5)
def ek(t,x,g,p=0):
    i=int(t*R)%N; j=(i+np.arange(len(x)))%N; o[j,0]+=x*g*(1-max(p,0)*.6); o[j,1]+=x*g*(1+min(p,0)*.6)
T=lambda d:np.arange(int(d*R))/R
def bant(x,a,b): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(F*(1/(1+(a/np.maximum(f,1))**4))*(1/(1+(f/b)**4)),len(x))
def tik(): t=T(.05); return bant(r.normal(0,1,len(t)),1800,7500)*np.exp(-t/.004)*1.6+np.sin(2*np.pi*2300*t)*np.exp(-t/.006)*.3
def sub(d=.42,f=52): t=T(d); return np.sin(2*np.pi*(f*t+5*(1-np.exp(-t/.03))))*np.exp(-t/(d*.35))*np.minimum(t/.002,1)
def viz(d): t=T(d); return (np.sign(np.sin(2*np.pi*100*t))*.3+bant(r.normal(0,1,len(t)),2500,6500)*(.5+.5*np.sin(2*np.pi*100*t)))*np.minimum(t/.004,1)*np.exp(-t/(d*.5))
def whoosh(d): t=T(d); e=np.sin(np.pi*np.minimum(t/d,1))**2*(t/d); return bant(r.normal(0,1,len(t)),200,2400)*e
if len(sys.argv)>2:
    KES=[0,1.12,2.1,3.1,4.06,4.85,5.35,5.95,6.65,7.2,7.8,8.87,9.8,10.75,11.7,12.45,13.45]; KEL=[.37,.63,.87,1.6,2.47,2.73,4.24,4.45,4.6,5.1,5.6,6.25,8.17,8.43,8.67,9.3,10.2,12.,12.7,12.95,13.2,13.55,13.7,13.85]; SON=14.2
    for t in KES: ek(t,sub(),.5)
    for t in(3.1,10.75): ek(t,sub(.9,44),.4); ek(t-.4,whoosh(.42),.28)
    for t in(5.7,7.45,13.1): ek(t,whoosh(.36),.2)
    for t in(.63,1.6,2.73,4.45,5.6,8.43,9.3,12.95): ek(t,sub(.3),.34)
    VU=[t for t in KES if t not in(3.1,6.65,7.2,10.75,13.45)]+KEL; ek(15.05,whoosh(.55),.3)
else:
    VU=[0,.37,.63,.87,1.12,1.6,2.1,2.25,2.47,2.73,4.06,4.24,4.45,4.6,4.85,5.1,5.35,5.6,6.0,6.12,6.25]; SON=6.6
    for t in(0,.37,.63,.87,1.12,1.6,2.1,2.47,2.73,4.06,4.24,4.45,4.6,4.85,5.35): ek(t,sub(),.50 if t not in(4.06,4.24,4.45) else .36)
    ek(3.05,whoosh(.45),.30); ek(3.48,sub(.9,44),.5); ek(3.62,whoosh(.45),.28); ek(5.55,whoosh(.35),.2); ek(5.87,sub(.7,46),.4); ek(7.45,whoosh(.55),.30)
for k,t in enumerate(VU): ek(t,tik(),.30,(-1)**k*.5); ek(t,viz(.16),.045,(-1)**k*.4)
for t in(SON,SON+.067): ek(t,tik(),.4); ek(t,viz(.07),.12)
ek(SON+.133,sub(1.1,48),.75); ek(SON+.133,viz(1.1),.085)
o=np.tanh(o*1.25); o*=.8/abs(o).max(); w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); w.close()
