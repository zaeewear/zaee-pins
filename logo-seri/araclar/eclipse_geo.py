# 2D tasarım -> yükseklik haritası (npz).  kullanım: geo.py <px/birim>
import sys,numpy as np,cv2
from shapely.geometry import Polygon
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
S=int(sys.argv[1]); 
def bez(p,n=40):
    p=np.array(p,float);t=np.linspace(0,1,n)[:,None]
    if len(p)==3:return (1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2]
    return (1-t)**3*p[0]+3*t*(1-t)**2*p[1]+3*t*t*(1-t)*p[2]+t**3*p[3]
def blade(p,w,bulge=.18,n=70,tail=.35):
    c=bez(p,n);d=np.gradient(c,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]
    t=np.linspace(0,1,n);W=np.where(t<bulge,tail+(1-tail)*np.sin(t/bulge*np.pi/2),(1-((t-bulge)/(1-bulge)))**1.15)*w
    N=np.c_[-d[:,1],d[:,0]];return np.r_[c+N*W[:,None],(c-N*W[:,None])[::-1]]
class Layer:
    def __init__(s,x0,x1,y0,y1):
        s.b=(x0,x1,y0,y1);s.w=int((x1-x0)*S);s.h=int((y1-y0)*S);s.m=np.zeros((s.h*2,s.w*2),np.uint8)
    def px(s,p):
        return np.round(np.c_[(p[:,0]-s.b[0])*S*2,(s.b[3]-p[:,1])*S*2]*16).astype(np.int32)
    def add(s,p):cv2.fillPoly(s.m,[s.px(p)],255,shift=4,lineType=cv2.LINE_AA)
    def glyph(s,cs):
        g=np.zeros_like(s.m);cv2.fillPoly(g,[s.px(c) for c in cs],255,shift=4);s.m=np.maximum(s.m,g)
    def height(s,c,k,p,sm):
        m=s.m>127;d=(edt(m)-edt(~m))/(2*S)
        d=gf(d,1.0)[::2,::2]
        q=np.clip(d/c,0,1);h=k*c*(1-(1-q)**p)**(1/p)
        h=gf(h,sm*S);h=np.where(d<0,h*0-0.02+d*2,h+0.0)
        return d.astype('f4'),h.astype('f4')
# --- WORDMARK
f=TTFont('f/new-rocker.ttf');gs=f.getGlyphSet();cm=f.getBestCmap()
def contours(ch):
    pen=DecomposingRecordingPen(gs);gs[cm[ord(ch)]].draw(pen);out=[];cur=[]
    for op,a in pen.value:
        if op=='moveTo':cur=[np.array([a[0]],float)]
        elif op=='lineTo':cur.append(np.linspace(cur[-1][-1],a[0],30)[1:])
        elif op=='curveTo':cur.append(bez([cur[-1][-1],*a])[1:])
        elif op=='qCurveTo':
            P=[cur[-1][-1]];q=list(a)
            for i in range(len(q)-1):
                on=np.array(q[i+1],float) if i==len(q)-2 else (np.array(q[i],float)+q[i+1])/2
                cur.append(bez([cur[-1][-1],q[i],on],16)[1:])
        elif op in('closePath','endPath'):
            cur.append(np.linspace(cur[-1][-1],cur[0][0],20)[1:]);out.append(np.concatenate(cur))
    return out
word='ZAEECLIPSE';track=12;x=0;G=[]
kern={('Z','A'):-30,('A','E'):-20,('L','I'):-10}
for i,ch in enumerate(word):
    if i:x+=track+kern.get((word[i-1],ch),0)
    if ch=='L':
        # L: E'nin gövdesi ve alt kolu
        E_=contours('E');cp=np.concatenate(E_)[:,1].max();P=Polygon(E_[0]).buffer(0)
        xs=P.bounds;stem=xs[0]+(xs[2]-xs[0])*.50
        cut=Polygon([(stem,cp*.36),(stem-12,cp*2),(9999,cp*2),(9999,cp*.36)])
        q=P.difference(cut);q=max(q.geoms,key=lambda a:a.area) if q.geom_type!='Polygon' else q
        cs=[np.array(q.segmentize(8).exterior.coords)];adv=f['hmtx'][cm[ord('E')]][0]-12
    else:cs=contours(ch);adv=f['hmtx'][cm[ord(ch)]][0]
    wd={'Z':1.38,'A':1.22,'S':1.12}.get(ch,1)
    G.append([c*[wd,1]+[x,0] for c in cs]);x+=adv*wd
