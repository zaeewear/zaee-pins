"""Katalog karesi: boydan gercek foto, ust sol gercek isim + beden, ust sag detay, alt sol logo, alt sag urun notu.
Foto kesilip yapistirilmaz: maske yalniz duvarin tonunu ve duvara boyanan grafigi manken disinda tutar. 2000x3000"""
import cv2,numpy as np,sys,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=2000,3000
AR='/home/user/zaee-pins/kampanya/araclar/fnt/'
def F(n,s,ax=None):
    p=('/usr/share/fonts/opentype/inter/'+n+'.otf') if n.startswith('Inter') else AR+n+'.ttf'
    f=ImageFont.truetype(p,int(s))
    if ax: f.set_variation_by_axes(ax)
    return f
def tw(f,t,tr=0): return f.getlength(t)+tr*(len(t)-1)
def yaz(d,x,y,t,f,tr=0,a='l',fill=255):
    if a=='r': x-=tw(f,t,tr)
    if not tr: d.text((x,y),t,font=f,fill=fill,anchor='ls');return
    for c in t: d.text((x,y),c,font=f,fill=fill,anchor='ls');x+=f.getlength(c)+tr
def sar(t,f,w):
    L=[];s=''
    for k in t.split():
        if s and f.getlength(s+' '+k)>w: L.append(s);s=k
        else: s=(s+' '+k).strip()
    return L+[s]
def netles(I,a=.5):
    lab=cv2.cvtColor(np.clip(I,0,1).astype('f4'),cv2.COLOR_RGB2LAB);l=lab[...,0]
    b=cv2.GaussianBlur(cv2.bilateralFilter(cv2.resize(l,None,fx=.25,fy=.25),9,12,12),(0,0),6);b=cv2.resize(b,l.shape[::-1])
    l=l+.14*(l-b);l=l+a*np.clip(l-cv2.GaussianBlur(l,(0,0),1.3),-6,6);l=l+1.6*np.sin((l-50)/50*np.pi)
    lab[...,0]=np.clip(l,0,100);lab[...,1:]*=1.03;return np.clip(cv2.cvtColor(lab,cv2.COLOR_LAB2RGB),0,1)
def oku(u,n,mask=True):
    I=np.asarray(Image.open(f'u{u}/src/{n}.webp').convert('RGB')).astype('f4')/255
    return (I,cv2.imread(f'u{u}/m/{n}.png',0).astype('f4')/255) if mask else I
