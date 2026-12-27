"""31 Aralik seti: 34 Sandstorm, 35 Cherry, 36 Basic, 37 Kopekli, 39 Stillgood, 40 Keep Ready, 41 Quiet Place, 42 '98.
python3 seri31.py <urun>-<renk> ..."""
import sys
from ortak import *
F=txt.F;BAR=(1040*S,40*S)
def ph(C,u,q,x,y,w,h,fr=0,col=(.985,.98,.97)):
    I,_=load(f'u{u}/',q[0],False);x,y,w,h=[int(v*S) for v in(x,y,w,h)];e=int(fr*S)
    if e: C[max(0,y-e):y+h+e,max(0,x-e):x+w+e]=col
    C[y:y+h,x:x+w]=np.clip(comp.crop(I,*q[1],w,h),0,1)
def flat(c): C=np.empty((H,W,3),'f4');C[:]=np.array(c,'f4')/255;return C
def hero(C,u,f,bg,wide=1.2,top=.2,dx=0,shade=.32):
    from motive import cut
    I,M=load(f'u{u}/',f);_,lb,st,_=cv2.connectedComponentsWithStats((M>.35).astype('u1'));big=(lb==1+np.argmax(st[1:,4])).astype('u1');M=M*cv2.dilate(big,np.ones((9,9),'u1'));xs=np.where(M.max(0)>.5)[0]/M.shape[1];ys=np.where(M.max(1)>.5)[0]/M.shape[0];A=I.shape[1]/I.shape[0];w=(xs[-1]-xs[0])*wide
    i,m=cut(I,M,bg,((xs[0]+xs[-1])/2-w/2-dx*w,ys[0]-top*w*A*H/W,w),W,H);s=np.roll(m,14*S,0);s[:14*S]=0
    C=C*(1-shade*cv2.GaussianBlur(s,(0,0),24*S))[...,None];return (C*(1-m[...,None])+i*m[...,None]).astype('f4')
def foot(C,a=.55,s=.86): y=np.linspace(0,1,H)[:,None,None];return (C*(1-a*np.clip((y-s)/(1-s),0,1))).astype('f4')
def ink(C,m,c): a=m.astype('f4')[...,None]/255 if m.dtype==np.uint8 else m[...,None];return C*(1-a)+a*np.array(c,'f4')/255
def mask(fn): m=Image.new('L',(W,H),0);fn(ImageDraw.Draw(m));return np.asarray(m)
def lines(im,ad,s,c1,c2,sh=1.4,mid=None):
    text(im,lambda d:(txt.line(d,40*S,60*S,ad,F('Bold',17*S),2.6*S,'l'),txt.line(d,1040*S,60*S,s,F('Bold',17*S),4*S,'r')),c1,0 if sum(c1)<400 else .5)
    text(im,lambda d:(txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),c2,sh,7)
def lensp(C,u,q,cx,cy,r,ring):
    from motive import lens
    I,_=load(f'u{u}/',q[0],False);n=int(2*r*S);lens(C,cx*S,cy*S,r*S,np.clip(comp.crop(I,*q[1],n,n),0,1),ring*S)
yy,xx=np.mgrid[0:H,0:W].astype('f4');L=(250,248,244);K=(28,27,28)
def firtina(n):
    k={'beyaz':dict(h='01',f=('00',(.16,.02,.72)),t='DRIFT',s='WHITE',bg=(206,172,128),c=(120,84,48)),'siyah':dict(h='05',f=('04',(.16,.02,.74)),t='STORM',s='BLACK',bg=(150,140,132),c=(44,40,40))}[n]
    C=flat(k['bg']);cx,cy=W/2,660*S;a=np.arctan2(yy-cy,xx-cx);r=np.hypot(xx-cx,yy-cy)/W;R=np.random.default_rng(5);w=np.interp(a,np.linspace(-np.pi,np.pi,49),np.r_[(q:=R.uniform(.25,.85,48)*np.tile([1,.45],24)),q[0]])
    g=cv2.GaussianBlur(R.normal(0,1,(H,W)).astype('f4'),(0,0),1.2*S);g/=g.std();v=np.clip((w-r)/.42,0,1)**1.1;d=np.clip((v*2.6-1+g*.55)*3,0,1);C=ink(C,d,k['c'])
    f=fit('Unbounded.ttf',k['t'],W-76*S,[900]);C=ink(C,mask(lambda d:d.text((W/2,300*S),k['t'],font=f,fill=255,anchor='ms')),L)
    C=foot(hero(C,34,k['h'],k['bg'],1.14,.195));ph(C,34,k['f'],874,1016,168,228,6)
    finish(C,f's34-{n}',lambda im:lines(im,'SANDSTORM OVERSIZE TİŞÖRT',k['s'],L if n=='siyah' else K,L))
