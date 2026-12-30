# Tasarım atölyesi masası: kesim matı, kalem, keçeli, cetvel, mezura, makara, kumaş. gercek.py üstüne kurulur.
from gercek import *
P3=lambda x,y,z=0:Vector((x,y,z))
def yerles(obs,x,y,z,rot,tilt=0):
    from mathutils import Matrix
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')
    for o in obs:o.matrix_world=M@o.matrix_world
def boru(P,m,seg=40,smooth=True):
    # x ekseni boyunca dönel gövde: P=[(x,yarıçap)]
    v=[];f=[]
    for x,r in P:
        for k in range(seg):a=2*math.pi*(k+.5)/seg;v.append((x,r*math.cos(a),r*math.sin(a)))
    for i in range(len(P)-1):
        for k in range(seg):q=(k+1)%seg;f.append((i*seg+k,(i+1)*seg+k,(i+1)*seg+q,i*seg+q))
    f.append(tuple(range(seg)));f.append(tuple(range((len(P)-1)*seg,len(P)*seg))[::-1]);return obj('boru',v,f,m,smooth=smooth)
def kursun(x,y,rot,col=(.02,.05,.13),z=0,L=.165,uc=None):
    r=.0037;b=boru([(0,r),(L,r)],simple('kb%f'%x,col,.28,0,Coat_Weight=.6),6,False)
    m,nt,bs=mat('ahsap');nt.links.new(mixc(nt,ramp(nt,noisen(nt,260,4,.15,1),.3,.7,0,1),(.62,.40,.22),(.74,.52,.32)),bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.75
    w=boru([(L,r*.98),(L+.0165,.0011)],m,30);g=boru([(L+.0165,.0011),(L+.0218,.00018)],(simple('uc%f%f'%(x,y),uc,.6,0) if uc else simple('grafit',(.035,.035,.04),.38,.3)),20);d=boru([(-.0035,r*.8),(-.0025,r*1.0),(0,r*1.02)],simple('uc',(.75,.72,.66),.4),30)
    yerles([b,w,g,d],x,y,z+r*.9,rot);return b
def keceli3(x,y,rot,col,z=0,kapak=True):
    gv=simple('govde%f'%x,(.80,.80,.79),.32,0,Coat_Weight=.3);c=simple('kap%f'%x,tuple(col),.30,0,Coat_Weight=.4);r=.0078
    L=[boru([(0,r*.8),(.001,r*.97),(.004,r),(.088,r),(.089,r*.96)],gv,48),boru([(.0895,r*.98),(.0905,r*1.05),(.128,r*1.03),(.134,r*.95),(.1355,r*.6)],c,48),boru([(-.0012,r*.55),(.0002,r*.8)],c,40),boru([(.020,r*1.004),(.034,r*1.004)],c,48)]
    yerles(L,x,y,z+r,rot)
def cetvel(x,y,rot,L_=.31,w=.030,z=0):
    P=6000;im=Image.new('RGB',(int(L_*P),int(w*P)),(196,198,200));a=np.array(im).astype('f4');r=np.random.default_rng(3);a+=cv2.GaussianBlur(r.normal(0,1,a.shape[:2]).astype('f4'),(0,0),sigmaX=30,sigmaY=.7)[...,None]*60;im=Image.fromarray(a.clip(0,255).astype(np.uint8));d=ImageDraw.Draw(im);f=F('Jost.ttf',30,500)
    for i in range(301):
        X=int((.005+i*.001)*P);h=(.0082 if i%10==0 else .0062 if i%5==0 else .0042)*P;d.line((X,0,X,h),fill=(18,18,20),width=1 if i%10 else 2)
        if i%10==0 and i<300:d.text((X+6,h-6),str(i//10),font=f,fill=(18,18,20))
    im.save(f'tex/{ON}cetvel.png');m,nt,b=pmat(ON+'cetvel',.30,False,.5);b.inputs['Metallic'].default_value=.9;e=grid('cetvel',0,0,L_,w,0,lambda u,t,px,py:.0009,m,4,4);q=e.modifiers.new('s','SOLIDIFY');q.thickness=.0009;q.offset=-1;yerles([e],x,y,z+.0002,rot);return e
def mezura(P,col=(236,190,40),w=.015,z=.0012,bas=0,son=.0):
    # masada kıvrılan terzi mezurası: P merkez çizgisi (x,y,yükseklik)
    P=np.array(P,'f4');n=260;t=np.linspace(0,len(P)-1,n)
    def cr(t):
        i=int(min(t,len(P)-1.0001));u=t-i;p=[P[max(0,min(len(P)-1,i+k))] for k in(-1,0,1,2)];return .5*(2*p[1]+(p[2]-p[0])*u+(2*p[0]-5*p[1]+4*p[2]-p[3])*u*u+(3*p[1]-p[0]-3*p[2]+p[3])*u**3)
    Q=np.array([cr(v) for v in t]);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q[:,:2],axis=0),axis=1))];L_=s[-1];pp=5000;im=Image.new('RGB',(int(L_*pp),int(w*pp)),col);d=ImageDraw.Draw(im);f=F('Jost.ttf',40,600);H_=im.height
    for i in range(int(L_*1000)):
        X=int(i*pp/1000);h=(.0075 if i%10==0 else .0045 if i%5==0 else .003)*pp;d.line((X,0,X,h),fill=(20,18,16),width=2);d.line((X,H_-h*.5,X,H_),fill=(20,18,16),width=2)
        if i%10==0:
            k=bas+i//10;d.text((X+7,H_*.50),str(k),font=f,fill=(170,24,20) if k%10==0 else (20,18,16),anchor='lm')
    im.save(f'tex/{ON}mez.png');m,nt,b=pmat(ON+'mez',.42,False,.4);bumps(nt,b,[(noisen(nt,900,2),.15,.0002)]);T=np.gradient(Q[:,:2],axis=0);T/=np.linalg.norm(T,axis=1)[:,None];v=[];uv=[];K=6
    for i in range(n):
        for j in range(K+1):o=(j/K-.5)*w;v.append((Q[i,0]-T[i,1]*o,Q[i,1]+T[i,0]*o,z+Q[i,2]+.0012*(1-(2*j/K-1)**2)*0));uv.append((s[i]/L_,j/K))
    e=obj('mez',v,[(i*(K+1)+j,(i+1)*(K+1)+j,(i+1)*(K+1)+j+1,i*(K+1)+j+1) for i in range(n-1) for j in range(K)],m,uv);q=e.modifiers.new('s','SOLIDIFY');q.thickness=.0005;q.offset=0;return e
