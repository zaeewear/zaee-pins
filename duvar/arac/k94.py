exec(open('k74.py').read().split("{'74'")[0])
import kagit as _k
_eski=_k.urunmaske
def _m(a,*q,**k):
    v=(255-a.min(2).astype(int));
    if np.median(v[:20])>0:return _eski(a,*q,**k)
    f=cv2.morphologyEx(np.uint8(v>5),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(f);return np.uint8(nd.binary_fill_holes(l==1+st[1:,4].argmax()))
_k.urunmaske=_m
def k94():
    S='angel-dust-oversize-tisort';W,H=3350,2700;z=Kagit(W,H,seed=941)
    koy(z,S,100,1560,860,420,-.6,-.5,21)
    z.yazi('angel dust',150,95,250,rot=2,kal=700,koyu=1);z.cizgi([(160,400),(500,385),(980,352)],6,.95,tek=2);z.logo(lg,2790,130,400)
    a=al(S,100)[...,:3];h,w=a.shape[:2]
    z.yazi('sırtta pembe,\nsimli kanat',2560,760,118,rot=2);z.cizgi([(2580,960),(2440,990),(2350,960)],5,.8,ok=True)
    z.yazi('tüyler aşağı\ndoğru uzuyor',140,1010,118,rot=-2);z.cizgi([(640,1170),(780,1215),(905,1210)],5,.8,ok=True)
    z.yazi('kol dirseğe\niniyor',2620,1480,112,rot=-1);z.cizgi([(2640,1600),(2540,1600),(2420,1420)],5,.8,ok=True)
    for i,(c,n) in enumerate((((214,160,168),'pembe sim'),((196,198,206),'gümüş'),((24,24,27),'siyah'))):z.boya(170,1560+i*340,330,150,c,60+i);z.yazi(n,170,1742+i*340,84)
    son(z,'k94','p2.jpg')
def k95():
    S='sakura-flow-premium-embroidered-zip-hoodie';W,H=2700,3350;z=Kagit(W,H,seed=952)
    koy(z,S,102,1720,470,620,-.5,-.4,41)
    z.yazi('sakura flow',150,110,250,rot=-2,kal=700,koyu=1);z.cizgi([(160,440),(600,405),(1130,380)],6,.95,tek=2);z.logo(lg,2150,170,390)
    z.yazi('kapüşonda\nkoi balığı',130,640,118,rot=-2);z.cizgi([(560,790),(720,820),(960,850)],5,.8,ok=True)
    z.yazi('dallar omuzdan\nkola iniyor',180,2760,120,rot=-3);z.cizgi([(330,2740),(390,2600),(560,2360)],5,.8,ok=True)
    z.yazi('hepsi nakış,\nbaskı yok' if 0 else 'hepsi nakış',1750,2790,120,rot=2)
    for i,c in enumerate(((232,178,186),(246,232,226),(226,150,70),(150,156,162))):z.boya(1130+i*330,3060,260,150,c,70+i)
    son(z,'k95','p3.jpg')
{'94':k94,'95':k95}[sys.argv[1]]()
