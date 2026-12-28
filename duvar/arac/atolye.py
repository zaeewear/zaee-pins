# Duvar serisi ortak kütüphanesi: kâğıt/kumaş dokuları + Blender sahnesi. Kullanım: python3 02-nakisli.py GEN YUK ORNEK cikti.png
import json,subprocess,io,os,random
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import cv2
J=json.load(open('web/J.json'));os.makedirs('tex',exist_ok=True)
def get(p,i):
    f=f'prod/{p[:90]}-{i}.png'  # kısa anahtar benzer adlı ürünleri karıştırıyordu
    if not os.path.exists(f):
        b=subprocess.run(['curl','-sL',f'https://cdn.myikas.com/images/{J[p][i]}/image_1080.webp'],capture_output=True).stdout
        Image.open(io.BytesIO(b)).convert('RGB').save(f)
    return Image.open(f)
def cut(p,i):
    a=np.array(get(p,i));h,w=a.shape[:2]
    m=np.zeros((h+2,w+2),np.uint8);b=a.copy()
    for s in [(2,2),(w-3,2),(2,h-3),(w-3,h-3),(w//2,2),(2,h//2),(w-3,h//2)]:
        cv2.floodFill(b,m,s,(255,)*3,(2,)*3,(2,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    m=m[1:-1,1:-1]; fg=255-m
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(fg);k=1+st[1:,4].argmax()
    fg=np.uint8(l==k)*255;fg=cv2.erode(fg,np.ones((3,3)));fg=cv2.GaussianBlur(fg,(0,0),.8)
    im=Image.fromarray(np.dstack([a,fg]));return im.crop(Image.fromarray(fg).point(lambda v:255*(v>40)).getbbox())
def mul(p,i):
    a=np.array(get(p,i)).astype('f4');bg=np.median(np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3)]),0)
    a=(a/np.maximum(bg-3,1)*255).clip(0,255);m=np.uint8(a.min(2)<247)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));ys,xs=np.where(m>0)
    q=a[ys.min():ys.max()+1,xs.min():xs.max()+1]/255*np.array([250,249,246])
    return Image.fromarray(q.astype(np.uint8)).convert('RGBA')
def pick(p,i):
    if p.startswith('g:'):return gor(p[2:])
    return cut(p,i) if p.startswith('kislik') else mul(p,i)
def F(n,s,w=None):
    f=ImageFont.truetype(f'fonts/{n}',s)
    if w:f.set_variation_by_axes([w])
    return f
lg=get('on-siparis-london-tasli-oversize-hoodie',1).convert('L');lb=lg.point(lambda v:255*(v<128)).getbbox();LOGO=lg.crop(lb)
def logo(im,x,y,w):
    l=LOGO.resize((w,int(w*LOGO.height/LOGO.width)),Image.LANCZOS);im.paste((18,18,18),(x,y),l.point(lambda v:255-v))
W,H=1782,1260;K=(28,28,30)
GD=os.environ.get('ZGOR','/home/user/zaee-pins/gorseller')
def gor(n):
    # gorseller/ içindeki temiz ürün kartından ürünü al
    a=Image.open(f'{GD}/{n}.png').convert('RGB').crop((60,232,1140,1108));m=np.array(a).min(2)<244
    ys,xs=np.where(m);q=np.array(a)[ys.min():ys.max()+1,xs.min():xs.max()+1]/255*np.array([250,249,246]);return Image.fromarray(q.astype(np.uint8)).convert('RGBA')
def fit(im,p,box):
    x0,y0,x1,y1=box;s=min((x1-x0)/p.width,(y1-y0)/p.height);q=p.resize((int(p.width*s),int(p.height*s)),Image.LANCZOS)
    im.paste(q,((x0+x1-q.width)//2,(y0+y1-q.height)//2),q)
def sheet(fn,name,bul,prods,hand=None,full=False):
    im=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(im)
    logo(im,70,78,230)
    d.text((410,66),name,font=F('Jost.ttf',50,600),fill=K);d.text((1560,72),'FW 26',font=F('Jost.ttf',38,500),fill=K)
    d.line((60,160,W-60,160),fill=K,width=3);d.line((365,50,365,160),fill=K,width=3);d.line((1510,50,1510,160),fill=K,width=3)
    x0=70
    if not full:
        x0=560;d.line((540,160,540,H-60),fill=K,width=3)
        for i,t in enumerate(bul):d.text((74,205+i*52),'-  '+t,font=F('Jost.ttf',38,450),fill=K)
        if hand:
            for i,t in enumerate(hand.split('\n')):
                l=Image.new('L',(460,110),0);ImageDraw.Draw(l).text((8,4),t,font=F('Caveat.ttf',66,600),fill=235)
                l=l.rotate(3.5,Image.BICUBIC);im.paste((25,40,110),(62,240+len(bul)*52+i*74),l)
    n=len(prods);cw=(W-60-x0)/n
    for i,(p,k) in enumerate(prods):fit(im,pick(p,k),(int(x0+i*cw+22),205,int(x0+(i+1)*cw-22),H-85))
    im.save(f'tex/{fn}.png')
def small(fn,prods,wh,grid):
    im=Image.new('RGB',wh,(250,249,246));c,r=grid
    logo(im,60,60,190);d=ImageDraw.Draw(im);d.text((wh[0]-190,50),'FW 26',font=F('Jost.ttf',38,500),fill=K);d.line((50,130,wh[0]-50,130),fill=K,width=3)
    for i,(p,k) in enumerate(prods):
        x=i%c;y=i//c;cw=(wh[0]-80)/c;ch=(wh[1]-200)/r
        fit(im,pick(p,k),(int(40+x*cw+25),int(160+y*ch+20),int(40+(x+1)*cw-25),int(160+(y+1)*ch-20)))
    im.save(f'tex/{fn}.png')
def tapetex(fn,t,w,h=150,col=(222,205,142),ink=(22,20,24)):
    rng=np.random.default_rng(len(t)+w);a=np.zeros((h,w,4),np.uint8)
    base=np.array(col)+cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),7)[...,None]*60+cv2.resize(rng.normal(0,5,(h,w//14)).astype('f4'),(w,h))[...,None]
    a[...,:3]=base.clip(0,255);a[...,3]=255
    for s in (0,1):
        e=cv2.GaussianBlur(np.cumsum(rng.normal(0,2.2,h)).astype('f4')[None],(0,0),1.2)[0];e=e-e.min()+4
        for y in range(h):
            if s:a[y,w-int(e[y]):,3]=0
            else:a[y,:int(e[y]),3]=0
    im=Image.fromarray(a)
    if t:
        l=Image.new('L',(w,h),0);dd=ImageDraw.Draw(l);f=F('CaveatBrush.ttf',112);b=dd.textbbox((0,0),t,font=f)
        dd.text(((w-b[2]+b[0])//2-b[0],(h-b[3]+b[1])//2-b[1]),t,font=f,fill=240);l=l.rotate(.8,Image.BICUBIC);al=im.getchannel('A');im.paste(ink,(0,0),l);im.putalpha(al)
    im.save(f'tex/{fn}.png')
def clothtex(fn,col,seed,w=420,h=520,mel=0):
    r=np.random.default_rng(seed);yy,xx=np.mgrid[:h,:w]
    k=np.sin(xx*2*np.pi/6)*np.cos((yy+np.abs((xx%6)-3)*1.4)*2*np.pi/6)
    n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),1.1)*3
    big=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),30)*30
    v=1+.10*k+.10*n+.08*big;a=np.array(col)[None,None]*v[...,None]
    if mel:a+=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),1.5,sigmaY=.6)[...,None]*mel
    al=np.full((h,w),255,np.uint8)
    def ed(n):
        e=cv2.GaussianBlur(np.cumsum(r.normal(0,1,n)).astype('f4')[None],(0,0),8)[0];return (e-e.min()+3+r.random(n)**6*9).astype(int)
    for y,(p,q) in enumerate(zip(ed(h),ed(h))):al[y,:p]=0;al[y,w-q:]=0
    for x,(p,q) in enumerate(zip(ed(w),ed(w))):al[:p,x]=0;al[h-q:,x]=0
    Image.fromarray(np.dstack([a.clip(0,255).astype(np.uint8),al])).save(f'tex/{fn}.png')

def portrait(fn,name,sub,bul,prod,hand=None,paper=(250,249,246)):
    w,h=1050,1485;im=Image.new('RGB',(w,h),paper);d=ImageDraw.Draw(im);logo(im,125,84,210)
    d.text((w-125,80),'FW 26',font=F('Jost.ttf',38,500),fill=K,anchor='ra');d.line((60,158,w-60,158),fill=K,width=3)
    d.text((60,178),name,font=F('Jost.ttf',54,600),fill=K);d.text((60,246),sub,font=F('Jost.ttf',36,450),fill=(70,70,74))
    q=pick(*prod);x0,y0,x1,y1=70,320,w-70,1130;s=min((x1-x0)/q.width,(y1-y0)/q.height);q=q.resize((int(q.width*s),int(q.height*s)),Image.LANCZOS).convert('RGBA')
    t=Image.new('RGBA',q.size,paper+(255,));t.alpha_composite(q);b=im.crop((0,0,1,1)).resize(q.size);b=np.minimum(np.array(t.convert('RGB')),np.array(b));im.paste(Image.fromarray(b),((w-q.width)//2,(y0+y1-q.height)//2))
    d.line((60,1190,w-60,1190),fill=K,width=3)
    for i,t in enumerate(bul):d.text((60,1215+i*54),'-  '+t,font=F('Jost.ttf',40,480),fill=K)
    if hand:
        l=Image.new('L',(560,130),0);ImageDraw.Draw(l).text((10,8),hand,font=F('Caveat.ttf',78,600),fill=240);l=l.rotate(4,Image.BICUBIC);im.paste((25,40,110),(520,1290),l)
    im.save(f'tex/{fn}.png')

import bpy,math,sys
from mathutils import Vector,noise
W0,H0,SPP,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),os.path.abspath(sys.argv[4])
S=os.path.join(os.getcwd(),'tex')+'/'
random.seed(4);bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
R=random.uniform
def mat(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;return m,nt,nt.nodes.get('Principled BSDF')
def obj(n,v,f,m,uv=None,smooth=True):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.materials.append(m)
    if uv:
        l=me.uv_layers.new()
        for lp in me.loops:l.data[lp.index].uv=uv[lp.vertex_index]
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(f))
    me.update();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
# ---- steel wall
def steel():
    m,nt,b=mat('steel');N=nt.nodes;L=nt.links
    b.inputs['Metallic'].default_value=1
    tc=N.new('ShaderNodeTexCoord');
    def nz(scale,sx,sy,det=4):
        mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sx,sy,1);L.new(tc.outputs['Object'],mp.inputs[0])
        t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=det;L.new(mp.outputs[0],t.inputs['Vector']);return t.outputs[0]
    def rng(x,a,c):
        r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=a;r.inputs[4].default_value=c;L.new(x,r.inputs[0]);return r.outputs[0]
    cl=nz(3,1,1,8);br=nz(30,1,40);fine=nz(900,1,1,2)
    r1=rng(cl,.36,.5);r2=rng(br,-.03,.03);ad=N.new('ShaderNodeMath');L.new(r1,ad.inputs[0]);L.new(r2,ad.inputs[1]);L.new(ad.outputs[0],b.inputs['Roughness'])
    cr=N.new('ShaderNodeMix');cr.data_type='RGBA';L.new(rng(nz(5,1,.6,10),0,1),cr.inputs['Factor']);cr.inputs['A'].default_value=(.40,.415,.42,1);cr.inputs['B'].default_value=(.50,.51,.51,1);L.new(cr.outputs['Result'],b.inputs['Base Color'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.06;bp.inputs['Distance'].default_value=.0006;L.new(fine,bp.inputs['Height'])
    b2=N.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.25;b2.inputs['Distance'].default_value=.004;L.new(nz(2.2,1,1,1),b2.inputs['Height']);L.new(bp.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],b.inputs['Normal'])
    return m
dk,_,b=mat('dark');b.inputs['Base Color'].default_value=(.01,.01,.01,1)
def box(x0,x1,y0,y1,z0,z1,m,bev=.0015):
    v=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]
    o=obj('box',v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,smooth=False)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    return o
def cyl(x,y,z,r,h,m,seg=40):
    bpy.ops.mesh.primitive_cylinder_add(vertices=seg,radius=r,depth=h,location=(x,y,z+h/2));o=bpy.context.object;o.data.materials.append(m)
    q=o.modifiers.new('b','BEVEL');q.width=min(r,h)*.18;q.segments=3;q.limit_method='ANGLE'
    o.data.polygons.foreach_set('use_smooth',[len(p.vertices)==4 for p in o.data.polygons]);return o
# ---- paper
def img(n,m,nt,b,alpha=False):
    t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(S+n+'.png');t.interpolation='Cubic';t.extension='EXTEND';nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if alpha:nt.links.new(t.outputs[1],b.inputs['Alpha'])
    return t
def bump(nt,b,scale,st,dist):
    t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=3
    c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],t.inputs['Vector'])
    p=nt.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=st;p.inputs['Distance'].default_value=dist;nt.links.new(t.outputs[0],p.inputs['Height']);nt.links.new(p.outputs[0],b.inputs['Normal'])
def pmat(n,rough=.62,alpha=False,sp=.35):
    m,nt,b=mat(n);img(n,m,nt,b,alpha);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=sp;return m,nt,b
def grid(n,x,y,w,h,rot,zf,m,nx=48,ny=36):
    v=[];uv=[];c,s=math.cos(rot),math.sin(rot)
    for j in range(ny+1):
        for i in range(nx+1):
            u,t=i/nx,j/ny;px,py=(u-.5)*w,(t-.5)*h
            v.append((x+px*c-py*s,y+px*s+py*c,zf(u,t,px,py)));uv.append((u,t))
    return obj(n,v,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],m,uv)
mg,_,b=mat('mag');b.inputs['Metallic'].default_value=1;b.inputs['Base Color'].default_value=(.72,.71,.69,1);b.inputs['Roughness'].default_value=.2
def paper(n,x,y,w,h,rot=0,pins=(1,1,1,1),z=.0008,mags=True,pin=None):
    rot=math.radians(rot);m,nt,b=pmat(n);bump(nt,b,350,.12,.0004)
    P=[(.028,.965),(.972,.965),(.028,.035),(.972,.035)];off=random.random()*99;cu=[random.uniform(.016,.03) for _ in P];ed=[random.uniform(.002,.008) for _ in range(4)]
    def zf(u,t,px,py):
        q=z+.0012*(1+noise.noise(Vector((px*7+off,py*7,0))))
        for k,(a,c) in enumerate(P):
            d=math.hypot((u-a)*w,(t-c)*h)
            if not pins[k]:q+=cu[k]*max(0,1-d/.085)**2
        q+=ed[0]*math.sin(math.pi*u)**2*t**8+ed[1]*math.sin(math.pi*u)**2*(1-t)**8+ed[2]*math.sin(math.pi*t)**2*u**10+ed[3]*math.sin(math.pi*t)**2*(1-u)**10
        for k,(a,c) in enumerate(P):
            if pins[k]:
                d=math.hypot((u-a)*w,(t-c)*h);f=math.exp(-(d/.022)**2);q=q*(1-f)+z*f
        return q
    grid(n,x,y,w,h,rot,zf,m)
    if mags:
        for k,(a,c) in enumerate(P):
            if pins[k]:
                px=(a-.5)*w+random.uniform(-.002,.002);py=(c-.5)*h+random.uniform(-.002,.002)
                X_,Y_=x+px*math.cos(rot)-py*math.sin(rot),y+px*math.sin(rot)+py*math.cos(rot);(pin(X_,Y_,z,k) if pin else cyl(X_,Y_,z,.0036,.0042,mg))
