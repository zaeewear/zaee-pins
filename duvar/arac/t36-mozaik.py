from masa import *
random.seed(436);R=random.Random(36);rs=np.random.default_rng(36)
duvar('plywood',1.1,(.2,.3),.85,.60,.5,kab=.05)
PW=.262;PH=PW*3300/2500;e=kagit('k36',-.124,.112,PW,PH,1.8,.0010,(.0,.007,.0,.0),.0005)
d=np.load('tex/k36m.npz');hh,ww=int(d['hh']),int(d['ww']);HP=.418;S_=HP/hh;WP=ww*S_;print(WP)
CX,CY,RO=.128,-.052,-2.5
bas=set(sc.objects)
ker=simple('kenar',(.20,.105,.048),.55);B=.0095;box(-WP/2-B,WP/2+B,-HP/2-B,HP/2+B,0,.0048,ker,.0002)
for x0,x1,y0,y1 in((-WP/2-B,-WP/2-.0008,-HP/2-B,HP/2+B),(WP/2+.0008,WP/2+B,-HP/2-B,HP/2+B),(-WP/2-.0007,WP/2+.0007,-HP/2-B,-HP/2-.0008),(-WP/2-.0007,WP/2+.0007,HP/2+.0008,HP/2+B)):box(x0,x1,y0,y1,.0050,.0118,ker,.0010)
har,nt,b=mat('harc');nt.links.new(mixc(nt,noisen(nt,60,5),(.050,.047,.043),(.105,.098,.088)),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;bumps(nt,b,[(noisen(nt,420,5),.7,.0008)]);box(-WP/2,WP/2,-HP/2,HP/2,.0050,.0072,har,.0001)
# taşlar
tasm,nt,b=mat('tas');at=nt.nodes.new('ShaderNodeVertexColor');at.layer_name='renk';hs=nt.nodes.new('ShaderNodeHueSaturation');mr=nt.nodes.new('ShaderNodeMapRange');nt.links.new(noisen(nt,700,4),mr.inputs[0]);mr.inputs[3].default_value=.72;mr.inputs[4].default_value=1.28;nt.links.new(at.outputs[0],hs.inputs['Color']);nt.links.new(mr.outputs[0],hs.inputs['Value']);nt.links.new(hs.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.30;b.inputs['Specular IOR Level'].default_value=.45;bumps(nt,b,[(noisen(nt,500,4),.35,.0003)])
def taslar(cx,cy,cz,th,sx,sy,hg,ren,n3=None,ad='t'):
    n=len(cx);V=[];lin=((ren/255.)**2.2)
    k=np.array([(-1,-1),(1,-1),(1,1),(-1,1)],float);kat=[(1.0,0.),(1.0,.82),(.87,1.0)]
    V=np.zeros((n,12,3));jit=rs.uniform(-.11,.11,(n,4,2))
    for q,(o_,z_) in enumerate(kat):
        p=(k[None]+jit)*o_;X=p[...,0]*sx[:,None]/2;Y=p[...,1]*sy[:,None]/2;Z=np.broadcast_to((z_*hg)[:,None],X.shape)-0*X
        if n3 is None:
            tx,ty=(rs.normal(0,.045,n)[:,None],rs.normal(0,.045,n)[:,None]) if q==0 else (tx,ty);Z=Z+X*tx+Y*ty
            c,s=np.cos(th)[:,None],np.sin(th)[:,None];V[:,q*4:q*4+4]=np.stack([cx[:,None]+X*c-Y*s,cy[:,None]+X*s+Y*c,cz[:,None]+Z],-1)
        else:V[:,q*4:q*4+4]=np.einsum('nij,nkj->nki',n3,np.stack([X,Y,Z-hg[:,None]/2],-1))+np.stack([cx,cy,cz],-1)[:,None]
    f=[(8,9,10,11),(3,2,1,0)]+[(a*4+i,a*4+(i+1)%4,a*4+4+(i+1)%4,a*4+4+i) for a in(0,1) for i in range(4)];F=(np.arange(n)[:,None,None]*12+np.array(f)[None]).reshape(-1,4)
    me=bpy.data.meshes.new(ad);me.from_pydata(V.reshape(-1,3).tolist(),[],F.tolist());me.materials.append(tasm);ca=me.color_attributes.new('renk','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.repeat(np.c_[lin,np.ones(n)],12,0).astype('f4').ravel());o=bpy.data.objects.new(ad,me);sc.collection.objects.link(o);return o
P=d['P'];t=d['t'];a=d['al'];ren=d['ren'].astype(float);x=(P[:,1]-ww/2)*S_;y=-(P[:,0]-hh/2)*S_;r=np.sqrt(a)*S_
# sağ alt köşe henüz döşenmedi
u=(P[:,1]/ww-1)*1.0;v=(P[:,0]/hh-1)*1.7;m=np.hypot(u,v)>.40+.05*np.sin(np.arctan2(v,u)*9)+rs.normal(0,.012,len(P))
m&=(a>14);koy=ren.max(1)<46;ren=np.where(koy[:,None],np.array([30,30,33])+rs.normal(0,5,(len(P),1)),ren);ren=(ren*rs.uniform(.86,1.14,(len(P),1))).clip(4,250)
asp=rs.uniform(.92,1.08,len(P));mx=WP/2-np.abs(x);my=HP/2-np.abs(y);sx=r*.90*asp;sy=r*.90/asp
taslar(x[m],y[m],np.full(m.sum(),.0060)+rs.normal(0,.00012,m.sum()),-t[m],sx[m],sy[m],np.full(m.sum(),.0030),ren[m])
# boş köşede çizim izi
o=[o for o in sc.objects if o not in bas];bpy.context.view_layer.update();yerles(o,CX,CY,.0004,RO)
# --- renkli taş kaseleri ve dökülenler
def rot3(n):
    q=rs.normal(0,1,(n,4));q/=np.linalg.norm(q,axis=1)[:,None];w,x,y,z=q.T;return np.stack([np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],-1),np.stack([2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],-1),np.stack([2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],-1)],1)
def dolu(x,y,rr,c,n=230):
    kase(x,y,.0004,r=rr,h=.015);a=rs.uniform(0,6.283,n);q=rr*.80*rs.random(n)**.5;z=.0050+rs.random(n)*.0085*(1-(q/rr)**2*.45);s=rs.uniform(.0032,.0046,n)
    R3=rot3(n);taslar(x+q*np.cos(a),y+q*np.sin(a),z,None,s,s,s*.8,(np.array(c)*rs.uniform(.72,1.2,(n,1))+rs.normal(0,6,(n,3))).clip(3,250),R3)
dolu(-.208,-.150,.030,(196,88,26));dolu(-.134,-.140,.026,(66,104,58));dolu(-.066,-.158,.028,(150,18,26));dolu(-.176,-.224,.027,(222,200,158));dolu(-.104,-.216,.024,(168,162,76))
n=46;x=rs.normal(-.050,.022,n);y=rs.normal(-.236,.018,n);c=np.array([(196,88,26),(66,104,58),(150,18,26),(222,200,158),(36,36,40)])[rs.integers(0,5,n)]*rs.uniform(.8,1.15,(n,1));s=rs.uniform(.0034,.0046,n);taslar(x,y,np.full(n,.0004),rs.uniform(0,3,n),s,s,np.full(n,.0030),c.clip(3,250))
cimbiz(-.215,-.285,14,.0004,L=.130)
area((-.95,.70,.55),(0,0,0),.40,.6,25,(1,.94,.86),True);area((.3,.3,1.4),(0,0,0),1.0,1.0,4.5,(1,.97,.93),False);isik('photo_studio_loft_hall',.5,1.0)
cek2(e,'k36f',(.0,-.243,1.12),(.0,-.017,0),34.4,roll=0,exp=float(os.environ.get('EX','.12')),f=10)
