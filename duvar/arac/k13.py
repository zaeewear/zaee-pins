import sys;sys.path.insert(0,'.')
from kagit import *
S='cherry-tasli-oversize-tisort'
W,H=2600,3000;z=Kagit(W,H,seed=61);a,m,L,R=hazir(S,3,2050,4,seed=2,esik=3);h,w=m.shape;gx,gy=(W-w)//2+20,640
z.gecis(a,m,L,R,gx,gy,b1=.24,b2=.50,eg_=.10,seed=6)
z.yazi('kiraz',150,110,270,rot=2,kal=700,koyu=1);z.cizgi([(160,410),(420,398),(700,378)],6,.95,tek=2)
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_);z.logo(lg,2030,180,400)
z.yazi('taşlı, ön göğüs',300,gy+h+90,140,rot=2,koyu=1);z.cizgi([(900,gy+h+120),(1080,gy+h+70),(1200,gy+h-30)],5,.85,ok=True)
A,F_=z.bas();Image.fromarray(A).save('tex/k13.png');Image.fromarray(F_).save('tex/k13f.png')
# kraft kalıplar: P px/m, eğri kenarlı parçalar
P=6000;ft=ImageFont.truetype('fonts/Caveat.ttf',150);ft.set_variation_by_axes([700]);r=np.random.default_rng(5)
def bez(p,n=40):
    p=np.array(p,'f8');t=np.linspace(0,1,n)[:,None];return (1-t)**3*p[0]+3*(1-t)**2*t*p[1]+3*(1-t)*t*t*p[2]+t**3*p[3]
G={}
# yarım ön beden (kat yeri solda)
w_,h_=.170,.250
G['on']=(w_,h_,np.concatenate([bez([(0,.030),(.022,.030),(.038,.018),(.040,0)]),bez([(.040,0),(.070,.004),(.110,.012),(.128,.016)]),bez([(.128,.016),(.118,.050),(.128,.082),(.168,.096)]),[(.168,.248),(0,.248)]]),'ön',[(.018,.10,.018,.21)])
G['arka']=(w_,h_,np.concatenate([bez([(0,.012),(.022,.012),(.036,.009),(.040,0)]),bez([(.040,0),(.070,.004),(.110,.012),(.128,.016)]),bez([(.128,.016),(.122,.050),(.132,.082),(.168,.096)]),[(.168,.248),(0,.248)]]),'arka',[(.018,.10,.018,.21)])
G['kol']=(.190,.120,np.concatenate([bez([(.002,.062),(.045,.060),(.060,.002),(.095,.002)]),bez([(.095,.002),(.130,.002),(.145,.060),(.188,.062)]),[(.170,.118),(.020,.118)]]),'kol',[(.095,.022,.095,.105)])
G['yaka']=(.170,.022,np.array([(.001,.001),(.169,.001),(.169,.021),(.001,.021)]),'yaka',[])
for n,(gw,gh,Q,ad,ok) in G.items():
    WW,HH=int(gw*P),int(gh*P);SS=2;im=Image.new('L',(WW*SS,HH*SS),0);ImageDraw.Draw(im).polygon([tuple(q*P*SS) for q in Q],fill=255);al_=im.resize((WW,HH),Image.LANCZOS)
    y=np.zeros((HH,WW,3),'f4');y[:]=(196,160,116);f=cv2.GaussianBlur(r.normal(0,1,(HH,WW)).astype('f4'),(0,0),1.)*9;f2=cv2.GaussianBlur(r.normal(0,1,(HH,WW)).astype('f4'),(0,0),sigmaX=9,sigmaY=.8)*28;f3=cv2.resize(cv2.GaussianBlur(r.normal(0,1,(HH//16+2,WW//16+2)).astype('f4'),(0,0),4),(WW,HH))*50;y+=(f+f2+f3)[...,None]
    im=Image.fromarray(np.uint8(y.clip(0,255)));d=ImageDraw.Draw(im);k=(40,36,34)
    c=Q.mean(0);ic=[tuple((q+(c-q)/max(np.hypot(*(c-q)),1e-6)*.0055)*P) for q in Q]
    if n!='yaka':
        # dikiş payı kesik çizgisi
        ic.append(ic[0]);s_=0
        for p0,p1 in zip(ic,ic[1:]):
            p0,p1=np.array(p0),np.array(p1);l=np.hypot(*(p1-p0));t=0
            while t<l:
                e=min(l,t+6)
                if int((s_+t)//26)%2==0:d.line([tuple(p0+(p1-p0)*t/l),tuple(p0+(p1-p0)*e/l)],fill=k,width=4)
                t+=6
            s_+=l
    for x0,y0,x1,y1 in ok:
        d.line((x0*P,y0*P,x1*P,y1*P),fill=k,width=5)
        for yy,s_ in((y0,1),(y1,-1)):d.line([((x0-.003)*P,(yy+s_*.007)*P),(x0*P,yy*P),((x0+.003)*P,(yy+s_*.007)*P)],fill=k,width=5)
    if n=='yaka':d.text((WW*.08,HH*.48),'yaka',font=ft.font_variant(size=95),fill=k,anchor='lm');im.paste(k,(int(WW*.86),int(HH*.38)),Image.fromarray(255-np.asarray(lg.resize((95,int(95*lg.height/lg.width))))))
    else:
        cx=.36 if n!='kol' else .555;cy=.52 if n!='kol' else .56
        d.text((WW*cx,HH*cy),ad,font=ft.font_variant(size=230 if n!='kol' else 190),fill=k,anchor='lm');d.text((WW*cx,HH*(cy+(.10 if n!='kol' else .19))),'oversize  L',font=ft.font_variant(size=105 if n!='kol' else 92),fill=k,anchor='lm')
        lw=190;im.paste(k,(int(WW*(.66 if n!='kol' else .24)),int(HH*(.90 if n!='kol' else .82))),Image.fromarray(255-np.asarray(lg.resize((lw,int(lw*lg.height/lg.width))))))
    im=im.convert('RGBA');im.putalpha(al_);im.save(f'tex/k13{n}.png')
    # sabun taşı izi: parçanın çevresi
    pd=int(.014*P);cz=Image.new('L',(WW+2*pd,HH+2*pd),0);q=[tuple((q+(q-c)/max(np.hypot(*(q-c)),1e-6)*.0035)*P+pd) for q in Q];q.append(q[0]);ImageDraw.Draw(cz).line(q,fill=255,width=11,joint='curve')
    cz=np.asarray(cz).astype('f4')/255;g=cv2.GaussianBlur(r.normal(0,1,cz.shape).astype('f4'),(0,0),1.3);cz=cv2.GaussianBlur(cz,(0,0),2)*np.clip(.62+g*1.1,0,1);o=np.zeros(cz.shape+(4,),'u1');o[...,:3]=(38,72,150);o[...,3]=np.uint8(cz*225);Image.fromarray(o).save(f'tex/k13{n}c.png')
W_=Image.new('RGB',(2100,1200),(90,90,90));W_.paste(Image.fromarray(A).resize((1040,1200)),(0,0))
for n,x,y in(('on',1050,0),('arka',1500,0),('kol',1050,640),('yaka',1050,1000)):t=Image.open(f'tex/k13{n}.png');t=t.resize((int(t.width*.42),int(t.height*.42)));W_.paste(t,(x,y),t)
W_.save('t5.jpg')
