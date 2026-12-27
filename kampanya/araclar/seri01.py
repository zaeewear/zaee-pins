"""1 Ocak seti: 44 '85 forma, 45 zip, 46 Sports League, 47 deri ceket, 49 ZAEE nakisli, 51 Star nakisli, 52 keten sort, 54 biyeli, 55 yaprak nakisli.
python3 seri01.py <urun>-<renk> ..."""
import sys
from seri31 import *
import seri31 as s31
def grad(c,a=1.12,b=.42,cy=.4): return flat(c)*(a-b*np.hypot((xx-W/2)/W,(yy-H*cy)/H))[...,None]
def t(C,s,fn,mw,x,y,c,anc='ms',mx=999,vf=None):
    f=fit(fn,s,mw*S,vf) if vf else fit(fn,s,mw*S);f=font(fn,min(f.size,mx*S),vf) if vf else font(fn,min(f.size,mx*S));return ink(C,mask(lambda d:d.text((x*S,y*S),s,font=f,fill=255,anchor=anc)),c)
def saha(n):
    k={'siyah':dict(h='00',f=('02',(.10,.06,.86)),b=('01',(.16,.02,.70)),t='OVERTIME',s='BLACK',bg=(44,92,58)),'beyaz':dict(h='06',f=('09',(.04,.10,.92)),b=('07',(.12,.02,.76)),t='KICKOFF',s='WHITE',bg=(26,38,74))}[n]
    C=flat(k['bg']);R=np.random.default_rng(3);g=cv2.GaussianBlur(R.normal(0,1,(H,W)).astype('f4'),(0,0),sigmaX=.8*S,sigmaY=3*S);C=C*(1+.10*g/g.std())[...,None]
    band=((yy//(168*S))%2)*.10;C=C*(1+band)[...,None]   # bicilmis cim seritleri
    ln=np.zeros((H,W),'f4')
    for y in range(150,1250,168): ln[(y-4)*S:(y+4)*S]=1
    for y in range(150,1270,34):
        for x in(24,330,720,1026): ln[(y-2)*S:(y+2)*S,x*S:(x+30)*S]=1
    ln*=np.clip(.80+.25*g/g.std(),0,1);C=ink(C,ln*.72,(244,244,238))
    C=t(C,k['t'],'Graduate.ttf',1000,540,286,(250,248,240),mx=240)
    C=foot(hero(C,44,k['h'],k['bg'],1.18,.215));ph(C,44,k['b'],40,986,206,262,6);ph(C,44,k['f'],834,986,206,262,6)
    finish(C,f's44-{n}',lambda im:lines(im,'85 OVERSIZE PREMIUM FORMA',k['s'],L,L))
def imza(n):
    C=flat((222,223,226));ph(C,45,('01',(.10,.0,.86)),0,0,1080,930);ph(C,45,('02',(.10,.02,.80)),40,900,300,380,8);ph(C,45,('04',(.10,.12,.86)),372,900,300,380,8)
    C=t(C,'Low','Parisienne.ttf',330,850,1058,(26,26,28),mx=150);C=t(C,'Key','Parisienne.ttf',330,900,1190,(26,26,28),mx=150)
    finish(C.astype('f4'),'s45-siyah',lambda im:lines(im,'NAKIŞ DETAY ZIPP HOODIE','BLACK',K,K,0))
def kart(n):
    k={'gumus-gri':dict(p=('00',(.10,.03,.80)),b=('05',(.14,.02,.72)),q=('08',(.18,.0,.62)),t='HOME',s='SILVER GREY',bg=(24,24,27),c=(206,210,212)),'siyah':dict(p=('10',(.10,.02,.80)),b=('14',(.12,.02,.76)),q=('17',(.20,.08,.58)),t='AWAY',s='BLACK',bg=(204,206,206),c=(24,24,27)),
       'krem':dict(p=('19',(.10,.0,.80)),b=('20',(.10,.02,.80)),q=('21',(.12,.18,.80)),t='CUP',s='CREAM',bg=(24,44,88),c=(240,228,196)),'kobalt-mavi':dict(p=('23',(.08,.0,.80)),b=('24',(.10,.02,.80)),q=('25',(.16,.18,.80)),t='DERBY',s='COBALT BLUE',bg=(240,228,196),c=(28,56,112))}[n]
    # parcali tisortun yan kavisleri kart cercevesine tasindi
    C=flat(k['bg']);x0,x1,y0,y1=70,1010,96,1254;m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);d.rounded_rectangle((x0*S,y0*S,x1*S,y1*S),46*S,fill=255);a=np.asarray(m,'f4')/255
    C=C*(1-.35*cv2.GaussianBlur(np.roll(a,14*S,0),(0,0),20*S))[...,None];C=ink(C,a,k['c']).astype('f4');T=C.copy();ph(T,46,k['p'],x0+26,y0+26,888,850)
    q=Image.new('L',(W,H),0);d=ImageDraw.Draw(q);d.rounded_rectangle(((x0+26)*S,(y0+26)*S,(x1-26)*S,(y0+876)*S),26*S,fill=255);d.ellipse((-150*S,520*S,176*S,1500*S),fill=0);d.ellipse((904*S,520*S,1230*S,1500*S),fill=0);C=ink(C,np.asarray(q,'f4')/255,(0,0,0))+T*(np.asarray(q,'f4')/255)[...,None]
    C=np.clip(C,0,1).astype('f4');ph(C,46,k['b'],96,1000,190,228,5,np.array(k['bg'])/255);ph(C,46,k['q'],794,1000,190,228,5,np.array(k['bg'])/255)
    C=t(C,k['t'],'Anton-Regular.ttf',450,540,1196,k['bg'],mx=205)
    finish(C.astype('f4'),f's46-{n}',lambda im:lines(im,'SPORTS LEAGUE PARÇALI OVERSIZE TİŞÖRT',k['s'],k['c'],k['c'],0))
def film(n):
    C=flat((14,14,15));ph(C,47,('03',(.10,.03,.80)),0,0,1080,1010)
    g=C[:1010*S].mean(2,keepdims=True);C[:1010*S]=np.clip((C[:1010*S]*.35+g*.65-.5)*1.18+.44,0,1)*np.array([1.03,1.0,.95],'f4');v=np.clip((yy-700*S)/(310*S),0,1)[...,None]*.85*(yy<1010*S)[...,None];C=C*(1-v)
    for x,q in((60,('00',(.10,.10,.80))),(394,('01',(.06,.02,.90))),(728,('02',(.08,.06,.84)))): ph(C,47,q,x,1040,292,206)
    for y in(1016,1256):
        for x in range(34,1060,44): C[y*S:(y+13)*S,x*S:(x+20)*S]=(.90,.89,.86)
    C=t(C.astype('f4'),'Midnight Ride','PirataOne.ttf',980,540,962,(242,238,230),mx=230)
    finish(C.astype('f4'),'s47-siyah',lambda im:lines(im,'VINTAGE İNCE DERİ CEKET','BLACK',K,L,0))
def ev(n):
    k={'siyah':dict(h='04',a=('00',(.14,.02,.70)),b=('02',(.20,.30,.64)),t='HOUSE BLACK',s='BLACK',bg=(236,92,44),c=(20,20,22)),'beyaz':dict(h='12',a=('08',(.10,.0,.76)),b=('10',(.12,.30,.70)),t='HOUSE WHITE',s='WHITE',bg=(34,84,214),c=(250,249,246))}[n]
    C=grad(k['bg'],1.06,.30);f=fit('Anton-Regular.ttf','ZAEE',1000*S);b=f.getbbox('ZAEE',anchor='ls');m=Image.new('L',(b[2]-b[0],-b[1]),0);ImageDraw.Draw(m).text((-b[0],-b[1]),'ZAEE',font=f,fill=255,anchor='ls');m=np.asarray(m.resize((1000*S,560*S),Image.LANCZOS));M=np.zeros((H,W),'u1');M[92*S:652*S,40*S:1040*S]=m;C=ink(C,M,k['c'])
    I,MM=load('u49/',k['h']);ys,xs=np.where(MM>.5);h0,w0=MM.shape;x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();ww=800*S;sc=ww/(x1-x0);hh=int((y1-y0)*sc);i=cv2.resize(np.clip(I[y0:y1,x0:x1],0,1).astype('f4'),(ww,hh),interpolation=cv2.INTER_AREA);MM=cv2.GaussianBlur(cv2.erode(MM.astype('f4'),np.ones((5,5))),(0,0),.8);a=cv2.resize(MM[y0:y1,x0:x1].astype('f4'),(ww,hh),interpolation=cv2.INTER_AREA)
    X,Y=140*S,300*S;hh=min(hh,H-Y);A=np.zeros((H,W),'f4');A[Y:Y+hh,X:X+ww]=a[:hh];C=C*(1-.42*cv2.GaussianBlur(np.roll(A,22*S,0),(0,0),26*S))[...,None];B=C.copy();B[Y:Y+hh,X:X+ww]=i[:hh];C=(C*(1-A[...,None])+B*A[...,None]).astype('f4')
    ph(C,49,k['a'],40,960,230,290,6);ph(C,49,k['b'],810,960,230,290,6)
    finish(C.astype('f4'),f's49-{n}',lambda im:lines(im,'ZAEE NAKIŞLI OVERSIZE PREMIUM TİŞÖRT',k['s'],L,L,0))
def yildiz(n):
    k={'beyaz':dict(h='00',f=('01',(.12,.26,.62)),b=('02',(.14,.02,.70)),t='FIRST LIGHT',s='WHITE',bg=(238,150,96),c=(255,232,196)),'siyah':dict(h='08',f=('13',(.24,.24,.56)),b=('15',(.12,.02,.76)),t='LAST LIGHT',s='BLACK',bg=(40,46,96),c=(198,204,246))}[n]
    # tisorttaki yildiz nakisindan cikan sekil
    P=[[(385,274),(398,291),(364,309)],[(313,326),(463,283),(398,352),(428,331),(459,369),(408,354),(331,383),(410,312),(349,337)]];u=1010/150
    A=mask(lambda d:[d.polygon([((35+(x-313)*u)*S,(96+(y-274)*u)*S) for x,y in p],fill=255) for p in P]).astype('f4')/255
    C=flat(k['bg'])*(np.linspace(.86,1.12,H)[:,None,None]);C=np.clip(C+cv2.GaussianBlur(A,(0,0),46*S)[...,None]*.20,0,1);C=ink(C,A,k['c'])
    C=hero(C.astype('f4'),51,k['h'],k['bg'],1.22,.20);q=(np.clip((yy/H-.74)/.13,0,1)*.90)[...,None];C=(C*(1-q)+q*np.array(k['bg'],'f4')/255*.62).astype('f4');ph(C,51,k['b'],616,972,200,250,6);ph(C,51,k['f'],840,972,200,250,6)
    C=t(C,k['t'].split()[0],'Unbounded.ttf',540,40,1130,L,'ls',118,[800]);C=t(C,k['t'].split()[1],'Unbounded.ttf',540,40,1232,L,'ls',118,[800])
    finish(C.astype('f4'),f's51-{n}',lambda im:lines(im,'STAR NAKIŞLI OVERSIZE TİŞÖRT',k['s'],K if n=='beyaz' else L,L))
def avlu(n):
    k={'siyah':dict(p=(('02',(.18,.0,.64)),('03',(.10,.0,.80)),('04',(.20,.12,.62))),t='Marble Yard',s='BLACK',bg=(226,216,200),c=(40,36,34)),'bugday':dict(p=(('05',(.17,.0,.64)),('07',(.14,.0,.80)),('09',(.18,.13,.62))),t='Sun Court',s='WHEAT',bg=(122,38,46),c=(246,230,204)),
       'koyu-kahverengi':dict(p=(('10',(.18,.0,.64)),('12',(.12,.0,.80)),('14',(.22,.12,.62))),t='Garden Gate',s='DARK BROWN',bg=(196,206,178),c=(74,44,38)),'kobalt-mavi':dict(p=(('15',(.25,.06,.47)),('17',(.24,.04,.52)),('18',(.14,.40,.72))),t='Vine House',s='COBALT BLUE',bg=(54,66,96),c=(240,232,216))}[n]
    C=flat(k['bg'])
    def arch(q,x,y,w,h):
        nonlocal C
        T=C.copy();ph(T,52,q,x,y,w,h);m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);r=w*.5
        # sivri kemer: iki dairenin kesisimi
        g=np.asarray(m,'f4').copy();cx=x+w/2;R=w*.80;top=(R*R-(R-w/2)**2)**.5;ys=y+top;X=xx/S;Y=yy/S;i1=np.hypot(X-(x+R),Y-ys)<R;i2=np.hypot(X-(x+w-R),Y-ys)<R;g=(((Y>=ys)&(Y<y+h)&(X>=x)&(X<x+w))|((Y<ys)&i1&i2)).astype('f4');g=cv2.GaussianBlur(g,(0,0),.7*S)[...,None]
        e=(cv2.dilate((g[...,0]>.5).astype('u1'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25*S//1|1,25*S//1|1)))-cv2.dilate((g[...,0]>.5).astype('u1'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21*S|1,21*S|1)))).astype('f4');C=ink(C*(1-g)+T*g,e,k['c'])
    arch(k['p'][0],52,110,590,900);arch(k['p'][1],694,110,334,430);arch(k['p'][2],694,576,334,434)
    C=t(C,k['t'],SERIF,976,540,1216,k['c'],mx=200)
    finish(C.astype('f4'),f's52-{n}',lambda im:lines(im,'PREMIUM KETEN ŞORT',k['s'],k['c'],k['c'],0))
def biye(n):
    k={'siyah':dict(p=(('00',(.10,.0,.80)),('03',(.10,.02,.80)),('01',(.14,.14,.70))),t='OUTLINE',s='BLACK',bg=(20,20,22),c=(248,248,246)),'beyaz':dict(p=(('06',(.10,.0,.80)),('08',(.10,.02,.80)),('07',(.12,.12,.72))),t='CONTOUR',s='WHITE',bg=(240,240,238),c=(22,22,24))}[n]
    # tisortun gogus kavisi tum yerlesimi boler
    C=flat(k['bg']);T=C.copy();ph(T,54,k['p'][0],0,0,1080,1096);cur=(860+210*((xx/S-540)/540)**2);C=np.where((yy/S<cur)[...,None],T,C)
    for d,w in((0,9),(24,3),(40,3)): v=np.abs(yy/S-cur-d);C=ink(C,np.clip((w/2-v)*S+.5,0,1),k['c'] )
    C=C.astype('f4');lensp(C,54,k['p'][1],150,1146,104,5);lensp(C,54,k['p'][2],930,1146,104,5)
    C=t(C,k['t'],'Unbounded.ttf',500,540,1150,k['c'],vf=[300]);
    finish(C.astype('f4'),f's54-{n}',lambda im:lines(im,'BİYELİ OVERSIZE TİŞÖRT',k['s'],K,k['c'],0))
def yaprak(n):
    k={'beyaz':dict(m=('01',(.0,.04,1.0)),p=(('00',(.14,.0,.74)),('04',(.14,.0,.74)),('02',(.10,.0,.80))),t='First Frost',s='WHITE',bg=(28,58,92),c=(238,242,246)),'siyah':dict(m=('06',(.0,.03,1.0)),p=(('05',(.14,.0,.74)),('08',(.14,.0,.74)),('09',(.12,.0,.78))),t='Late October',s='BLACK',bg=(150,62,30),c=(252,236,214))}[n]
    C=flat(k['bg']);ph(C,55,k['m'],0,84,1080,706)
    for x,q in zip((40,380,720),k['p']): ph(C,55,q,x,700,320,400,8)
    C=t(C,k['t'],SERIF,900,540,1236,k['c'],mx=140)
    finish(C.astype('f4'),f's55-{n}',lambda im:lines(im,'NAKIŞLI OVERSIZE PREMIUM TİŞÖRT',k['s'],k['c'],k['c'],0))
SERIF='Gloock.ttf'
Z={'44':saha,'45':imza,'46':kart,'47':film,'49':ev,'51':yildiz,'52':avlu,'54':biye,'55':yaprak}
if __name__=='__main__':
    for a in sys.argv[1:]: u,r=a.split('-',1);Z[u](r)
