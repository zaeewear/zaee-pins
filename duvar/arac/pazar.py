import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw,ImageFont
from mathutils import Matrix, noise as mn
R=random.Random(20);SL='vintage-baskili-oversize-tisort';FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def kaydet(M,f):
    once=set(sc.collection.objects);f()
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
def mix(nt,f,a,b):
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA'
    for i,v in((0,f),(6,a),(7,b)):
        if isinstance(v,tuple):x.inputs[i].default_value=(*v,1)
        else:nt.links.new(v,x.inputs[i])
    return x.outputs[2]
def ahsap(ad,c1,c2,eks,r=.65):
    m,nt,b=mat(ad);s=[12,12,12];s[eks]=.7;n=noise(nt,2.4,9,s);oi=nt.nodes.new('ShaderNodeObjectInfo');h=nt.nodes.new('ShaderNodeHueSaturation');nt.links.new(ramp(nt,oi.outputs['Random'],0,1,.78,1.2),h.inputs['Value']);nt.links.new(mix(nt,ramp(nt,n,.33,.68),c1,c2),h.inputs['Color']);nt.links.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;return m
wx=ahsap('wx',(.42,.27,.14),(.66,.47,.28),0);wy=ahsap('wy',(.42,.27,.14),(.66,.47,.28),1);wz=ahsap('wz',(.22,.12,.055),(.40,.24,.12),2);wk=ahsap('wk',(.22,.12,.055),(.40,.24,.12),0)
def kabuk(ad,c,c2=None,r=.32,ben=0,sss=.0,sc_=3.):
    m,nt,b=mat(ad);oi=nt.nodes.new('ShaderNodeObjectInfo');h=nt.nodes.new('ShaderNodeHueSaturation');nt.links.new(ramp(nt,oi.outputs['Random'],0,1,.82,1.14),h.inputs['Value'])
    if c2:
        tc=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc_/.04;n.inputs['Detail'].default_value=4;nt.links.new(tc.outputs['Object'],n.inputs['Vector']);nt.links.new(mix(nt,ramp(nt,n.outputs[0],.42,.64),c,c2),h.inputs['Color'])
    else:h.inputs['Color'].default_value=(*c,1)
    nt.links.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=.25
    if ben:
        tc=nt.nodes.new('ShaderNodeTexCoord');v=nt.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=420;nt.links.new(tc.outputs['Object'],v.inputs['Vector']);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=ben;bu.inputs['Distance'].default_value=.0009;nt.links.new(v.outputs['Distance'],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
    return m
yes=simple('yes',(.07,.17,.035),.6);sap=simple('sap',(.16,.13,.05),.8)
def me_(ad,V,F,ms,ix=None):
    o=gen(ad,V,F,ms[0]);d=o.data;[d.materials.append(m) for m in ms[1:]]
    if ix:d.polygons.foreach_set('material_index',ix)
    bpy.data.objects.remove(o);return d
def donel(prf,n=30,lob=0,la=0):
    V=[];k=len(prf)
    for r,z in prf:
        for i in range(n):a=2*math.pi*i/n;q=r*(1+la*math.cos(lob*a)*min(1,r*30));V.append((q*math.cos(a),q*math.sin(a),z))
    return V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]
def yildiz(V,F,z,r,n=5,w=.22,kv=.35):
    a0=len(F)
    for k in range(n):
        a=2*math.pi*k/n;b=len(V)
        for i in range(5):
            q=i/4;ww=r*w*math.sin(math.pi*(.18+.8*q));zz=z+r*.12*math.sin(q*3)-kv*r*q*q
            for s in(-1,1):V.append((r*q*math.cos(a)-s*ww*math.sin(a),r*q*math.sin(a)+s*ww*math.cos(a),zz))
        F+=[(b+2*i,b+2*i+1,b+2*i+3,b+2*i+2) for i in range(4)]
    return len(F)-a0
