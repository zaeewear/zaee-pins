import cv2,numpy as np
a=cv2.imread('t10b.png');s=cv2.resize(a,(600,750),interpolation=cv2.INTER_AREA);hs=cv2.cvtColor(s,cv2.COLOR_BGR2HSV);H,S,V=[hs[...,i].astype(int) for i in range(3)]
g=np.full((750,600),cv2.GC_BGD,np.uint8);P=np.array([(196,410),(256,400),(290,440),(300,360),(330,328),(425,352),(470,405),(500,470),(514,540),(520,560),(532,640),(500,690),(420,738),(290,742),(228,705),(205,650),(185,575)]);R=np.zeros_like(g);cv2.fillPoly(R,[P],1);R=cv2.dilate(R,np.ones((9,9)))
g[R>0]=cv2.GC_PR_BGD;cr=(H>=20)&(H<=30)&(S>35)&(S<115)&(V>130)&(R>0);g[cr]=cv2.GC_PR_FGD;co=cv2.erode(np.uint8(cr),np.ones((5,5)))>0;g[co]=cv2.GC_FGD
g[(V<60)&(R>0)]=cv2.GC_BGD
# saç, yüz, gömlek, eller, kalem
for q in([(306,508),(350,502),(395,528),(411,552),(414,566),(406,600),(400,640),(375,655),(345,640),(300,612),(283,585),(286,545)],[(335,645),(414,596),(428,625),(412,678),(385,680),(350,668)],[(195,413),(253,404),(262,300),(170,300)],[(292,362),(326,335),(290,270),(230,280)]):cv2.fillPoly(g,[np.array(q)],cv2.GC_BGD)
cv2.grabCut(s,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);m=np.uint8((g&1)>0)
n,l,st,_=cv2.connectedComponentsWithStats(m);m=np.uint8(np.isin(l,[i for i in range(1,n) if st[i,4]>300]));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5)))
M=cv2.resize(m.astype('f4'),(2400,3000),interpolation=cv2.INTER_CUBIC);M=cv2.ximgproc.guidedFilter(a,M,10,30.) if hasattr(cv2,'ximgproc') else M;np.save('m8.npy',np.clip(M,0,1).astype('f2'))
v=s.copy();v[m>0]=v[m>0]*.4+np.array([255,0,255])*.6;cv2.imwrite('p1.png',np.hstack([cv2.resize(v,(1000,1250)),cv2.resize(s,(1000,1250))]));print(np.median(s[m>0],0))