cap=np.concatenate(G[2])[:,1].max();W=x
def warp(p):
    u=(p[:,0]/W-.5)*2;v=p[:,1]/cap-.5
    s=.60*(1+.40*np.abs(u)**1.9)
    return np.c_[u*1.36,v*s]
L=Layer(-1.98,1.98,-.95,.95)
for g in G:L.glyph([warp(c) for c in g])
letters=L.m.copy()
def sym(p,w,**k):
    for sx in(-1,1):L.add(blade([(sx*a,b) for a,b in p],w,**k))
# uçlardaki bıçaklar
sym([(1.24,-.38),(1.38,-.45),(1.60,-.36),(1.90,-.08)],.048)
sym([(1.26,.38),(1.42,.47),(1.54,.34),(1.76,.56)],.042)
sym([(1.22,-.38),(1.25,-.55),(1.36,-.56),(1.47,-.80)],.034)
sym([(1.20,.39),(1.20,.55),(1.18,.64),(1.32,.84)],.030)
# harfleri kalınlaştır
kk=int(.007*2*S)*2+1;L.m=cv2.GaussianBlur(cv2.dilate(L.m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(kk,kk))),(0,0),1)
dw,hw=L.height(.046,1.1,1.7,.0024)
# --- KORONA
C=Layer(-1.5,1.5,-1.98,1.98);R=.93
def pol(a,r):a=np.radians(a);return np.array([np.sin(a)*r,np.cos(a)*r])
def cor(a,l,sw,w,**k):
    for s in(1,-1):
        C.add(blade([pol(s*a,R-.02),pol(s*(a+sw*.10),R+l*.38),pol(s*(a+sw*.75),R+l*.62),pol(s*(a+sw),R+l)],w,**k))
for a,l,sw,w in[(13,.46,-9,.052),(27,.60,13,.060),(41,.30,-9,.040),(53,.40,13,.050),
                (167,.46,9,.052),(153,.60,-13,.060),(139,.30,9,.040),(127,.40,-13,.050)]:cor(a,l,sw,w)
for y in(1,-1):
    C.add(blade([(0,y*(R-.03)),(0,y*(R+.25)),(0,y*(R+.5)),(0,y*(R+.90))],.075,bulge=.22,tail=.3))
    for s in(1,-1):C.add(blade([(0,y*(R+.20)),(s*.06,y*(R+.20)),(s*.12,y*(R+.24)),(s*.19,y*(R+.40))],.026))
t=np.linspace(0,2*np.pi,721)
o=np.c_[np.sin(t),np.cos(t)]
C.glyph([o*(R+.035),o*(R-.03)])
dc,hc=C.height(.055,1.0,1.6,.0025)
db=L.b
lm=letters>127;pd=(edt(lm)-edt(~lm))[::2,::2]/(2*S);pd=gf(pd,.004*S)+.040
hp=np.clip(pd/.03,0,1);hp=.05*np.sqrt(1-(1-hp)**2)
np.savez('geo.npz',dw=dw,hw=hw,bw=L.b,dp=pd,hp=hp,dc=dc,hc=hc,bc=C.b,S=S,R=R)
cv2.imwrite('mask_w.png',cv2.resize(L.m,None,fx=.5*600/S,fy=.5*600/S,interpolation=3));cv2.imwrite('mask_c.png',cv2.resize(C.m,None,fx=.5*400/S,fy=.5*400/S,interpolation=3))
