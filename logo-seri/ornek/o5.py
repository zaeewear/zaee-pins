from o3 import *
def uc(m,P,L=100,ang=-38,kal=12):
    """kesik uçlu marker: sabit açılı uçla sürülen çizgi"""
    C=spline(P,50) if len(P)>2 else np.linspace(P[0],P[1],60);v=np.array([np.cos(np.radians(ang)),np.sin(np.radians(ang))])*L/2;a=np.zeros((H,W),'u1')
    for i in range(len(C)-1):
        q=cv2.convexHull(np.round(np.array([C[i]-v,C[i]+v,C[i+1]+v,C[i+1]-v])*16).astype('i4'));cv2.fillConvexPoly(a,q,255,cv2.LINE_AA,4)
    return np.maximum(m,grow(a.astype('f4')/255,kal/2))
def tag():
    o=np.zeros((H,W),'f4');S=[[[(380,1230),(930,1090)],[(930,1090),(420,1700)],[(420,1700),(960,1560)]],[[(720,1860),(1130,1010)],[(1130,1010),(1240,1690)],[(840,1530),(1330,1400)]],[[(1610,1090),(1390,1140)],[(1390,1140),(1330,1640)],[(1330,1640),(1650,1530)],[(1350,1390),(1570,1330)]],[[(2080,960),(1760,1070)],[(1760,1070),(1690,1650)],[(1690,1650),(2130,1500)],[(1720,1370),(2010,1280)]],[[(2060,1700),(1500,1880),(800,1990)],[(800,1990),(1080,2090)],[(1080,2090),(1700,1950)]]]
    ms=[]
    for g in S:
        m=np.zeros((H,W),'f4')
        for s in g:m=uc(m,s,112)
        ms.append(m)
    for x,y in((290,1480),(290,1610),(2190,1690)):
        q=aa(50-np.abs(X-x)*.95-np.abs(Y-y)*.8);ms.append(q)
    m=ust(ms,9);M=np.max(ms,0);A=np.array([[1,-.10,150],[0,1,0]],'f4');K_=np.array([[.90,0,110],[0,.90,140]],'f4');f=lambda a:cv2.warpAffine(a,(np.vstack([K_,[0,0,1]])@np.vstack([A,[0,0,1]]))[:2].astype('f4'),(W,H),flags=cv2.INTER_AREA);ms=[f(q) for q in ms];m=ust(ms,8);M=np.max(ms,0)
    e=np.zeros((H,W),'f4')
    for i in range(0,46,2):e=np.maximum(e,np.roll(np.roll(M,i,0),-int(i*.55),1))
    im=zemin('#050506');n=np.zeros((H,W),'f4')+np.sin(X/57+Y/91)+np.sin(X/23-Y/37)*.6+noise(90,3,2)*.6;pr=np.stack([np.clip(.45+.5*np.sin(n*1.6+k),0,1) for k in(0,1.1,2.3)],-1)*np.array([1,.85,.95],'f4');pr=pr**1.8*.9+np.clip(np.sin(n*3.1),0,1)[...,None]**6*.8
    im=over(im,np.clip(pr,0,1).astype('f4'),e)
    h=bev(m,20,.6);r=film(render3(gf(h,1.5),m,KR,'studio_small_08',rot=180,guc=1.5,spp=32));d=np.clip(sdf(m)/20,0,1)
    t=np.clip((Y-1000)/1000+.25*np.sin((X-1200)/520)+.05*noise(200,6,2),0,1);yz=np.interp(t,[0,.3,.5,.56,.62,.8,1],[.10,.16,.30,.93,.55,.24,.12])[...,None]*np.array([.72,.88,1.05],'f4');yz=np.clip(yz,0,1)
    c=r*(1-aa(d-.93,.12)[...,None]*.88)+yz*aa(d-.93,.12)[...,None]*.88;im=over(im,c.astype('f4'),m)
    rim=np.clip(aa(sdf(m)+1)-aa(sdf(m)-6),0,1);ry=np.stack([np.roll(np.roll(rim,k,1),k//2,0) for k in(-5,0,5)],-1);im=1-(1-np.clip(im,0,1))*(1-ry*np.clip(.55+.45*np.sin(X/210+Y/170),.1,1)[...,None])
    im=isik(im,.35,.82,(14,80));
    for x,y,s,w in((1930,1005,330,1.),(1080,1060,200,.9),(430,1650,170,.8),(1010,2020,150,.8)):im=pul(im,x,y,s,w,rot=0)
    save(im,'tag')
def nova():   # iri serifli keskin krom
    a=put(text('ZAEE','cinzel',900,-.02),1200,1420,1900,620);a=grow(a,13);bl=lambda P,w:blade(spline(P),w,None,lambda t:np.interp(t,[0,.15,.5,1],[.55,1,.7,0]))
    f=lambda m:warp(m,X,1420+(Y-1420)/(1+.42*np.abs((X-1200)/950)**2.2));m=f(a);m=dik(m,2);ln=np.maximum(yc(1200,1900,1500,9,3)*(np.abs(X-1200)>470),0);t=put(text('NOUVEAU','cinzel',400,.35),1200,1900,800)
    M=m;k=grow(M,20);h=sert(m,.95);c1=render3(gf(np.minimum(sert(k,.9),15),2),k,KR,'studio_small_03',rot=150,guc=1.3,spp=24);c2=film(render3(gf(h,2.6),m,{'Base Color':(.70,.72,.76,1),'Metallic':1,'Roughness':.12},'studio_small_08',rot=20,guc=1.5,spp=32))
    im=over(zemin(),film(c1),k);im=im*(1-(grow(m,4)*(1-m)*.8)[...,None]);im=over(im,c2,m);im=over(im,full('#BFC3C9'),np.maximum(ln,t));im=isik(im,.3,.85)
    for x,y,s in((330,1010,230),(2080,1000,230),(1010,1130,130),(1640,1720,120)):im=pul(im,x,y,s)
    save(im,'nova')
if __name__=='__main__':globals()[sys.argv[1]]()