def kiraz(n):
    k={'siyah':dict(h='01',f=('00',(.10,.02,.80)),t=('Black','Cherry'),s='BLACK',bg=(244,196,204),dot=(236,172,184),c=(150,12,32)),'beyaz':dict(h='05',f=('04',(.12,.02,.78)),t=('Cherry','Pop'),s='WHITE',bg=(206,24,44),dot=(184,14,34),c=(255,226,226))}[n]
    C=flat(k['bg']);p=64*S;d=np.minimum(np.hypot((xx%p)-p/2,(yy%p)-p/2),np.hypot(((xx+p/2)%p)-p/2,((yy+p/2)%p)-p/2));C=ink(C,np.clip(13*S-d,0,1),k['dot'])
    t=' '.join(k['t']);f=fit('Shrikhand.ttf',t,W-84*S);C=ink(C,mask(lambda d:d.text((W/2,238*S),t,font=f,fill=255,anchor='ms')),k['c'])
    C=foot(hero(C,35,k['h'],k['bg'],1.10,.215));lensp(C,35,k['f'],160,1140,118,6)
    finish(C,f's35-{n}',lambda im:lines(im,'CHERRY OVERSIZE TİŞÖRT',k['s'],k['c'],L))
def basic(n):
    k={'siyah':dict(p=(('00',(.12,.02,.78)),('01',(.18,.02,.74)),('02',(.10,.02,.80))),t='BLACK',s='BLACK',bg=(226,226,224),c=(16,16,17)),'beyaz':dict(p=(('03',(.14,.02,.76)),('05',(.12,.02,.78)),('04',(.10,.02,.82))),t='BLANK',s='WHITE',bg=(28,28,30),c=(246,245,242))}[n]
    C=flat(k['bg']);ph(C,36,k['p'][0],40,392,640,850);ph(C,36,k['p'][1],700,392,340,415);ph(C,36,k['p'][2],700,827,340,415)
    f=fit('Anton-Regular.ttf',k['t'],W-80*S);b=f.getbbox(k['t'],anchor='ls');m=Image.new('L',(b[2]-b[0],-b[1]),0);ImageDraw.Draw(m).text((-b[0],-b[1]),k['t'],font=f,fill=255,anchor='ls');m=np.asarray(m.resize((W-80*S,272*S),Image.LANCZOS));M=np.zeros((H,W),'u1');M[96*S:368*S,40*S:W-40*S]=m;C=ink(C,M,k['c'])
    finish(C.astype('f4'),f's36-{n}',lambda im:lines(im,'HS BASIC OVERSIZE PREMIUM TİŞÖRT',k['s'],k['c'],k['c'],0))
def kopek(n):
    k={'beyaz':dict(h='00',f=('01',(.14,.02,.74)),m=('02',(.22,.30,.70)),t='Top Dog',s='WHITE',bg=(150,150,152),c=(22,22,24)),'siyah':dict(h='07',f=('06',(.12,.02,.76)),m=('08',(.24,.24,.62)),t='Night Watch',s='BLACK',bg=(196,190,184),c=(30,28,30))}[n]
    C=flat(k['bg'])*(1.10-.34*np.hypot((xx-W/2)/W,(yy-H*.4)/H))[...,None];f=fit('PirataOne.ttf',k['t'],W-70*S);f=font('PirataOne.ttf',min(f.size,300*S));M=mask(lambda d:d.text((W/2,306*S),k['t'],font=f,fill=255,anchor='ms'))
    # harfler tisorttaki tas deseni gibi altigen dizili noktalar
    g=7.2*S;ry=g*.866;j=np.round(yy/ry);o=(j%2)*g/2;i=np.round((xx-o)/g);D=np.hypot(xx-(i*g+o),yy-j*ry);cj=np.clip(j*ry,0,H-1).astype(int);ci=np.clip(i*g+o,0,W-1).astype(int);C=ink(C,np.clip(g*.47-D,0,1)*(M[cj,ci]>120),k['c'])
    C=foot(hero(C,37,k['h'],k['bg'],1.16,.225));ph(C,37,k['f'],40,986,206,262,6);ph(C,37,k['m'],856,1012,184,236,6)
    finish(C,f's37-{n}',lambda im:lines(im,'TAŞLI KÖPEKLİ OVERSIZE TİŞÖRT',k['s'],K,L))