def tape(n,x,y,w,h,rot,z=.0025,k=0):
    m,nt,b=pmat(n,.5,True);bump(nt,b,160,.5,.0008)
    o=random.random()*50
    grid(n,x,y,w,h,math.radians(rot),lambda u,t,px,py:z+BASE[-1](x+px,y+py)+.0004*(1+noise.noise(Vector((px*60+o,py*18,1))))+.004*max(0,u-.93)/.07*k,m,60,10)
def cloth(n,x,y,w,h,rot,z,lift=.006,seg=40):
    m,nt,b=pmat(n,.95,True,.1);b.inputs['Sheen Weight'].default_value=.25;b.inputs['Sheen Roughness'].default_value=.5;bump(nt,b,900,.5,.0006);o=random.random()*90
    e=grid(n,x,y,w,h,math.radians(rot),lambda u,t,px,py:z+.0022*(1+noise.noise(Vector((px*28+o,py*28,0))))+lift*(1-t)**3*(.5+.5*math.sin(u*5+o)),m,seg,seg)
    q=e.modifiers.new('s','SOLIDIFY');q.thickness=.0014;q.offset=1
# ---- stones
GL=[]
for i,(c,r) in enumerate([((.95,.96,1),.04),((.85,.88,.95),.07),((1,.93,.85),.05),((.65,.02,.04),.06),((.05,.12,.7),.06),((.02,.4,.12),.06),((.9,.25,.5),.06)]):
    m,_,b=mat('st%d'%i);b.inputs['Metallic'].default_value=1;b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=1;GL.append(m)
def gem(m):
    v=[];n=8
    for r,z,o in((1,0,0),(1,.18,0),(.80,.48,.5),(.52,.66,0)):
        for k in range(n):a=(k+o)*2*math.pi/n;v.append((r*math.cos(a),r*math.sin(a),z))
    f=[tuple(range(24,32))]
    for k in range(n):
        q=(k+1)%n;f+=[(k,q,8+q,8+k),(8+k,8+q,16+k),(16+k,8+q,16+q),(16+k,16+q,24+q),(16+k,24+q,24+k)]
    me=bpy.data.meshes.new('gem');me.from_pydata(v,[],f);me.materials.append(m);me.update();return me
GM=[gem(m) for m in GL]
def stone(x,y,z,r,k,tilt=.12,any=False):
    o=bpy.data.objects.new('g',GM[k]);o.location=(x,y,z);o.scale=(r,)*3
    o.rotation_euler=(R(0,6.3),R(0,6.3),R(0,6.3)) if any else (R(-tilt,tilt),R(-tilt,tilt),R(0,6.3));sc.collection.objects.link(o)
def zipbag(bx,by,bw=.125,bh=.165):
    # ---- zip bag with loose stones
    pm,nt,b=mat('poly');b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=.08;b.inputs['IOR'].default_value=1.12;b.inputs['Specular IOR Level'].default_value=.9;b.inputs['Alpha'].default_value=.30;b.inputs['Coat Weight'].default_value=.6;b.inputs['Coat Roughness'].default_value=.06;bump(nt,b,38,.55,.004)
    def bag(u,t,px,py):
        f=(1-abs(2*u-1)**6)*(1-abs(2*t-1)**8);return .003+f*(.004+.010*math.exp(-((t-.16)/.17)**2))+.0014*noise.noise(Vector((px*45,py*22,3)))*f
    grid('bag',bx,by,bw,bh,.02,bag,pm,70,80)
    ln,_,b=mat('zip');b.inputs['Base Color'].default_value=(.75,.78,.8,1);b.inputs['Roughness'].default_value=.25;b.inputs['Alpha'].default_value=.55
    for q in(.060,.0575):box(bx-bw/2,bx+bw/2,by+q-.0005,by+q+.0005,.0035,.005,ln,.0003)
    for s in(-1,1):box(bx+s*bw/2-.0008,bx+s*bw/2+.0008,by-bh/2,by+bh/2,.002,.0034,ln,.0003)

def ramp(nt,x,a,b,c,d):
    r=nt.nodes.new('ShaderNodeMapRange')
    for i,v in zip((1,2,3,4),(a,b,c,d)):r.inputs[i].default_value=v
    nt.links.new(x,r.inputs[0]);return r.outputs[0]
def noisen(nt,scale,det=4,sx=1,sy=1,rough=.5):
    N=nt.nodes;c=N.new('ShaderNodeTexCoord');m=N.new('ShaderNodeMapping');m.inputs['Scale'].default_value=(sx,sy,1);nt.links.new(c.outputs['Object'],m.inputs[0])
    t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=det;t.inputs['Roughness'].default_value=rough;nt.links.new(m.outputs[0],t.inputs['Vector']);return t.outputs[0]
def mixc(nt,f,a,b):
    x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';nt.links.new(f,x.inputs['Factor'])
    for k,v in(('A',a),('B',b)):
        if isinstance(v,tuple):x.inputs[k].default_value=(*v,1)
        else:nt.links.new(v,x.inputs[k])
    return x.outputs['Result']
def bumps(nt,b,L):
    prev=None
    for h,st,di in L:
        p=nt.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=st;p.inputs['Distance'].default_value=di;nt.links.new(h,p.inputs['Height'])
        if prev:nt.links.new(prev,p.inputs['Normal'])
        prev=p.outputs[0]
    nt.links.new(prev,b.inputs['Normal'])
def concrete(a=(.36,.355,.34),d=(.22,.217,.21)):
    m,nt,b=mat('beton');v=nt.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=55
    c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],v.inputs['Vector'])
    pore=ramp(nt,v.outputs['Distance'],.05,.13,0,1)
    f=ramp(nt,noisen(nt,2.6,10,1,.6,.62),.35,.68,0,1);q=mixc(nt,f,a,d);q=mixc(nt,ramp(nt,noisen(nt,60,6),.55,.8,0,.35),q,(.5,.49,.47));q=mixc(nt,pore,(.10,.098,.095),q)
    nt.links.new(q,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.82;b.inputs['Specular IOR Level'].default_value=.3
    bumps(nt,b,[(noisen(nt,4,3),.4,.01),(noisen(nt,120,6),.25,.0015),(pore,.6,.0015)]);return m
def simple(n,col,rough=.5,metal=0,**k):
    m,nt,b=mat(n);b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    for q,v in k.items():b.inputs[q.replace('_',' ')].default_value=v
    return m
def torus(x,y,z,R_,r,m,sz=1):
    bpy.ops.mesh.primitive_torus_add(location=(x,y,z),major_radius=R_,minor_radius=r,major_segments=128,minor_segments=20);o=bpy.context.object;o.scale[2]=sz;o.data.materials.append(m);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));return o
def disc(tex,x,y,R_,z,rot=0):
    # yuvarlak gergin kumaş, tex/<tex>.png kare görsel
    m,nt,b=pmat(tex,.85,False,.2);bump(nt,b,700,.35,.0005);v=[(x,y,z+.001)];uv=[(.5,.5)];f=[];n=96
    for k in range(n):a=2*math.pi*k/n;v.append((x+R_*math.cos(a),y+R_*math.sin(a),z));uv.append((.5+.5*math.cos(a-rot),.5+.5*math.sin(a-rot)))
    for k in range(n):f.append((0,1+k,1+(k+1)%n))
    obj('disc',v,f,m,uv)
# ---- room & light
rm,_,b=mat('room');b.inputs['Base Color'].default_value=(.42,.41,.39,1);b.inputs['Roughness'].default_value=.9
box(-3,3.2,-1.3,-1.25,-.2,4.5,rm,0);box(3.2,3.25,-1.3,1.9,-.2,4.5,rm,0);box(-3,3.2,1.9,1.95,-.2,4.5,rm,0);box(-3,3.2,-1.3,1.9,4.5,4.55,rm,0)
def area(loc,to,sx_,sy_,e,c,glossy=True):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx_;l.size_y=sy_;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);o.visible_glossy=glossy;o.visible_camera=False
def render(exp=.95,amb=.12,cam=(.03,-.02,1.5),rot=(2.4,.84,.6)):
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=amb
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
    co.location=cam;co.rotation_euler=tuple(math.radians(v) for v in rot)
    c.sensor_fit='VERTICAL';c.sensor_height=24;c.lens=12/math.tan(math.atan(.612/1.5));c.dof.use_dof=False
    sc.render.engine='CYCLES';sc.cycles.samples=SPP;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.max_bounces=8;sc.cycles.transparent_max_bounces=16;sc.cycles.sample_clamp_indirect=6;sc.cycles.adaptive_threshold=.02
    sc.render.resolution_x=W0;sc.render.resolution_y=H0;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=exp
    sc.render.filepath=OUT
    if os.environ.get('BOLGE'):
        # BOLGE=x0,x1,y0,y1 (0-1, y alttan): yalnız o bölgeyi çeker, yama.py ile eskisine yapıştırılır
        r=sc.render;r.use_border=True;r.use_crop_to_border=False;r.film_transparent=False;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=map(float,os.environ['BOLGE'].split(','))
    bpy.ops.render.render(write_still=True)

BASE=[lambda x,y:0.]
# ---- ikinci kuşak: gerçek zemin, güneş, fotoğraf baskıları, eşyalar
def world(hdr,st=1,rotz=0):
    w=bpy.data.worlds.new('w2');sc.world=w;w.use_nodes=True;nt=w.node_tree;e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(os.path.abspath('hdri/'+hdr))
    c=nt.nodes.new('ShaderNodeTexCoord');m=nt.nodes.new('ShaderNodeMapping');m.inputs['Rotation'].default_value=(math.pi/2,0,rotz);nt.links.new(c.outputs['Generated'],m.inputs[0]);nt.links.new(m.outputs[0],e.inputs[0])
    b=nt.nodes['Background'];nt.links.new(e.outputs[0],b.inputs[0]);b.inputs[1].default_value=st
def sun(d,energy,col=(1,.9,.76),ang=.55):
    l=bpy.data.lights.new('s','SUN');l.energy=energy;l.angle=math.radians(ang);l.color=col;o=bpy.data.objects.new('s',l);o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
def gobo(d,x0,x1,y0,y1,nx,ny,bar=.045,h=1.9):
    # pencere gölgesi: yalnız güneşi keser, kamerada görünmez
    d=Vector(d).normalized();k=h/-d.z;ox,oy=-d.x*k,-d.y*k;m=simple('gobo',(0,0,0),1);B=[(-9,x0,-9,9),(x1,9,-9,9),(x0,x1,-9,y0),(x0,x1,y1,9)]
    for i in range(1,nx):q=x0+(x1-x0)*i/nx;B.append((q-bar/2,q+bar/2,y0,y1))
    for i in range(1,ny):q=y0+(y1-y0)*i/ny;B.append((x0,x1,q-bar/2,q+bar/2))
    for a,b,c,e in B:
        o=box(a+ox,b+ox,c+oy,e+oy,h,h+.01,m,0)
        for q in('camera','diffuse','glossy','transmission'):setattr(o,'visible_'+q,False)
def floorcon(a=(.30,.29,.27),b_=(.16,.155,.148),gloss=.45):
    m,nt,b=mat('zemin');N=nt.nodes
    f=ramp(nt,noisen(nt,1.7,12,1,.8,.68),.36,.66,0,1);q=mixc(nt,f,a,b_)
    q=mixc(nt,ramp(nt,noisen(nt,9,10,1,1,.72),.5,.72,0,.55),q,(.40,.385,.36));q=mixc(nt,ramp(nt,noisen(nt,260,3),.58,.75,0,.6),q,(.10,.098,.095))
    c=N.new('ShaderNodeTexCoord');wn=N.new('ShaderNodeTexNoise');wn.inputs['Scale'].default_value=5;wn.inputs['Detail'].default_value=8;nt.links.new(c.outputs['Object'],wn.inputs['Vector'])
    ad=N.new('ShaderNodeVectorMath');ad.operation='MULTIPLY_ADD';nt.links.new(wn.outputs[1],ad.inputs[0]);ad.inputs[1].default_value=(.22,.22,0);nt.links.new(c.outputs['Object'],ad.inputs[2])
    v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=1.05;nt.links.new(ad.outputs[0],v.inputs['Vector']);cr=ramp(nt,v.outputs[0],.0004,.0022,0,1)
    q=mixc(nt,cr,(.045,.043,.04),q)
    v2=N.new('ShaderNodeTexVoronoi');v2.inputs['Scale'].default_value=16;v2.inputs['Randomness'].default_value=1;nt.links.new(ad.outputs[0],v2.inputs['Vector']);sp=ramp(nt,v2.outputs['Distance'],.045,.055,1,0);q=mixc(nt,sp,q,(.52,.51,.48))
    nt.links.new(q,b.inputs['Base Color']);nt.links.new(ramp(nt,noisen(nt,3,9,1,1,.65),.35,.65,gloss,.8),b.inputs['Roughness'])
    bumps(nt,b,[(noisen(nt,6,6),.35,.006),(noisen(nt,300,4),.22,.0008),(cr,.8,.002)]);return m
def photo(fn,slug,i,w,h,box_=None,border=0,cap=None,ink=(20,22,30),bot=0,capy=None,size=70,fade=.06,font=None,paper=(243,241,235)):
    # baskı fotoğraf: w,h piksel; border beyaz kenar; bot alt boşluk (polaroid)
    a=get(slug,i) if isinstance(slug,str) else slug
    W_,H_=a.size
    if box_:a=a.crop((int(box_[0]*W_),int(box_[1]*H_),int(box_[2]*W_),int(box_[3]*H_)))
    iw,ih=w-2*border,h-2*border-bot;s=max(iw/a.width,ih/a.height);a=a.resize((int(a.width*s+1),int(a.height*s+1)),Image.LANCZOS);x=(a.width-iw)//2;y=(a.height-ih)//2;a=a.crop((x,y,x+iw,y+ih))
    q=np.array(a).astype('f4');q=q*(1-fade)+fade*np.array([140,128,116]);im=Image.new('RGB',(w,h),paper);im.paste(Image.fromarray(q.clip(0,255).astype(np.uint8)),(border,border))
    if cap:
        l=Image.new('L',(w,h),0);ImageDraw.Draw(l).text((w//2,capy or h-bot//2-border//2),cap,font=F(font,size) if font else F('Caveat.ttf',size,650),fill=238,anchor='mm');l=l.rotate((0 if font else random.uniform(-2.5,2.5)),Image.BICUBIC,center=(w//2,capy or h-bot//2));im.paste(ink,(0,0),l)
    im.save(f'tex/{fn}.png')
def sheet3(n,x,y,w,h,rot=0,z=.0006,curl=(0,0,0,0),wave=.0012,rough=.5,alpha=False,fold=None,creases=0,sp=.4,coat=0,thick=.0003,nx=70,ny=70,base=False):
    # serbest duran kâğıt/fotoğraf; curl: sol üst, sağ üst, sol alt, sağ alt köşe kalkması (m)
    m,nt,b=pmat(n,rough,alpha,sp);b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12;o=random.random()*99
    L=[(noisen(nt,300,3),.08,.0004)]
    if creases:
        v=nt.nodes.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=creases;c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],v.inputs['Vector']);L.append((ramp(nt,v.outputs[0],0,.05,0,1),.35,.002))
    bumps(nt,b,L);P=[(0,1),(1,1),(0,0),(1,0)]
    ra=math.radians(rot);B0=BASE[-1]
    def zf(u,t,px,py):
        q=z+wave*(1+noise.noise(Vector((px*8+o,py*8,0))))+wave*.4*noise.noise(Vector((px*30+o,py*30,5)))
        for (a,c),k in zip(P,curl):
            if k:q+=k*max(0,1-math.hypot((u-a)*w,(t-c)*h)/(.42*min(w,h)))**1.8
        if fold:
            for ax,pos,hh in fold:d=abs((u if ax=='x' else t)-pos)*(w if ax=='x' else h);q+=hh*max(0,1-d/.05)**1.0
        X_=x+px*math.cos(ra)-py*math.sin(ra);Y_=y+px*math.sin(ra)+py*math.cos(ra)
        return q+B0(X_,Y_)
    e=grid(n,x,y,w,h,math.radians(rot),zf,m,nx,ny);q=e.modifiers.new('s','SOLIDIFY');q.thickness=thick;q.offset=-1
    if base:
        # bundan sonra konan her şey bu kâğıdın yüzeyine oturur
        def surf(X_,Y_):
            a,c=X_-x,Y_-y;px=a*math.cos(ra)+c*math.sin(ra);py=-a*math.sin(ra)+c*math.cos(ra);u,t=px/w+.5,py/h+.5
            return zf(u,t,px,py) if 0<=u<=1 and 0<=t<=1 else B0(X_,Y_)
        BASE.append(surf)
    return e
