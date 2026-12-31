import sys;sys.path.insert(0,'/tmp/claude-0/s/147736879047/scratchpad/s')
from ort import *
from PIL import ImageDraw
from mathutils import Matrix, noise as mn
R=random.Random(12);SL='keep-readi-baskili-oversize-tisort'
def mix(nt,f,a,b):
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA'
    for i,v in((0,f),(6,a),(7,b)):
        if isinstance(v,tuple):x.inputs[i].default_value=(*v,1)
        else:nt.links.new(v,x.inputs[i])
    return x.outputs[2]
# ---------- havuz dibi: mozaik + ZAEE + gerçek ışık kırılması
HW,HH=7.0,8.0;PX=460;W_,H_=int(HW*PX),int(HH*PX);rg=np.random.default_rng(5)
if not os.path.exists('tex/hv_dip5.png'):
    def dalga(n,lo,hi):
        o=[]
        for _ in range(n):f=rg.uniform(lo,hi);a=rg.uniform(0,6.283);o.append((f*math.cos(a),f*math.sin(a),rg.uniform(0,6.283),1/f**1.25))
        return o
    yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32);x=xx/PX;y=yy/PX;gx=np.zeros_like(x);gy=np.zeros_like(x)
    for kx,ky,p,a in dalga(26,4,17):
        c=np.cos(kx*x+ky*y+p)*a;gx+=c*kx;gy+=c*ky
    s=1/np.sqrt((gx**2).mean());gx*=s;gy*=s
    dx=gx*.034;dy=gy*.034;H=np.zeros((H_,W_),np.float32)
    for ox,oy in((0,0),(.5,0),(0,.5),(.5,.5)):
        X=(x+dx)*PX+ox;Y=(y+dy)*PX+oy;h,_,_=np.histogram2d(Y.ravel(),X.ravel(),bins=(H_//2,W_//2),range=((0,H_),(0,W_)));H+=cv2.resize(h.astype(np.float32),(W_,H_),interpolation=cv2.INTER_CUBIC)
    H/=H.mean();ca=cv2.GaussianBlur(H,(0,0),1.6)*.65+cv2.GaussianBlur(H,(0,0),6)*.35;ca=np.clip(ca,0,5.0)
    # mozaik
    t=.041;U=x+gx*.010;V=y+gy*.010;iu=np.floor(U/t).astype(int)+20;iv=np.floor(V/t).astype(int)+20;fu=(U/t)%1;fv=(V/t)%1
    rv=rg.random((iv.max()+3,iu.max()+3)).astype(np.float32);v=rv[iv,iu];base=np.dstack([.30+.10*v,.70+.10*v,.76+.07*v]).astype(np.float32)
    c,al=logo(SL,1000,(255,255,255));al=np.asarray(al,np.float32)/255;lw=2.08;lh=lw*al.shape[0]/al.shape[1];cx,cy=2.99,5.86;u=(((iu-20+.5)*t)-(cx-lw/2))/lw;w=(((iv-20+.5)*t)-(cy-lh/2))/lh
    ok=(u>=0)&(u<1)&(w>=0)&(w<1);ui=np.clip((u*al.shape[1]).astype(int),0,al.shape[1]-1);wi=np.clip((w*al.shape[0]).astype(int),0,al.shape[0]-1);L=np.where(ok&(al[wi,ui]>.5),1,0)[...,None]
    base=base*(1-L)+np.dstack([.03+.03*v,.12+.08*v,.36+.10*v])*L;g=((fu<.055)|(fu>.945)|(fv<.055)|(fv>.945)).astype(np.float32);g=cv2.GaussianBlur(g,(0,0),.8)[...,None];base=base*(1-g*.55)+np.array((.72,.88,.90),np.float32)*g*.55
    o=base*(.50+.44*ca[...,None]**.9);o=np.where(o>.8,.8+.2*np.tanh((o-.8)/.35),o);cv2.imwrite('tex/hv_dip5.png',(np.clip(o,0,1)[...,::-1]*255).astype(np.uint8))
m,nt,b=mat('dip');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/hv_dip5.png');nt.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;b.inputs['Specular IOR Level'].default_value=.1;yuzey((-3.0,-4.0,-.62),(4.0,-4.0,-.62),(4.0,4.0,-.62),(-3.0,4.0,-.62),m,1,1)
su=bpy.data.materials.new('su');su.use_nodes=True;nt=su.node_tree;out=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0];gl=nt.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.03;tr=nt.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.80,.97,.985,1);fr=nt.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.33;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.55;bu.inputs['Distance'].default_value=.05;nt.links.new(noise(nt,3.2,3,(1,1.4,1)),bu.inputs['Height']);nt.links.new(bu.outputs[0],gl.inputs['Normal']);nt.links.new(bu.outputs[0],fr.inputs['Normal']);mx=nt.nodes.new('ShaderNodeMixShader');nt.links.new(fr.outputs[0],mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(gl.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],out.inputs[0]);o=yuzey((-3,-4,0),(4,-4,0),(4,4,0),(-3,4,0),su,1,1);o.visible_shadow=False
def kaydet(M,f):
    once=set(sc.collection.objects);f()
    for o in set(sc.collection.objects)-once:o.matrix_world=M@o.matrix_world
