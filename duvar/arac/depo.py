import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
from mathutils import Matrix
R=random.Random(12);rng=np.random.default_rng(12)
UR=['mrtn-nakisli-oversize-premium-kot-ceket','biker-premium-deri-i-ceket','urban-panel-oversize-kot-ceket','kadife-bomber-ceket'];AD=['MRTN KOT CEKET','BIKER DERİ CEKET','URBAN PANEL KOT CEKET','KADİFE BOMBER CEKET'];SL=UR[0]
F_='/usr/share/fonts/opentype/inter/'
# --- karton
def karton(ad,c):
    m,nt,b=mat(ad);L=nt.links;mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*[v*.92 for v in c],1);mx.inputs[7].default_value=(*[v*1.08 for v in c],1);L.new(ramp(nt,noise(nt,34,9,(1,1,3)),.2,.8),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.82;w=nt.nodes.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=42;w.inputs['Distortion'].default_value=.6;tc=nt.nodes.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],w.inputs['Vector']);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.10;bu.inputs['Distance'].default_value=.0015;L.new(w.outputs[1],bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal']);return m
KR=[karton('krt%d'%i,c) for i,c in enumerate(((.42,.26,.13),(.38,.235,.12),(.46,.30,.16)))]
bant=simple('bant',(.50,.32,.13),.18);bant.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.6;bb=simple('zbant',(.70,.05,.03),.25);sy=simple('siyah',(.015,.015,.017),.4);bey=simple('beyaz',(.80,.79,.76),.5)
EK=[]
def koli(x,y,z,w,d,h,a,sl=None,ad='',k=0):
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(a),4,'Z');P=lambda o:setattr(o,'matrix_world',M);m=KR[k%3]
    P(kutu(-w/2,w/2,-d/2,d/2,0,h,m,.004));P(kutu(-w/2-.0003,w/2+.0003,-.030,.030,h-.0002,h+.0006,bant,0))
    for s in(-1,1):P(kutu(s*(w/2)-.0005,s*(w/2)+.0005,-.030,.030,h-.07,h+.0004,bant,0))
    P(kutu(-w/2+.004,w/2-.004,-.0012,.0012,h,h+.0009,sy,0))
    if not sl:return
    f=urun(sl,0);pw=w*.80;r=(h*.78)/pw;W=f.width;H=min(f.height,int(W*r));f=f.crop((0,0,W,H));ph=pw*H/W;zt=h-.035-ph;y=-d/2-.0009
    q=lambda x0,x1,z0,z1,yy:[(x0,yy,z0),(x1,yy,z0),(x1,yy,z1),(x0,yy,z1)]
    fn=f'tex/dp{len(EK)}.png';f.save(fn);m,nt,b=mat('dp%d'%len(EK));t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45
    P(kutu(-pw/2-.006,pw/2+.006,-d/2-.0006,-d/2,zt-.006,zt+ph+.006,bey,0));P(yuzey(*q(-pw/2,pw/2,zt,zt+ph,y),m,1,1));EK.append(([tuple(M@Vector(v)) for v in((-pw/2,y,zt+ph),(pw/2,y,zt+ph),(pw/2,y,zt),(-pw/2,y,zt))],f))
    # alt şerit: logo, ad, barkod, işaretler
    sh=zt-.022;Wd=1800;Hd=int(Wd*sh/pw);T=Image.new('RGBA',(Wd,Hd),(0,0,0,0));D=ImageDraw.Draw(T);ink=(26,20,16,255);c,al=logo(SL,620,ink[:3]);T.paste(c,(0,(Hd-c.height)//2),al);ft=ImageFont.truetype(F_+'Inter-Bold.otf',int(min(62,Hd*.22,62*760/ImageFont.truetype(F_+'Inter-Bold.otf',62).getlength(ad))));D.text((700,Hd*.22),ad,font=ft,fill=ink);D.text((700,Hd*.54),'İSTANBUL  1/1',font=ft,fill=ink);xx=1500
    while xx<Wd-8:g=R.choice((4,4,8,12));D.rectangle((xx,Hd*.14,xx+g,Hd*.86),fill=ink);xx+=g+R.choice((5,8,12))
    fn=fn.replace('dp','dy');T.save(fn);m,nt,b=mat('dy%d'%len(EK));t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.8;P(yuzey(*q(-pw/2,pw/2,.010,.010+sh-.002,y),m,1,1))
# --- makaralı bant (x boyunca)
cel=simple('celik',(.50,.51,.52),.28,1);sari=simple('sari',(.80,.42,.02),.35);gri=simple('gri',(.20,.21,.22),.4,.3);KZ=.74;yo,yi=-.36,.36
for i in range(66):x=-3.4+i*.1;tel([(x,yo+.03,KZ-.026),(x,yi-.03,KZ-.026)],.0255,cel);
for y in(yo,yi):kutu(-3.5,3.3,y-.022,y+.022,KZ-.095,KZ-.004,sari if y==yo else gri,.004)
for i in range(66):x=-3.4+i*.1;tel([(x,yo-.030,KZ-.05),(x,yo-.020,KZ-.05)],.009,cel)
for x in(-2.6,-.95,.75,2.4):
    for y in(yo,yi):kutu(x-.035,x+.035,y-.02,y+.02,0,KZ-.09,gri,.003);kutu(x-.07,x+.07,y-.06,y+.06,0,.012,gri,.002)
    kutu(x-.02,x+.02,yo,yi,.22,.26,gri,.003)
# marka plakası + acil düğmesi
c,al=logo(SL,900,(18,16,14));T=Image.new('RGB',(1100,300),(0,0,0));T.paste((204,122,14),(0,0,1100,300));T.paste(c,(100,(300-c.height)//2),al);T.save('tex/dplk.png');m,nt,b=mat('plk');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/dplk.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.35
kutu(.98,1.10,yo-.055,yo-.02,KZ-.30,KZ-.13,sari,.006);tel([(1.04,yo-.055,KZ-.215),(1.04,yo-.085,KZ-.215)],.030,simple('kirmizi',(.6,.015,.01),.3))
# --- banttaki koliler
z=KZ
koli(-.62,.02,z,.62,.50,.80,3,UR[0],AD[0],0);koli(.20,-.01,z,.60,.50,.62,-4,UR[1],AD[1],1);koli(.215,.0,z+.62,.52,.44,.58,5,UR[3],AD[3],2);koli(.98,.03,z,.56,.48,.74,2,UR[2],AD[2],0);koli(-1.55,.05,z,.55,.5,.42,-6,None,'',2);koli(-1.52,.06,z+.42,.42,.4,.30,9,None,'',1)
# --- arka raflar
tur=simple('turuncu',(.62,.16,.02),.4);mav=simple('mavi',(.02,.07,.26),.4,.2);tah=simple('palet',(.42,.28,.15),.8)
def raf(y0,xs):
    d=1.0
    for x in xs:
        for y in(y0,y0+d):kutu(x-.045,x+.045,y-.035,y+.035,0,5.6,mav,.004)
        for i in range(7):tel([(x,y0,.3+i*.75),(x,y0+d,.65+i*.75)],.016,mav)
    for a,b_ in zip(xs[:-1],xs[1:]):
        for z in(.14,1.55,2.95,4.35):
            for y in(y0,y0+d):kutu(a+.045,b_-.045,y-.025,y+.025,z-.11,z,tur,.004)
            kutu(a+.05,b_-.05,y0,y0+d,z,z+.02,tah,0);x=a+.12
            while x<b_-.45:
                w=R.uniform(.36,.62);w=min(w,b_-.08-x);zz=z+.02
                for _ in range(R.randint(1,3)):
                    h=R.uniform(.26,.44)
                    if zz+h>z+1.22:break
                    o=kutu(x+R.uniform(0,.03),x+w-R.uniform(0,.03),y0+R.uniform(-.02,.08),y0+.8,zz,zz+h,R.choice(KR),.004);kutu(x+w/2-.03,x+w/2+.03,y0-.021,y0-.019,zz+h-.09,zz+h,bant,0)
                    if R.random()<.45:kutu(x+w*.12,x+w*.42,y0-.0225,y0-.020,zz+h*.2,zz+h*.55,bey,0)
                    zz+=h
                x+=w+R.uniform(.02,.10)
raf(2.6,[-5.2,-2.7,-.2,2.3,4.8])
# zemin: parlak beton, sarı çizgi
zm=kaplama('zemin','concrete_floor_worn_001',3.2,(.2,.1),.4,1.05,.6,.1);b=zm.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=.55;b.inputs['Coat Roughness'].default_value=.12;yuzey((-8,-6,0),(8,-6,0),(8,9,0),(-8,9,0),zm,16,15)
kutu(-8,8,1.35,1.45,0,.0012,sari,0);kutu(-8,8,-1.05,-.95,0,.0012,sari,0);yuzey((-8,6.5,0),(8,6.5,0),(8,6.5,7),(-8,6.5,7),simple('ark',(.30,.33,.35),.7),1,1)
# --- palet üstünde streçli yığın yerine: el arabası solda önde yok; tavan armatürleri
fl=isikli('fl',(.95,.98,1),7)
for x in(-3.2,0,3.2):
    for y in(-1.0,1.6):kutu(x-.7,x+.7,y-.05,y+.05,5.2,5.24,fl,0);alan((x,y,5.15),(x,y,0),1.4,.3,120,(.93,.97,1))
alan((-3.4,-3.2,3.0),(0,0,1.1),1.4,1.4,150,(1,.90,.76));alan((3.6,-2.2,1.6),(.6,0,1.1),.6,1.6,40,(.75,.86,1))
dunya((.8,.88,1),.18)
cek((-.52,-3.9,1.50),(.06,0,1.36),34.5,float(os.environ.get('EX','-.1')),4.5,3.65)
D=oku()
for ks,im in EK:D,_=yapistir(D,ks,im,OUT)
yaz(D)