def strand(P,r,m):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=3;sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(P)-1)
    for p,q in zip(sp.bezier_points,P):p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
    cu.materials.append(m);o=bpy.data.objects.new('c',cu);sc.collection.objects.link(o);return o
def denimtex(fn,col,seed,w=700,h=800,fade=.3):
    r=np.random.default_rng(seed);yy,xx=np.mgrid[:h,:w];t=((xx+yy*.9)%7)/7;tw=np.where(t<.33,1.0,0.)
    sl=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),sigmaX=.8,sigmaY=14)*3;gr=r.normal(0,1,(h,w));big=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),70)*70
    a=np.array(col)[None,None]*(1+.16*sl+.07*gr)[...,None];a=a+(tw*(38+12*gr)+big*fade*22)[...,None]
    al=np.zeros((h,w),np.uint8);e=26;al[e:-e,e:-e]=255
    for _ in range(int(h*1.6)):
        y=r.integers(e//2,h-e//2);
        for s in(0,1):
            L=int(e*r.random()**.6);x0=(e-L) if s==0 else w-e;al[y,x0:x0+L]=255;a[y,x0:x0+L]=(205,202,192)
    for _ in range(int(w*1.3)):
        x=r.integers(e//2,w-e//2)
        for s in(0,1):
            L=int(e*r.random()**.8);y0=(e-L) if s==0 else h-e;al[y0:y0+L,x]=255;a[y0:y0+L,x]=np.array(col)*.9
    Image.fromarray(np.dstack([a.clip(0,255).astype(np.uint8),al])).save(f'tex/{fn}.png')
def shoot(loc,look,fovh,roll=0,exp=0,fstop=2.2,focus=None):
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;co.location=loc;
    from mathutils import Matrix
    zz=(co.location-Vector(look)).normalized();xx=Vector((0,1,0)).cross(zz).normalized();yy=zz.cross(xx);q=Matrix((xx,yy,zz)).transposed().to_quaternion();co.rotation_mode='QUATERNION'
    from mathutils import Quaternion
    co.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll))
    c.sensor_fit='VERTICAL';c.sensor_height=7.3;c.lens=3.65/math.tan(math.radians(fovh/2));c.dof.use_dof=True;c.dof.focus_distance=focus or (Vector(look)-co.location).length;c.dof.aperture_fstop=fstop
    sc.render.engine='CYCLES';y=sc.cycles;y.samples=SPP;y.use_denoising=True;y.denoiser='OPENIMAGEDENOISE';y.max_bounces=8;y.transparent_max_bounces=16;y.sample_clamp_indirect=6;y.adaptive_threshold=.02
    sc.render.resolution_x=W0;sc.render.resolution_y=H0;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=exp;sc.render.filepath=OUT
    if os.environ.get('BOLGE'):
        # BOLGE=x0,x1,y0,y1 (0-1, y alttan): yalnız o bölgeyi çeker, yama.py ile eskisine yapıştırılır
        r=sc.render;r.use_border=True;r.use_crop_to_border=False;r.film_transparent=False;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=map(float,os.environ['BOLGE'].split(','))
    bpy.ops.render.render(write_still=True)
def diecut(fn,slug,i,wpx=900,edge=16,col=(246,245,241)):
    # ürün siluetinden kesilmiş çıkartma; döndürür: en/boy oranı
    p=cut(slug,i) if isinstance(slug,str) else slug;p=p.resize((wpx,int(p.height*wpx/p.width)),Image.LANCZOS);e=edge+6
    im=Image.new('RGBA',(p.width+2*e,p.height+2*e),(0,0,0,0));im.paste(p,(e,e));al=np.array(im)[...,3]
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*edge+1,)*2);o=cv2.GaussianBlur(cv2.dilate(np.uint8(al>128)*255,k),(0,0),1.2)
    b=np.dstack([np.full(al.shape+(3,),col,np.float32),o]);a=al[...,None]/255.;b[...,:3]=b[...,:3]*(1-a)+np.array(im)[...,:3]*a
    Image.fromarray(b.clip(0,255).astype(np.uint8)).save(f'tex/{fn}.png');return im.height/im.width
def glassmat(dust=.02,rough=0.):
    m=bpy.data.materials.new('cam');m.use_nodes=True;nt=m.node_tree;N=nt.nodes;N.clear();out=N.new('ShaderNodeOutputMaterial');t=N.new('ShaderNodeBsdfTransparent');g=N.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=rough
    f=N.new('ShaderNodeFresnel');f.inputs[0].default_value=1.75;a=N.new('ShaderNodeMixShader');nt.links.new(f.outputs[0],a.inputs[0]);nt.links.new(t.outputs[0],a.inputs[1]);nt.links.new(g.outputs[0],a.inputs[2])
    d=N.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(.8,.82,.85,1);b=N.new('ShaderNodeMixShader');n=ramp(nt,noisen(nt,2.2,10,1,.5,.7),.42,.8,0,dust*3);nt.links.new(n,b.inputs[0]);nt.links.new(a.outputs[0],b.inputs[1]);nt.links.new(d.outputs[0],b.inputs[2]);nt.links.new(b.outputs[0],out.inputs[0]);return m

def yarn(x,y,r,col,z0=0,th=.0017,tail=None,seed=1):
    rr=random.Random(seed);m,nt,b=mat('yun');b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.5;b.inputs['Sheen Roughness'].default_value=.4;b.inputs['Specular IOR Level'].default_value=.1
    f=noisen(nt,900,3);nt.links.new(mixc(nt,ramp(nt,f,.3,.7,0,1),tuple(c*.62 for c in col),tuple(min(1,c*1.2) for c in col)),b.inputs['Base Color'])
    w=nt.nodes.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=170;w.inputs['Distortion'].default_value=2;c=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(c.outputs['Object'],w.inputs['Vector']);bumps(nt,b,[(w.outputs[0],.7,.0012),(f,.6,.0010)])
    P=[]
    for k in range(9):
        ax=Vector((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(0,1))).normalized();e1=ax.orthogonal().normalized();e2=ax.cross(e1);n=26
        for j in range(n):
            off=(j/(n-1)-.5)*1.25*rr.uniform(.9,1.05);R1=r*(.95+.006*k)
            for s in range(30):
                a=2*math.pi*s/30;o=off+.05*(s/30);P.append((e1*math.cos(a)+e2*math.sin(a))*math.cos(o)*R1+ax*math.sin(o)*R1)
    cu=bpy.data.curves.new('y','CURVE');cu.dimensions='3D';cu.bevel_depth=th;cu.bevel_resolution=2;sp=cu.splines.new('POLY');sp.points.add(len(P)-1)
    for p,q in zip(sp.points,P):p.co=(q.x+x,q.y+y,q.z*.94+r*.94+z0,1)
    cu.materials.append(m);sc.collection.objects.link(bpy.data.objects.new('y',cu))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r*.93,location=(x,y,r*.94+z0));bpy.context.object.data.materials.append(m)
    if tail:strand([(a,b_,c_+th) for a,b_,c_ in tail],th,m)
    return m
def lathe(P,x,y,z,m,seg=96):
    v=[];f=[]
    for r,h in P:
        for k in range(seg):a=2*math.pi*k/seg;v.append((x+r*math.cos(a),y+r*math.sin(a),z+h))
    for i in range(len(P)-1):
        for k in range(seg):q=(k+1)%seg;f.append((i*seg+k,i*seg+q,(i+1)*seg+q,(i+1)*seg+k))
    return obj('lathe',v,f,m)
def planks(z=0,w=.145,y0=-1.3,y1=.74,c1=(.30,.17,.085),c2=(.13,.065,.03),rough=.5,x0=-1.6,x1=1.6):
    y=y0
    while y<y1:
        m,nt,b=mat('tahta');s=R(.75,1.2);g_=noisen(nt,16,8,.09,1.6,.62);k=noisen(nt,3,4,.25,2.4);q=mixc(nt,ramp(nt,g_,.3,.7,0,1),tuple(c*s for c in c1),tuple(c*s for c in c2));q=mixc(nt,ramp(nt,k,.45,.75,0,.6),q,tuple(c*s*.6 for c in c2))
        fg=noisen(nt,150,6,.03,1.3,.7);q=mixc(nt,ramp(nt,fg,.42,.66,0,.65),q,tuple(c*s*.45 for c in c2));sc_=ramp(nt,noisen(nt,70,3,.02,1),.68,.74,0,.35);q=mixc(nt,sc_,q,(.42,.30,.19));nt.links.new(q,b.inputs['Base Color']);nt.links.new(ramp(nt,noisen(nt,5,8),.35,.7,rough,rough+.25),b.inputs['Roughness']);bumps(nt,b,[(g_,.35,.0012),(fg,.3,.0006),(sc_,.4,.0006)])
        ox,oy=R(-40,40),R(-40,40);o=box(x0+ox,x1+ox,y+oy,y+w-.0018+oy,z-.035,z-R(0,.0012),m,.0018);o.location=(-ox,-oy,0);y+=w
def leaves(d,n=70,cx=0,cy=0,sx_=.6,sy_=.5,h=1.7,size=.07):
    d=Vector(d).normalized();k=h/-d.z;m=simple('yaprak',(0,0,0),1)
    for _ in range(n):
        x=cx+R(-sx_,sx_)-d.x*k;y=cy+R(-sy_,sy_)-d.y*k;a=R(0,6.3);s=size*R(.6,1.4);v=[(x+math.cos(a)*s*p-math.sin(a)*s*q,y+math.sin(a)*s*p+math.cos(a)*s*q,h+R(-.25,.25)) for p,q in((-1,0),(-.4,.32),(.3,.28),(1,0),(.3,-.28),(-.4,-.32))]
        o=obj('yap',v,[(0,1,2,3,4,5)],m,smooth=False)
        for q in('camera','diffuse','glossy','transmission'):setattr(o,'visible_'+q,False)
def knit(n,x,y,w,h,rot,z,seed,thick=.004,wavy=.006):
    # örgü parçası: gerçek yakın çekim dokusu, kalın ve yumuşak kenarlı
    m,nt,b=pmat(n,.95,True,.08);b.inputs['Sheen Weight'].default_value=.35;t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(S+n+'.png');bumps(nt,b,[(t.outputs[0],.9,.0025)]);o=seed*7.3
    e=grid(n,x,y,w,h,math.radians(rot),lambda u,t,px,py:z+BASE[-1](x+px,y+py)+wavy*(1+noise.noise(Vector((px*14+o,py*14,0))))+.0025*noise.noise(Vector((px*50+o,py*50,2)))-.6*wavy*max(0,(max(abs(u-.5),abs(t-.5))*2-.86)/.14),m,80,80);q=e.modifiers.new('s','SOLIDIFY');q.thickness=thick;q.offset=1
def knittex(fn,slug,i,b_,w=800,h=900):
    a=get(slug,i);W_,H_=a.size;a=a.crop((int(b_[0]*W_),int(b_[1]*H_),int(b_[2]*W_),int(b_[3]*H_)));s=max(w/a.width,h/a.height);a=a.resize((int(a.width*s)+1,int(a.height*s)+1),Image.LANCZOS).crop((0,0,w,h))
    r=np.random.default_rng(w+i);al=np.zeros((h,w),np.float32);yy,xx=np.mgrid[:h,:w]
    e1=8+5*np.abs(np.sin(yy[:,0]*math.pi/17))+cv2.GaussianBlur(np.cumsum(r.normal(0,.8,h)).astype('f4')[None],(0,0),9)[0]*.4;e2=8+5*np.abs(np.sin(xx[0]*math.pi/15))+cv2.GaussianBlur(np.cumsum(r.normal(0,.8,w)).astype('f4')[None],(0,0),9)[0]*.4
    e1-=e1.min()-3;e2-=e2.min()-3;al=((xx>e1[:,None])&(xx<w-e1[::-1,None])&(yy>e2[None])&(yy<h-e2[None,::-1])).astype(np.uint8)*255
    Image.fromarray(np.dstack([np.array(a),al])).save(f'tex/{fn}.png')
def xerox(fn,slug,i,w,h,b_=None,seed=1,con=1.5,torn=True,margin=40):
    # siyah beyaz fotokopi: yüksek kontrast, toner çizgisi, yırtık alt kenar
    a=get(slug,i).convert('L');W_,H_=a.size
    if b_:a=a.crop((int(b_[0]*W_),int(b_[1]*H_),int(b_[2]*W_),int(b_[3]*H_)))
    iw,ih=w-2*margin,h-2*margin;s=max(iw/a.width,ih/a.height);a=a.resize((int(a.width*s)+1,int(a.height*s)+1),Image.LANCZOS);x=(a.width-iw)//2;a=a.crop((x,0,x+iw,ih));r=np.random.default_rng(seed)
    q=np.array(a).astype('f4')/255;q=np.clip((q-.42)*con+.55,0,1)**.75;q=np.clip(q+r.normal(0,.085,q.shape)*(q<.93),0,1);q=q*.9+.06
    for _ in range(5):x=r.integers(0,iw);q[:,x:x+r.integers(1,4)]*=r.uniform(.8,.93)
    P=np.full((h,w),.90,'f4');P[margin:margin+ih,margin:margin+iw]=np.minimum(q,.90);P+=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),1)*.012;sp=r.random((h,w))<.00012;P[cv2.dilate(sp.astype(np.uint8),np.ones((2,2)))>0]=.2
    al=np.full((h,w),255,np.uint8)
    if torn:
        e=cv2.GaussianBlur(np.cumsum(r.normal(0,2.4,w)).astype('f4')[None],(0,0),1.6)[0];e=e-e.min()+2
        for x in range(w):
            al[h-int(e[x]):,x]=0;P[max(0,h-int(e[x])-r.integers(3,14)):h-int(e[x]),x]=.95
    g=(P.clip(0,1)*255)[...,None]*np.array([1,.99,.965]);Image.fromarray(np.dstack([g.clip(0,255).astype(np.uint8),al])).save(f'tex/{fn}.png')