def kare(c,out):
    u,n=c['foto'].split('/');I,M=oku(u,n)
    s=c.get('olcek',1.0)*W/I.shape[1];sz=(int(I.shape[1]*s),int(I.shape[0]*s));q=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC
    I=cv2.resize(I,sz,interpolation=q);M=np.clip(cv2.resize(M,sz,interpolation=q),0,1)
    # beyaz ayari: duvar notr olsun (urun da ayni dogru isiga gelir)
    L=I**2.2;h=L.shape[0];wl=np.median(L[int(h*.08):int(h*.6)][M[int(h*.08):int(h*.6)]<.01],0);g=wl.mean()/wl;L=L*(1+(g-1)*c.get('wb',.85))*c.get('pz',1.0)
    # manken doldurulmus zemin: yalniz kadraj disina tasan seritler icin
    k=8;sm=cv2.resize(L,(sz[0]//k,sz[1]//k),interpolation=cv2.INTER_AREA);mm=cv2.dilate((cv2.resize(M,(sz[0]//k,sz[1]//k),interpolation=cv2.INTER_AREA)>.02).astype('u1'),np.ones((5,5)))
    pl=cv2.inpaint((np.clip(sm,0,1)**(1/2.2)*255).astype('u1'),mm,5,cv2.INPAINT_TELEA);pl=cv2.resize((pl/255.).astype('f4')**2.2,sz,interpolation=cv2.INTER_CUBIC)
    md=cv2.GaussianBlur(cv2.dilate((M>.02).astype('f4'),np.ones((41,41))),(0,0),12)[...,None];
    rh=int(h*c.get('ufuk',.75));mr=md[rh:,:,0];fl=pl[rh:].copy();ok=np.zeros_like(mr,bool)
    for sh in (500,-500,700,-700,900,-900,1100,-1100):
        r=np.roll(L[rh:],sh,1);rm=np.roll(mr,sh,1);u_=(rm<.01)&~ok;fl[u_]=r[u_];ok|=u_
    pl[rh:]=fl;pl=L*(1-md)+pl*md
    # zemini temizle: duvardaki isik lekesi ve yerdeki gunes yamasi yumusatilir
    if c.get('temiz',True):
        q=cv2.GaussianBlur(cv2.resize(pl.astype('f4'),(sz[0]//k,sz[1]//k),interpolation=cv2.INTER_AREA),(0,0),2);hh,ww=q.shape[:2];Y,Xx=np.mgrid[-1:1:hh*1j,-1:1:ww*1j]
        uf=c.get('ufuk',.75);yr=(Y+1)/2;G=np.ones_like(q);FT=q.copy();YM=np.zeros((hh,ww),'f4')
        for bol,der in(('d',2),('z',1)):
            B=np.stack([np.ones_like(Y),Xx,Y]+([Xx*Y,Xx*Xx,Y*Y] if der==2 else []),-1);z=(yr<uf-.04) if bol=='d' else (yr>uf+.05)
            for ch in range(3):
                v=q[...,ch];z2=z&(v<np.median(v[z])*1.3)&(v>np.median(v[z])*.6);f_=B@np.linalg.lstsq(B[z2],v[z2],rcond=None)[0];o=f_/np.maximum(v,.02)
                if bol=='d': FT[...,ch]=np.where(yr<uf,f_,q[...,ch])
                elif ch==1: YM=((o<.8)&(yr>uf+.1)&(yr>.86)).astype('f4')
                G[...,ch]=np.where(z,np.clip(o,.4,1.6)**.8 if bol=='d' else np.where(o<.87,np.clip(o,.25,1)*1.03,1),G[...,ch])
        G=cv2.resize(cv2.GaussianBlur(G.astype('f4'),(0,0),1.5),sz,interpolation=cv2.INTER_CUBIC);pl=pl*G;L=L*(M[...,None]+(1-M[...,None])*G)
        ds=cv2.distanceTransform((mm==0).astype('u1'),cv2.DIST_L2,5)*k;a=np.clip((ds-30)/200,0,1);a=a*a*(3-2*a)*np.clip((uf-.05-yr)/.04,0,1)
        a=cv2.resize(a.astype('f4'),sz,interpolation=cv2.INTER_CUBIC)[...,None];FT=cv2.resize(cv2.GaussianBlur(FT.astype('f4'),(0,0),2),sz,interpolation=cv2.INTER_CUBIC)
        gz=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,sz[::-1]).astype('f4'),(0,0),1.2)[...,None]*.012;FT=FT*(1+gz)
        L=L*(1-a)+FT*a;pl=pl*(1-a)+FT*a
        if YM.sum()>40:
            y_=cv2.resize(cv2.GaussianBlur(cv2.dilate(YM,np.ones((7,7))),(0,0),1.5),sz,interpolation=cv2.INTER_CUBIC);rh=int(h*uf);bad=(y_[rh:]>.02)|(md[rh:,:,0]>.01);fl=pl[rh:].copy();ok=~bad
            for sh in (420,-420,640,-640,860,-860,1080,1300):
                r=np.roll(pl[rh:],sh,1);rb=np.roll(bad,sh,1);u_=bad&~ok&~rb;fl[u_]=r[u_];ok|=u_
            y_=np.clip(y_[...,None]*1.5,0,1);t_=pl.copy();t_[rh:]=fl;L=L*(1-y_*(1-M[...,None]))+t_*y_*(1-M[...,None]);pl=pl*(1-y_)+t_*y_
    dx,dy=c.get('dx',-120),c.get('dy',H-sz[1]-40)
    T=np.array([[1,0,dx],[0,1,dy]],'f4')
    E=cv2.warpAffine(pl.astype('f4'),T,(W,H),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_REFLECT_101);A=cv2.warpAffine(L.astype('f4'),T,(W,H),flags=cv2.INTER_NEAREST)
    ic=cv2.warpAffine(np.ones(sz[::-1],'f4'),T,(W,H),flags=cv2.INTER_NEAREST)[...,None];m=cv2.warpAffine(M,T,(W,H),flags=cv2.INTER_NEAREST)[...,None]
    X=A*ic+E*(1-ic)
    # duvar tonu
    yy=int(H*.2);w0=np.median(X[200:1700][m[200:1700,:,0]<.01],0);t=(np.array(c['ton'])/255.)**2.2/w0
    zemin=np.clip((np.arange(H)-(dy+c.get('ufuk',.75)*sz[1]))/60,0,1)[:,None,None]
    fac=t*(1-zemin)+zemin*(t*.35+np.mean(t)*.65)
    # duvara boyanmis grafik
    gm=Image.new('L',(W,H),0);
    if c.get('grafik'): c['grafik'](ImageDraw.Draw(gm),gm)
    gr=(np.asarray(gm).astype('f4')/255)[...,None];gr=gr*(1-zemin)
    fac=fac*(1-gr*(1-(np.array(c.get('gton',c['ton']))/np.array(c['ton'],'f4'))**2.2))
    m=np.clip((m-.08)/.84,0,1)
    X=X*(m+(1-m)*fac)
    X=np.where(X>.82,.82+.18*(1-np.exp(-(X-.82)/.18)),X);I=netles(np.clip(X,0,1)**(1/2.2))
    im=Image.fromarray((I*255+.5).astype('u1'))
    ink=tuple(c.get('ink',(24,23,22)))
    # detay karti
    du,dn=c['detay'].split('/');D=oku(du,dn,False);x0,y0,w=c['kirp'];cw,ch=c.get('kart',(500,640));Hh,Ww=D.shape[:2];pw=int(w*Ww);ph=int(pw*ch/cw);x0=int(min(x0*Ww,Ww-pw));y0=int(min(y0*Hh,Hh-ph))
    D=D[y0:y0+ph,x0:x0+pw];D=cv2.resize(D,(cw,ch),interpolation=cv2.INTER_AREA);D=np.clip(D**2.2*(1+(g-1)*c.get('dwb',.6))*c.get('dpz',1),0,1)**(1/2.2);D=netles(D,.6)
    im.paste(Image.fromarray((D*255).astype('u1')),(W-90-cw,100))
    d=ImageDraw.Draw(im);K=Image.new('L',(W,H),0);e=ImageDraw.Draw(K)
    # baslik
    y=100
    for t_,f,tr,ls in c['baslik']:
        b=f.getbbox('H',anchor='ls');y+=-b[1];yaz(e,90-f.getbbox(t_[0],anchor='ls')[0],y,t_,f,tr);y+=ls
    f=F('Inter-SemiBold',46);yaz(e,92,y+34,c['beden'],f,1)
    # logo
    lg=Image.open('lw.png').convert('RGBA').split()[3];lw=c.get('logo',430);lg=lg.resize((lw,int(lw*lg.size[1]/lg.size[0])),Image.LANCZOS);lb=H-100;K.paste(lg,(90,lb-lg.size[1]))
    # not
    nw=c.get('notw',540);x=W-90-nw;f1=F('Inter-Bold',52);f2=F('Inter-Medium',45);N=sar(c['not'],f2,nw);B=sar(c['nbas'],f1,nw)
    y=lb-(len(N)-1)*60
    for i,l in enumerate(N): yaz(e,x,y+i*60,l,f2)
    y-=84+(len(B)-1)*62
    for i,l in enumerate(B): yaz(e,x,y+i*62,l,f1)
    a_=np.asarray(im);kk=np.asarray(K)
    for bx in((90,lb-120,90+lw,lb),(x,y-60,W-90,lb+20)):   # zemine gore koyu ya da acik yazi
        r=a_[bx[1]:bx[3],bx[0]:bx[2]].mean()
        if r<124: q_=Image.new('L',(W,H),0);q_.paste(K.crop(bx),bx[:2]);im.paste((248,246,242),(0,0),q_);K.paste(0,bx)
    im.paste(ink,(0,0),K);im.save(out,quality=95,subsampling=0)