def cubuk(V,F,z,h,r=.0022,ex=.004):
    b=len(V);a0=len(F)
    for j in range(2):
        for i in range(6):a=i*1.047;V.append((r*math.cos(a)+ex*j,r*math.sin(a),z+h*j))
    F+=[(b+i,b+(i+1)%6,b+6+(i+1)%6,b+6+i) for i in range(6)]+[tuple(b+6+i for i in range(6))];return len(F)-a0
S_=lambda r,k=20:[(max(.0002,r*math.sin(t)),-r*math.cos(t)) for t in np.linspace(0,np.pi,k)]
def meyve(ad,V,F,m,z,yr,ys,yn=5,sp=.012,kv=.35):
    a=len(F);yildiz(V,F,z,yr,yn,ys,kv);b=len(F);cubuk(V,F,z,sp);return me_(ad,V,F,[m,yes,sap],[0]*a+[1]*(b-a)+[2]*(len(F)-b))
V,F=donel(S_(.040));por=meyve('por',V,F,kabuk('por',(.88,.27,.012),(.92,.36,.03),.36,.5),.0405,.009,.3,5,.002,.1)
V,F=donel([(r*(1 if abs(z)<.030 else 1),z*1.18+(.010 if z>.030 else -.010 if z<-.030 else 0)*abs(z/.036)**6) for r,z in S_(.033,24)]);lim=me_('lim',V,F,[kabuk('lim',(.90,.68,.03),(.92,.76,.08),.36,.45)])
V,F=donel([(r*1.12,z*.86-(.008*max(0,1-r/.022) if z>0 else 0)) for r,z in S_(.039)],40,5,.045);dom=meyve('dom',V,F,kabuk('dom',(.68,.022,.010),(.74,.05,.012),.18),.0262,.024,.16,6,.012,.2)
prA=[(r*(1.06 if z>0 else .96),z*.96-(.012*max(0,1-r/.020) if z>0 else -.005*max(0,1-r/.018))) for r,z in S_(.039,26)]
V,F=donel(prA,36,5,.018);elk=meyve('elk',V,F,kabuk('elk',(.50,.015,.018),(.78,.30,.06),.22,0,0,1.1),.026,.0005,.1,3,.020);V,F=donel(prA,36,5,.018);ely=meyve('ely',V,F,kabuk('ely',(.30,.50,.045),(.40,.58,.09),.24),.026,.0005,.1,3,.020)
def patlican():
    pr=[(.0004,-.095),(.018,-.092),(.029,-.078),(.034,-.055),(.0335,-.025),(.029,.010),(.024,.045),(.021,.070),(.016,.080)];V,F=donel(pr,26);V=[(x+.9*(z+.0)**2,y,z) for x,y,z in V];a=len(F);b0=len(V);yildiz(V,F,.0,.045,5,.26,1.15);
    V[b0:]=[(x+.0066,y,z+.082) for x,y,z in V[b0:]];b=len(F);b1=len(V);cubuk(V,F,.080,.030,.0055,.006);V[b1:]=[(x+.0066,y,z) for x,y,z in V[b1:]];return me_('pat',V,F,[kabuk('pat',(.030,.006,.045),None,.10),yes,yes],[0]*a+[1]*(b-a)+[2]*(len(F)-b))
pat=patlican()
def biber(ad,c,L=.12):
    pr=[(.0004,-L*.62),(.004,-L*.58),(.009,-L*.35),(.013,-L*.05),(.0155,L*.22),(.014,L*.34),(.006,L*.38)];V,F=donel(pr,18,3,.07);V=[(x+3.*(z-.02)**2,y+.004*math.sin(z*40),z) for x,y,z in V];a=len(F);b1=len(V);cubuk(V,F,L*.36,.028,.0034,.010);V[b1:]=[(x+.003,y,z) for x,y,z in V[b1:]];return me_(ad,V,F,[kabuk(ad,c,None,.16),yes],[0]*a+[1]*(len(F)-a))
