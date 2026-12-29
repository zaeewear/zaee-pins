# Sokak serisi, beşinci parti
import sys
from s import *
from d import bloom
from e import I3,soft,yuv
def full(c):return np.ones((H,W,1),'f4')*hx(c)
# 64 ZAEESYSTEM: küçük karakterlerden kurulan hacimli harfler
def system():
    m=put(text('ZAEE','unbounded',900,-.01),1200,1330,2000,620);m=put(text('SYSTEM','unbounded',900,.04),1200,1905,2000,240,0,m);d=sdf(m);n=normal(gf(inflate(yuv(m,5))*1.2,5),1.);l=np.clip(n@np.array([-.5,-.62,.60]),0,1)*.95+spec(n,(-.5,-.7,.6),30)*.5
    cw,ch=20,30;F=fnt('vt323',38);S=" .:-=+*ZAE#%@";G=[]
    for c in S:
        im=Image.new('L',(cw,ch));q=ImageDraw.Draw(im);q.text((cw/2,ch/2),c,font=F,fill=255,anchor='mm');G.append(np.asarray(im)/255.)
    G=np.array(G,'f4');gy,gx=H//ch,W//cw;B=lambda a:cv2.resize(a.astype('f4'),(gx,gy),interpolation=cv2.INTER_AREA);v=B(l*m);cov=B(m);r=np.random.default_rng(4)
    I=np.where(cov>.3,np.clip(np.round(3+v/np.maximum(cov,.3)*10+r.normal(0,.6,(gy,gx))),2,len(S)-1),np.where(r.random((gy,gx))<.10,1,0)).astype(int);t=G[I].transpose(0,2,1,3).reshape(gy*ch,gx*cw);t=np.pad(t,((0,H-gy*ch),(0,W-gx*cw)));lv=cv2.resize(np.where(cov>.3,.35+.75*v/np.maximum(cov,.3),.16).astype('f4'),(gx*cw,gy*ch),interpolation=cv2.INTER_NEAREST);lv=np.pad(lv,((0,H-gy*ch),(0,W-gx*cw)))
    C=I3(lv,[.1,.4,.75,1.1],['#1B4B3A','#1FA36B','#7DFFB0','#F2FFF5']);im=black(331,'#07090A',.08);im=im+hx('#19E68C')*(m*.045+soft(m,90)*.05)[...,None];return bloom(over(im,C,t*np.clip(lv+.3,0,1)),.22,.7,hx('#9CFFC9'))
# 65 ZAEEFROST: buzdan harfler
def frost():
    m=put(text('ZAEE','dela-gothic-one',900,.02),1200,1290,1960,700);m=put(text('FROST','dela-gothic-one',900,.05),1200,1905,1960,330,0,m);m=yuv(m,6);d=sdf(m);a,i=vor(170,41,.35);r=np.random.default_rng(6);tl=r.normal(0,1,(i.max()+1,2)).astype('f4')[i]
    h=gf(np.clip(d,0,34),3)*1.0+gf(inflate(m),6)*.25;n=normal(h+noise(16,7,2)*.5,1.);n[...,0]+=tl[...,0]*.10;n[...,1]+=tl[...,1]*.10;n/=np.linalg.norm(n,axis=-1,keepdims=True);e=chrome(n,0,.05)
    dp=np.clip(d/70,0,1);C=I3(np.clip(.25+.55*e+.12*tl[...,0]*dp-.18*dp+.06*noise(90,8,3),0,1),[0,.25,.55,.8,1.],['#04182C','#0E4A77','#4FA9D6','#BFE8F7','#FFFFFF']);w=np.exp(-(a/2.2)**2)*np.clip(d/14,0,1)*sm(noise(200,9,2),-.4,.8);C=C+w[...,None]*.6
    fz=np.clip((1-dp)*1.0+.35*noise(9,12,3)-.55,0,1)*.8+sm(noise(5,14,2)+(Y-1700)*0,2.2,2.8)*.5;C=over(C,full('#EAF7FD')*(.82+.10*noise(3,15))[...,None],np.clip(fz,0,.85));im=black(341,'#070A0E',.10);im=im+hx('#4FB4E6')*(soft(m,120)*.13)[...,None];im=over(im,C,aa(d));return bloom(im,.18,.85,hx('#CDEFFF'))
# 66 ZAEEDISTRICT: iç içe kontur çizgiler
def district():
    m=put(text('ZAEE','bowlby-one',900,.10),1200,1290,1740,560);m=put(text('DISTRICT','bowlby-one',900,.12),1200,1850,1740,215,0,m);m=yuv(m,8);d=sdf(m);g=gf(d,2.5);im=black(351,'#0C0A09',.10);L=['#F4E7CF','#F2A33A','#E4572E','#B3263A','#5A1B3B']
    for k in range(4,-1,-1):
        w0=k*36.;im=over(im,full(L[k]),aa(g+w0+22));im=over(im,full('#0C0A09'),aa(g+w0))
    im=over(im,full('#F4E7CF'),aa(d-9));o=np.clip(1-.16*np.clip(noise(3,21)*.6+noise(1.6,22)*.6-.9,0,1.5),0,1);return im*o[...,None]
if __name__=='__main__':
    for k in sys.argv[1:]:save(globals()[k](),k)
