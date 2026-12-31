# konsept 4 dokuları: A4 çıktılar, tablet ekranı, monitör
import sys;sys.path.insert(0,'.')
from kagit import *
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
Z='star-nakisli-premium-oversize-cropped-zipper';import kagit;kagit.GR=np.array([20,20,24],'f4')/255
P='blade-star-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti';T='star-nakisli-oversize-tisort';FN='CaveatBrush.ttf';V='vnm-nakisli-premium-oversize-cropped-zipper';VT='vnm-premium-tasli-oversize-tisort';E9='95-nakisli-ayarlanabilir-paca-premium-baggy-esofman-alti'
W,H=3508,2480
def yeni(w,h,s):return Kagit(w,h,seed=s,pp=np.array([250,250,249],'f4')/255)
def urun(z,s,i,w,cx,y):
    a,m,L,R=hazir(s,i,w,2,seed=1,**(dict(golge=8) if (s,i)==(V,4) else {}));h=m.shape[0];x=int(cx-w/2);f=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)).astype('f4'),(0,0),.9);q=z.F[y:y+h,x:x+w];al_=f[...,None];q[...,:3]=q[...,:3]*(1-al_)+a/255.*al_;q[...,3]=np.maximum(q[...,3],f);return h
def yaz(z,t,x,y,b=130,r=0,**k):z.yazi(t,x,y,b,font=FN,rot=r,koyu=1.,kal=0,**k)
def ok(z,P,iki=False):
    z.cizgi(P,11,1.,ok=True)
    if iki:z.cizgi(P[::-1],11,1.,ok=True)
def kay(z,n):A,_=z.bas();Image.fromarray(A).save(f'tex/{n}.png');return A

E9=[k for k in J if k.startswith('95-nakisli')][0]
def tk(z,zi,s2,pi,cx,y,w):
    h=urun(z,V,zi,w,cx,y);urun(z,s2,pi,int(w*.70),cx,y+int(h*.93))
def bas(z,t,w=0):yaz(z,t,150,110,250,2);z.cizgi([(150,390),(480,382),(w or 860,376)],14,1.,tek=2)
def d1():
    z=yeni(W,H,11);tk(z,0,'444-nakisli-ayarlanabilir-paca-baggy-esofman-alti',0,1330,420,830);tk(z,2,'444-nakisli-ayarlanabilir-paca-baggy-esofman-alti',3,2280,420,830);bas(z,'VNM KIŞ');z.logo(lg,2960,150,400,1.)
    yaz(z,'göğüste\nnakış',200,640,140);ok(z,[(640,700),(1000,560),(1390,690)]);yaz(z,'sırtı\nsade',2860,640,140,1);ok(z,[(2840,740),(2700,740),(2640,800)]);yaz(z,'belde biter',190,1240,140,-2);ok(z,[(700,1290),(860,1240),(1000,1160)]);yaz(z,'bol paça',2830,1880,140);ok(z,[(2810,1950),(2720,1990),(2600,1990)]);kay(z,'a4a')
def d2():
    z=yeni(W,H,12);tk(z,4,E9,4,1250,420,830);bas(z,'gri takım',900);z.logo(lg,2960,150,400,1.)
    yaz(z,'gri melanj',190,700,150,-1);ok(z,[(690,810),(770,820),(870,850)]);z.boya(2100,560,420,210,(207,207,209),4);z.boya(2100,880,420,210,(150,150,152),5);z.boya(2100,1200,420,210,(24,24,27),6)
    yaz(z,'hoodie',2640,590,150);yaz(z,'eşofman',2640,910,150);yaz(z,'siyahı da var',2640,1230,150);yaz(z,'ton ton gri,\naynı kalıp',2100,1700,170,-2);kay(z,'a4b')
def d3():
    z=yeni(H,W,13);bas(z,'vnm nakış',980);z.logo(lg,1930,150,400,1.);a=al(V,0);h,w=a.shape[:2];c=a[int(.385*h):int(.455*h),int(.595*w):int(.70*w)].min(2);k=1500/c.shape[1];c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC).astype('f4');c=cv2.GaussianBlur(c,(0,0),7);m=np.clip((c-118)/14,0,1);n_,l_,st_,_=cv2.connectedComponentsWithStats(np.uint8(m>.5));print('nakış',c.shape,st_[1:,4])
    y,x=560,(H-1500)//2;q=z.K[y:y+m.shape[0],x:x+1500];q[:]=np.maximum(q,m*.95);yb=y+m.shape[0]+120
    yaz(z,'beyaz iplik',330,yb,190,-1);yaz(z,'siyah kumaş üstüne',330,yb+240,190,-1);yaz(z,'göğsün solunda, küçük',330,yb+480,190,-1);kay(z,'a4c')
def d4():
    z=yeni(H,W,14);bas(z,'vnm tişört',980);z.logo(lg,1930,150,400,1.);urun(z,VT,3,1180,720,560);urun(z,VT,2,1500,1500,1500);yaz(z,'önü küçük',1500,760,170,1);ok(z,[(1480,850),(1300,900),(900,960)]);yaz(z,'sırtı\nbüyük',230,1900,170,-2);ok(z,[(480,2290),(620,2440),(1000,2430)]);yaz(z,'tek tek taş',330,3130,200,-1);kay(z,'a4d')
def d5():
    f=lambda s,w=500:(lambda q:(q.set_variation_by_axes([w]),q)[1])(ImageFont.truetype('fonts/Jost.ttf',s));tw,th=2620,1848;im=Image.new('RGB',(tw,th),(255,255,255));d=ImageDraw.Draw(im);d.rectangle((0,0,tw,96),fill=(24,24,28));d.text((60,48),'VNM taşlı tişört',font=f(40),fill=(240,240,240),anchor='lm');d.rounded_rectangle((tw-260,22,tw-50,74),26,fill=(70,100,235));d.text((tw-155,48),'Paylaş',font=f(32),fill='white',anchor='mm')
    b=Image.fromarray(al(VT,2));b=b.resize((1220,int(b.height*1220/b.width)),3);im.paste(b,(40,110));a=al(VT,2);h,w=a.shape[:2];c=Image.fromarray(a[int(.30*h):int(.60*h),int(.22*w):int(.78*w)]);k=1240/c.width;c=c.resize((1240,int(c.height*k)),3);im.paste(c,(1310,300));d.text((1310,230),'sırt, yakından',font=f(46),fill=(40,40,44),anchor='lm');im.save('tex/a4t.png')
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as p:
        for r in [p.apply_async(g) for g in(d1,d2,d3,d4,d5)]:r.get()
    G=Image.new('RGB',(2010,1300),(90,90,90))
    for n,x,y,w in(('a4a',0,0,660),('a4b',670,0,660),('a4t',1340,0,660),('a4c',0,480,560),('a4d',670,480,560)):q=Image.open(f'tex/{n}.png').convert('RGB');q=q.resize((w,int(q.height*w/q.width)),3);G.paste(q,(x,y))
    G.save('p1.jpg')