bys=biber('bys',(.13,.32,.03),.16);bkr=biber('bkr',(.50,.012,.010),.11)
# karpuz
T=Image.new('RGB',(1600,800),(96,150,52));D=ImageDraw.Draw(T);r_=random.Random(4)
for k in range(11):
    x0=k*1600/11+40;P=[(x0+r_.uniform(-22,22)*math.sin(math.pi*j/40),j*20) for j in range(41)];[D.line([(x+d_,y) for x,y in P],fill=(18,58,24),width=r_.randrange(26,46),joint='curve') for d_ in(0,14)]
    for x,y in P:s=r_.uniform(8,34);D.polygon([(x-s,y+r_.uniform(-9,9)),(x,y-9),(x+s,y+r_.uniform(-9,9)),(x,y+9)],fill=(22,66,28))
T.save('tex/pz_k.png');mk,nt,b=mat('mk');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/pz_k.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.25;b.inputs['Coat Weight'].default_value=.3
def karpuz(x,y,z,r,M=None):
    n,k=64,32;V=[];uv=[]
    for j in range(k+1):
        for i in range(n+1):t_,a=math.pi*j/k,2*math.pi*i/n;V.append((r*math.sin(t_)*math.cos(a),r*math.sin(t_)*math.sin(a),r*1.10*math.cos(t_)));uv.append((i/n,1-j/k))
    kaydet(Matrix.Translation((x,y,z))@Matrix.Rotation(R.uniform(.7,1.5),4,'Y')@Matrix.Rotation(R.uniform(0,6),4,'Z'),lambda:gen('krp',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(k) for i in range(n)],mk,uv))
T=Image.new('RGB',(1400,1400),(200,24,28));a=np.asarray(T,np.float32).copy();yy,xx=np.mgrid[0:1400,0:1400];q=np.hypot(xx-700,yy-700)/700;nz=cv2.resize(np.random.default_rng(1).random((90,90)).astype(np.float32),(1400,1400),interpolation=cv2.INTER_CUBIC);a*=(.85+.3*nz)[...,None];w_=np.clip((q-.84)/.05,0,1)[...,None];a=a*(1-w_)+np.array((226,232,190))*w_;w_=np.clip((q-.945)/.02,0,1)[...,None];a=a*(1-w_)+np.array((28,72,30))*w_;T=Image.fromarray(np.clip(a,0,255).astype(np.uint8));D=ImageDraw.Draw(T)
for k in range(64):
    an=r_.uniform(0,6.28);rr=r_.choice((.42,.58,.68))*700*r_.uniform(.93,1.07);x,y=700+rr*math.cos(an),700+rr*math.sin(an);D.polygon([(x+17*math.cos(u)*math.cos(an)-9*math.sin(u)*math.sin(an),y+17*math.cos(u)*math.sin(an)+9*math.sin(u)*math.cos(an)) for u in np.linspace(0,6.28,14)],fill=(22,12,10))
T.save('tex/pz_i.png')
def yarim(M,r):
    mi,nt,b=mat('mi');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/pz_i.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.22
    def f_():
        n,k=64,16;V=[];uv=[]
        for j in range(k+1):
            for i in range(n+1):t_,a=math.pi/2*j/k,2*math.pi*i/n;V.append((r*math.cos(t_)*math.cos(a),r*math.cos(t_)*math.sin(a),-r*math.sin(t_)));uv.append((i/n,.5-.5*j/k))
        gen('ky',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(k) for i in range(n)],mk,uv);t=np.linspace(0,2*np.pi,72,endpoint=False);gen('ki',[(r*math.cos(a),r*math.sin(a),.0005) for a in t],[tuple(range(72))],mi,[(.5+.5*math.cos(a),.5+.5*math.sin(a)) for a in t],False)
    kaydet(M,f_)