def vinil(ad,c,r=.16):
    m,nt,b=mat(ad);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=.5;b.inputs['Coat Roughness'].default_value=.06;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.12;bu.inputs['Distance'].default_value=.02;nt.links.new(noise(nt,7,3),bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);return m
# ---------- şişme yatak
f=urun(SL,0);pw=1.20;ph=pw*f.height/f.width;f.save('tex/hv_af.png')
MP=Matrix.Translation((-.36,.10,0))@Matrix.Rotation(math.radians(9),4,'Z')
yw,yl=1.62,ph+.34;PLH=.42   # yatak eni, boyu, yastık
s1=vinil('s1',(.84,.13,.055));s2=vinil('s2',(.90,.84,.72));s3=vinil('s3',(.93,.46,.02))
def yatak():
    x0,x1=-yw/2,yw/2;y0=-ph/2-.17;y1=y0+yl
    # gövde: boyuna borular (renkli çizgili)
    n=9;w=yw/n;k=26;L=70
    for i in range(n):
        cx=x0+(i+.5)*w;V=[]
        for j in range(L+1):
            q=j/L;y=y0+yl*q;e=min(1,math.sqrt(max(0,1-(1-min(1,min(q,1-q)*yl/.09))**2)));r=w*.515*max(.02,e)
            for a in np.linspace(0,2*np.pi,k,endpoint=False):V.append((cx+r*math.cos(a)*(1 if e>.98 else .97),y,.055+r*.86*math.sin(a)*(1+.03*mn.noise(Vector((i,y*7,a))))))
        gen('br',V,[(j*k+a,j*k+(a+1)%k,(j+1)*k+(a+1)%k,(j+1)*k+a) for j in range(L) for a in range(k)],(s1,s2)[i%2])
    # yastık
    nx,ny=80,30;V=[];uv=[]
    for sgn in(1,-1):
        for j in range(ny+1):
            for i in range(nx+1):
                u,v=-1+2*i/nx,-1+2*j/ny;e=max(0,(1-abs(u)**5)*(1-abs(v)**3.2))**.5;ed=1-max(abs(u),abs(v));kr=.006*math.sin(u*46)*max(0,1-abs(abs(v)-1)*5);V.append((u*yw/2*(1-.02*v*v),y1+.01+PLH/2+v*PLH/2*(1-.03*u*u),.075+sgn*.105*e+kr));uv.append((i/nx,j/ny))
    N=(nx+1)*(ny+1);F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)];F+=[tuple(N+q for q in f_)[::-1] for f_ in F]
    T=Image.new('RGB',(2000,int(2000*PLH/yw)),(246,174,30));c,al=logo(SL,900,(255,250,238));T.paste(c,((2000-c.width)//2,(T.height-c.height)//2),al);T.save('tex/hv_y.png');m=vinil('yst',(1,1,1));nt=m.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'tex/hv_y.png');nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']);gen('yas',V,F,m,uv)
    tel([(x0+.25,y0-.0,.06),(x0+.25,y0-.05,.07)],.014,s2)
kaydet(MP,yatak);zt=.142
kaydet(MP,lambda:kutu(-pw/2-.012,pw/2+.012,-ph/2-.012,ph/2+.012,zt-.05,zt-.002,s2,.01))
KS=[tuple(MP@Vector(p)) for p in((-pw/2,ph/2,zt),(pw/2,ph/2,zt),(pw/2,-ph/2,zt),(-pw/2,-ph/2,zt))];yuzey(KS[3],KS[2],KS[1],KS[0],isikli('af',K+'tex/hv_af.png',.8),1,1)
# ---------- simitler, top
def simit(x,y,z,Rr,r,ms,n_,tilt=(0,0)):
    def f_():
        N,k=180,30;V=[(( Rr+r*math.cos(b_))*math.cos(a),(Rr+r*math.cos(b_))*math.sin(a),r*.9*math.sin(b_)*(1+.02*math.sin(a*40))) for a in np.linspace(0,2*np.pi,N,endpoint=False) for b_ in np.linspace(0,2*np.pi,k,endpoint=False)];o=gen('sm',V,[(i*k+j,((i+1)%N)*k+j,((i+1)%N)*k+(j+1)%k,i*k+(j+1)%k) for i in range(N) for j in range(k)],ms[0]);[o.data.materials.append(m) for m in ms[1:]];o.data.polygons.foreach_set('material_index',[int(i/N*n_)%len(ms) for i in range(N) for j in range(k)])
    kaydet(Matrix.Translation((x,y,z))@Matrix.Rotation(tilt[0],4,'X')@Matrix.Rotation(tilt[1],4,'Y'),f_)
pm=vinil('pm',(.88,.24,.38));by=vinil('by',(.88,.86,.82));tk=vinil('tk',(.02,.33,.42))
simit(-1.66,-1.98,.04,.37,.135,(pm,by),12);simit(1.02,1.98,.04,.32,.115,(tk,by),10,(.03,.02))
def top_():
    N,k=96,48;V=[(.21*math.sin(p)*math.cos(a),.21*math.sin(p)*math.sin(a),.21*math.cos(p)) for a in np.linspace(0,2*np.pi,N,endpoint=False) for p in np.linspace(.001,np.pi-.001,k+1)];o=gen('tp',V,[(i*(k+1)+j,i*(k+1)+j+1,((i+1)%N)*(k+1)+j+1,((i+1)%N)*(k+1)+j) for i in range(N) for j in range(k)],by);[o.data.materials.append(q) for q in(s1,s3,tk)];o.data.polygons.foreach_set('material_index',[(0 if j<3 or j>44 else (1,0,2,0,3,0)[int(i/N*6)]) for i in range(N) for j in range(k)])
kaydet(Matrix.Translation((.86,-.93,.13))@Matrix.Rotation(.55,4,'X')@Matrix.Rotation(.5,4,'Y'),top_)
# ---------- havuz kenarı
def kenar():
    mr=kaplama('mrm','white_plaster_02',1.6,(.1,.2),.3,1.7,.4,.45);dk,nt,b=mat('dck');s=[13,.7,13];n=noise(nt,2.4,9,s);oi=nt.nodes.new('ShaderNodeObjectInfo');h=nt.nodes.new('ShaderNodeHueSaturation');nt.links.new(ramp(nt,oi.outputs['Random'],0,1,.75,1.2),h.inputs['Value']);nt.links.new(mix(nt,ramp(nt,n,.33,.68),(.30,.17,.085),(.55,.35,.20)),h.inputs['Color']);nt.links.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6
    fay=simple('fy',(.03,.16,.36),.15)
    for i in range(-14,15):yy_=i*.62;o=kutu(0,.36,yy_+.004,yy_+.616,.02,.085,mr,.016)
    for i in range(-80,80):
        for j in range(5):kutu(.02,.025,i*.055+.002,i*.055+.053,-.02-j*.055-.05,-.02-j*.055,fay,0)
    kutu(.025,.3,-8,8,-.7,.02,simple('drz',(.6,.62,.6),.9),0)
    for i in range(12):x=.366+i*.142;kutu(x,x+.136,-8,8,.02,.078,dk,.004)
    kutu(.36,3,-8,8,-.05,.02,simple('kr',(.03,.02,.015),.9),0)
MK=Matrix.Translation((1.27,0,0))@Matrix.Rotation(math.radians(-7),4,'Z');kaydet(MK,kenar)
krm=simple('krm',(.75,.77,.79),.10,1)
for y in(.62,1.10):kaydet(MK,lambda:(tel(egri([(-.10,y,-.55),(-.10,y,.02),(-.09,y,.42),(.06,y,.62),(.26,y,.60),(.40,y,.42),(.42,y,.08)],14),.022,krm),kutu(.37,.47,y-.05,y+.05,.078,.088,krm,.004)))
for z in(-.06,-.28):kaydet(MK,lambda:kutu(-.14,-.05,.62,1.10,z-.012,z+.012,krm,.006))
# ---------- kenarda: terlik, bardak, havlu
def terlik(sg):
    def f_():
        P=[];n=60
        for i in range(n):a=2*math.pi*i/n;y=.135*math.sin(a);w=.046+.010*math.sin(a)-.008*math.cos(2*a);P.append((w*math.cos(a)+sg*.007*math.sin(a*1)**2,y))
        for r_,z0,z1,m in((1,0,.014,s2),(1,.014,.024,tk)):
            V=[(x*r_,y*r_,z) for z in(z0,z1) for x,y in P];gen('tr',V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n,2*n))],m,None,False)
        for q in(-1,1):tel(egri([(sg*-.006,.085,.022),(q*.018,.060,.046),(q*.036,.020,.046),(q*.043,-.018,.020)],10),.0062,s1)
    return f_