def dymo(fn,t,col=(24,24,26)):
    f=F('Jost.ttf',100,650);w=int(f.getlength(t)+len(t)*14)+110;h=150;r=np.random.default_rng(len(t));l=Image.new('L',(w,h),0);d=ImageDraw.Draw(l);x=55
    for ch in t:d.text((x,h//2+r.integers(-3,4)),ch,font=f,fill=255,anchor='lm');x+=f.getlength(ch)+14
    m=np.array(l).astype('f4')/255;g=cv2.GaussianBlur(m,(0,0),9);a=np.array(col)[None,None]*(1+.35*g)[...,None];v=(m*np.clip(.86+.14*r.normal(0,1,m.shape),0,1))[...,None];a=a*(1-v)+np.array([238,238,234])*v
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(f'tex/{fn}.png');return w/h
def label(fn,ar,x,y,rot,z=.004,h=.0105):
    m,nt,b=pmat(fn,.22,sp=.6);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(S+fn+'.png');bumps(nt,b,[(t.outputs[0],.5,.0008)])
    e=grid(fn,x,y,h*ar,h,math.radians(rot),lambda u,t_,px,py:z+BASE[-1](x+px,y+py),m,30,3)
def spray(fn,t,font,size,w,h,col=(236,234,228),seed=1,drips=14,at=None):
    # sprey boya yazı: yumuşak kenar, benek, akıntı
    r=np.random.default_rng(seed);l=Image.new('L',(w,h),0);d=ImageDraw.Draw(l);d.text(at or (w//2,h//2),t,font=F(font,size),fill=255,anchor='mm');m=np.array(l).astype('f4')/255
    n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),30)*30;c=cv2.GaussianBlur(m,(0,0),7);c=np.clip((c-.25)*2.0,0,1)*(.90+.08*n);hz=cv2.GaussianBlur(m,(0,0),42);c=np.maximum(c,(r.random((h,w))<hz*.20)*r.uniform(.3,.9,(h,w)));c=cv2.GaussianBlur(c.astype('f4'),(0,0),.8)
    dl=Image.new('L',(w,h),0);dd=ImageDraw.Draw(dl);ys,xs=np.where((m[:-30]>.5)&(m[30:]<.5))
    for _ in range(drips):
        k=r.integers(len(xs));x,y=xs[k],ys[k];L=int(r.uniform(60,420));wd=int(r.integers(7,14))
        for s in range(0,L,3):dd.ellipse((x-wd*(1-.45*s/L)/1,y+s-wd,x+wd*(1-.45*s/L),y+s+wd),fill=235)
        dd.ellipse((x-wd*.8,y+L-wd*.8,x+wd*.8,y+L+wd*1.5),fill=240)
    c=np.maximum(c,np.array(dl.filter(ImageFilter.GaussianBlur(1.5)))/255.*.93);Image.fromarray(np.dstack([np.full((h,w,3),col,np.uint8),(c.clip(0,1)*255).astype(np.uint8)])).save(f'tex/{fn}.png')
def decal(n,x,y,w,h,z,rough=.6,rot=0):
    m,nt,b=pmat(n,rough,True,.3);return grid(n,x,y,w,h,math.radians(rot),lambda u,t,px,py:z+BASE[-1](x+px,y+py),m,2,2)
def zipper(P,n=150,open_=.28,col=(.02,.02,.022),z=.004,metal=(.75,.70,.58)):
    # P: orta hattın (x,y) noktaları; üst kısmı Y gibi açık metal fermuar
    from mathutils import geometry
    tp=simple('serit',col,.9);mt=simple('dis',metal,.25,1);Q=[]
    for i in range(len(P)-1):
        p0=Vector(P[max(0,i-1)]);p1=Vector(P[i]);p2=Vector(P[i+1]);p3=Vector(P[min(len(P)-1,i+2)])
        for k in range(20):
            t=k/20;Q.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    L=[0]
    for a,b in zip(Q,Q[1:]):L.append(L[-1]+(b-a).length)
    def at(s):
        s*=L[-1];i=min(range(len(L)),key=lambda j:abs(L[j]-s));i=min(max(i,1),len(Q)-2);d=(Q[i+1]-Q[i-1]).normalized();return Q[i]+d*(s-L[i]),d
    me=box(-.0024,.0024,-.0009,.0009,-.0011,.0011,mt,.0003)
    for s in(-1,1):
        v=[];f=[]
        for i in range(n+1):
            t=i/n;p,d=at(t);nn=Vector((-d.y,d.x));o=.0009+(.055*max(0,1-t/open_)**1.35 if t<open_ else 0);zz=z+BASE[-1](p.x,p.y)+.0015*math.sin(t*23)+(.007*max(0,1-t/open_) if t<open_ else 0)
            for q in(o,o+.0135):v.append((p.x+nn.x*s*q,p.y+nn.y*s*q,zz))
        f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)];e=obj('serit',v,f,tp);e.modifiers.new('s','SOLIDIFY').thickness=.0007
        N=int(L[-1]/.0034)
        for i in range(N):
            t=(i+(.5 if s>0 else 0))/N;p,d=at(t);nn=Vector((-d.y,d.x));o=(.055*max(0,1-t/open_)**1.35 if t<open_ else 0);zz=z+BASE[-1](p.x,p.y)+.0015*math.sin(t*23)+(.007*max(0,1-t/open_) if t<open_ else 0)
            g=bpy.data.objects.new('dis',me.data);g.location=(p.x+nn.x*s*(o+.0008),p.y+nn.y*s*(o+.0008),zz+.0008);g.rotation_euler=(0,0,math.atan2(nn.y,nn.x));sc.collection.objects.link(g)
    me.location=(0,0,-5);p,d=at(open_);a=math.atan2(d.y,d.x);zz=z+BASE[-1](p.x,p.y)+.002
    for (x0,x1,y0,y1,z0,z1) in((-.008,.007,-.0062,.0062,.001,.0045),(.004,.034,-.0045,.0045,.0050,.0068)):
        o=box(x0,x1,y0,y1,z0,z1,mt,.001);o.location=(p.x,p.y,zz);o.rotation_euler=(0,0,a+(.35 if x1>.01 else 0))
def weather(im,fn,seed=1,tear=.35,fade=.1,core=(226,222,212)):
    # sokak afişi: solma, leke, yırtık (beyaz kâğıt çekirdeği görünür)
    r=np.random.default_rng(seed);a=np.array(im.convert('RGB')).astype('f4');h,w=a.shape[:2]
    def nz(s,k=1):
        n=cv2.GaussianBlur(r.normal(0,1,(h//4+1,w//4+1)).astype('f4'),(0,0),s/4);n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);return (n-n.mean())/n.std()*k
    a=a*(1-fade)+np.array([182,176,164])*fade;a*=(1+.035*nz(60)+.03*nz(14))[...,None]
    st=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),sigmaX=5,sigmaY=130);st=st/st.std();a*=(1-.05*np.clip(st-.6,0,2))[...,None]
    yy,xx=np.mgrid[:h,:w];ed=np.minimum(np.minimum(xx,w-xx)/w,np.minimum(yy,h-yy)/h);f=nz(120)+.35*nz(30)+.16*nz(9)+.07*nz(3)-ed*7.5
    t=np.quantile(f,1-tear*.30);gone=f>t;c=f+.10*nz(16)+.10*nz(5)>t-.42*(1+.5*nz(70)).clip(.15,2)
    a[c]=np.array(core)*(1+.03*nz(4))[c][...,None]
    sc=(nz(26)+.6*nz(6)>3.0)&~gone;a[sc]=np.array(core)*.97
    al=np.where(gone,0,255).astype(np.uint8);Image.fromarray(np.dstack([a.clip(0,255).astype(np.uint8),al])).save(f'tex/{fn}.png')
def pasted(n,x,y,w,h,rot=0,z=.0012,peel=0,wr=1.,rough=.7):
    # tutkallanmış afiş: ince kabarcık ve dikey kırışık; peel: sağ üst köşe sarkması
    m,nt,b=pmat(n,rough,True,.3);b.inputs['Roughness'].default_value=rough
    bumps(nt,b,[(ramp(nt,noisen(nt,9,5,2.6,.7,.62),.46,.60,0,1),.55*wr,.008),(noisen(nt,38,5,1.7,.8),.35*wr,.003),(noisen(nt,4,3),.4*wr,.01)]);o=random.random()*99
    def zf(u,t,px,py):
        q=z+.0016*(1+noise.noise(Vector((px*9+o,py*4,0))))
        if peel:q+=peel*max(0,(u*.6+t-1.18)/.42)**1.7
        return q
    return grid(n,x,y,w,h,math.radians(rot),zf,m,60,60)
def stamp(fn,slug,i,name,val,w=900,h=1180,box_=None,bg=(244,241,232),ink=(26,34,58),pm=True,seed=1):
    # tırtıklı büyük posta pulu + damga
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);a=get(slug,i).convert('RGB');W_,H_=a.size
    if box_:a=a.crop((int(box_[0]*W_),int(box_[1]*H_),int(box_[2]*W_),int(box_[3]*H_)))
    m=78;tw,th=w-2*m,h-2*m-110;k=max(tw/a.width,th/a.height);a=a.resize((int(a.width*k)+1,int(a.height*k)+1),Image.LANCZOS);x=(a.width-tw)//2;y=(a.height-th)//2;im.paste(a.crop((x,y,x+tw,y+th)),(m,m));d.rectangle((m-6,m-6,m+tw+5,m+th+5),outline=ink,width=3)
    d.text((m,m+th+62),name,font=F('InstrumentSerif_400Regular.ttf',66),fill=ink,anchor='lm');d.text((w-m,m+th+62),val,font=F('InstrumentSerif_400Regular_Italic.ttf',62),fill=ink,anchor='rm')
    l=LOGO.resize((150,int(150*LOGO.height/LOGO.width)),Image.LANCZOS);lw=l.point(lambda v:255-v);im.paste((246,244,238),(m+22,m+24),lw)
    if pm:
        p=Image.new('L',(620,620),0);q=ImageDraw.Draw(p)
        for r_ in(230,216,150):q.ellipse((310-r_,310-r_,310+r_,310+r_),outline=230,width=5)
        q.text((310,285),'28.12.26',font=F('SpaceMono_700Bold.ttf',46),fill=230,anchor='mm');q.text((310,340),'KIŞ',font=F('SpaceMono_700Bold.ttf',46),fill=230,anchor='mm')
        for c in range(4):q.line([(540+0*c,220+c*52),(620,220+c*52)],fill=230,width=5)
        p=p.rotate(-14+seed*9%30,resample=3);g=np.random.default_rng(seed);n=cv2.GaussianBlur(g.normal(0,1,(620,620)).astype('f4'),(0,0),5)*9;pa=np.array(p)*np.clip(.75+.35*n,0,.9);im.paste((22,24,34),(w-470,h-560),Image.fromarray(pa.clip(0,255).astype(np.uint8)))
    al=Image.new('L',(w,h),255);q=ImageDraw.Draw(al);r_=17
    for x in np.linspace(0,w,round(w/50)+1):q.ellipse((x-r_,-r_,x+r_,r_),fill=0);q.ellipse((x-r_,h-r_,x+r_,h+r_),fill=0)
    for y in np.linspace(0,h,round(h/50)+1):q.ellipse((-r_,y-r_,r_,y+r_),fill=0);q.ellipse((w-r_,y-r_,w+r_,y+r_),fill=0)
    im.putalpha(al);im.save(f'tex/{fn}.png')