def kop(me,M):o=bpy.data.objects.new('i',me);o.matrix_world=M;sc.collection.objects.link(o)
# ---------- kasa + damga
T=Image.new('RGBA',(900,300),(0,0,0,0));c,al=logo(SL,620,(40,20,10));T.paste((60,28,14),(140,150-al.height//2),al);a=np.asarray(T).copy();a[...,3]=(a[...,3]*np.clip(cv2.resize(np.random.default_rng(8).random((75,225)).astype(np.float32),(900,300))*1.8,.35,1)).astype(np.uint8);Image.fromarray(a).save('tex/pz_d.png');dm,nt,b=mat('damga');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/pz_d.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.9
KW,KD,KH=.50,.42,.145
def kasa(M):
    def f_():
        for q in(0,1):
            z=.004+q*.074
            for y in(0,KD-.012):kutu(0,KW,y,y+.012,z,z+.066,wx,.003)
            for x in(0,KW-.012):kutu(x,x+.012,.012,KD-.012,z,z+.066,wy,.003)
        for x in(.012,KW-.034):
            for y in(.012,KD-.034):kutu(x,x+.022,y,y+.022,0,KH+.012,wz,.002)
        for i in range(4):kutu(0,KW,i*.107,i*.107+.095,-.008,.002,wx,.002)
        yuzey((KW/2-.15,-.0015,.022),(KW/2+.15,-.0015,.022),(KW/2+.15,-.0015,.122),(KW/2-.15,-.0015,.122),dm,1,1)
    kaydet(M,f_)
def doldur(M,mes,r,kat=4,yat=False,asp=1.,z0=.055):
    for k in range(kat):
        d=2*r*.97;nx=int((KW-.05)/(d*asp));ny=int((KD-.05)/d);g=k*.55*r
        for j in range(ny+1):
            for i in range(nx+1):
                x=.03+r*.8+i*d*asp+(k%2)*r*.9;y=.03+r*.8+j*d*1.0+(k%2)*r*.9
                if x>KW-.02-r*.6-g or x<.02+r*.6+g or y>KD-.02-r*.6-g or y<.02+r*.6+g:continue
                p=Vector((x+R.uniform(-.1,.1)*r,y+R.uniform(-.1,.1)*r,z0+k*d*.80+R.uniform(-.1,.1)*r))
                if yat:Q=Matrix.Rotation(R.uniform(-.22,.22),4,'Z')@Matrix.Rotation(math.pi/2+R.uniform(-.12,.12),4,'X')@Matrix.Rotation(R.uniform(0,6.3),4,'Z')
                else:Q=Matrix.Rotation(R.uniform(0,6.3),4,'Z')@Matrix.Rotation(R.uniform(0,.75),4,'X')@Matrix.Rotation(R.uniform(0,6.3),4,'Z')
                kop(R.choice(mes),M@Matrix.Translation(p)@Q@Matrix.Scale(R.uniform(.90,1.07),4))
TL=math.radians(17)
def yer(x,y,z):return Matrix.Translation((x,y,z))@Matrix.Rotation(R.uniform(-.02,.02),4,'Z')@Matrix.Rotation(TL,4,'X')
def kart(M,ad,x=.25,dz=0):
    T=Image.new('RGB',(700,420),(26,30,28));D=ImageDraw.Draw(T);D.rectangle((12,12,687,407),outline=(200,170,120),width=10);f_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',10) if 0 else ImageFont.truetype(FB,92 if len(ad)<8 else 78);D.text((350,170),ad,font=f_,fill=(246,240,224),anchor='mm');D.line([(150,262),(300,270),(420,258),(550,266)],fill=(255,190,60),width=9);D.ellipse((335,300,365,330),fill=(255,120,60));fn='tex/pz_c%s.png'%abs(hash(ad)) if 0 else 'tex/pz_c_%d.png'%sum(map(ord,ad));T.save(fn);m,nt,b=mat('kt'+ad);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+fn);nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.8
    def f_2():w,h=.17,.102;yuzey((x-w/2,KD-.045,.30),(x+w/2,KD-.045,.30),(x+w/2,KD-.02,.30+h),(x-w/2,KD-.02,.30+h),m,1,1);kutu(x-w/2,x+w/2,KD-.012,KD-.004,.302,.302+h-.004,wz,0);tel([(x,KD-.03,.05),(x,KD-.03,.33)],.004,wz)
    kaydet(M@Matrix.Translation((0,.03 if dz else 0,dz)),f_2)
ROW=[(-.78,.66,[(por,),(dom,),(lim,),(elk,)],['PORTAKAL','DOMATES','LİMON','ELMA']),(-.33,.86,[(ely,),(pat,),(bys,),(dom,)],['YEŞİL ELMA','PATLICAN','BİBER','DOMATES'])]
X=[-1.06,-.53,.0,.53]
for ri,(y,z,ms,ad) in enumerate(ROW):
    for x,mm,a in zip(X,ms,ad):
        if ri==1 and x>.5:continue
        M=yer(x+.015,y,z);kasa(M);me=mm[0]
        if me in(pat,):doldur(M,mm,.033,3,True,2.2 if 0 else 1.05)
        elif me is bys:
            for _ in range(150):kop(me,M@Matrix.Translation((R.uniform(.07,KW-.07),R.uniform(.09,KD-.08),.03+.13*R.random()**.8))@Matrix.Rotation(R.uniform(-.5,.5),4,'Z')@Matrix.Rotation(math.pi/2+R.uniform(-.2,.2),4,'X')@Matrix.Rotation(R.uniform(0,6.3),4,'Z'))
        else:doldur(M,mm,.037 if me is not lim else .034,4)
        if a!='DOMATES' or ri==0:kart(M,a,.09 if a=='ELMA' else R.uniform(.20,.30),-.095 if ri else 0)
        for sx in(.0,):kutu(x-.02,x+.55,y+.02,y+.06,z-.16,z-.02,wk,.004)
# karpuzlar sağ önde/altta
for x,y,z,r in((.72,-.16,.955,.135),(1.01,-.13,.955,.14),(.87,-.12,1.165,.125),(1.27,-.16,.95,.13)):karpuz(x,y,z,r)
yarim(Matrix.Translation((-1.26,-.98,.80))@Matrix.Rotation(1.05,4,'X')@Matrix.Rotation(.3,4,'Z') if 0 else Matrix.Translation((.90,-.37,1.0))@Matrix.Rotation(-.25,4,'Y')@Matrix.Rotation(1.05,4,'X'),.128)
kutu(.56,1.55,-.36,.05,.78,.82,wk,.004);kutu(.56,1.55,-.36,-.33,.70,.78,wk,.004)
# tezgâh örtüsü
or_=simple('ortu',(.012,.085,.050),.9);n=260;V=[]
for v in(0,1):
    for i in range(n+1):x=-1.8+3.7*i/n;V.append((x,-.84+(.040*math.sin(x*23+1.2*math.sin(x*3))+.016*math.sin(x*51))*v-.03*v,.70 if not v else .0))
gen('ort',V,[(i,i+1,n+2+i,n+1+i) for i in range(n)],or_);kutu(-1.8,1.9,-.84,.4,.66,.70,wk,.003)
# ---------- direkler + tente
for x in(-1.45,1.45):kutu(x-.035,x+.035,.36,.43,0,3.05,wz,.006)
kutu(-1.9,1.9,.36,.42,2.80,2.86,wk,.005)
tn=[]
for i,c in enumerate(((.90,.50,.03),(.90,.86,.76))):
    m,nt,b=mat('tn%d'%i);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=.9;out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0];tr=nt.nodes.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(*c,1);mx=nt.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.5;nt.links.new(b.outputs[0],mx.inputs[1]);nt.links.new(tr.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],out.inputs[0]);tn.append(m)