kaydet(MK@Matrix.Translation((.52,-1.42,.079))@Matrix.Rotation(.25,4,'Z')@Matrix.Scale(1.25,4),terlik(1));kaydet(MK@Matrix.Translation((.68,-1.38,.079))@Matrix.Rotation(.05,4,'Z')@Matrix.Scale(1.25,4),terlik(-1))
def torna(x,y,z,pr_,M_,k=48):
    t=np.linspace(0,2*np.pi,k,endpoint=False);return gen('tn',[(x+r_*math.cos(a),y+r_*math.sin(a),z+h_) for r_,h_ in pr_ for a in t],[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(pr_)-1) for i in range(k)],M_)
cam=simple('cm',(1,1,1),.02);b=cam.node_tree.nodes['Principled BSDF'];b.inputs['Alpha'].default_value=.22
def icecek():
    torna(0,0,0,[(0,0),(.036,0),(.043,.15),(.041,.15),(.034,.008)],cam);torna(0,0,.006,[(0,0),(.033,0),(.039,.115),(0,.116)],simple('pk',(.90,.33,.03),.12))
    for x,y,a in((.012,.010,.3),(-.016,-.008,1.)):kaydet(Matrix.Translation((x,y,.118))@Matrix.Rotation(a,4,'Z'),lambda:kutu(-.011,.011,-.011,.011,-.01,.012,cam,.003))
    tel([(-.01,.0,.03),(.045,.030,.215)],.0035,s1);torna(0,0,0,[(0,0)],cam) if 0 else None
    k=40;V=[(0,0,0)]+[(.030*math.cos(a),0,.030*math.sin(a)) for a in np.linspace(0,2*np.pi,k,endpoint=False)]