def serit(n):
    k={'gumus-gri':dict(p=(('00',(.08,.0,.86)),('03',(.26,.12,.60)),('01',(.10,.02,.80))),t='STILL COOL',s='SILVER GREY',bg=(28,30,34),c=(222,226,230)),'beyaz':dict(p=(('05',(.08,.0,.86)),('08',(.24,.12,.60)),('06',(.10,.02,.80))),t='STILL FRESH',s='WHITE',bg=(236,238,240),c=(26,60,190)),
       'siyah':dict(p=(('10',(.08,.0,.86)),('13',(.24,.12,.62)),('11',(.10,.02,.80))),t='STILL LOUD',s='BLACK',bg=(16,16,18),c=(250,250,250)),'kobalt-mavi':dict(p=(('15',(.08,.0,.86)),('19',(.14,.12,.62)),('16',(.10,.02,.80))),t='STILL FAST',s='COBALT BLUE',bg=(24,44,92),c=(236,240,250))}[n]
    C=flat(k['bg']);ph(C,39,k['p'][0],0,84,716,956);ph(C,39,k['p'][1],760,84,320,472);ph(C,39,k['p'][2],760,568,320,472)
    for x in(724,742): C[84*S:1040*S,x*S:(x+10)*S]=np.array(k['c'],'f4')/255   # koldaki cift serit
    f=fit('Unbounded.ttf',k['t'],W-220*S,[900]);M=mask(lambda d:d.text((W/2,1204*S),k['t'],font=f,fill=255,anchor='ms'));M=cv2.warpAffine(M,np.array([[1,-.22,.22*1170*S],[0,1,0]],'f4'),(W,H));cap=-f.getbbox('S',anchor='ls')[1];cy=1204*S-cap/2
    def orb(a,b,t,rot,up):
        c,s=np.cos(rot),np.sin(rot);X=(xx-W/2)*c+(yy-cy)*s;Y=-(xx-W/2)*s+(yy-cy)*c;e=np.hypot(X/a,Y/b);th=t*(.25+.75*np.clip((X/a+1)/2,0,1));g=np.abs(e-1)*b;return np.clip(th-g,0,1)*((Y<0) if up else (Y>=0))
    C[1040*S:]=np.array(k['bg'],'f4')/255;O=orb(486*S,96*S,8*S,-.045,True)+orb(486*S,96*S,8*S,-.045,False);keep=1-cv2.dilate(M,np.ones((9*S,9*S))).astype('f4')/255;C=ink(C,O*keep*(yy>1050*S),k['c']);C=ink(C,M,k['c']).astype('f4')
    finish(C,f's39-{n}',lambda im:lines(im,'STILLGOOD ŞERİTLİ OVERSIZE TİŞÖRT',k['s'],k['c'],k['c'],0))
def kolej(n):
    k={'beyaz':dict(h='00',f=('04',(.08,.16,.84)),b=('02',(.14,.02,.74)),t='ON DECK',s='WHITE',bg=(24,66,48),c=(246,240,222),z=(214,164,60)),'siyah':dict(h='07',f=('07',(.24,.28,.56)),b=('09',(.12,.02,.78)),t='FULL TIME',s='BLACK',bg=(226,214,188),c=(132,26,36),z=(34,32,34))}[n]
    C=flat(k['bg'])
    f=font('Graduate.ttf',200*S);Rr=1180*S;gw=[f.getlength(c)+10*S for c in k['t']];sc=min(1,(W-150*S)/sum(gw));f=font('Graduate.ttf',210*S*sc);gw=[f.getlength(c)+10*S for c in k['t']];T=Image.new('L',(W,H),0);x=-sum(gw)/2
    for c,w in zip(k['t'],gw):
        a=(x+w/2)/Rr;x+=w
        if c==' ': continue
        t=Image.new('L',(420*S,420*S),0);ImageDraw.Draw(t).text((210*S,280*S),c,font=f,fill=255,anchor='ms',stroke_width=3*S);t=t.rotate(-np.degrees(a),center=(210*S,280*S),resample=Image.BICUBIC);px=W/2+Rr*np.sin(a);py=300*S+Rr*(1-np.cos(a));T.paste(255,(int(px-210*S),int(py-280*S)),t)
    M=np.asarray(T);el=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17*S,17*S));C=ink(C,cv2.dilate(M,el),k['z']);C=ink(C,cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7*S,7*S))),k['bg']);C=ink(C,M,k['c'])
    C=foot(hero(C,40,k['h'],k['bg'],1.24,.235));ph(C,40,k['b'],40,986,206,262,6);ph(C,40,k['f'],834,986,206,262,6)
    finish(C,f's40-{n}',lambda im:lines(im,'KEEP READY OVERSIZE TİŞÖRT',k['s'],k['c'],L))
