# 10 ZAEEDEN: gövdesiyle Zaee yazan zümrüt yılan. kullanım: eden.py <genişlik> <örnek> <çıktı> [x0,x1,y0,y1]   (genişlik 0: yalnız 2B yol)
import sys,numpy as np,cv2
from scipy.interpolate import splprep,splev
from scipy.ndimage import gaussian_filter1d as g1
A=np.array
P=[(-1.56,1.34),(-1.68,1.50),(-1.55,1.65),(-1.27,1.62),(-1.02,1.67),(-.86,1.60),(-.90,1.40),(-1.15,.92),(-1.46,.34),(-1.55,.10),(-1.43,.00),(-1.18,.05),(-.97,.02),
 (-.74,.22),(-.50,.66),(-.36,.96),(-.53,1.09),(-.75,.92),(-.83,.55),(-.76,.14),(-.56,.01),(-.38,.18),(-.265,.50),(-.245,.85),(-.24,1.0),(-.19,1.045),(-.145,1.0),(-.14,.85),(-.145,.50),(-.09,.14),(.06,.00),(.27,.13)]
e=[(.54,.42),(.69,.76),(.67,1.02),(.50,1.09),(.33,.90),(.27,.52),(.36,.14),(.57,.00)]
P+=e+[(.80,.12)]+[(x+.545,y) for x,y in e]+[(1.36,.05),(1.60,-.10),(1.63,-.40),(1.36,-.61),(.92,-.53),(.45,-.42),(0,-.54),(-.45,-.67),(-.86,-.60),(-1.10,-.535),(-1.32,-.475),(-1.54,-.415)]
P=A(P,float);P[:,0]*=1.0;P[:,1]=(P[:,1]-.50)*1.36
tck,_=splprep(P.T,s=.004,k=3);u=np.linspace(0,1,6000);c=A(splev(u,tck)).T;s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))];Ls=s[-1];t=np.linspace(0,Ls,3600);c=np.c_[np.interp(t,s,c[:,0]),np.interp(t,s,c[:,1])];c=g1(c,14,axis=0,mode='nearest');s=t;n=len(s);ds=s[1]
R0=.108
def sm(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
q=Ls-s;K=1.3                                                        # uçtan (burundan) uzaklık
r=R0*(.10+.90*sm(0,2.3,s)**.8)*(1-.22*sm(1.0,.45,q))
hw=np.interp(q,A([0,.012,.04,.10,.18,.27,.34,.42,.54,.72])*1.3,A([.012,.042,.066,.088,.122,.152,.156,.130,.092,.074])*1.3);hh=np.interp(q,A([0,.012,.04,.10,.20,.30,.42,.55,.70])*1.3,A([.012,.036,.052,.068,.088,.094,.088,.078,.076])*1.3)
hw=g1(hw,6,mode='nearest');hh=g1(hh,6,mode='nearest');k=sm(.93,.70,q);W=r*(1-k)+hw*k;Hh=r*(1-k)+hh*k
# kesişmelerde sonra gelen üstten geçer
z=np.zeros(n);D=np.hypot(c[:,None,0]-c[None,:,0],c[:,None,1]-c[None,:,1])
for i in range(n):
    js=np.where((D[i,:max(0,i-50)]<(W[i]+W[:max(0,i-50)])*1.02))[0]
    if len(js):
        o=(W[i]+W[js]);z[i]=max(z[i],np.max(np.sqrt(np.clip(1-(D[i,js]/o)**2,0,1))*o*1.02))
z=np.maximum(g1(z,30),0);z=g1(np.maximum(z,0),18)*1.28
if sys.argv[1]=='0':
    im=np.full((900,900,3),235,'u1')
    for i in range(0,n,3):cv2.circle(im,(int(450+c[i,0]*210),int(450-c[i,1]*210)),max(1,int(W[i]*210)),(40+int(z[i]*500),110,40),-1,cv2.LINE_AA) if 1 else 0
    cv2.imwrite(sys.argv[3],im);print(Ls,z.max());sys.exit()
import bpy,mathutils,math
rn=np.random.default_rng(2);Wp,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
C=np.c_[c,z];T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];Bn=np.cross(A([0,0,1.]),T);Bn/=np.linalg.norm(Bn,axis=1)[:,None];Nn=np.cross(T,Bn)
# pul alanı
NU=26;nv=NU*9;ls=.050;SS=5200;si=np.linspace(0,Ls,SS)
f=lambda a:np.interp(si,s,a)
C2=np.stack([f(C[:,i]) for i in range(3)],1);N2=np.stack([f(Nn[:,i]) for i in range(3)],1);B2=np.stack([f(Bn[:,i]) for i in range(3)],1);W2,H2=f(W),f(Hh);q2=(Ls-si)/K
# pul boyu gövde inceldikçe küçülsün
sc_=np.interp(si,s,np.maximum(r/R0,.22));v=np.cumsum(np.gradient(si)/(ls*sc_));ph=np.arange(nv)/nv*2*np.pi;uu=ph/(2*np.pi)*NU
Vv,Uu=np.meshgrid(v,uu,indexing='ij');best=np.full(Vv.shape,-9.,'f4');ci=np.zeros(Vv.shape,'f4');cj=np.zeros(Vv.shape,'f4')
for lat in(0,.5):
    j0=np.floor(Vv-lat+.5)+lat
    for dj in(-1,0,1):
        j=j0+dj;l=(j-Vv)                                                   # + yön kuyruğa doğru
        i=np.floor(Uu-lat+.5)+lat;d=Uu-i
        w=.60*np.sqrt(np.clip(1-((l-.05)/.80)**2,0,1))+1e-4;e=np.abs(d)/w;ok=(e<1)&(abs(l-.05)<.80)
        h=.55*np.sqrt(np.clip(1-e**2.6,0,1))+.42*(l+.75)+.10*np.exp(-(d/.07)**2)
        up=ok&(h>best);best=np.where(up,h,best);ci=np.where(up,i%NU,ci);cj=np.where(up,j,cj)