def makara(x,y,col,rot=0,yatik=False,z=0,H=.052,R0=.0135):
    pl=simple('mk%f%f'%(x,y),(.86,.84,.78),.4);m,nt,b=mat('ip%f%f'%(x,y));b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=.55;b.inputs['Sheen Weight'].default_value=.4
    P=[];n=150
    for i in range(n+1):
        u=i/n;P.append((H*(.09+.82*u),R0*(1+.05*math.sin(u*math.pi))+.00022*math.sin(u*n*1.9)+R(-.00006,.00006)))
    L=[boru(P,m,90),boru([(0,R0*1.06),(.0008,R0*1.13),(.0035,R0*1.13),(.0045,R0*.9)],pl,60),boru([(H-.0045,R0*.9),(H-.0035,R0*1.13),(H-.0008,R0*1.13),(H,R0*1.06)],pl,60),boru([(-.0004,.004),(H+.0004,.004)],simple('delik',(.02,.02,.02),.9),24)]
    if yatik:yerles(L,x,y,z+R0*1.13,rot)
    else:
        from mathutils import Matrix
        M=Matrix.Translation((x,y,z))@Matrix.Rotation(-math.pi/2,4,'Y')
        for o in L:o.matrix_world=M@o.matrix_world
def igne(x,y,rot,col,z=0):
    L=[boru([(0,.00032),(.030,.00032),(.034,.00004)],simple('ig',(.8,.8,.82),.2,1),10)];bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.0024);o=bpy.context.object;o.data.materials.append(simple('ib%f'%x,col,.15,0,Coat_Weight=1));o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));L.append(o);yerles(L,x,y,z+.0022,rot,0)
