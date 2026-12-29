"""1020 Lacivert, ikinci tasarim: gokyuzu haritasi. Fildisi kagit, lacivert cizgi; beredeki yildizin uclari haritadaki yildizlara baglanir. python3 bere3.py"""
from seri31 import *
from PIL import Image as Im
def yap(src='02',out='bere-lacivert-harita',C2=(20,30,66),KG=(238,231,214),t='True North',s='NAVY'):
    I=np.asarray(Im.open(f'u1020/src/{src}.webp').convert('RGB'));m=(I.min(2)<236).astype('u1');_,lb,st,_=cv2.connectedComponentsWithStats(m);j=1+np.argmax(st[1:,4]);x,y,w,h=st[j][:4]
    z=(lb==j).astype('u1');cn,_=cv2.findContours(z,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);z[:]=0;cv2.drawContours(z,cn,-1,1,-1)
    P=I[y:y+h,x:x+w].astype('f4')/255;Z=z[y:y+h,x:x+w].astype('f4');c2=np.array(C2,'f4')
    C=flat(KG);cx,cy=540,560;R=np.random.default_rng(11)
    L_=Im.new('L',(W,H),0);d=ImageDraw.Draw(L_);q=lambda r,a:((cx+r*np.cos(a))*S,(cy+r*np.sin(a))*S)
    def ring(r,wd,v): d.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],outline=v,width=int(wd*S))
    for r in(120,225,330): ring(r,1,90)
    ring(435,2.2,255);ring(470,1.2,255)
    for k in range(24): d.line([q(60 if k%2==0 else 225,k*np.pi/12),q(435,k*np.pi/12)],fill=80,width=S)
    for k in range(180):
        a=k*np.pi/90;d.line([q(435,a),q(470 if k%15==0 else 455 if k%5==0 else 446,a)],fill=255 if k%5==0 else 170,width=S*(2 if k%15==0 else 1))
    for v in((0,.42),(.9,.36)):   # egik gok cemberi
        a=np.linspace(0,2*np.pi,400);X=330*np.cos(a);Y=330*v[1]*np.sin(a)
        X,Y=X*np.cos(v[0])-Y*np.sin(v[0]),X*np.sin(v[0])+Y*np.cos(v[0]);p=[((cx+i)*S,(cy+k)*S) for i,k in zip(X,Y)]
        for i in range(0,398,4): d.line(p[i:i+3],fill=110,width=S)
    # yildizlar
    def yil(X,Y,r,v=255):
        p=[]
        for k in range(8): a=k*np.pi/4-np.pi/2;rr=r if k%2==0 else r*.3;p.append(((X+rr*np.cos(a))*S,(Y+rr*np.sin(a))*S))
        d.polygon(p,fill=v)
    n=0
    while n<150:
        r=430*np.sqrt(R.random());a=R.random()*2*np.pi
        if r<425: X,Y=cx+r*np.cos(a),cy+r*np.sin(a);e=R.choice([1.4,2,2.8]);d.ellipse([(X-e)*S,(Y-e)*S,(X+e)*S,(Y+e)*S],fill=210);n+=1
    # bere: yildizin uclari (urun fotografindaki oran) cemberdeki yildizlara baglanir
    ww=560;hh=h*ww/w;bx,by=cx-ww/2,cy-hh/2
    for u,v,a in((.50,.03,-96),(.87,.36,-24),(.06,.74,170),(.115,.96,140),(.93,.935,38)):
        a=np.radians(a);X,Y=cx+392*np.cos(a),cy+392*np.sin(a);d.line([((bx+u*ww)*S,(by+v*hh)*S),(X*S,Y*S)],fill=255,width=int(2.2*S));yil(X,Y,24)
    C=ink(C,np.asarray(L_),c2).astype('f4')
    pw,ph_=ww*S,int(hh*S);i=cv2.resize(P,(pw,ph_),interpolation=cv2.INTER_AREA);zz=cv2.resize(cv2.GaussianBlur(cv2.erode(Z,np.ones((5,5)),borderValue=0),(0,0),.8),(pw,ph_),interpolation=cv2.INTER_AREA)
    A=np.zeros((H,W),'f4');J=np.zeros_like(C);a,b=int(by*S),int(bx*S);A[a:a+ph_,b:b+pw]=zz;J[a:a+ph_,b:b+pw]=i
    for dd,bl,o in((6,7,.34),(26,30,.30)): C*=(1-o*cv2.GaussianBlur(np.roll(A,dd*S,0),(0,0),bl*S))[...,None]
    C=C*(1-A[...,None])+J*A[...,None]
    f=fit('Gloock.ttf',t,900*S);C=ink(C,mask(lambda d:d.text((W/2,1236*S),t,font=f,fill=255,anchor='ms')),c2).astype('f4')
    def yaz(im):
        def l(x,y,tx,al,sz=17,tr=2.4):
            m=Image.new('L',im.size,0);txt.line(ImageDraw.Draw(m),x*S,y*S,tx,txt.F('SemiBold',sz*S),tr*S,al);im.paste(tuple(C2),(0,0),m)
        l(40,60,'STAR PREMIUM BEANIE','l');l(1040,60,s,'r');l(40,1310,'ZAEE','l',18,7);l(1040,1310,'zaeegiyim.com.tr','r',17,1.6)
    finish(C,out,yaz)
if __name__=='__main__': yap()