n=280;V=[];rows=[(1.5,3.34),(.9,3.20),(.3,3.07),(-.35,2.93)]
for y,z in rows:
    for i in range(n+1):x=-2.8+5.6*i/n;V.append((x,y,z-.03*abs(math.sin(x*2.3))*(y<1.4)+.01*math.sin(x*11)))
o=gen('tnt',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(3) for i in range(n)],tn[0]);o.data.materials.append(tn[1]);o.data.polygons.foreach_set('material_index',[(i//14)%2 for j in range(3) for i in range(n)])
V=[]
for v in range(2):
    for i in range(n+1):x=-2.8+5.6*i/n;z=2.93-.03*abs(math.sin(x*2.3))+.01*math.sin(x*11);V.append((x,-.35-.012*v*math.sin(x*22),z-v*(.13+.05*abs(math.sin(math.pi*i/14))**.7)))
o=gen('sck',V,[(i,i+1,n+2+i,n+1+i) for i in range(n)],tn[0]);o.data.materials.append(tn[1]);o.data.polygons.foreach_set('material_index',[(i//14)%2 for i in range(n)])
# ---------- asılı ürün bezi
f=urun(SL,int(os.environ.get('UI','0')));
if f.height/f.width>1.40:f=f.crop((0,0,f.width,int(f.width*1.40)))
bh=int(f.width*.135);A=Image.new('RGB',(f.width,f.height+bh),(244,236,216));A.paste(f,(0,0));c,al=logo(SL,int(f.width*.32),(24,70,48));A.paste(c,((A.width-c.width)//2,f.height+(bh-c.height)//2),al);A.save('tex/pz_af.png');h=1.50;w=h*A.width/A.height;zb=1.24;MP=Matrix.Translation((0,.33,0))@Matrix.Rotation(math.radians(-2.),4,'Z');bz=simple('bz',(.80,.74,.60),.95)
kaydet(MP,lambda:(kutu(-w/2-.03,w/2+.03,.006,.012,zb-.03,zb+h+.03,bz,.002),tel([(-w/2-.07,.01,zb+h+.035),(w/2+.07,.01,zb+h+.035)],.013,wk),tel([(-w/2-.06,.01,zb-.035),(w/2+.06,.01,zb-.035)],.013,wk),[tel([(s*w*.38,.01,zb+h+.035),(s*w*.38,.05,2.83)],.003,sap) for s in(-1,1)]))
KS=[tuple(MP@Vector(p)) for p in((-w/2,.004,zb+h),(w/2,.004,zb+h),(w/2,.004,zb),(-w/2,.004,zb))];yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/pz_af.png',.85),1,1)
# ---------- kuru biber / patlıcan dizileri
for x,me,L in((-.98,bkr,.95),(-1.20,bkr,.72),(.98,bkr,.80),(1.20,pat,.62)):
    tel([(x,.30,2.83),(x,.30,2.83-L-.1)],.0025,sap)
    for k in range(int(L*(75 if me is bkr else 26))):
        a=k*2.4;z=2.74-L*k/(L*(75 if me is bkr else 26));d=.022 if me is bkr else .035;kop(me,Matrix.Translation((x+d*math.cos(a),.30+d*math.sin(a),z))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(.75+R.uniform(-.25,.25),4,'Y')@Matrix.Scale(.86 if me is bkr else .62,4)@Matrix.Translation((0,0,-.045 if me is bkr else -.10)))
amp=isikli('amp',(1,.74,.40),9);P=[]
for i in range(41):x=-1.9+3.8*i/40;P.append((x,-.28,2.74-.09*abs(math.sin(x*1.65))))
tel(P,.004,simple('kb',(.02,.02,.02),.6))
for i in range(2,40,5):x,y,z=P[i];tel([(x,y,z),(x,y,z-.035)],.010,simple('dy',(.03,.03,.03),.5));V,F=donel([(.010,0),(.020,-.018),(.026,-.040),(.018,-.060),(.0004,-.066)],18);gen('am',[(x+a,y+b,z-.033+c_) for a,b,c_ in V],F,amp)
# ---------- arka plan sokağı
kt=kaplama('kt','concrete_floor_worn_001',3.,(.1,.1),.4,1.7,.8,.5);yuzey((-12,-4,0),(12,-4,0),(12,24,0),(-12,24,0),kt,24,28)
for x0,x1,yb,h_,c in((-9,-2.6,9,9,(.80,.50,.28)),(-2.6,1.4,13,8,(.78,.66,.46)),(1.4,5,10,9.5,(.42,.56,.58)),(5,10,8,8,(.80,.42,.32))):
    m=simple('bn%.1f'%x0,c,.9);kutu(x0,x1,yb,yb+3,0,h_,m,.02)
    for k in range(int((x1-x0)/1.3)):
        for z in(3.0,5.4):x=x0+.65+k*1.3;kutu(x-.28,x+.28,yb-.03,yb+.02,z,z+1.2,simple('cmm',(.06,.08,.10),.1),0);[kutu(*sorted((x+s*.30,x+s*.58)),yb-.06,yb,z-.03,z+1.23,simple('pj%d'%int(x0),((.05,.22,.20) if x0<0 else (.55,.50,.40)),.7),.01) for s in(-1,1)]
for x,y,c in((-2.9,3.6,(.75,.10,.06)),(2.7,3.2,(.06,.34,.42)),(-1.2,5.6,(.10,.42,.18)),(1.3,6.2,(.80,.28,.05)),(4.2,5.6,(.75,.12,.10)),(-4.6,5.8,(.10,.26,.55))):
    a=simple('tz%.1f'%x,c,.9);b_=simple('ty%.1f'%x,(.85,.82,.74),.9)
    for i in range(12):xx_=x-1.2+i*.2;gen('q',[(xx_,y-.9,2.25),(xx_+.2,y-.9,2.25),(xx_+.2,y+.6,2.8),(xx_,y+.6,2.8)],[(0,1,2,3)],(a,b_)[i%2],None,False);gen('q',[(xx_,y-.9,2.25),(xx_+.2,y-.9,2.25),(xx_+.2,y-.9,2.05),(xx_,y-.9,2.05)],[(0,1,2,3)],(a,b_)[i%2],None,False)
    for s in(-1.15,1.15):kutu(x+s-.03,x+s+.03,y-.85,y-.79,0,2.3,wz,0)
    kutu(x-1.1,x+1.1,y-.6,y+.4,0,.8,or_,.01)
    for _ in range(90):kop(R.choice((por,dom,lim,ely,elk)),Matrix.Translation((x+R.uniform(-1,1),y+R.uniform(-.55,.2),.84+R.random()*.14))@Matrix.Scale(1.6,4))
# bayraklar
for k in range(3):
    y=3.+k*2.6;PP=[(-6+12*i/60,y,4.0+k*.5-.35*(1-((i-30)/30)**2)) for i in range(61)];tel(PP,.006,sap)
    for i in range(1,60,2):x,yy_,z=PP[i];gen('fl',[(x-.09,yy_,z),(x+.09,yy_,z),(x,yy_,z-.22)],[(0,1,2)],(tn[0],tn[1],or_,simple('kfl',(.70,.08,.05),.9))[(i//2)%4],None,False)
# ---------- ışık
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];e_=nt.nodes.new('ShaderNodeTexEnvironment');e_.image=bpy.data.images.load(K+'ph/kloofendal_48d_partly_cloudy_puresky.hdr');nt.links.new(e_.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.55
l=bpy.data.lights.new('g','SUN');l.energy=5.0;l.color=(1,.90,.74);l.angle=math.radians(.8);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-3.2,-3.6,4.4))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((.10,-3.35,1.95),(.0,.33,1.63),42,float(os.environ.get('EX','-.35')),2.8,3.65)
sc.view_settings.look=os.environ.get('LK','AgX - Medium High Contrast') if 'AgX' in sc.view_settings.view_transform else 'Medium High Contrast'
D=oku();D,_=yapistir(D,KS,A,OUT);yaz(D)