kaydet(MK@Matrix.Translation((.53,-.50,.079))@Matrix.Scale(1.35,4),icecek)
def havlu():
    ms=(simple('h1',(.80,.77,.70),.95),simple('h2',(.05,.22,.38),.95));nx,ny=60,90;V=[]
    for j in range(ny+1):
        for i in range(nx+1):x=.62*i/nx;y=1.05*j/ny;V.append((x+.012*math.sin(y*7),y,.006+.010*(1+mn.noise(Vector((x*5,y*5,0))))+.012*max(0,math.sin(y*5+x*3))**4))
    o=gen('hv',V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],ms[0]);o.data.materials.append(ms[1]);o.data.polygons.foreach_set('material_index',[(j//9)%2 for j in range(ny) for i in range(nx)]);md=o.modifiers.new('s','SOLIDIFY');md.thickness=.008
kaydet(MK@Matrix.Translation((.42,1.30,.079))@Matrix.Rotation(-.12,4,'Z'),havlu)
# ---------- palmiye dalları
yp=[]
for i,c in enumerate(((.05,.15,.035),(.09,.21,.05))):m,nt,b=mat('yp%d'%i);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=.38;yp.append(m)
def dal(p,a,s,z,eg=.25):
    V=[];F=[];L=1.5*s;sp=[]
    for i in range(64):
        q=i/63;c=Vector((L*q,0,-eg*L*q*q));sp.append(tuple(c));l=.46*s*math.sin(math.pi*(.10+.86*q))**.8
        if q<.08:continue
        for sg in(-1,1):
            an=math.radians(62-32*q)+R.uniform(-.06,.06);d=Vector((math.cos(an),sg*math.sin(an),-.22+R.uniform(-.07,.07)));u=Vector((-d.y,d.x,0)).normalized()*.013*s;b0=len(V);V+=[c-u*.4,c+u*.4,c+d*l*.45+u,c+d*l*.45-u,c+d*l+Vector((0,0,-.06*s))];F+=[(b0,b0+1,b0+2,b0+3),(b0+3,b0+2,b0+4)]
    M=Matrix.Translation((*p,z))@Matrix.Rotation(a,4,'Z');kaydet(M,lambda:(gen('dl',V,F,yp[R.random()<.5],None,False),tel(sp,.009*s,yp[1])))
for p,a,s,z in(((-2.42,2.75),-.42,.98,1.0),((-2.5,2.6),-1.05,.90,1.1),((-1.9,2.95),-.02,.80,.95),((2.75,-2.75),2.35,.85,1.0),((2.6,-2.9),2.9,.75,1.1)):dal(p,a,s,z)
# yüzen yaprak + çiçekler
ct=simple('ct',(.88,.80,.70),.6);sr=simple('sr',(.90,.52,.05),.6)
for x,y,r in((.78,1.10,.055),(-1.62,.72,.060),(.58,-2.22,.052),(-1.25,-2.18,.05),(-.72,-1.52,.055)):
    V=[];F=[]
    for k in range(5):
        a=k*1.2566+x*9;b0=len(V)
        for i in range(7):
            q=i/6;w=.42*r*math.sin(math.pi*min(.97,.12+.80*q))**.7
            for sg in(-1,0,1):V.append((x+r*q*math.cos(a)-sg*w*math.sin(a)+q*q*.2*r*math.cos(a+1.4),y+r*q*math.sin(a)+sg*w*math.cos(a)+q*q*.2*r*math.sin(a+1.4),.012+.020*q*q*1.2+(.004*abs(sg))))
        F+=[(b0+i*3+j,b0+i*3+j+1,b0+i*3+j+4,b0+i*3+j+3) for i in range(6) for j in range(2)]
    gen('cc',V,F,ct);torna(x,y,.012,[(.0,.006),(.012,.004),(.014,0)],sr,16)
# ---------- güneş + gök
w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;nt=w_.node_tree;bg=nt.nodes['Background'];e_=nt.nodes.new('ShaderNodeTexEnvironment');e_.image=bpy.data.images.load(K+'ph/kloofendal_48d_partly_cloudy_puresky.hdr');nt.links.new(e_.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.55
l=bpy.data.lights.new('g','SUN');l.energy=4.4;l.color=(1,.93,.82);l.angle=math.radians(.6);o=bpy.data.objects.new('g',l);o.rotation_euler=(-Vector((-2.6,2.2,4.6))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cek((.0,-1.35,7.4),(.0,.02,0),31,float(os.environ.get('EX','-.1')),11,7.4)
D=oku();D,_=yapistir(D,KS,f,OUT);yaz(D)