def kapi(n):
    k={'siyah':dict(h=('00',(.14,.06,.72)),b=('01',(.20,.02,.60)),t='Do Not Disturb',s='BLACK',bg=(178,164,146),card=(34,32,34),c=(244,238,226)),'kobalt-mavi':dict(h=('06',(.08,.03,.74)),b=('07',(.18,.02,.66)),t='Late Checkout',s='COBALT BLUE',bg=(190,198,214),card=(40,44,76),c=(240,238,230)),
       'cam-yesili':dict(h=('10',(.08,.03,.80)),b=('11',(.10,.02,.76)),t='Out of Office',s='PINE GREEN',bg=(204,212,196),card=(28,66,48),c=(244,238,220)),'beyaz':dict(h=('16',(.12,.02,.80)),b=('18',(.06,.24,.88)),t='Slow Morning',s='WHITE',bg=(150,172,204),card=(250,248,242),c=(36,72,150))}[n]
    im=Image.fromarray((flat(k['bg'])*255).astype('u1'));q=2;m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);d.rounded_rectangle((170*S,92*S,910*S,1256*S),64*S,fill=255);d.ellipse((430*S,136*S,650*S,356*S),fill=0);d.polygon([(436*S,220*S),(360*S,88*S),(420*S,88*S),(500*S,150*S)],fill=0)
    a=np.asarray(m,'f4')/255;C=np.asarray(im,'f4')/255*(1-.42*cv2.GaussianBlur(np.roll(a,16*S,0),(0,0),20*S))[...,None];C=ink(C,a,k['card']).astype('f4');ph(C,41,k['h'],206,474,668,640);ph(C,41,k['b'],760,960,250,290,7)
    f=fit('Parisienne.ttf',k['t'],620*S);f=font('Parisienne.ttf',min(f.size,120*S))
    def draw(im):
        text(im,lambda d:d.text((540*S,443*S),k['t'],font=f,fill=255,anchor='ms'),k['c'],0);text(im,lambda d:(txt.line(d,214*S,1160*S,'QUIET PLACE',F('SemiBold',17*S),4*S,'l'),txt.line(d,214*S,1188*S,'OVERSIZE PREMIUM POLO YAKA',F('Medium',14*S),2.4*S,'l'),txt.line(d,214*S,1216*S,k['s'],F('Medium',14*S),2.4*S,'l')),k['c'],0)
        text(im,lambda d:(txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),K,0)
    finish(C,f's41-{n}',draw)
def catlak(n):
    k={'siyah':dict(h='00',f=('01',(.12,.02,.76)),t='WILD ROSE',s='BLACK',bg=(120,20,34),c=(236,226,216)),'beyaz':dict(h='04',f=('05',(.12,.02,.76)),t='WINTER ROSE',s='WHITE',bg=(176,190,204),c=(34,44,58))}[n]
    C=flat(k['bg'])*(1.12-.4*np.hypot((xx-W/2)/W,(yy-H*.4)/H))[...,None];f=fit('Graduate.ttf','98',W-20*S);b=f.getbbox('98',anchor='ls');t=Image.new('L',(b[2]-b[0],-b[1]),0);ImageDraw.Draw(t).text((-b[0],-b[1]),'98',font=f,fill=255,anchor='ls',stroke_width=8*S);t=np.asarray(t.resize((W-60*S,850*S),Image.LANCZOS));M=np.zeros((H,W),'f4');M[96*S:946*S,30*S:W-30*S]=t/255
    R=np.random.default_rng(8);P=np.c_[R.uniform(0,W/4,520),R.uniform(0,H/4,520)].astype('f4');from scipy.spatial import cKDTree
    gy,gx=np.mgrid[0:H//4,0:W//4];dd,_=cKDTree(P).query(np.c_[gx.ravel()+R.normal(0,.8,gx.size),gy.ravel()],k=2);e=(dd[:,1]-dd[:,0]).reshape(gx.shape).astype('f4');e=cv2.resize(cv2.GaussianBlur(e,(0,0),.8),(W,H),interpolation=cv2.INTER_CUBIC);cr=np.clip((e-1.5)*1.3,0,1);C=ink(C,M*cr,k['c'])
    C=hero(C,42,k['h'],k['bg'],1.26,.165);y=np.linspace(0,1,H)[:,None,None];q=np.clip((y-.76)/.12,0,1)*.92;C=(C*(1-q)+q*np.array(k['bg'],'f4')/255*.6).astype('f4');ph(C,42,k['f'],834,940,206,262,6)
    f2=fit('Graduate.ttf',k['t'],740*S)
    def draw(im): text(im,lambda d:d.text((38*S,1236*S),k['t'],font=f2,fill=255,anchor='ls'),L,.5);lines(im,"98 OVERSIZE TİŞÖRT",k['s'],L if n=='siyah' else K,L)
    finish(C,f's42-{n}',draw)
Z={'34':firtina,'35':kiraz,'36':basic,'37':kopek,'39':serit,'40':kolej,'41':kapi,'42':catlak}
if __name__=='__main__':
    for a in sys.argv[1:]: u,r=a.split('-',1);Z[u](r)