def kesimmati(x,y,w,h,rot,z=.0008,col=(26,74,62)):
    P=3000;W,H=int(w*P),int(h*P);im=Image.new('RGB',(W,H),col);a=np.array(im).astype('f4');r=np.random.default_rng(8);a+=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype('f4'),(0,0),1.)[...,None]*5+cv2.resize(cv2.GaussianBlur(r.normal(0,1,(H//20,W//20)).astype('f4'),(0,0),6),(W,H))[...,None]*50;im=Image.fromarray(a.clip(0,255).astype(np.uint8));d=ImageDraw.Draw(im);c=(150,186,160);p=int(.015*P);f=F('Jost.ttf',26,500);n=int((w-.03)*100);k=int((h-.03)*100)
    for i in range(n+1):d.line((p+i*P//100,p,p+i*P//100,p+k*P//100),fill=c if i%5==0 else (62,112,94),width=3 if i%5==0 else 1);d.text((p+i*P//100,p//2),str(i),font=f,fill=c,anchor='mm')
    for j in range(k+1):d.line((p,p+j*P//100,p+n*P//100,p+j*P//100),fill=c if j%5==0 else (62,112,94),width=3 if j%5==0 else 1);d.text((p//2,p+j*P//100),str(j),font=f,fill=c,anchor='mm')
    for q in range(46):
        X,Y=r.uniform(0,W),r.uniform(0,H);an=r.normal(math.pi/2*(q%2),.12);l=r.uniform(80,900);v=int(r.integers(-16,14));d.line((X,Y,X+l*math.cos(an),Y+l*math.sin(an)),fill=tuple(max(0,s+v) for s in(44,92,78)),width=1)
    im.save(f'tex/{ON}mat.png');m,nt,b=pmat(ON+'mat',.62,False,.35);bumps(nt,b,[(noisen(nt,1400,2),.22,.0002)]);e=grid('mat',x,y,w,h,math.radians(rot),lambda u,t,px,py:z+.0022,m,6,6);q=e.modifiers.new('s','SOLIDIFY');q.thickness=.0026;q.offset=-1;q2=e.modifiers.new('b','BEVEL');q2.width=.0005;return z+.0022
def orgu(fn,slug,i,bx,x,y,w,h,rot,z):
    # gerçek ürün dokusundan kumaş numunesi, zikzak kesimli
    a=getb(slug,i);W,H=a.size;a=a.crop((int(bx[0]*W),int(bx[1]*H),int(bx[2]*W),int(bx[3]*H)));P=int(w*9000);a=a.resize((P,int(P*h/w)),Image.LANCZOS);zz=int(P*.035);m=Image.new('L',a.size,0);d=ImageDraw.Draw(m);X,Y=a.size;pts=[];n=X//zz;k=Y//zz
    pts+=[(i_*X/n,0 if i_%2 else zz*.55) for i_ in range(n+1)]+[(X if j%2 else X-zz*.55,j*Y/k) for j in range(k+1)]+[(X-i_*X/n,Y if i_%2 else Y-zz*.55) for i_ in range(n+1)]+[(0 if j%2 else zz*.55,Y-j*Y/k) for j in range(k+1)];d.polygon(pts,fill=255);a.putalpha(m.filter(ImageFilter.GaussianBlur(1)));fn=ON+fn;a.save(f'tex/{fn}.png');cloth(fn,x,y,w,h,rot,z,.003,60)
def kagit(fn,x,y,w,h,rot,z,kiv=(0,0,0,0),dalga=.0006):
    e=sheet3(fn,x,y,w,h,rot,z,kiv,dalga,.62,False,sp=.25,thick=.00025,nx=130,ny=150);q=e.modifiers.new('k','EDGE_SPLIT');q.split_angle=math.radians(40);return e
def _shoot_only(loc,look,fov,roll,exp,f):
    # yalnız fotoğraf katmanı yeniden çekilecekse: ışıklı çekim 1 örnekle geçici dosyaya
    G=shoot.__globals__;o,s=G['OUT'],G['SPP'];w_,h_=G['W0'],G['H0'];G['OUT'],G['SPP'],G['W0'],G['H0']='v4/_bos.png',1,36,45;shoot(loc,look,fov,roll=roll,exp=exp,fstop=f);G['OUT'],G['SPP'],G['W0'],G['H0']=o,s,w_,h_;sc.render.resolution_x=w_;sc.render.resolution_y=h_
def cek2(e,urun,loc,look,fov,roll=0,exp=0,f=9):
    # 1) masa ışıkla  2) yalnız gerçek ürün parçası, ışıksız ve orijinal renk
    s=sc.render.image_settings;s.file_format='PNG';s.color_depth='16'
    if os.environ.get('FOTO'):_shoot_only(loc,look,fov,roll,exp,f)
    else:shoot(loc,look,fov,roll=roll,exp=exp,fstop=f)
    ho=bpy.data.materials.new('ho');ho.use_nodes=True;n=ho.node_tree;n.nodes.clear();o=n.nodes.new('ShaderNodeOutputMaterial');h=n.nodes.new('ShaderNodeHoldout');n.links.new(h.outputs[0],o.inputs[0])
    for ob in sc.objects:
        if ob.type in('MESH','CURVE') and ob is not e:ob.data.materials.clear();ob.data.materials.append(ho)
    nt=e.data.materials[0].node_tree;em=nt.nodes.new('ShaderNodeEmission');nt.links.new(em.outputs[0],[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0].inputs[0])
    a=Image.open(f'tex/{urun}.png').getchannel('A');Image.merge('RGB',(a,a,a)).save(f'tex/{urun}m.png')
    v=sc.view_settings;v.look='None';v.view_transform='Standard';v.exposure=0;v.gamma=1;sc.render.film_transparent=True;s.color_mode='RGBA';y=sc.cycles;sc.camera.data.dof.use_dof=False;y.use_denoising=False;y.use_adaptive_sampling=False;y.samples=max(24,SPP);y.pixel_filter_type='BLACKMAN_HARRIS';y.filter_width=1.1;y.max_bounces=0
    for ek,dos in(('-foto',urun[:-1]),('-maske',urun+'m')):
        t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{os.getcwd()}/tex/{dos}.png');t.interpolation='Cubic';t.extension='EXTEND';nt.links.new(t.outputs[0],em.inputs[0]);sc.render.filepath=OUT.replace('.png',ek+'.png');bpy.ops.render.render(write_still=True)

def tebesir(x,y,rot,col,z=0,L=.055,r=.0052):
    m,nt,b=mat('tb%f'%x);b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=.95;b.inputs['Specular IOR Level'].default_value=.1;bumps(nt,b,[(noisen(nt,500,4),.5,.0006)]);yerles([boru([(0,r*.86),(.0006,r*.97),(.002,r),(L-.004,r),(L-.001,r*.9),(L,r*.6)],m,40)],x,y,z+r,rot)
def kase(x,y,z,r=.036,h=.012,col=(.80,.79,.76)):
    m=simple('kase',col,.18,0,Coat_Weight=.8);t=.0016;lathe([(0,0),(r*.80,0),(r*.92,.002),(r,h),(r-t*.5,h+.0006),(r-t,h),(r*.92-t,.0035),(r*.8,.0022),(0,.0022)],x,y,z,m)
def cimbiz(x,y,rot,z=0,L=.115):
    m=simple('cimb',(.62,.63,.65),.24,1);o=[]
    for s in(-1,1):
        v=[];f=[];n=40
        for i in range(n+1):
            u=i/n;w_=.0044*(1-u**3*.88);yy=s*(.0002+.0050*math.sin(min(1,u*1.12)*math.pi)**.8*(1-u*.35));X=u*L
            for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):v.append((X,yy+b*.00045,a*w_))
        for i in range(n):
            for k in range(4):q=(k+1)%4;f.append((i*4+k,i*4+q,(i+1)*4+q,(i+1)*4+k))
        f+=[(0,1,2,3),(n*4+3,n*4+2,n*4+1,n*4)];o.append(obj('cimb',v,f,m,smooth=False))
    from mathutils import Matrix
    for q in o:q.matrix_world=Matrix.Rotation(math.radians(76),4,'X')@q.matrix_world
    yerles(o,x,y,z+.0052,rot)
def tasdok(cx,cy,n,s,z,r=(.0011,.0017),k=(0,0,0,1)):
    for i in range(n):stone(random.gauss(cx,s),random.gauss(cy,s),z,R(*r),random.choice(k),.25)

def makas(x,y,rot,z=0,ac=16,L=.125,sap=(.012,.012,.013)):
    # terzi makası: iki ağız, vida, siyah saplar
    cel=simple('celik',(.66,.67,.69),.20,1);s_=simple('sap',sap,.30,0,Coat_Weight=.5);from mathutils import Matrix;T=[]
    for s in(-1,1):
        A=[(0,-.0085),(L*.25,-.0095),(L*.7,-.0062),(L,-.0004),(L,0),(0,.0022),(-.030,.0075),(-.034,-.0035)];n=len(A);z0=.0036+(s+1)*.0012;z1=z0+.0021
        v=[(a,b*s,z0) for a,b in A]+[(a,b*s*(.80 if 0<i<4 else 1),z1) for i,(a,b) in enumerate(A)];f=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        o=obj('agiz',v,f,cel);q=o.modifiers.new('b','BEVEL');q.width=.00035
        k=1.16 if s>0 else 1;cy=.0205*k;P=[Vector((-.026,.0020,z0+.001)),Vector((-.040,.0045,z0+.001))]
        h1=strand([Vector((-.022,-.001,z0+.0012)),Vector((-.036,.004,z0+.0012)),Vector((-.047,.009,z0+.0015))],.0050,s_)
        cu=bpy.data.curves.new('sap','CURVE');cu.dimensions='3D';cu.bevel_depth=.0046;cu.bevel_resolution=6;sp=cu.splines.new('BEZIER');E=[(-.044,.006),(-.060,.026*k),(-.090*k,.030*k),(-.104*k,.017*k),(-.092*k,.003),(-.064,-.0015)];sp.bezier_points.add(len(E)-1)
        for p,(a,b) in zip(sp.bezier_points,E):p.co=(a,b,z0+.0016);p.handle_left_type=p.handle_right_type='AUTO'
        sp.use_cyclic_u=True;cu.materials.append(s_);h2=bpy.data.objects.new('sap',cu);sc.collection.objects.link(h2)
        R_=Matrix.Rotation(math.radians(s*ac/2),4,'Z')
        for q in(o,h1,h2):
            if q is not o and s<0:q.matrix_world=Matrix.Scale(-1,4,(0,1,0))
            q.matrix_world=R_@q.matrix_world;T.append(q)
    b=set(sc.objects);lathe([(0,.0100),(.0026,.0096),(.0040,.0084),(.0042,.0060)],0,0,0,simple('vida',(.70,.68,.62),.25,1),48);T+=[o for o in sc.objects if o not in b];yerles(T,x,y,z,rot)
def top(fn,x0,x1,y,r,z=0,olc=.30,tek=0,uc=True):
    # kumaş topu: x boyunca rulo, dış yüzde gerçek desen
    m,nt,b=pmat(fn,.88,False,.15);b.inputs['Sheen Weight'].default_value=.25;[setattr(q,'extension','MIRROR') for q in nt.nodes if q.type=='TEX_IMAGE'];n=120;L_=x1-x0;K=60;v=[];uv=[]
    for i in range(K+1):
        for k in range(n+1):
            a=2*math.pi*k/n;rr=r*(1+.012*noise.noise(Vector((i*.12+tek*7,math.cos(a)*1.4,math.sin(a)*1.4))))+(.0016 if k>n*.36 and k<n*.98 else 0);v.append((x0+L_*i/K,y+rr*math.cos(a),z+r+rr*math.sin(a)));uv.append((L_*i/K/olc+tek*.13,a*r/olc))
    e=obj('top',v,[(i*(n+1)+k,(i+1)*(n+1)+k,(i+1)*(n+1)+k+1,i*(n+1)+k+1) for i in range(K) for k in range(n)],m,uv);return e
