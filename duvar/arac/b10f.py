# afişlerdeki ürün fotoğrafları birebir kendi renginde: odanın ışığı korunur
import sys,cv2,numpy as np
import bpy
from mathutils import Vector,Matrix,Quaternion
import math
a,o,PN=sys.argv[1:4];CC={'D':((-.55,-.04,3.90),.15),'E':((.90,-.02,3.95),-.15),'F':((-.75,-.10,3.80),.15),'A':((-.55,-.04,3.90),.15),'B':((.90,-.02,3.95),-.15),'C':((-.75,-.10,3.80),.15),'s':((.90,-.02,3.95),-.15),'t':((-.55,-.04,3.90),.15),'u':((-.75,-.10,3.80),.15),'q':((-.55,-.04,3.90),.15),'r':((1.10,-.06,3.80),-.15),'m':((-.55,-.04,3.90),.15),'o':((1.10,-.06,3.80),-.15),'y':((.90,-.02,3.95),-.15),'l':((-.75,-.10,3.80),.15)}[PN];d=cv2.imread(a).astype('f4')/255;H,W=d.shape[:2]
c=Vector(CC[0]);zz=(c-Vector((-.01,-.07,0))).normalized();xx=Vector((0,1,0)).cross(zz).normalized();yy=zz.cross(xx);r=math.radians(CC[1]);X=xx*math.cos(r)+yy*math.sin(r);Yv=yy*math.cos(r)-xx*math.sin(r);f=H/2/math.tan(math.radians(18.25))
def pr(p):v=Vector(p)-c;z=-v.dot(zz);return W/2+v.dot(X)/z*f,H/2-v.dot(Yv)/z*f
for i,(n,x) in enumerate(((PN+'101',-.645),(PN+'102',0),(PN+'103',.645))):
    t=cv2.imread(f'tex/{n}.png')[...,:3].astype('f4')/255;h,w=t.shape[:2];a_=math.radians((.12,-.10,.08)[i]);cy=.10+(.002,-.001,.001)[i];Q=[]
    for u,v in((-1,1),(1,1),(1,-1),(-1,-1)):
        px,py=u*.305,v*.305*1.38;Q.append(pr((x+px*math.cos(a_)-py*math.sin(a_),cy+px*math.sin(a_)+py*math.cos(a_),.003)))
    s=3;M=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(Q)*s);x0,y0=np.int32(np.min(Q,0))-6;x1,y1=np.int32(np.max(Q,0))+6;T=np.array([[1,0,-x0*s],[0,1,-y0*s],[0,0,1]],'f4');k=cv2.warpPerspective(t,T@M,((x1-x0)*s,(y1-y0)*s),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);k=cv2.resize(k,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)
    m=cv2.warpPerspective(np.ones((h,w),'f4'),T@M,((x1-x0)*s,(y1-y0)*s));m=cv2.resize(m,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA);g=W/1920;m=cv2.erode(m,np.ones((max(3,int(5*g)|1),)*2));m=cv2.GaussianBlur(m,(0,0),.9)
    R=d[y0:y1,x0:x1];br=k.min(2)>.72;w_=(br*(m>.98)).astype('f4')+1e-5;S=cv2.GaussianBlur(R.mean(2)*w_,(0,0),45*g)/cv2.GaussianBlur(k.mean(2)*w_,(0,0),45*g);
    if PN in 'ruB': # gri fonlu fotoğraf: ışık yalnız fondan, düz eğimle; hale olmasın
        v=(m>.98)&(k.max(2)-k.min(2)<.06)&(k.mean(2)>.35)&(k.mean(2)<.72);yy,xx=np.mgrid[:S.shape[0],:S.shape[1]];TT=np.stack([np.ones(S.shape),xx/S.shape[1],yy/S.shape[0]],2);S=(TT@np.linalg.lstsq(TT[v],(R.mean(2)/k.mean(2))[v],rcond=None)[0]).astype('f4')
    S=np.clip(S,.5,1.12)[...,None];d[y0:y1,x0:x1]=R*(1-m[...,None])+k*S*m[...,None]
n=np.random.default_rng(4).normal(0,1,(H,W)).astype('f4');n=cv2.GaussianBlur(n,(0,0),.8);d+=(n/n.std()*.007)[...,None]
cv2.imwrite(o,np.uint8(d.clip(0,1)*255+.5),[cv2.IMWRITE_JPEG_QUALITY,97])
