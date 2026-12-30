from hf import *
from j import arc,yildiz
KR={'Base Color':(.66,.69,.74,1),'Metallic':1,'Roughness':.07}
def sert(m,k=1.):return np.clip(sdf(m),0,None)*k          # çatı biçimli keskin sırt
def zemin(c='#060607',seed=3):return black(seed,c,.12)
def disli():   # kırmızı krom + parlak krom kenar
    f=lambda x,y:(x,y+((x-1200)/900)**2*150*(y>0)-(1-((x-1200)/900)**2)*(y-1500)*-.10)
    B=[(300,1130,520,620),(800,1190,480,560),(1290,1190,400,560),(1690,1130,420,620)]
    ms=kelime('ZAEe','dis',B,f,yum=3);m=ust(ms,9);k=grow(np.max(ms,0),34);k=dik(k,7)
    hk=bev(k,44,.6)*1.1;c1=render3(gf(hk,2),k,dict(KR,Roughness=.05),'studio_small_03',rot=150,guc=1.7,spp=32)
    h=np.max([inflate(q)*.75+bev(q,30)*.5 for q in ms],0);c2=render3(gf(h,2),m,{'Base Color':(.62,.004,.008,1),'Metallic':.85,'Roughness':.16,'Coat Weight':1,'Coat Roughness':.03},'studio_small_08',rot=0,guc=1.9,spp=32)
    im=over(zemin(),film(c1),k);im=im*(1-(grow(m,7)*(1-m)*.75)[...,None]);im=over(im,film(c2),m);im=isik(im,.35,.8)
    for x,y,r,q in((352,1110,190,1),(2050,1080,230,1),(1250,1700,130,.8),(330,1880,120,.8),(1640,1240,110,.7)):im=pul(im,x,y,r,q,rot=18)
    save(im,'disli')
def sivi():    # sıvı kırmızı
    B=[(300,1090,530,560),(800,1080,510,580),(1290,1100,430,540),(1700,1070,440,600)]
    ms=kelime('ZAEE','akis',B,yum=10);ms=[dik(grow(q,11),7) for q in ms];m=dik(np.max(ms,0),9);h=inflate(m)*1.9
    c=render3(gf(h,3),m,{'Base Color':(.72,.003,.012,1),'Metallic':1,'Roughness':.06,'Coat Weight':1,'Coat Roughness':.02},'photo_studio_01',rot=70,guc=1.05,spp=32)
    im=zemin('#070304');f=film(c);im=im+(gf(cv2.resize(m,(300,375)),12)[...,None]*hx('#FF1020')*.16).repeat(1,0) if 0 else im
    g=cv2.resize(gf(cv2.resize(m,(300,375),interpolation=cv2.INTER_AREA),10),(W,H));im=im+g[...,None]*hx('#C00818')*.16;im=over(im,f,m);im=isik(im,.22,.8,c=(1,.3,.28))
    a=put(text('STUDIO','michroma',300,.75),1200,1870,900);im=over(im,full('#E31323'),a)
    for x,y,r,q in((330,1090,150,.9),(1190,1040,190,1),(2080,1370,130,.8),(610,1870,110,.8),(1790,1870,110,.8)):im=pul(im,x,y,r,q,(1,.45,.42))
    save(im,'sivi')
def full(c):return np.ones((H,W,1),'f4')*hx(c)
def gok(seed,rot):
    """HDR gökyüzünden kesit"""
    e=cv2.imread(HD+'kloofendal_48d_partly_cloudy_puresky.hdr',-1)[...,::-1];e=np.roll(e,rot,1)[60:460,600:920];e=cv2.resize(gf(e,(.6,.6,0)),(W,H),interpolation=cv2.INTER_CUBIC).clip(0);return e
def capraz():
    B=[(330,1230,480,470),(790,1230,450,470),(1230,1230,400,470),(1610,1215,420,480)]
    ms=kelime('ZAEE','akis',B,sk=.22,yum=4);ms=[grow(q,7) for q in ms];ms=[np.roll(q,60,0) for q in ms]
    y=ciz(yol("M 1500 640 Q 1330 960 1370 1180 Q 1500 1170 1640 1085 Q 1480 1230 1330 1290 Q 1230 1310 1150 1290 Q 1010 1190 860 1090 Q 1110 1170 1190 1130 Q 1330 960 1500 640 Z M 240 1880 Q 900 1690 1400 1760 Q 1750 1790 2160 1600 Q 1850 1880 1400 1850 Q 1290 1840 1230 1860 Q 1260 1900 1370 1900 Q 1180 1960 1100 2060 Q 960 2200 850 2450 Q 900 2130 1040 1930 Q 1070 1870 1010 1840 Q 700 1810 240 1880 Z"))
    y=np.where(Y<1400,np.roll(y,-52,0)*(Y<1340),y);t=np.max(ms,0);y=y*(1-grow(t,16));m=np.maximum(y,t)
    h=np.maximum(np.max([sert(q,.55)+inflate(q)*.8 for q in ms],0),sert(y,.55)+inflate(y)*.7)
    c=render3(gf(h,4),m,{'Base Color':(.50,.54,.60,1),'Metallic':1,'Roughness':.13},'kloofendal_48d_partly_cloudy_puresky',rot=200,guc=.8,spp=32,cards=((-3,-4,4,2,1,260,(1,1,1)),(4,-2,-1,.5,3,120,(.8,.9,1))))
    im=gok(0,0);l=im.mean(-1,keepdims=True);im=film(im*.35+l*np.array([.60,.68,.80],'f4')*.65,.55);im*=np.clip(1.05-.55*np.hypot((X-1200)/1700,(Y-1500)/2000),0,1)[...,None]
    sh=np.roll(np.roll(m,40,0),26,1);sh=cv2.resize(gf(cv2.resize(sh,(600,750)),7),(W,H));im*=1-.35*sh[...,None]
    im=over(im,film(c),m);save(im,'capraz')
if __name__=='__main__':globals()[sys.argv[1]]()
