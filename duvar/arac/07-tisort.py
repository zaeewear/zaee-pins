from atolye import *
random.seed(71)
AN='Anton_400Regular.ttf';BB='BebasNeue_400Regular.ttf';SM_='SpaceMono_700Bold.ttf';IS='InstrumentSerif_400Regular.ttf';ISI='InstrumentSerif_400Regular_Italic.ttf'
W,H=1000,1414;OF=(232,227,214);BK=(20,20,21);RD=(146,30,26);BL=(60,78,98)
def lg(im,x,y,w,c):
    l=LOGO.resize((w,int(w*LOGO.height/LOGO.width)),Image.LANCZOS);im.paste(c,(x,y),l.point(lambda v:255-v))
def fitw(d,t,font,y,w,c,x=None,maxs=700):
    s=maxs
    while F(font,s).getlength(t)>w:s-=4
    f=F(font,s);b=d.textbbox((0,0),t,font=f);d.text(((W-(b[2]-b[0]))//2-b[0] if x is None else x-b[0],y-b[1]),t,font=f,fill=c);return b[3]-b[1]
def ph(im,s,i,box_,to,mode=None):
    a=get(s,i);w,h=a.size;a=a.crop((int(box_[0]*w),int(box_[1]*h),int(box_[2]*w),int(box_[3]*h)));tw,th=to[2]-to[0],to[3]-to[1];k=max(tw/a.width,th/a.height);a=a.resize((int(a.width*k)+1,int(a.height*k)+1),Image.LANCZOS);x=(a.width-tw)//2;a=a.crop((x,0,x+tw,th))
    if mode=='bw':
        q=np.array(a.convert('L')).astype('f4')/255;q=np.clip((q-.5)*1.45+.5,0,1);a=Image.fromarray(np.uint8(q[...,None]*np.array([232,227,214])+8*(1-q[...,None])))
    im.paste(a,to[:2])
P={}
def new(n,bg):P[n]=Image.new('RGB',(W,H),bg);return P[n],ImageDraw.Draw(P[n])
im,d=new('thorn',BK);ph(im,'dark-thorn-oversize-tisort',0,(.08,.05,.92,.98),(0,0,W,1120),'bw');d.rectangle((0,1080,W,H),fill=BK);fitw(d,'DARK THORN',AN,1125,900,OF);lg(im,50,50,190,BK)
im,d=new('n80',OF);ph(im,'80-aplikeli-bol-kalip-tisort',3,(0,0,1,1),(0,0,W,H));d.text((50,1330),'80 APLİKELİ',font=F(SM_,46),fill=OF);lg(im,760,1338,190,OF)
im,d=new('escape',BL);ph(im,'escape-baskili-biye-gecisli-oversize-tisort',2,(.05,.02,.95,.95),(70,70,W-70,1010));fitw(d,'ESCAPE',AN,1050,860,OF,maxs=420);lg(im,70,1370,0+150,OF) if False else None
im,d=new('easy',(186,64,34));q=pick('eagle-world-oversize-tisort',8);
q=cut('eagle-world-oversize-tisort',8);s=880/q.width;q=q.resize((880,int(q.height*s)),Image.LANCZOS);im.paste(q,(60,430),q);fitw(d,'EAGLE',AN,60,880,BK,maxs=360);fitw(d,'WORLD',AN,1240,300,BK,x=60,maxs=200);lg(im,740,1300,200,BK)
im,d=new('angel',(214,206,196));ph(im,'angel-dust-oversize-tisort',0,(.1,.04,.9,1),(120,250,W-120,1190));d.text((W//2,150),'Angel Dust',font=F(ISI,190),fill=(90,20,28),anchor='mm');lg(im,400,1260,200,(90,20,28))
im,d=new('cherry',RD);ph(im,'cherry-rush-baskili-tisort',0,(.06,.06,.94,1),(60,60,W-60,1080));fitw(d,'CHERRY RUSH',AN,1120,880,OF);lg(im,60,1362,130,OF)
im,d=new('cross',BK);q=cut('cross-script-oversize-tisort',7);s=900/q.width;q=q.resize((900,int(q.height*s)),Image.LANCZOS);q=q.crop((0,0,q.width,820));im.paste(q,(50,290),q);d.text((50,20),'cross',font=F(IS,230),fill=OF);d.text((470,1120),'script',font=F(ISI,230),fill=OF);lg(im,60,1290,180,OF)
im,d=new('eclipse',(196,190,178));ph(im,'eclipse-baskili-ekstra-oversize-premium-tisort',0,(0,.02,1,.98),(0,0,W,H));d.rectangle((0,1150,W,H),fill=(120,30,26));fitw(d,'ÉCLIPSE',IS,1185,780,OF)
im,d=new('logo',BK);lg(im,110,610,780,OF)
im,d=new('yazi',OF)
y=70
for t in('GRAFİK','TİŞÖRT'):
    f=F(AN,390);y+=0;s=390
    while F(AN,s).getlength(t)>880:s-=4
    f=F(AN,s);b=d.textbbox((0,0),t,font=f);d.text((60-b[0],y-b[1]),t,font=f,fill=BK);y+=b[3]-b[1]+50
for i,t in enumerate(['Dark Thorn','80 Aplikeli','Escape','Eagle World','Angel Dust','Cherry Rush','Cross Script','Éclipse']):d.text((60,y+20+i*58),t.replace('i','i'),font=F(SM_,42),fill=RD)
lg(im,650,1310,290,BK)
im,d=new('retro',(24,40,36));ph(im,'california-baskili-oversize-tisort-1',0,(.05,.03,.95,1),(0,0,W,1130));d.rectangle((0,1090,W,H),fill=(24,40,36));fitw(d,'CALIFORNIA',AN,1135,900,(226,204,150))
# yerleşim: yeni kat + eski kat
wd,hh=.47,.665;cols=[-1.25,-.775,-.30,.175,.65];G=[['logo','cherry','thorn','cross','logo'],['eclipse','yazi','n80','angel','retro'],['escape','thorn','easy','eclipse','escape']]
CN=concrete((.40,.385,.355),(.20,.19,.175));box(-6,6,-1.42,4,-.2,0,CN,0)
rr=list(P)
for k in range(17):
    n=rr[(k*5+2)%len(rr)];weather(P[n],f'o{k}',100+k,.75,.45);pasted(f'o{k}',-1.42+(k%6)*.44+R(-.05,.05),(.80,.10,-.60)[k//6]+R(-.05,.05),wd,hh,R(-3,3),.0008,0,1.2)
k=0
for j,row in enumerate(G):
    for i,n in enumerate(row):
        t=[.14,.03,.05,.04,.35, .28,.01,.05,.05,.10, .16,.08,.03,.14,.28][k];weather(P[n],f'p{k}',k+3,t,.07)
        pasted(f'p{k}',cols[i]+R(-.008,.008),(.745,.075,-.60)[j]+R(-.012,.012)+(.03 if i%2 else 0),wd,hh,R(-1.1,1.1),.0045+.0009*((i+j)%3),[0,0,0,0,0,0,0,.05,0,0,0,0,0,.09,0][k]);k+=1
# kaldırım, bordür, yağmur borusu, yapraklar
GR=floorcon((.27,.26,.245),(.14,.135,.13),.35);gy=-1.16;o=box(-6,6,-.10,0,-.2,5,GR,0);o.location=(0,gy,0)
for i in range(9):box(-3+i*.62,-3+i*.62+.006,gy-.001,gy+.0012,0,1.1,dk,0)
box(-6,6,gy-.002,gy+.0012,1.1,1.108,dk,0)
pp=simple('boru',(.20,.21,.205),.5,.3);o=cyl(0,0,0,.055,3.6,pp,48);o.rotation_euler=(math.pi/2,0,0);o.location=(1.08,.66,.075)
for y in(-.75,.35,1.2):
    o=cyl(0,0,0,.060,.035,pp,48);o.rotation_euler=(math.pi/2,0,0);o.location=(1.08,y,.075);box(1.01,1.15,y-.012,y+.012,0,.03,pp,.003)
for _ in range(38):
    x=R(-1.7,1.3);z=.02+abs(random.gauss(0,.22));s=R(.010,.022);a=R(0,6.3);c=random.choice([(.16,.085,.035),(.12,.06,.03),(.21,.14,.06),(.07,.045,.025)]);v=[(x+math.cos(a)*s*p-math.sin(a)*s*q,gy+.003+R(0,.014),z+math.sin(a)*s*p+math.cos(a)*s*q) for p,q in((-1,0),(-.4,.42),(.3,.36),(1,0),(.3,-.36),(-.4,-.42))];obj('y',v,[(0,1,2,3,4,5)],simple('yp',c,.8),smooth=False)
# yere düşmüş yırtık afiş
weather(P['cherry'],'yere',77,.9,.2);m,nt,b=pmat('yere',.7,True);e=grid('yere',0,0,.40,.56,.5,lambda u,t,px,py:.012+.022*(1+noise.noise(Vector((px*9,py*9,4))))+.05*max(0,u-.7),m,50,50);e.rotation_euler=(-math.pi/2,0,0);e.location=(-.55,gy,.42)
# güneş + ağaç gölgesi
D=(.62,-.52,-.58);sun(D,5.2,(1,.90,.77),.6);leaves(D,75,-1.0,.6,1.0,.9,2.6,.11)
world('city.exr',1.5,.5)
shoot((1.15,-.12,2.55),(-.20,-.055,0),50,roll=1.2,exp=1.05,fstop=1.6,focus=2.75)