best=np.clip(best,0,1.25)
hk=sm(.60,.40,q2)                                                        # başta pullar yassılaşır
amp=(.0135*sc_*(1-.62*hk))[:,None];hz=best*amp
cp,sp_=np.cos(ph),np.sin(ph)                                               # ph=0 sırt (yukarı)
ang=np.minimum(ph,2*np.pi-ph)[None]
rad=1+0*hz
# kaş çıkıntısı, göz çukuru, ağız çizgisi
def bump(q0,wq,a0,wa):return np.exp(-((q2-q0)/wq)[:,None]**2-((ang-a0)/wa)**2)
extra=K*(.026*bump(.205,.05,1.02,.20)-.006*bump(.165,.036,1.0,.26)+.012*bump(.165,.05,.72,.10)-.010*np.exp(-((ang-1.80)/.05)**2)*sm(.36,.28,q2)[:,None]-.010*bump(.30,.10,0,.16)+.008*bump(.33,.07,.9,.4))
X=C2[:,None]+B2[:,None]*((W2[:,None]*np.sin(ph)[None])[...,None])+N2[:,None]*((H2[:,None]*np.cos(ph)[None])[...,None]);nr=B2[:,None]*(np.sin(ph)[None]*H2[:,None])[...,None]+N2[:,None]*(np.cos(ph)[None]*W2[:,None])[...,None];nr/=np.linalg.norm(nr,axis=-1,keepdims=True)+1e-9
X=X+nr*(hz+extra)[...,None];X[...,2]+=R0*1.0+.012
# renk: pul pul desen
sv=np.interp(cj,v,si);a_=np.minimum(ci/NU,1-ci/NU)*2                      # 0 sırt, 1 karın
per=.40;saw=np.abs(((sv/per)%1)*2-1);dm=a_/.46+saw*.92;rh=np.sin(ci*12.9898+cj*78.233)*43758.5;rh=rh-np.floor(rh)
em1,em2,dk,go,be=A([.006,.115,.060]),A([.018,.21,.105]),A([.003,.018,.013]),A([.62,.40,.12]),A([.50,.46,.30])
col=em1+(em2-em1)*(rh**1.5)[...,None];w1=(dm<.62)[...,None];w2=((dm>=.62)&(dm<.86))[...,None];col=np.where(w1,dk*(1+1.6*rh[...,None]),col);col=np.where(w2,go*(.72+.45*rh[...,None]),col)
wb=sm(.60,.74,a_)[...,None];col=col*(1-wb)+be*wb
# başta oklu desen
hd=hk[:,None];ar=np.abs(ang/1.0-(q2[:,None]-.10)*3.0);hc=np.where((ar<.17)&(ang<1.2),1,0)[...,None];hcol=em2*(.55+.5*rh[...,None]);hcol=np.where(ang[...,None]<np.maximum((q2[:,None]-.13)*2.6,0)[...,None],dk*2,hcol);hcol=hcol*(1-hc)+go*hc;hcol=np.where((ang>1.80)[...,None],be,hcol);er=np.exp(-(((q2[:,None]-.165)/.040)**4+((ang-1.0)/.30)**4))[...,None];hcol=hcol*(1-er)+dk*er
col=col*(1-hd[...,None])+hcol*hd[...,None]
crease=np.clip(best/.55,0,1)[...,None];col=col*(.25+.75*crease)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
V=X.reshape(-1,3);i=np.arange(SS*nv).reshape(SS,nv);j=np.roll(i,-1,1);F=np.stack([i[:-1],j[:-1],j[1:],i[1:]],-1).reshape(-1,4)
me=bpy.data.meshes.new('y');me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype('f4').ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32));me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
at=me.color_attributes.new('Col','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.c_[np.clip(col,0,1).reshape(-1,3),np.ones(len(V))].astype('f4').ravel());sc.collection.objects.link(bpy.data.objects.new('y',me))
def mat(n,c,ro,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=ro
    for a,b in k.items():p.inputs[a].default_value=b
    return m,m.node_tree,p
m,nt,p=mat('pul',(1,1,1),.30,**{'Specular IOR Level':.65,'Coat Weight':.45,'Coat Roughness':.12});vc=nt.nodes.new('ShaderNodeVertexColor');vc.layer_name='Col';nt.links.new(vc.outputs[0],p.inputs['Base Color']);me.materials.append(m)
# gözler, burun delikleri, dil
def at_(q0,a,k=1.,dz=0):
    ii=int(np.argmin(abs(q2-q0)));w=C2[ii]+B2[ii]*W2[ii]*math.sin(a)*k+N2[ii]*H2[ii]*math.cos(a)*k;return w+A([0,0,R0+.012+dz]),ii
eye,_,_=mat('goz',(.75,.30,.02),.08,**{'Coat Weight':1.});blk,_,_=mat('siyah',(.002,.002,.002),.12);ton,_,_=mat('dil',(.30,.006,.010),.3,**{'Coat Weight':.6})
for sg in(1,-1):
    w,ii=at_(.165,sg*.98,.86);bpy.ops.mesh.primitive_uv_sphere_add(radius=.026*K,location=w,segments=48,ring_count=32);o=bpy.context.object;o.data.materials.append(eye);bpy.ops.object.shade_smooth()
    nrm=(B2[ii]*sg*.62+N2[ii]*.78);nrm/=np.linalg.norm(nrm);tq=-(T[-60]);bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=w+nrm*.0190*K,segments=32,ring_count=16);o=bpy.context.object;ax=np.cross(nrm,tq);ax/=np.linalg.norm(ax);tt=np.cross(ax,nrm)
    o.matrix_world=mathutils.Matrix.Translation(w+nrm*.0193*K)@mathutils.Matrix((tt*.0165*K,ax*.0045*K,nrm*.0085*K)).transposed().to_4x4();o.data.materials.append(blk)
    w,_=at_(.030,sg*.95,1.0);bpy.ops.mesh.primitive_uv_sphere_add(radius=.0062*K,location=w);bpy.context.object.data.materials.append(blk)
d=T[-1];e=np.cross([0,0,1.],d);tip=C2[-1]+A([0,0,R0*.80]);
for sg in(1,-1):
    cu=bpy.data.curves.new('d','CURVE');cu.dimensions='3D';cu.bevel_depth=.0085;cu.bevel_resolution=6;sp=cu.splines.new('NURBS');pt=[tip-d*.05,tip+d*.06+[0,0,.012],tip+d*.13+[0,0,.008],tip+d*.17+e*sg*.012,tip+d*.215+e*sg*.050+[0,0,.012],tip+d*.24+e*sg*.085+[0,0,.034]];sp.points.add(5)
    for pp,x,rr in zip(sp.points,pt,(1,1,.9,.8,.6,.2)):pp.co=(*x,1);pp.radius=rr
    sp.use_endpoint_u=True;sp.order_u=4;cu.materials.append(ton);sc.collection.objects.link(bpy.data.objects.new('d',cu))
# zemin: ince sıva
g,nt,p=mat('zemin',(.64,.545,.42),.82);nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.2;nz.inputs['Detail'].default_value=12;nz.inputs['Roughness'].default_value=.62;geo=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(geo.outputs['Position'],nz.inputs['Vector']);bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.05;nt.links.new(nz.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],p.inputs['Normal'])
cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[0].color=(.40,.30,.20,1);cr.color_ramp.elements[1].position=.7;cr.color_ramp.elements[1].color=(.62,.50,.36,1);nt.links.new(nz.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],p.inputs['Base Color'])
bpy.ops.mesh.primitive_plane_add(size=30);bpy.context.object.data.materials.append(g)
def area(loc,to,sx,sy,e,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=c;q=bpy.data.objects.new('a',l);sc.collection.objects.link(q);q.location=loc;q.rotation_euler=(mathutils.Vector(to)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-3.6,3.6,3.2),(0,0,0),.9,.9,300,(1,.90,.76));area((3.8,.6,2.8),(0,0,0),.5,4,55,(.80,.90,1));area((.4,4.6,2.6),(0,.3,0),4,.4,45,(1,1,1))
wo=bpy.data.worlds.new('w');sc.world=wo;wo.use_nodes=True;b=wo.node_tree.nodes['Background'];b.inputs[0].default_value=(.75,.84,1,1);b.inputs[1].default_value=.16
V3=mathutils.Vector;cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.lens=75;cam.sensor_fit='HORIZONTAL';cam.sensor_width=36;loc=V3((0,-.9,8.1));to=V3((0,-.02,0));ff=(to-loc).normalized();rt=ff.cross(V3((0,1,0))).normalized();up=rt.cross(ff)
co.matrix_world=mathutils.Matrix.Translation(loc)@mathutils.Matrix((rt,up,-ff)).transposed().to_4x4()
R=sc.render;R.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;R.resolution_x=Wp;R.resolution_y=Wp*3//2;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.25;R.filepath=out
if len(sys.argv)>4:a=[float(v) for v in sys.argv[4].split(',')];R.use_border=True;R.use_crop_to_border=True;R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=a
bpy.ops.render.render(write_still=True)