def fogglass(fn,ow,oh,texts,seed=1,ppm=2000,drips=60):
    # buğulu cam: dışarısı (mavi saat, kar, ışıklar) + parmakla yazı. texts: (yazı,font,boy_m,x,y,dönüş)
    r=np.random.default_rng(seed);w,h=int(ow*ppm),int(oh*ppm);sw,sh=w//4,h//4;yy,xx=np.mgrid[:sh,:sw];t=(yy/sh)[...,None]
    bg=np.array([.07,.13,.27])*(1-t)+np.array([.36,.42,.56])*t
    im=Image.fromarray(np.uint8(bg.clip(0,1)*255));d=ImageDraw.Draw(im)
    gl=int(sh*.76)
    for k in range(46):
        x=r.integers(-20,sw+20);H=r.uniform(.12,.42)*sh;W2=H*r.uniform(.17,.26);c=tuple(int(v) for v in np.array([24,38,58])*r.uniform(.7,1.7));base=gl+r.integers(-8,14)
        for s in range(5):yb=base-H*s/5.5;d.polygon([(x-W2*(1-s/5.5),yb),(x+W2*(1-s/5.5),yb),(x,yb-H*.36)],fill=c)
    d.rectangle((0,gl,sw,sh),fill=(150,170,198))
    for k in range(5):
        x=int(sw*(.08+.21*k+r.uniform(-.04,.04)));s=r.integers(34,60);d.polygon([(x-s,gl-s),(x,gl-s*1.7),(x+s,gl-s)],fill=(158,178,206));d.rectangle((x-s*.85,gl-s,x+s*.85,gl+6),fill=(40,38,44));d.rectangle((x-s*.5,gl-s*.75,x-s*.1,gl-s*.3),fill=(255,196,96));d.rectangle((x+s*.15,gl-s*.75,x+s*.5,gl-s*.3),fill=(255,184,84))
    a=np.array(im).astype('f4')/255;lm=np.zeros_like(a)
    for k in range(34):
        x,y=r.integers(0,sw),int(gl-r.uniform(-.02,.34)*sh);cv2.circle(lm,(int(x),y),int(r.integers(7,15)),tuple(np.array([1.0,.60,.22])*r.uniform(1.0,2.6)),-1)
    a+=lm
    for k in range(700):cv2.circle(a,(int(r.integers(0,sw)),int(r.integers(0,sh))),int(r.integers(1,4)),(.80,.86,.95),-1)
    sharp=cv2.resize(cv2.GaussianBlur(a,(0,0),5),(w,h),interpolation=cv2.INTER_CUBIC);blur=cv2.resize(cv2.GaussianBlur(a,(0,0),13),(w,h),interpolation=cv2.INTER_CUBIC)
    M=Image.new('L',(w,h),0);d=ImageDraw.Draw(M)
    for (s,f,hm,x,y,rot) in texts:
        ft=F(f,int(hm*ppm));b=ft.getbbox(s);l=Image.new('L',(b[2]-b[0]+80,b[3]-b[1]+80),0);ImageDraw.Draw(l).text((40-b[0],40-b[1]),s,font=ft,fill=255);l=l.rotate(rot,expand=True,resample=3);M.paste(255,(int((x+ow/2)*ppm-l.width/2),int((oh/2-y)*ppm-l.height/2)),l)
    m0=np.array(M);ys,xs=np.where((m0[:-24]>128)&(m0[24:]<128));tb=(oh/2-texts[0][4]+texts[0][2]*.62)*ppm;kk=ys<tb;ys,xs=ys[kk],xs[kk]
    def drip(x,y,L,wd):
        xf=x
        for s in range(0,L,4):
            xf+=r.normal(0,.5);k=wd*(.55+.45*s/L);d.ellipse((xf-k,y+s-k,xf+k,y+s+k),fill=255)
        d.ellipse((xf-wd*1.35,y+L-wd,xf+wd*1.35,y+L+wd*2.2),fill=255)
    for _ in range(drips):k=r.integers(len(xs));drip(xs[k],ys[k],int(r.uniform(50,520)),r.uniform(4,8))
    for _ in range(26):drip(r.integers(0,w),r.integers(0,int(h*.75)),int(r.uniform(200,900)),r.uniform(3.5,6.5))
    m=np.array(M).astype('f4')/255;n=cv2.resize(cv2.GaussianBlur(r.normal(0,1,(h//4,w//4)).astype('f4'),(0,0),3),(w,h))*6
    m=np.clip((cv2.GaussianBlur(m,(0,0),3.5)+.10*n*(m>0)-.5)*5+.5,0,1)
    n2=cv2.resize(cv2.GaussianBlur(r.normal(0,1,(h//8,w//8)).astype('f4'),(0,0),22),(w,h),interpolation=cv2.INTER_CUBIC);n2/=n2.std();fog=np.clip(.62+.13*n2,.25,.95)
    fine=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),1.3);fine/=fine.std()
    F_=blur*(1-.42*fog[...,None])+np.array([.50,.60,.76])*.42*fog[...,None];F_*=(1+.05*fine)[...,None]
    rim=np.clip(cv2.GaussianBlur(m,(0,0),5)-m,0,1);C=sharp*.80;res=F_*(1-m[...,None])+C*m[...,None]+rim[...,None]*.22
    dr=np.zeros((h,w),'f4');hi=np.zeros((h,w),'f4')
    for _ in range(2600):
        x,y=int(r.integers(8,w-8)),int(r.integers(8,h-8));q=int(min(9,1.5+r.exponential(1.9)))
        cv2.ellipse(dr,(x,y),(q,int(q*1.2)),0,0,360,1,-1);cv2.circle(hi,(x-q//3,y+q//3),max(1,q//3),1,-1)
    dr=cv2.GaussianBlur(dr,(0,0),.8)[...,None]*.32;res=res*(1-dr)+sharp*.7*dr+cv2.GaussianBlur(hi,(0,0),.8)[...,None]*.22
    sn=np.clip((yy/sh-.90-.05*np.cos(xx/sw*6.28)-.012*np.sin(xx/23.))*18,0,1).astype('f4');sn=cv2.resize(cv2.GaussianBlur(sn,(0,0),5),(w,h))[...,None];res=res*(1-sn*.8)+np.array([.70,.79,.92])*sn*.8
    Image.fromarray(np.uint8(res.clip(0,1)*255)).save(f'tex/{fn}.png');Image.fromarray(np.uint8((.42-.36*np.maximum(m,dr[...,0]*1.6)).clip(.04,1)*255)).save(f'tex/{fn}r.png')
def fogplane(fn,x,y,w,h,z=0,e=1.0,fr=.10):
    m,nt,b=pmat(fn,.4);t=next(n for n in nt.nodes if n.type=='TEX_IMAGE');nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=e
    nt.links.new(mixc(nt,ramp(nt,noisen(nt,1),0,1,fr,fr),(0,0,0),(1,1,1)),b.inputs['Base Color'])
    q=nt.nodes.new('ShaderNodeTexImage');q.image=bpy.data.images.load(S+'tex/'+fn+'r.png') if os.path.exists(S+'tex/'+fn+'r.png') else bpy.data.images.load(S+fn+'r.png');q.image.colorspace_settings.name='Non-Color';nt.links.new(q.outputs[0],b.inputs['Roughness']);b.inputs['Specular IOR Level'].default_value=.5
    return grid(fn,x,y,w,h,0,lambda *a:z,m,2,2)
def pantcut(slug,i,top=.24,bot=.93):
    # yalnız eşofman kalsın: üstte el/tişört, altta ayakkabı silinir
    p=cut(slug,i);a=np.array(p);H=a.shape[0];lum=a[...,:3].max(2);k=np.ones(lum.shape,bool);t=int(H*top);b=int(H*bot);k[:t]=lum[:t]<78;k[b:]=(a[b:,:,:3].min(2)<118)
    m=np.uint8(k&(a[...,3]>100));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8));n,lb,s,_=cv2.connectedComponentsWithStats(m)
    m=np.uint8(lb==1+np.argmax(s[1:,4]));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)));v=(a[...,:3].astype('f4')/255);a[...,:3]=np.uint8((v**.66*.93+.035).clip(0,1)*255);a[...,3]=np.minimum(a[...,3],cv2.GaussianBlur(m*255,(0,0),1));q=Image.fromarray(a);return q.crop(q.getbbox())
def aqua(fn,slug,i,w,h,name,dye,box_=None,seed=1,edge=.055):
    # kenarı elle yırtılmış suluboya kâğıdı: baskının sınırı suyla dağılmış, alttan boya emmiş
    r=np.random.default_rng(seed)
    def nz(s):
        n=cv2.GaussianBlur(r.normal(0,1,(h//4+2,w//4+2)).astype('f4'),(0,0),max(.6,s/4));n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);return (n-n.mean())/n.std()
    yy,xx=np.mgrid[:h,:w].astype('f4');a=get(slug,i).convert('RGB');W_,H_=a.size
    if box_:a=a.crop((int(box_[0]*W_),int(box_[1]*H_),int(box_[2]*W_),int(box_[3]*H_)))
    m=int(w*.075);tw,th=w-2*m,h-2*m-int(w*.10);k=max(tw/a.width,th/a.height);a=a.resize((int(a.width*k)+1,int(a.height*k)+1),Image.LANCZOS);x=(a.width-tw)//2;y=(a.height-th)//2;pic=np.full((h,w,3),238,'f4');pic[m:m+th,m:m+tw]=np.array(a.crop((x,y,x+tw,y+th)))
    d=np.minimum(np.minimum(xx-m,m+tw-xx),np.minimum(yy-m,m+th-yy));e=np.clip((d-6-7*nz(30)-5*nz(8))/5,0,1)
    P=np.array([240,235,222],'f4')[None,None]*(1+.012*nz(3)+.012*nz(90))[...,None]
    P=P*(1-e[...,None])+P/240*pic*e[...,None]*.97+6*e[...,None]
    # boya: alttan yükselen, kenarında koyu halka bırakan leke
    f=(yy/h-.80)*7+.55*nz(130)+.22*nz(40)+.07*nz(10);s=np.clip(f,0,1);ring=np.exp(-((f-.03)/.05)**2)
    f2=(np.hypot((xx/w-r.uniform(.1,.9))*w/h,yy/h-r.uniform(.05,.3))-r.uniform(.05,.10))*-14+.4*nz(60)+.15*nz(12);ring2=np.exp(-((f2-.05)/.09)**2);al=np.clip(.10*(s>0)+.52*s+.35*ring+.16*np.clip(f2,0,1)+.22*ring2,0,.85)[...,None]
    P=P*(1-al)+P*np.array(dye)/255*al
    im=Image.fromarray(P.clip(0,255).astype(np.uint8));ImageDraw.Draw(im).text((m+8,h-int(w*.085)),name,font=F('SpaceMono_700Bold.ttf',int(w*.05)),fill=(28,30,38),anchor='lm')
    ed=np.minimum(np.minimum(xx,w-xx),np.minimum(yy,h-yy))-w*.012-w*.004*nz(26)-w*.003*nz(6);A=np.clip(ed/1.5,0,1);q=np.array(im).astype('f4');q=q*(1+.05*np.clip(1-ed/9,0,1))[...,None]
    Image.fromarray(np.dstack([q.clip(0,255).astype(np.uint8),(A*255).astype(np.uint8)])).save(f'tex/{fn}.png')
def swatch(fn,slug,i,box_,w=700,h=700,z=34):
    # gerçek ürün kumaşından zikzak makasla kesilmiş parça
    a=get(slug,i).convert('RGB');W_,H_=a.size;a=a.crop((int(box_[0]*W_),int(box_[1]*H_),int(box_[2]*W_),int(box_[3]*H_)));k=max(w/a.width,h/a.height);a=a.resize((int(a.width*k)+1,int(a.height*k)+1),Image.LANCZOS).crop((0,0,w,h))
    yy,xx=np.mgrid[:h,:w];t=lambda v:np.abs((v%z)-z/2)*1.0;A=(yy>t(xx))&(h-yy>t(xx))&(xx>t(yy))&(w-xx>t(yy));q=np.array(a);Image.fromarray(np.dstack([q,cv2.GaussianBlur(np.uint8(A)*255,(0,0),.8)])).save(f'tex/{fn}.png')
def wetfloor(paint,px0,px1,py0,py1,lvl=.52,a=(.27,.265,.25),b_=(.15,.147,.14),pcol=(.72,.70,.64)):
    # ıslak beton: su birikintisi (ayna), etrafında koyu ıslak halka, aşınmış şablon boya
    m,nt,b=mat('islak');N=nt.nodes;c=N.new('ShaderNodeTexCoord')
    q=mixc(nt,ramp(nt,noisen(nt,1.7,12,1,.8,.68),.36,.66,0,1),a,b_);q=mixc(nt,ramp(nt,noisen(nt,9,10,1,1,.72),.5,.72,0,.5),q,(.34,.33,.31));q=mixc(nt,ramp(nt,noisen(nt,240,3),.58,.75,0,.6),q,(.08,.078,.075))
    mp=N.new('ShaderNodeMapping');mp.vector_type='TEXTURE';mp.inputs['Location'].default_value=(px0,py0,0);mp.inputs['Scale'].default_value=(px1-px0,py1-py0,1);nt.links.new(c.outputs['Object'],mp.inputs['Vector'])
    t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(S+paint+'.png');t.extension='CLIP';t.image.colorspace_settings.name='Non-Color';nt.links.new(mp.outputs[0],t.inputs[0])
    w1=ramp(nt,noisen(nt,22,8,1,1,.62),.50,.60,1,.22);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';nt.links.new(t.outputs[0],mu.inputs[0]);nt.links.new(w1,mu.inputs[1]);q=mixc(nt,mu.outputs[0],q,pcol)
    n=noisen(nt,1.55,5,1,1.25,.52);wet=ramp(nt,n,lvl-.075,lvl-.035,0,1);pud=ramp(nt,n,lvl,lvl+.012,0,1)
    dk_=N.new('ShaderNodeMix');dk_.data_type='RGBA';dk_.blend_type='MULTIPLY';nt.links.new(wet,dk_.inputs[0]);nt.links.new(q,dk_.inputs[6]);dk_.inputs[7].default_value=(.40,.40,.42,1);nt.links.new(dk_.outputs[2],b.inputs['Base Color'])
    r1=mixc(nt,wet,(.62,.62,.62),(.24,.24,.24));r1=mixc(nt,pud,r1,(.015,.015,.015));nt.links.new(r1,b.inputs['Roughness'])
    h=mixc(nt,pud,noisen(nt,280,4),(.5,.5,.5));h2=mixc(nt,pud,noisen(nt,7,6),(.5,.5,.5));bumps(nt,b,[(h2,.35,.006),(h,.3,.0010),(noisen(nt,5,2),.025,.004)]);b.inputs['Specular IOR Level'].default_value=.55;return m
def riso(fn,slug,i,w,h,name,ink,paper=(236,229,212),box_=None,seed=1,dot=7,font='Anton_400Regular.ttf'):
    # iki renk riso baskı: noktalı ton, kayık kalıp, mürekkep boşlukları
    r=np.random.default_rng(seed);a=get(slug,i).convert('RGB');W_,H_=a.size
    if box_:a=a.crop((int(box_[0]*W_),int(box_[1]*H_),int(box_[2]*W_),int(box_[3]*H_)))
    bh=int(h*.17);m=int(w*.05);tw,th=w-2*m,h-m-bh;k=max(tw/a.width,th/a.height);a=a.resize((int(a.width*k)+1,int(a.height*k)+1),Image.LANCZOS);x=(a.width-tw)//2;y=int((a.height-th)*.4);a=np.array(a.crop((x,y,x+tw,y+th)).convert('L')).astype('f4')/255
    lo,hi=np.percentile(a,2),np.percentile(a,80);a=np.clip((a-lo)/(hi-lo),0,1)**.85
    yy,xx=np.mgrid[:th,:tw].astype('f4')
    def ht(v,ang,d):
        c,s=math.cos(ang),math.sin(ang);u=(xx*c+yy*s)*2*math.pi/d;t=(-xx*s+yy*c)*2*math.pi/d;return np.clip(((1-v)-(.5+.25*(np.cos(u)+np.cos(t))))*4+.5,0,1)
    K=ht(np.clip(a*1.15,0,1),.78,dot);C=ht(np.clip(.35+a*.75,0,1),.26,dot);KK=np.zeros((h,w),'f4');CC=np.zeros((h,w),'f4');KK[m:m+th,m:m+tw]=K;CC[m:m+th,m:m+tw]=C;CC=np.roll(CC,(5,-6),(0,1))
    l=Image.new('L',(w,h),0);d=ImageDraw.Draw(l);s=int(bh*.9);f=F(font,s)
    while f.getlength(name)>tw*.98:s-=2;f=F(font,s)
    b=d.textbbox((0,0),name,font=f);d.text((m-b[0],m+th+(bh-(b[3]-b[1]))//2-b[1]),name,font=f,fill=255)
    if f.getlength(name)<tw*.72:lg=LOGO.resize((int(tw*.24),int(tw*.24*LOGO.height/LOGO.width)),Image.LANCZOS);l.paste(255,(w-m-lg.width,m+th+(bh-lg.height)//2),lg.point(lambda v:255-v))
    T=np.array(l).astype('f4')/255;KK=np.maximum(KK,T);n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),1.1);n/=n.std();n2=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),50);n2/=n2.std();cov=np.clip(.93-.10*(n>1.1)-.35*(n>2.2)+.04*n2,0,1)
    P=np.array(paper,'f4')[None,None]*(1+.012*n)[...,None]
    P=P*(1-(CC*cov)[...,None]*(1-np.array(ink,'f4')/255));P=P*(1-(KK*cov)[...,None]*(1-np.array([34,32,40],'f4')/255));Image.fromarray(P.clip(0,255).astype(np.uint8)).save(f'tex/{fn}.png')
def vinyl(fn,im,w,h,border=26,rad=60,circle=False,col=(246,246,243)):
    # parlak vinil etiket: yuvarlak köşe, ince beyaz kenar
    k=max((w-2*border)/im.width,(h-2*border)/im.height);im=im.resize((int(im.width*k)+1,int(im.height*k)+1),Image.LANCZOS);x=(im.width-(w-2*border))//2;y=(im.height-(h-2*border))//2;im=im.crop((x,y,x+w-2*border,y+h-2*border)).convert('RGB')
    def mk(W_,H_,r_):
        q=Image.new('L',(W_*2,H_*2),0);d=ImageDraw.Draw(q);d.ellipse((0,0,W_*2-1,H_*2-1),fill=255) if circle else d.rounded_rectangle((0,0,W_*2-1,H_*2-1),r_*2,fill=255);return q.resize((W_,H_),Image.LANCZOS)
    o=Image.new('RGB',(w,h),col);o.paste(im,(border,border),mk(im.width,im.height,max(4,rad-border)));o.putalpha(mk(w,h,rad));o.save(f'tex/{fn}.png')
PITCH=.078;DEP=.011
def slat(X,Y):t=(Y/PITCH)%1;return -DEP*abs(2*t-1)**5
def slatp(X,Y):t=(Y/PITCH)%1;return -DEP*.62*abs(2*t-1)**4+.0004
def shutter(x0,x1,y0,y1,col=(.045,.075,.072)):
    # oluklu kepenk: solmuş boya, pas lekesi, aşağı akan pas izi
    m,nt,b=mat('kepenk');N=nt.nodes;q=mixc(nt,ramp(nt,noisen(nt,2.2,9,1,1,.6),.35,.68,0,1),col,tuple(c*1.7+.01 for c in col))
    big=noisen(nt,3.1,12,1,1,.7);st=noisen(nt,7,8,3.2,.35,.62);sm=noisen(nt,26,10,1,1,.72)
    ru=mixc(nt,ramp(nt,noisen(nt,40,8),.35,.65,0,1),(.20,.062,.016),(.075,.024,.010));f1=ramp(nt,big,.555,.615,0,1);f2=ramp(nt,st,.57,.72,0,.75);f3=ramp(nt,sm,.635,.665,0,1)
    q=mixc(nt,f2,q,(.13,.050,.018));q=mixc(nt,f1,q,ru);q=mixc(nt,f3,q,ru)
    c=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');nt.links.new(c.outputs['Object'],s.inputs[0]);g=ramp(nt,s.outputs[2],-DEP*.98,-DEP*.45,1,0);q=mixc(nt,g,q,(.016,.011,.008))
    nt.links.new(q,b.inputs['Base Color']);rr=mixc(nt,f1,(.36,.36,.36),(.85,.85,.85));nt.links.new(mixc(nt,f3,rr,(.8,.8,.8)),b.inputs['Roughness']);b.inputs['Metallic'].default_value=.15
    bumps(nt,b,[(sm,.35,.0012),(big,.5,.002),(noisen(nt,2.1,2),.5,.012)])
    n=int((y1-y0)/PITCH*26);return grid('kepenk',(x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0,0,lambda u,t,px,py:slat(0,(y0+y1)/2+py),m,2,n)
def painted(fn,text,font,size,w,h,seed=1,wear=.35):
    # fırçayla boyanmış yazı, altından pas çıkmış
    r=np.random.default_rng(seed);l=Image.new('L',(w,h),0);f_=F(font,size);sp_=size*.045;tw_=sum(f_.getlength(c) for c in text)+sp_*(len(text)-1);x_=(w-tw_)/2;d_=ImageDraw.Draw(l)
    for c in text:d_.text((x_,h//2),c,font=f_,fill=255,anchor='lm');x_+=f_.getlength(c)+sp_
    m=np.array(l).astype('f4')/255
    def nz(s,sx=1):
        n=cv2.GaussianBlur(r.normal(0,1,(h//2,w//2)).astype('f4'),(0,0),sigmaX=s*sx/2,sigmaY=s/2);n=cv2.resize(n,(w,h));return n/n.std()
    dx=(nz(14)*2.2).astype('f4');dy=(nz(14)*2.2).astype('f4');yy,xx=np.mgrid[:h,:w].astype('f4');m=cv2.remap(m,xx+dx,yy+dy,cv2.INTER_LINEAR)
    br=nz(2.2,22);f=nz(34)+.6*nz(9)+.35*nz(3);k=np.quantile(f,1-wear*.5);a=m*np.clip((k-f)*5+.5,0,1)*np.clip(.93+.07*br,.55,1);c=np.array([226,218,200],'f4')[None,None]*(1+.035*br+.02*nz(60))[...,None]
    Image.fromarray(np.dstack([c.clip(0,255).astype(np.uint8),(a.clip(0,1)*255).astype(np.uint8)])).save(f'tex/{fn}.png')
def cropn(slug,i,tw,th,b_=None,bias=.5):
    a=get(slug,i).convert('RGB');W_,H_=a.size
    if b_:a=a.crop((int(b_[0]*W_),int(b_[1]*H_),int(b_[2]*W_),int(b_[3]*H_)))
    k=max(tw/a.width,th/a.height);a=a.resize((int(a.width*k)+1,int(a.height*k)+1),Image.LANCZOS);x=(a.width-tw)//2;y=int((a.height-th)*bias);return a.crop((x,y,x+tw,y+th))
def film45(fn,slug,i,code,w=1000,h=1260,b_=None,seed=1):
    # büyük format dia: siyah kenar, çentikler, kenar yazısı
    r=np.random.default_rng(seed);im=Image.new('RGB',(w,h),(7,6,8));m=52;im.paste(cropn(slug,i,w-2*m,h-2*m,b_),(m,m));a=np.array(im).astype('f4')/255;a[m:h-m,m:w-m]=np.clip((a[m:h-m,m:w-m]-.02)*1.04,0,1)**1.12
    im=Image.fromarray(np.uint8(a*255));d=ImageDraw.Draw(im);f=F('SpaceMono_700Bold.ttf',25);d.text((m+6,h-m//2),code,font=f,fill=(226,150,40),anchor='lm');d.text((w-m-6,m//2),f'{int(r.integers(2,30))}A',font=f,fill=(226,150,40),anchor='rm')
    al=Image.new('L',(w*2,h*2),0);q=ImageDraw.Draw(al);q.rounded_rectangle((0,0,w*2-1,h*2-1),22,fill=255)
    for k,ww in enumerate((26,26,44)):x=w*2-190-k*78;q.polygon([(x-ww//2,0),(x+ww//2,0),(x+ww//2-6,22),(x-ww//2+6,22)],fill=0)
    im.putalpha(al.resize((w,h),Image.LANCZOS));im.save(f'tex/{fn}.png')
def strip35(fn,fr,neg=False,w=420,fh=430,code='ZAEE STAR'):
    # 35mm şerit (dikey): delikler, kare numaraları; neg: turuncu maskeli negatif
    gap=26;h=len(fr)*(fh+gap)+gap;base=(214,112,44) if neg else (8,7,9);im=Image.new('RGB',(w,h),base);d=ImageDraw.Draw(im);sm=66;f=F('SpaceMono_700Bold.ttf',19)
    for k,(s,i,b_) in enumerate(fr):
        a=cropn(s,i,w-2*sm,fh,b_,.35)
        if neg:q=np.array(a).astype('f4')/255;q=(1-q)**1.1;q=q*np.array([.86,.50,.24])+np.array([.02,.01,.0]);a=Image.fromarray(np.uint8(q.clip(0,1)*255))
        y=gap+k*(fh+gap);im.paste(a,(sm,y));ink=(90,30,10) if neg else (226,150,40)
        for T_,yy in((f'{k+11}',y+60),(code,y+fh//2+40)):
            t=Image.new('L',(260,24),0);ImageDraw.Draw(t).text((0,12),T_,font=f,fill=255,anchor='lm');t=t.rotate(90,expand=True);im.paste(ink,(2,yy-60),t)
    al=Image.new('L',(w*2,h*2),255);q=ImageDraw.Draw(al);n=round(h/57)
    for k in range(n):
        y=(k+.5)*h/n
        for x in(39,w-39):q.rounded_rectangle((x*2-23,y*2-32,x*2+23,y*2+32),10,fill=0)
    im.putalpha(al.resize((w,h),Image.LANCZOS));im.save(f'tex/{fn}.png');return h/w
def lith(fn,w,h,draw):
    # siyah lith film: harfler ışık geçirir, iğne delikleri
    m=Image.new('L',(w,h),0);draw(ImageDraw.Draw(m),m);r=np.random.default_rng(3);a=np.array(m).astype('f4')/255
    for _ in range(26):cv2.circle(a,(int(r.integers(0,w)),int(r.integers(0,h))),int(r.integers(1,3)),.8,-1)
    n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),40);n/=n.std();b=.028+.006*n;a=np.clip(b*(1-a)+.97*a,0,1);o=np.dstack([np.uint8(255*np.clip(a*c,0,1)**(1/2.2)) for c in(1.0,.93,.90)]);im=Image.fromarray(o);im.putalpha(255);im.save(f'tex/{fn}.png')
def filmmat(fn,gl=.09):
    m,nt,b=mat(fn);N=nt.nodes;t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(S+fn+'.png');t.interpolation='Cubic';t.extension='EXTEND'
    tr=N.new('ShaderNodeBsdfTransparent');gs=N.new('ShaderNodeBsdfGlossy');gs.inputs['Roughness'].default_value=.09;fr=N.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.45;mx=N.new('ShaderNodeMixShader');nt.links.new(t.outputs[0],tr.inputs[0]);nt.links.new(fr.outputs[0],mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(gs.outputs[0],mx.inputs[2])
    c=N.new('ShaderNodeBsdfTransparent');mo=N.new('ShaderNodeMixShader');nt.links.new(t.outputs[1],mo.inputs[0]);nt.links.new(c.outputs[0],mo.inputs[1]);nt.links.new(mx.outputs[0],mo.inputs[2]);nt.links.new(mo.outputs[0],N.get('Material Output').inputs[0]);return m
def film(fn,x,y,w,h,rot,z=.0006,curl=0,ax='y',wob=.0012):
    # hafif kıvrık film; curl: ax ekseninde uçların kalkması (m)
    o=R(0,99);return grid(fn,x,y,w,h,math.radians(rot),lambda u,t,px,py:z+wob*(1+noise.noise(Vector((px*7+o,py*7,0))))+curl*abs(2*(t if ax=='y' else u)-1)**2.4,filmmat(fn),40,50)
def mount(fn,slug,i,x,y,s,rot,z,b_=None,cap=None):
    # plastik çerçeveli slayt
    a=cropn(slug,i,520,520,b_,.4);a.putalpha(255);a.save(f'tex/{fn}.png');ra=math.radians(rot);q=s*.31;t=.0042;P=simple('slayt',(.74,.73,.70),.42)
    for x0,x1,y0,y1 in((-s/2,s/2,q,s/2),(-s/2,s/2,-s/2,-q),(-s/2,-q,-q,q),(q,s/2,-q,q)):
        e=box(x0,x1,y0,y1,0,t,P,0);e.location=(x,y,z);e.rotation_euler=(0,0,ra)
    grid(fn,x,y,2*q,2*q,ra,lambda *_:z+t*.45,filmmat(fn),2,2)
    if cap:
        l=Image.new('L',(620,90),0);ImageDraw.Draw(l).text((310,45),cap,font=F('Caveat.ttf',78,650),fill=255,anchor='mm');im=Image.new('RGBA',l.size,(26,28,44,0));im.putalpha(l);im.save(f'tex/{fn}y.png');m,nt,b=pmat(fn+'y',.6,True);c=-(q+s/2)/2;grid(fn+'y',x-c*math.sin(ra),y+c*math.cos(ra),s*.86,s*.125,ra,lambda *_:z+t+.0002,m,1,1)
def flyer(fn,slug,i,w,h,head,sub,hf,hs,bg=(246,245,240),ink=(20,20,22),b_=None,gone=(),seed=1,tabt='zaeegiyim.com.tr',bias=.4,mulp=True):
    # apartman ilanı: başlık, ürün, altta koparmalı şeritler (gone: koparılmış)
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);m=54;th=int(h*.165);s=hs
    while F(hf,s).getlength(head)>w-2*m:s-=3
    f=F(hf,s);b=d.textbbox((0,0),head,font=f);d.text(((w-b[2]+b[0])//2-b[0],m-b[1]),head,font=f,fill=ink);y0=m+b[3]-b[1]+26
    y1=h-th-86;a=np.array(cropn(slug,i,w-2*m,y1-y0,b_,bias)).astype('f4')
    if mulp:a=a/255*np.array(bg)
    im.paste(Image.fromarray(a.clip(0,255).astype(np.uint8)),(m,y0));d.text((w//2,y1+42),sub,font=F('Jost.ttf',50,550),fill=ink,anchor='mm')
    n=9;tw=w/n;al=Image.new('L',(w,h),255);q=ImageDraw.Draw(al);r=np.random.default_rng(seed)
    for k in range(n):
        x=k*tw;t=Image.new('L',(th-20,int(tw)-8),0);td=ImageDraw.Draw(t);td.text((t.width//2,t.height*.36),head[:18],font=F('Jost.ttf',25,700),fill=255,anchor='mm');td.text((t.width//2,t.height*.68),tabt,font=F('Jost.ttf',19,500),fill=255,anchor='mm');t=t.rotate(90,expand=True);im.paste(ink,(int(x)+4,h-th+10),t)
        if k:q.rectangle((x-2,h-th,x+1,h),fill=0)
        if k in gone:q.polygon([(x-1,h+2)]+[(x+tw*j/8,h-th+r.integers(-3,12)) for j in range(9)]+[(x+tw+1,h+2)],fill=0)
    im.putalpha(al);im.save(f'tex/{fn}.png');return h/w
def tabsheet(n,x,y,w,h,rot,z=.0010,cor=(0,0),seed=1,folds=True):
    # ilan kâğıdı: katlama izi, şeritler ayrı ayrı kıvrılır
    m,nt,b=pmat(n,.6,True,.35);bumps(nt,b,[(noisen(nt,6,5,1,1,.6),.35,.004),(noisen(nt,280,3),.08,.0004)]);r=np.random.default_rng(seed);L=r.uniform(.002,.020,9);T=r.uniform(-.006,.006,9);o=R(0,99)
    def zf(u,t,px,py):
        q=z+.0011*(1+noise.noise(Vector((px*9+o,py*9,0))))
        if folds:q+=.0035*max(0,1-abs(t-.52)*h/.03)
        k=min(8,int(u*9*.99999));f=max(0,(.175-t)/.175);q+=L[k]*f**1.6+T[k]*f*((u*9)%1-.5)*(f>0)
        for a,c in((0,cor[0]),(1,cor[1])):q+=c*max(0,1-math.hypot((u-a)*w,(t-1)*h)/(.4*w))**1.8
        return q
    e=grid(n,x,y,w,h,math.radians(rot),zf,m,108,90);q=e.modifiers.new('s','SOLIDIFY');q.thickness=.0002;q.offset=-1;return e
def cleartape(x,y,w,h,rot,z=.0024):
    # şeffaf bant
    m,nt,b=mat('seffaf');b.inputs['Base Color'].default_value=(.90,.90,.84,1);b.inputs['Alpha'].default_value=.26;b.inputs['Roughness'].default_value=.10;b.inputs['Specular IOR Level'].default_value=.6;bumps(nt,b,[(noisen(nt,70,3,.3,2),.25,.0008)]);o=R(0,99)
    grid('bant',x,y,w,h,math.radians(rot),lambda u,t,px,py:z+.0005*noise.noise(Vector((px*60+o,py*60,0))),m,20,6)
def scratched(col=(.50,.51,.52)):
    # fırçalanmış, çizilmiş, parmak izli paslanmaz çelik (dikey fırça)
    m,nt,b=mat('asansor');b.inputs['Metallic'].default_value=1;br=noisen(nt,34,4,26,.35);q=mixc(nt,ramp(nt,br,.3,.7,0,1),tuple(c*.82 for c in col),tuple(min(1,c*1.12) for c in col));N=nt.nodes
    tot=None
    for k,(sc_,an) in enumerate(((3.1,.5),(4.3,-.9),(2.3,1.9),(6.5,.15))):
        c=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,an);mp.inputs['Scale'].default_value=(sc_*16,sc_*.7,1);mp.inputs['Location'].default_value=(k*3.1,k*7.7,0);nt.links.new(c.outputs['Object'],mp.inputs[0]);t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1;t.inputs['Detail'].default_value=1;nt.links.new(mp.outputs[0],t.inputs['Vector']);s=ramp(nt,t.outputs[0],.75,.765,0,.8)
        if tot is None:tot=s
        else:mx=N.new('ShaderNodeMath');mx.operation='MAXIMUM';nt.links.new(tot,mx.inputs[0]);nt.links.new(s,mx.inputs[1]);tot=mx.outputs[0]
    q=mixc(nt,tot,q,(.80,.80,.79));nt.links.new(q,b.inputs['Base Color']);sm=noisen(nt,4.5,8,1,1,.65);nt.links.new(mixc(nt,ramp(nt,sm,.40,.62,0,1),(.24,.24,.24),(.40,.40,.40)),b.inputs['Roughness']);b.inputs['Anisotropic'].default_value=.6
    bumps(nt,b,[(br,.05,.0005),(tot,.35,.0004),(noisen(nt,1.6,1),.22,.006)]);return m
def velvet(x0,x1,y0,y1,H,col=(.085,.003,.010),sh=(1,.10,.14)):
    m,nt,b=mat('kadife');b.inputs['Roughness'].default_value=.85;b.inputs['Specular IOR Level'].default_value=.12;b.inputs['Sheen Weight'].default_value=1;b.inputs['Sheen Roughness'].default_value=.28;b.inputs['Sheen Tint'].default_value=(*sh,1)
    n1=noisen(nt,5,8,1,1,.62);nt.links.new(mixc(nt,ramp(nt,n1,.35,.65,0,1),tuple(c*.70 for c in col),tuple(c*1.5 for c in col)),b.inputs['Base Color']);bumps(nt,b,[(noisen(nt,9,8,1,1,.65),.55,.006),(noisen(nt,850,2),.55,.0007)])
    return grid('kadife',(x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0,0,lambda u,t,px,py:H((x0+x1)/2+px,(y0+y1)/2+py),m,320,320)
def stitched(fn,text,font,size,w,h,ppm):
    # altın iplik sarma nakış: iplik yönü, kalınlık haritası
    l=Image.new('L',(w,h),0);ImageDraw.Draw(l).text((w//2,h//2),text,font=F(font,size),fill=255,anchor='mm');m=np.array(l);r=np.random.default_rng(1);yy,xx=np.mgrid[:h,:w].astype('f4')
    dt=cv2.distanceTransform(np.uint8(m>128),cv2.DIST_L2,5);hgt=np.clip(dt/14,0,1)**.55;n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),3);n/=n.std();ph=(yy*.94+xx*.34)/5.2+.18*n;th=.5+.5*np.cos(ph*2*np.pi);jag=np.roll(m,2,1)*(th>.5)+m*(th<=.5)
    hh=np.clip(hgt*.65+.35*th*(dt>0),0,1);tone=.72+.28*th+.05*n;c=np.array([222,164,74],'f4')[None,None]*tone[...,None];c[(dt>0)&(dt<5)]*=.72
    Image.fromarray(np.dstack([c.clip(0,255).astype(np.uint8),np.uint8(jag)])).save(f'tex/{fn}.png');Image.fromarray(np.uint8(hh*255)).save(f'tex/{fn}h.png')
def gildmat(fn,rough=.5,metal=.95,mr=.24,bumpd=.0010,alpha=True):
    # fn.png renk, fnh.png yaldız/kabartma maskesi
    m,nt,b=pmat(fn,rough,alpha,.35);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(S+fn+'h.png');t.image.colorspace_settings.name='Non-Color';t.extension='EXTEND';g=ramp(nt,t.outputs[0],.02,.12,0,1)
    nt.links.new(ramp(nt,g,0,1,0,metal),b.inputs['Metallic']);nt.links.new(ramp(nt,g,0,1,rough,mr),b.inputs['Roughness']);bumps(nt,b,[(t.outputs[0],.8,bumpd),(noisen(nt,260,3),.08,.0004)]);return m
GOLD=(226,172,86)
def _gsave(fn,im,g,al):
    a=np.array(im.convert('RGB')).astype('f4');k=(np.array(g).astype('f4')/255)[...,None];a=a*(1-k)+np.array(GOLD,'f4')*k;Image.fromarray(np.dstack([a.clip(0,255).astype(np.uint8),np.array(al)])).save(f'tex/{fn}.png');g.save(f'tex/{fn}h.png')
def decocard(fn,slug,i,w,h,name,no,b_=None,bg=(52,8,16)):
    # yaldızlı art deco program kartı
    im=Image.new('RGB',(w,h),bg);g=Image.new('L',(w,h),0);d=ImageDraw.Draw(g);m=88;bt=190
    im.paste(cropn(slug,i,w-2*m,h-m-bt,b_,.3),(m,m))
    for o,wd in((26,5),(42,2)):
        c=46;x0,y0,x1,y1=o,o,w-o,h-o;d.line([(x0+c,y0),(x1-c,y0),(x1-c,y0+c),(x1,y0+c),(x1,y1-c),(x1-c,y1-c),(x1-c,y1),(x0+c,y1),(x0+c,y1-c),(x0,y1-c),(x0,y0+c),(x0+c,y0+c),(x0+c,y0)],fill=255,width=wd)
    d.rectangle((m-8,m-8,w-m+7,h-bt+7),outline=255,width=3)
    s=84;f=F('InstrumentSerif_400Regular_Italic.ttf',s)
    while f.getlength(name)>w-2*m-20:s-=2;f=F('InstrumentSerif_400Regular_Italic.ttf',s)
    d.text((w//2,h-bt//2-16),name,font=f,fill=255,anchor='mm')
    for k in range(-4,5):d.line([(w//2,h-58),(w//2+k*13,h-58-(26-abs(k)*3))],fill=255,width=2)
    al=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(al).rounded_rectangle((0,0,w*2-1,h*2-1),30,fill=255);_gsave(fn,im,g,al.resize((w,h),Image.LANCZOS))
def ticket(fn,slug,i,name,sira,koltuk,b_=None,bg=(238,224,196),ink=(84,12,24),w=1400,h=600,seed=1):
    # koçanlı tiyatro bileti
    r=np.random.default_rng(seed);im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);g=Image.new('L',(w,h),0);dg=ImageDraw.Draw(g);im.paste(cropn(slug,i,400,h-64,b_,.3),(32,32));X=470;sx=1130
    d.text((X,54),'ZAEE TİYATROSU',font=F('SpaceMono_700Bold.ttf',34),fill=ink,anchor='lm');d.line((X,86,sx-40,86),fill=ink,width=3)
    s=112;f=F('InstrumentSerif_400Regular.ttf',s)
    while f.getlength(name)>sx-X-40:s-=3;f=F('InstrumentSerif_400Regular.ttf',s)
    d.text((X,190),name,font=f,fill=ink,anchor='lm');d.text((X,285),'bordo gecesi, tek perde',font=F('InstrumentSerif_400Regular_Italic.ttf',56),fill=ink,anchor='lm');d.line((X,342,sx-40,342),fill=ink,width=3)
    for k,(a,b) in enumerate((('SIRA',sira),('KOLTUK',koltuk),('TARİH','28.12'))):x=X+k*205;d.text((x,382),a,font=F('SpaceMono_700Bold.ttf',26),fill=ink,anchor='lm');d.text((x,450),b,font=F('SpaceMono_700Bold.ttf',62),fill=ink,anchor='lm')
    l=LOGO.resize((210,int(210*LOGO.height/LOGO.width)),Image.LANCZOS);im.paste(ink,(X,h-78),l.point(lambda v:255-v))
    t=Image.new('L',(h-60,200),0);q=ImageDraw.Draw(t);q.text((t.width//2,60),name[:20],font=F('InstrumentSerif_400Regular.ttf',62),fill=255,anchor='mm');q.text((t.width//2,140),f'No {r.integers(1000,9999)}  {sira}-{koltuk}',font=F('SpaceMono_700Bold.ttf',42),fill=255,anchor='mm');t=t.rotate(90,expand=True);im.paste(ink,(sx+40,30),t)
    al=Image.new('L',(w*2,h*2),255);q=ImageDraw.Draw(al)
    for y in range(24,h,24):q.ellipse((sx*2-7,y*2-7,sx*2+7,y*2+7),fill=0)
    for x,y in((sx,0),(sx,h),(0,0),(w,0),(0,h),(w,h)):q.ellipse((x*2-44,y*2-44,x*2+44,y*2+44),fill=0)
    n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),45);n/=n.std();a=np.array(im).astype('f4')*(1+.02*n)[...,None];im=Image.fromarray(a.clip(0,255).astype(np.uint8));im.putalpha(al.resize((w,h),Image.LANCZOS));im.save(f'tex/{fn}.png')
def card3(n,x,y,w,h,rot,H,m=None,rough=.6,bend=.004,th=.0009,extra=.0006):
    # kıvrımlı kumaşın üstünde duran sert kart: en yüksek noktalara yaslanır
    ra=math.radians(rot);G=[]
    for i in range(15):
        for j in range(15):
            px,py=(i/14-.5)*w,(j/14-.5)*h;X,Y=x+px*math.cos(ra)-py*math.sin(ra),y+px*math.sin(ra)+py*math.cos(ra);G.append((px,py,H(X,Y)))
    A=np.array([(p,q,1) for p,q,_ in G]);z=np.array([g[2] for g in G]);c=np.linalg.lstsq(A,z,rcond=None)[0];off=(z-A@c).max()*.86+extra
    if m is None:m,nt,b=pmat(n,rough,True,.35);bumps(nt,b,[(noisen(nt,260,3),.10,.0005),(noisen(nt,4,3),.2,.003)])
    o=R(0,99);e=grid(n,x,y,w,h,ra,lambda u,t,px,py:c[0]*px+c[1]*py+c[2]+off+bend*((2*u-1)**2*.5+(2*t-1)**2*.5)*(.5+noise.noise(Vector((o,u*1.3,t*1.3)))),m,30,30);q=e.modifiers.new('s','SOLIDIFY');q.thickness=th;q.offset=-1;return e
def blackcut(slug,i,g=.70,lift=.03):
    # siyah ürün silüeti: gölgeler açılır ki kumaş görünsün
    p=cut(slug,i);a=np.array(p);v=a[...,:3].astype('f4')/255;a[...,:3]=np.uint8((v**g*.95+lift).clip(0,1)*255);q=Image.fromarray(a);return q.crop(q.getbbox())
class Chalk:
    # tebeşir çizimi: metre koordinatıyla çalışır, sonuç tek maske
    def __init__(s,w,h,ppm=1700,seed=1):s.w,s.h,s.k=w,h,ppm;s.W,s.H=int(w*ppm),int(h*ppm);s.a=np.zeros((s.H,s.W),'f4');s.r=np.random.default_rng(seed)
    def px(s,x,y):return (x+s.w/2)*s.k,(s.h/2-y)*s.k
    def stroke(s,P,wd=.007,al=.9,wob=.0022,passes=2):
        P=[Vector(p) for p in P]
        for q in range(passes):
            im=np.zeros((s.H,s.W),np.uint8);o=[];ph=s.r.uniform(0,9,4);L=0
            for a,b in zip(P,P[1:]):
                n=max(2,int((b-a).length/.004));d=(b-a).normalized();nn=Vector((-d.y,d.x))
                for t in range(n):
                    p=a+(b-a)*(t/n);L+=.004;e=wob*(math.sin(L*21+ph[0])+.6*math.sin(L*57+ph[1])+.3*math.sin(L*130+ph[2]));o.append(s.px(p.x+nn.x*e,p.y+nn.y*e))
            o.append(s.px(P[-1].x,P[-1].y));cv2.polylines(im,[np.array(o,np.float32).round().astype(np.int32)],False,255,max(2,int(wd*s.k*s.r.uniform(.75,1.05))),cv2.LINE_AA);s.a=np.maximum(s.a,im/255.*al*(1 if q==0 else .75))
    def text(s,t,font,size,x,y,rot=0,al=.9,wght=None,hatch=False,anchor='mm'):
        f=F(font,int(size*s.k),wght) if wght else F(font,int(size*s.k));b=f.getbbox(t);l=Image.new('L',(b[2]-b[0]+60,b[3]-b[1]+60),0);ImageDraw.Draw(l).text((30-b[0],30-b[1]),t,font=f,fill=255);l=l.rotate(rot,expand=True,resample=3);X,Y=s.px(x,y);X=int(X-l.width/2);Y=int(Y-l.height/2);m=np.array(l).astype('f4')/255
        if hatch:
            k=max(3,int(.0065*s.k));e=np.ones((k,k),np.uint8);u=np.uint8(m>.5);ed=u-cv2.erode(u,e);yy,xx=np.mgrid[:m.shape[0],:m.shape[1]].astype('f4');n=cv2.GaussianBlur(s.r.normal(0,1,m.shape).astype('f4'),(0,0),18);n/=n.std();hh=(np.cos((xx+yy*.9)/(.0078*s.k)*2*np.pi/1.35+n*1.1)>-.25)*(.62+.12*n);m=np.maximum(ed*.98,u*hh.clip(0,1))
        s.a[Y:Y+m.shape[0],X:X+m.shape[1]]=np.maximum(s.a[Y:Y+m.shape[0],X:X+m.shape[1]],m*al)
    def around(s,al_,x,y,w,rot,gap=.010,wd=.007):
        h=int(w*al_.height/al_.width*s.k);l=al_.resize((int(w*s.k),h));pad=int(.05*s.k);c=Image.new('L',(l.width+2*pad,l.height+2*pad),0);c.paste(l,(pad,pad));c=c.rotate(rot,expand=True);u=np.uint8(np.array(c)>120)*255
        E=lambda v:cv2.dilate(u,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(v*s.k)*2+1,)*2));u2=cv2.GaussianBlur(E(gap),(0,0),.006*s.k);cs,_=cv2.findContours(np.uint8(u2>127),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);X,Y=s.px(x,y);X-=c.width/2;Y-=c.height/2
        q=max(cs,key=cv2.contourArea)[::14,0];P=[((X+a)/s.k-s.w/2,s.h/2-(Y+b)/s.k) for a,b in q];s.stroke(P+P[:4],wd,.92,.0010)
    def save(s,fn):
        d=cv2.GaussianBlur(s.a,(0,0),.010*s.k)*.16;n=cv2.GaussianBlur(s.r.normal(0,1,(s.H//8,s.W//8)).astype('f4'),(0,0),9);n=cv2.resize(n/n.std(),(s.W,s.H));o=np.clip(s.a*(.88+.10*n)+d*(1+.4*n),0,1);Image.fromarray(np.uint8(o*255)).save(f'tex/{fn}.png')
def asphalt(chalk,w,h,col=(.034,.034,.036)):
    # iri taneli asfalt; tebeşir yalnız tanelerin tepesine tutunur
    m,nt,b=mat('asfalt');N=nt.nodes;c=N.new('ShaderNodeTexCoord')
    def vor(sc_,f='F1'):v=N.new('ShaderNodeTexVoronoi');v.feature=f;v.inputs['Scale'].default_value=sc_;nt.links.new(c.outputs['Object'],v.inputs['Vector']);return v
    v=vor(290);h1=ramp(nt,v.outputs['Distance'],.05,.62,1,0);sp=N.new('ShaderNodeSeparateColor');nt.links.new(v.outputs['Color'],sp.inputs[0]);g=mixc(nt,ramp(nt,sp.outputs[0],.55,1,0,1),col,tuple(k*4.2 for k in col));g=mixc(nt,ramp(nt,sp.outputs[1],.86,.90,0,.7),g,(.26,.245,.22));g=mixc(nt,ramp(nt,h1,.15,.6,1,0),g,(.010,.010,.011));g=mixc(nt,ramp(nt,noisen(nt,2.4,8,1,1,.62),.35,.68,0,.45),g,(.085,.082,.078))
    e=vor(1.15,'DISTANCE_TO_EDGE');wn=N.new('ShaderNodeTexNoise');wn.inputs['Scale'].default_value=6;wn.inputs['Detail'].default_value=8;nt.links.new(c.outputs['Object'],wn.inputs['Vector']);ad=N.new('ShaderNodeVectorMath');ad.operation='MULTIPLY_ADD';nt.links.new(wn.outputs[1],ad.inputs[0]);ad.inputs[1].default_value=(.20,.20,0);nt.links.new(c.outputs['Object'],ad.inputs[2]);nt.links.new(ad.outputs[0],e.inputs['Vector']);cr=ramp(nt,e.outputs[0],.0012,.0055,0,1);g=mixc(nt,cr,(.006,.006,.006),g)
    mp=N.new('ShaderNodeMapping');mp.vector_type='TEXTURE';mp.inputs['Location'].default_value=(-w/2,-h/2,0);mp.inputs['Scale'].default_value=(w,h,1);nt.links.new(c.outputs['Object'],mp.inputs['Vector']);t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(S+chalk+'.png');t.image.colorspace_settings.name='Non-Color';t.extension='CLIP';nt.links.new(mp.outputs[0],t.inputs[0])
    th=N.new('ShaderNodeMath');th.operation='MULTIPLY_ADD';nt.links.new(t.outputs[0],th.inputs[0]);th.inputs[1].default_value=1.12;nt.links.new(h1,th.inputs[2]);k=ramp(nt,th.outputs[0],.74,1.12,0,1);z=N.new('ShaderNodeMath');z.operation='MULTIPLY';nt.links.new(k,z.inputs[0]);nt.links.new(ramp(nt,t.outputs[0],.02,.35,0,1),z.inputs[1]);g=mixc(nt,z.outputs[0],g,(.80,.79,.76))
    nt.links.new(g,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.86;b.inputs['Specular IOR Level'].default_value=.25;bumps(nt,b,[(h1,.7,.0015),(noisen(nt,600,3),.3,.0006),(cr,.8,.004),(noisen(nt,3,3),.3,.01)]);return m
def pebble(x,y,r,col,z=0):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1,location=(x,y,z+r*.42));o=bpy.context.object;s=R(0,99)
    for v in o.data.vertices:v.co*=1+.22*noise.noise(v.co*1.1+Vector((s,0,0)))+.03*noise.noise(v.co*5)
    o.scale=(r*R(.95,1.25),r*R(.75,1),r*.55);o.rotation_euler=(0,0,R(0,6));m=simple('tas',col,.75);nt=m.node_tree;b=nt.nodes['Principled BSDF'];nt.links.new(mixc(nt,ramp(nt,noisen(nt,3,8),.35,.65,0,1),col,tuple(c*.55 for c in col)),b.inputs['Base Color']);bumps(nt,b,[(noisen(nt,14,6),.4,.02)]);o.data.materials.append(m);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));return o
def kraft(seed=0,col=(.36,.215,.115)):
    # oluklu mukavva: lif, dalga çizgisi, sürtünme izi
    m,nt,b=mat('koli');k=1+.10*math.sin(seed*2.3);c=tuple(v*k for v in col);q=mixc(nt,ramp(nt,noisen(nt,4+seed*.13,9,1,1,.65),.32,.70,0,1),tuple(v*.86 for v in c),tuple(v*1.12 for v in c));q=mixc(nt,ramp(nt,noisen(nt,90,6,.35,3,.7),.60,.74,0,.40),q,tuple(v*.62 for v in c));q=mixc(nt,ramp(nt,noisen(nt,9.3,10,1,.6,.72),.63,.69,0,.55),q,(.52,.37,.24))
    nt.links.new(q,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.82;b.inputs['Specular IOR Level'].default_value=.2;t=nt.nodes.new('ShaderNodeTexWave');t.inputs['Scale'].default_value=42;t.inputs['Distortion'].default_value=.3;co=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(co.outputs['Object'],t.inputs['Vector']);bumps(nt,b,[(t.outputs[0],.09,.0007),(noisen(nt,3.2,4),.4,.006),(noisen(nt,240,3),.10,.0004)]);return m
def koli(x0,x1,y0,y1,z,seed,flap=None):
    # ön yüzü hafif şişmiş, köşeleri ezik koli; flap: 'x' ya da 'y' yönünde kapak birleşimi
    K=kraft(seed);w,h=x1-x0,y1-y0;box(x0+.002,x1-.002,y0+.002,y1-.002,z-.32,z-.004,K,.004)
    def zf(u,t,px,py):
        e=min(u*w,(1-u)*w,t*h,(1-t)*h);q=z+.0045*math.sin(math.pi*u)*math.sin(math.pi*t)-.0045*max(0,1-e/.006)**2+.0016*noise.noise(Vector((px*6+seed,py*6,0)))
        for a,c in((0,0),(1,0),(0,1),(1,1)):q-=.007*(.5+.5*math.sin(seed*3+a*2+c*5))*max(0,1-math.hypot((u-a)*w,(t-c)*h)/.030)
        if flap:
            d=abs((px if flap=='y' else py)-.002);q-=.0045*max(0,1-d/.0035)
        return q
    grid('yuz',(x0+x1)/2,(y0+y1)/2,w,h,0,zf,K,150,150)
    return lambda X,Y:zf((X-x0)/w,(Y-y0)/h,X-(x0+x1)/2,Y-(y0+y1)/2) if x0<=X<=x1 and y0<=Y<=y1 else z-.004
def on(n,x,y,w,h,rot,H,dz=.0006,rough=.5,sp=.4,cor=(0,0,0,0),alpha=True,m=None,wr=.0005):
    # yüzeye yapışan kâğıt/etiket/baskı
    ra=math.radians(rot);o=R(0,99)
    if m is None:m,nt,b=pmat(n,rough,alpha,sp);bumps(nt,b,[(noisen(nt,26,3),.10,.0012),(noisen(nt,300,3),.06,.0003)])
    def zf(u,t,px,py):
        q=H(x+px*math.cos(ra)-py*math.sin(ra),y+px*math.sin(ra)+py*math.cos(ra))+dz+wr*(1+noise.noise(Vector((px*30+o,py*30,0))))
        for (a,c),k in zip(((0,1),(1,1),(0,0),(1,0)),cor):
            if k:q+=k*max(0,1-math.hypot((u-a)*w,(t-c)*h)/(.30*min(w,h)))**1.7
        return q
    return grid(n,x,y,w,h,ra,zf,m,60,60)
def ptapetex(fn,L_,w=150,seed=1,ppm=2600,W_=.052):
    # ZAEE baskılı kahverengi ambalaj bandı
    H_=int(W_*ppm);W=int(L_*ppm);r=np.random.default_rng(seed);im=Image.new('RGB',(W,H_),(176,124,70));l=LOGO.resize((int(H_*1.15),int(H_*1.15*LOGO.height/LOGO.width)),Image.LANCZOS);x=int(r.integers(-60,10));p=int(H_*1.9)
    while x<W:im.paste((66,38,18),(x,(H_-l.height)//2),l.point(lambda v:int((255-v)*.92)));x+=p
    a=np.array(im).astype('f4');n=cv2.GaussianBlur(r.normal(0,1,(H_,W)).astype('f4'),(0,0),sigmaX=16,sigmaY=5);n/=n.std();a*=(1+.035*n)[...,None];al=np.full((H_,W),242,np.uint8)
    for s in(0,1):
        e=np.abs(((np.arange(H_)/9)%1)-.5)*14
        for y in range(H_):k=int(e[y])+1;al[y,:k]=0 if s==0 else al[y,:k];al[y,W-k:]=0 if s else al[y,W-k:]
    Image.fromarray(np.dstack([a.clip(0,255).astype(np.uint8),al])).save(f'tex/{fn}.png')
def ptape(fn,x,y,L_,rot,H,dz=.0012,W_=.052):
    ptapetex(fn,L_,seed=len(fn)+int(L_*100),W_=W_);m,nt,b=pmat(fn,.16,True,.55);b.inputs['Coat Weight'].default_value=.4;b.inputs['Coat Roughness'].default_value=.10;bumps(nt,b,[(ramp(nt,noisen(nt,20,4,1,3.2,.6),.45,.6,0,1),.35,.0014),(noisen(nt,120,2),.12,.0005)]);ra=math.radians(rot)
    return grid(fn,x,y,L_,W_,ra,lambda u,t,px,py:H(x+px*math.cos(ra)-py*math.sin(ra),y+px*math.sin(ra)+py*math.cos(ra))+dz,m,140,10)
def cargo(fn,slug,i,name,code,w=900,h=1200,b_=None,bg=(247,246,242),acc=(18,18,20),kind=0,seed=1,to='ALICI: SEN'):
    # kargo etiketi: renkli ürün fotoğrafı, barkod, alanlar
    r=np.random.default_rng(seed);im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);M=F('SpaceMono_700Bold.ttf',30);A=lambda s:F('Anton_400Regular.ttf',s);ph=int(h*.60);m=34
    d.rectangle((0,0,w,112),fill=acc);l=LOGO.resize((250,int(250*LOGO.height/LOGO.width)),Image.LANCZOS);im.paste(bg,(m,(112-l.height)//2),l.point(lambda v:255-v));d.text((w-m,56),['KARGO','ÖNCELİKLİ','DEPO 15'][kind],font=A(62),fill=bg,anchor='rm')
    im.paste(cropn(slug,i,w-2*m,ph,b_,.35),(m,112+m));y=112+m+ph+18;s=104;f=A(s)
    while f.getlength(name)>w-2*m:s-=3;f=A(s)
    d.text((m,y+52),name,font=f,fill=(18,18,20),anchor='lm');y+=112;d.line((m,y,w-m,y),fill=(18,18,20),width=4)
    d.text((m,y+30),to,font=M,fill=(18,18,20),anchor='lm');d.text((m,y+70),code,font=M,fill=(18,18,20),anchor='lm');d.text((m,y+110),'28.12.2026',font=M,fill=(18,18,20),anchor='lm')
    x=w//2+10
    while x<w-m-8:k=int(r.integers(2,10));d.rectangle((x,y+16,x+k,h-m),fill=(18,18,20));x+=k+int(r.integers(3,10))
    al=Image.new('L',(w,h),0);ImageDraw.Draw(al).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.putalpha(al);im.save(f'tex/{fn}.png')
def inkprint(fn,im,seed=1,al=.88):
    # mukavvaya basılmış mürekkep (L maske): mürekkep yer yer tutmaz
    m=np.array(im).astype('f4')/255;h,w=m.shape;r=np.random.default_rng(seed);n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),1.6);n/=n.std();n2=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),sigmaX=30,sigmaY=3);n2/=n2.std();a=m*np.clip(al-.10*(n>1.5)-.10*(n2>1.4)+.03*n2,0,1);Image.fromarray(np.dstack([np.full((h,w,3),(22,17,14),np.uint8),(a*255).clip(0,255).astype(np.uint8)])).save(f'tex/{fn}.png')
def tiles(L,n='fayans',rough=.10,bump_=True):
    # L: (x,y,kenar,(r,g,b),kalınlık) tek tek döşenmiş sırlı karolar; hepsi hafif farklı eğimde
    V=[];Fc=[];C=[]
    for x,y,s,c,t in L:
        k=len(V);h=s/2;b=min(.0022,s*.06);ax,ay=random.gauss(0,.0045),random.gauss(0,.0045);dz=R(-.0004,.0004)
        for q,z in((h,0),(h,t-b),(h-b*.35,t-b*.3),(h-b*1.1,t)):
            for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)):V.append((x+sx*q,y+sy*q,z+dz+(sx*q*ax+sy*q*ay if z else 0)))
        for r in range(3):
            for i in range(4):j=(i+1)%4;Fc.append((k+r*4+i,k+r*4+j,k+r*4+4+j,k+r*4+4+i));C.append(c)
        Fc.append((k+12,k+13,k+14,k+15));C.append(c)
    m,nt,bs=mat(n);bs.inputs['Roughness'].default_value=rough;bs.inputs['Coat Weight'].default_value=.6;bs.inputs['Coat Roughness'].default_value=.03;a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='Renk';d=ramp(nt,noisen(nt,7,8,1,1,.65),.55,.80,0,.10);nt.links.new(mixc(nt,d,a.outputs['Color'],(.52,.47,.38)),bs.inputs['Base Color']);nt.links.new(ramp(nt,noisen(nt,9,6),.45,.8,rough,rough+.16),bs.inputs['Roughness']);bumps(nt,bs,[(noisen(nt,14,2),.10,.0016)])
    me=bpy.data.meshes.new(n);me.from_pydata(V,[],Fc);at=me.attributes.new('Renk','FLOAT_COLOR','FACE');at.data.foreach_set('color',[v for c in C for v in(*c,1)]);o=bpy.data.objects.new(n,me);me.materials.append(m);sc.collection.objects.link(o);return o
def palm(d,hx,hy,ang,L_=.9,h=1.0,n=34,seed=1):
    # palmiye dalı gölgesi: uç noktası (hx,hy) civarına düşer
    r=random.Random(seed);d=Vector(d).normalized();k=h/-d.z;m=simple('palm',(0,0,0),1);V=[];Fc=[];P=[]
    for i in range(n+1):t=i/n;a=ang-.75*t*t;P.append((P[-1][0]+math.cos(a)*L_/n,P[-1][1]+math.sin(a)*L_/n) if P else (0,0))
    ox,oy=hx-d.x*k,hy-d.y*k
    def q(p,b,w):
        dx,dy=b[0]-p[0],b[1]-p[1];l=math.hypot(dx,dy) or 1;nx,ny=-dy/l*w,dx/l*w;c=((p[0]*.55+b[0]*.45),(p[1]*.55+b[1]*.45));j=len(V);z=h+r.uniform(-.05,.05);V.extend([(ox+a,oy+e,z) for a,e in((p[0],p[1]),(c[0]+nx,c[1]+ny),b,(c[0]-nx,c[1]-ny))]);Fc.append((j,j+1,j+2,j+3))
    for i in range(n):q(P[i],P[i+1],.006)
    for i in range(3,n+1):
        t=i/n;a=ang-1.5*t*t*.5;l=.36*L_*(math.sin(math.pi*min(1,.18+t*.82))**.6+.12)
        for s in(-1,1):b=a+s*(1.05-.55*t)+r.uniform(-.09,.09);q(P[i],(P[i][0]+math.cos(b)*l,P[i][1]+math.sin(b)*l),.0105*L_)
    o=obj('palm',V,Fc,m,smooth=False)
    for v in('camera','diffuse','glossy','transmission'):setattr(o,'visible_'+v,False)
def postcard(fn,slug,i,w,h,name,hello,b_=None,ink=(255,255,255),font='CaveatBrush.ttf',seed=1):
    # tırtıklı kenarlı, renkleri hafif solmuş tatil kartpostalı
    r=np.random.default_rng(seed);im=Image.new('RGB',(w,h),(248,244,234));m=int(w*.045);bt=int(w*.13);p=cropn(slug,i,w-2*m,h-m-bt,b_,.35).convert('RGB');a=np.array(p).astype('f4');a=a*np.array([1.0,.985,.94])+np.array([6,5,8]);p=Image.fromarray(a.clip(0,255).astype(np.uint8))
    im.paste(p,(m,m));d=ImageDraw.Draw(im);d.text((m+4,h-bt//2-2),name,font=F('SpaceMono_700Bold.ttf',int(w*.046)),fill=(20,62,120),anchor='lm');s=int(w*.075);d.text((w-m-4,h-bt//2-4),hello,font=F(font,s),fill=ink,anchor='rm')
    al=np.zeros((h,w),'f4')+1;yy,xx=np.mgrid[:h,:w];q=int(w*.011);al[(xx<q*(.4+.6*abs(np.sin(yy/9.)))) | (w-1-xx<q*(.4+.6*abs(np.sin(yy/9.+1)))) | (yy<q*(.4+.6*abs(np.sin(xx/9.)))) | (h-1-yy<q*(.4+.6*abs(np.sin(xx/9.+2))))]=0
    im.putalpha(Image.fromarray(np.uint8(cv2.GaussianBlur(al,(0,0),.8)*255)));im.save(f'tex/{fn}.png')
def peg(x,y,rot=0,z=.012,col=(.62,.42,.22)):
    # ahşap mandal
    m=simple('mandal',col,.6);nt=m.node_tree;b=nt.nodes['Principled BSDF'];nt.links.new(mixc(nt,ramp(nt,noisen(nt,60,5,6,.5),.3,.7,0,1),col,tuple(c*.6 for c in col)),b.inputs['Base Color']);P=[]
    for s in(-1,1):o=box(x+s*.0042-.0036,x+s*.0042+.0036,y-.034,y+.034,z,z+.009,m,.0012);P.append(o)
    st=simple('yay',(.7,.7,.72),.25,1)
    for k in range(3):P.append(torus(x,y+.004,z+.002+k*.0035,.0042,.0009,st))
    return P
def droplets(n,x0,x1,y0,y1,hf,seed=1):
    r=random.Random(seed);m,nt,b=mat('damla');b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.33;b.inputs['Roughness'].default_value=0
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=20,ring_count=12,location=(0,0,-9));s=bpy.context.object;s.data.materials.append(m);s.data.polygons.foreach_set('use_smooth',[True]*len(s.data.polygons))
    for _ in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1);q=min(.0062,.0011*math.exp(abs(r.gauss(0,.75))));o=bpy.data.objects.new('d',s.data);o.scale=(q*r.uniform(.85,1.1),q*r.uniform(.95,1.45),q*.5);o.location=(x,y,hf);sc.collection.objects.link(o)
