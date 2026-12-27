"""Kapusonlu Puffer: hava haritasi. Arkada esyukselti cizgileri, montun ozelliklerine ince isaret cizgileri."""
import sys
from ortak import *
D='u19/'
K={
'saks-mavi':dict(h=('01',.08,.88),r=('05',(.08,.02,.84)),t='COLD FRONT',s='ROYAL BLUE',bg=(206,218,234),ink=(20,52,140),c=(28,80,204)),
'cam-yesili':dict(h=('06',.12,.88),r=('10',(.06,.02,.86)),t='TREE LINE',s='PINE GREEN',bg=(212,226,212),ink=(16,70,46),c=(52,138,88)),
}
def run(n):
    from motive import cut
    k=K[n];f,x0,x1=k['h'];I,M=load(D,f);ys=np.where(M.max(1)>.5)[0];top=ys[0]/M.shape[0];w=(x1-x0)*1.26;A=I.shape[1]/I.shape[0];sc=W/w
    bx,by=x0-(w-x1+x0)/2,top-.075*w*A*H/W;i,m=cut(I,M,k['bg'],(bx,by,w),W,H)
    C=np.empty((H,W,3),'f4');C[:]=np.array(k['bg'],'f4')/255;ink=np.array(k['ink'],'f4')/255
    z=cv2.resize(cv2.GaussianBlur(np.random.default_rng(4).normal(0,1,(270,216)).astype('f4'),(0,0),26),(W,H),interpolation=cv2.INTER_CUBIC);z=(z-z.min())/(z.max()-z.min())*22
    gx,gy=np.gradient(z);g=np.hypot(gx,gy)+1e-6;d=np.abs(z-np.round(z))/g;l=np.clip(1.1*S-d+.5,0,1);maj=(np.round(z)%5==0);a=l*np.where(maj,.42,.20);C=C*(1-a[...,None])+a[...,None]*ink
    ms=np.roll(m,14*S,0);ms[:14*S]=0;C*=(1-.30*cv2.GaussianBlur(ms,(0,0),24*S))[...,None];C=C*(1-m[...,None])+i*m[...,None]
    bh=1076*S;C[bh:]=ink*.9;C=C.astype('f4')
    r=(W-256*S,bh-120*S,216*S,290*S);x,y,w_,h_=r;J,_=load(D,k['r'][0],False);e=6*S;C[y-e:y+h_+e,x-e:x+w_+e]=.98;C[y:y+h_,x:x+w_]=np.clip(comp.crop(J,*k['r'][1],w_,h_),0,1);F=txt.F
    f1=fit('Syne.ttf',k['t'],740*S,[800])
    # isaretler: (tuvaldeki nokta) fotografin mask konumundan
    def P(u,v): return ((x0+(x1-x0)*u-bx)*sc,(top+v*(ys[-1]-ys[0])/M.shape[0]-by)*sc/A)
    def draw(im):
        d=ImageDraw.Draw(im)
        def call(p,tx,ty,s1,al):
            px,py=p;d.line([(tx*S,ty*S+12*S),(px,py)],fill=k['ink'],width=2*S);d.ellipse((px-6*S,py-6*S,px+6*S,py+6*S),fill=(255,255,255),outline=k['ink'],width=2*S)
            text(im,lambda q:txt.line(q,tx*S,ty*S,s1,F('Bold',17*S),2.6*S,al),k['ink'],0)
        call(P(.60,.06),1040,150,'KAPÜŞONLU','r');call(P(.42,.21),40,196,'DİK YAKA','l');call(P(.88,.36),1040,330,'OVERSIZE KALIP','r')
        text(im,lambda q:(txt.line(q,40*S,60*S,'KAPÜŞONLU PREMIUM PUFFER MONT',F('Bold',17*S),2.6*S,'l'),txt.line(q,1040*S,60*S,k['s'],F('Bold',17*S),4*S,'r')),k['ink'],0)
        text(im,lambda q:(q.text((36*S,bh+148*S),k['t'],font=f1,fill=255,anchor='ls'),txt.line(q,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(q,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),shadow=0)
    finish(C,f'soguk-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
