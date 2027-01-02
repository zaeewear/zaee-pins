"""Beyaz zeminli hazır ön/arka çekimi olan ürünlerden büyük logolu Reels görseli.  python3 kur.py <kod> ...   -> k/<kod>.png
U: on, ar = k/<ad>.png (cut.py çıktısı) + k/<ad>_3840.webp; V = ön yaka iç kenarı (soldan sağa, fotoğraf pikseli); jean = buz|gri; ac = siyahı açma üssü"""
import sys,cv2,numpy as np
from PIL import Image
import m
from m import G,P,poly,aff,over,head
from scipy.ndimage import binary_fill_holes,gaussian_filter1d
U={'027':dict(on='m2_on',boyun=22,kap=(378,.5),fh=1145,ar='m2_ar',jean='buz',ac=.8,V=[(360,300),(400,358),(439,404),(476,444),(510,482),(516,485),(521,487),(527,485),(534,482),(565,450),(600,410),(630,375),(668,328),(684,300)],ad='2M Motive Taşlı Oversize Zip Hoodie'),
   '028':dict(on='vb_on',dx=-12,boyun=22,kap=(575,.5),fh=1135,ar='vb_ar',jean='gri',ac=.93,V=[(437,485),(461,519),(500,563),(537,597),(571,631),(600,657),(612,670),(622,684),(631,687),(641,683),(652,669),(673,645),(707,611),(751,568),(786,534),(818,485)],ad='VNM Nakışlı Cropped Zip Hoodie'),
   '029':dict(on='kw_on',golge=900,boyun=22,kap=(395,.5),fh=1145,ar='kw_ar',jean='buz',ac=.8,aca=1.0,V=[(371,302),(391,341),(422,380),(459,418),(490,450),(510,472),(526,498),(533,503),(540,498),(553,472),(600,421),(637,385),(675,343),(690,305)],ad='ZAEE Kışlık Double Zip Hoodie'),
   '024':dict(on='rs_on',dx=-11,ar='rs_ar',jean='gri',ac=1.0,V=[(510,430),(520,467),(530,487),(550,510),(577,524),(610,529),(640,525),(670,510),(687,493),(700,467),(711,430)],ad='Script Raglan Uzun Kollu Tişört'),
   '025':dict(on='zl_on',dx=-12,boyun=22,kap=(500,.5),fh=1135,ar='zl_ar',jean='buz',ac=.93,V=[(427,440),(480,500),(540,562),(583,600),(594,612),(602,616),(610,612),(620,600),(640,580),(673,543),(700,520),(740,480),(777,440)],ad='ZAEE Basic Cropped Zip Hoodie'),
   '026':dict(on='kt_on',golge=1480,boyun=22,kap=(440,.5),fh=1145,ar='kt_ar',jean='gri',ac=.8,V=[(457,343),(477,377),(507,407),(550,443),(587,480),(620,517),(643,543),(653,550),(661,553),(670,550),(682,543),(703,517),(733,487),(763,457),(793,430),(830,390),(857,353)],ad='Premium Kontrast Dikişli Oversize Zip Hoodie'),
   '021':dict(on='sc_on',golge=1300,dx=-12,boyun=22,kap=(575,.5),fh=1135,ar='sc_ar',jean='gri',ac=1.0,V=[(450,515),(500,565),(551,622),(590,655),(621,677),(637,690),(652,680),(672,668),(720,622),(775,565),(825,512)],ad='Star Nakışlı Cropped Zip Hoodie'),
   '022':dict(on='mp_on',boyun=22,kap=(405,.5),fh=1145,ar='mp_ar',jean='buz',ac=1.0,V=[(350,322),(410,398),(446,446),(490,494),(512,512),(520,516),(530,512),(558,482),(602,438),(642,390),(682,330)],ad='2M Motive Taşlı Oversize Zip Hoodie'),
   '018':dict(on='ed_on',dx=-12,boyun=22,kap=(590,.5),fh=1135,ar='ed_ar',jean='buz',ac=.8,V=[(485,536),(500,556),(540,592),(590,640),(625,675),(640,694),(650,706),(660,712),(670,706),(680,694),(696,675),(731,640),(780,592),(820,556),(835,536)],ad='ZAEE Edition Cropped Zip Hoodie'),
   '019':dict(on='kp_on',golge=1250,dx=-11,ar='kp_ar',jean='gri',ac=.8,V=[(552,360),(553,380),(560,405),(575,432),(600,460),(622,475),(660,481),(697,474),(720,460),(740,436),(752,410),(760,380),(761,360)],ad='Yıldız Desenli Oversize Triko Kazak'),
   '020':dict(on='vn_on',dx=-12,boyun=22,kap=(500,.5),fh=1135,ar='vn_ar',jean='buz',ac=.85,V=[(426,440),(435,450),(470,486),(505,522),(540,560),(565,586),(582,602),(592,611),(602,617),(612,611),(620,602),(635,586),(661,558),(696,523),(731,487),(764,450),(772,440)],ad='VNM Nakışlı Cropped Zip Hoodie'),
   '016':dict(on='kd_on',golge=1480,ar='kd_ar',jean='gri',ac=1.0,V=[(487,360),(513,387),(580,450),(630,500),(663,540),(674,547),(680,548),(687,547),(699,540),(730,500),(780,450),(847,387),(872,360)],ad='Premium Kontrast Dikişli Oversize Zip Hoodie'),
   '017':dict(on='cb_on',golge=1130,dx=-12,boyun=22,kap=(475,.5),fh=1135,ar='cb_ar',jean='gri',ac=.93,V=[(440,421),(480,468),(520,511),(560,540),(600,581),(623,604),(632,614),(638,622),(646,623),(656,614),(668,602),(700,572),(730,540),(760,515),(800,481),(840,438),(850,420)],ad='ZAEE Nakışlı Cropped Zip Hoodie'),
   '002':dict(on='nb_on',ar='nb_ar',jean='gri',ac=.93,V=[(404,356),(462,400),(521,455),(530,458),(539,455),(600,400),(664,345)],ad='NMT CLTIVE Oversize Zip Hoodie'),
   '003':dict(on='ds_on',ar='ds_ar',jean='buz',ac=.80,V=[(470,400),(492,440),(520,482),(556,522),(600,570),(636,608),(650,612),(664,608),(702,570),(742,522),(772,482),(797,440),(820,400)],ad='Desert Soul Double Zip Hoodie'),
   '004':dict(on='sk_on',ar='sk_ar',jean='buz',ac=0.8,V=[(444,421),(493,479),(545,527),(563,533),(581,527),(630,479),(680,421)],ad='Sakura Nakışlı Double Zip Hoodie'),
   '005':dict(on='af_on',golge=True,ar='af_ar',jean='gri',ac=0.97,V=[(405,341),(440,392),(487,440),(503,454),(517,479),(524,481),(532,479),(546,454),(565,434),(608,392),(647,345)],ad='Angel Pullu Oversize Zip Hoodie'),
   '023':dict(on='ns_on',boyun=4,kap=(445,.5),fh=1145,ar='ns_ar',jean='buz',ac=0.8,V=[(403,341),(449,392),(499,442),(564,494),(575,498),(587,494),(650,442),(704,392),(750,341)],ad='NMT CLTIVE Oversize Zip Hoodie'),
   '007':dict(on='as_on',golge=True,ar='as_ar',jean='gri',ac=0.8,V=[(480,439),(538,502),(585,545),(631,592),(653,626),(662,631),(672,626),(693,592),(740,545),(786,502),(844,439)],ad='Angel Pullu Oversize Zip Hoodie'),
   '008':dict(on='df_on',ar='df_ar',jean='buz',ac=0.97,V=[(417,376),(464,438),(514,494),(528,502),(543,494),(592,438),(639,376)],ad='Desert Soul Double Zip Hoodie'),
   '009':dict(on='nf_on',ar='nf_ar',jean='gri',ac=0.97,V=[(405,356),(463,400),(522,455),(531,458),(540,455),(601,400),(665,345)],ad='NMT CLTIVE Oversize Zip Hoodie'),
   '010':dict(on='kz_on',golge=True,dx=-11,ar='kz_ar',jean='gri',ac=0.8,V=[(572,349),(581,407),(616,456),(650,475),(683,479),(728,473),(773,438),(792,390),(790,349)],ad='Yıldız Desenli Oversize Triko Kazak'),
   '011':dict(on='gm_on',dx=-11,ar='gm_ar',jean='buz',ac=0.95,V=[(412,225),(415,313),(441,336),(479,345),(511,347),(554,340),(588,325),(607,310),(606,225)],ad='Ekose Oversize Gömlek'),
   '013':dict(on='cl_on',ar='cl_ar',jean='buz',ac=.8,V=[(406, 325), (425, 350), (450, 375), (492, 401), (530, 431), (562, 457), (595, 431), (635, 398), (672, 375), (700, 350), (722, 320)],ad='ZAEE Club Baskılı Oversize Hoodie'),
   '014':dict(on='mb_on',ar='mb_ar',jean='gri',ac=1.0,V=[(372, 310), (400, 340), (425, 366), (450, 397), (480, 432), (505, 464), (518, 482), (527, 485), (538, 482), (547, 464), (575, 434), (607, 397), (640, 355), (670, 312), (688, 285)],ad='2M Motive Taşlı Oversize Zip Hoodie'),
   '015':dict(on='dt_on',dx=-11,ar='dt_ar',jean='buz',ac=.8,V=[(466, 382), (470, 400), (480, 421), (500, 445), (520, 455), (540, 461), (560, 463), (580, 461), (600, 455), (620, 445), (642, 421), (652, 400), (656, 382)],ad='Diş Desenli Oversize Triko Kazak'),
   '012':dict(on='rg_on',dx=-11,ar='rg_ar',jean='gri',ac=1.0,V=[(507,424),(512,450),(529,481),(560,512),(607,523),(653,515),(693,484),(708,450),(710,424)],ad='Script Raglan Uzun Kollu Tişört')}
DAR={'kw_ar':1,'kp_on':3,'kp_ar':3}   # kenarda beyaz iz kalırsa kaç piksel daha içeriden kesilsin
def kes(n,ac,S=2.,golge=False):
    im=Image.open(f'k/{n}.png'); src=np.asarray(Image.open(f'k/{n}_3840.webp').convert('RGB')).astype('f4'); a=np.asarray(im.getchannel('A')).astype('f4')/255
    nw=(src.min(-1)<243)|(a>.5); lab=cv2.connectedComponentsWithStats(nw.astype('u1')); big=lab[1]==1+lab[2][1:,4].argmax()
    f=binary_fill_holes(cv2.morphologyEx(big.astype('u1'),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))))
    if golge and golge is not True:   # gri ürün: bu satırdan aşağıda kenarı model maskesi belirler (etek altı parlaması gider)
        f=f&((a>.55)|(src.min(-1)<118)|(np.arange(a.shape[0])[:,None]<golge))
    elif golge:   # beyaz işlemesi olmayan üründe etek altındaki açık gölge şeridini at
        acik=((src.min(-1)>120)|~f).astype('u1'); l=cv2.connectedComponents(acik)[1]; g=(f&(l!=l[0,0])).astype('u1'); c=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((1,31)))*(abs(np.arange(g.shape[1])-g.shape[1]/2)<g.shape[1]*.05); f=f&((g>0)|(c>0)); f=cv2.morphologyEx(f.astype('u1'),cv2.MORPH_OPEN,np.ones((5,5)))>0
    # kolla gövde arası boşluk gerçek boşluksa açık kalsın
    hole=f&(a<.2)&(src.min(-1)>250); l=cv2.connectedComponentsWithStats(hole.astype('u1')); f=f&~np.isin(l[1],[i for i in range(1,l[0]) if l[2][i,4]>1500])
    f=cv2.erode(f.astype('u1'),np.ones((3+2*DAR.get(n,0),)*2)); al=np.clip((G(f,.9)-.25)/.6,0,1)
    core=cv2.erode(f,np.ones((5,5))); w=G(core,2.); fill=np.dstack([G(src[...,i]*core,2.)/np.maximum(w,1e-3) for i in range(3)]); edge=((f>0)&(core==0))&(src.min(-1)>200)&(w>.02)
    rgb=255*(np.clip(src/255,0,1)**ac)
    h,wd=al.shape; sz=(int(wd*S),int(h*S)); rgb=cv2.resize(rgb,sz,interpolation=cv2.INTER_LANCZOS4); al=cv2.resize(al,sz,interpolation=cv2.INTER_CUBIC)
    rgb=rgb+(rgb-np.dstack([G(rgb[...,i],1.5) for i in range(3)]))*.45
    return np.clip(rgb,0,255),np.clip(al,0,1)
def yatir(rgb,al,u,S):   # mankende kapüşonu omza indir: kap=(kapüşonun omza değdiği satır, oran)
    if 'kap' not in u: return rgb,al,u
    yj,f=u['kap']; h=al.shape[0]; ys=np.arange(h)/S; d=1-(1-f)/(1+np.exp((ys-yj+25)/14.)); g=np.cumsum(d)/S; g+=ys[-1]-g[-1]   # kaynak satır -> yeni satır
    src=np.interp(ys,g,ys,left=-9)*S; mx,my=np.meshgrid(np.arange(al.shape[1],dtype='f4'),src.astype('f4')); w=lambda t:cv2.remap(t.astype('f4'),mx,my,cv2.INTER_LINEAR,borderValue=0)
    u=dict(u); u['V']=[(x,float(np.interp(y,ys,g))) for x,y in u['V']]; a=w(al); a[src<0]=0; return w(rgb),a,u
def boyunlu(ek):   # boynu ek piksel uzat (baş biçimi değişmez), kapüşonluda boyun görünsün
    r,a=head(True); q=int((.95+1.9)/3.8*760); n=760-q; ek=int(round(ek))
    if not ek: return r,a
    z=lambda t:np.concatenate([t[:q],cv2.resize(t[q:],(760,n+ek),interpolation=cv2.INTER_LINEAR)],0); return z(r.astype('f4')),z(a.astype('f4'))
def crop(rgb,a): return P(rgb,a).crop(Image.fromarray((a>.3).astype('u1')*255).getbbox())
def jean_el(n):
    z=np.load(f'k/j_{n}.npz'); r,a,s=[z[k].astype('f4') for k in 'ras']; H,W=a.shape
    raw=binary_fill_holes(cv2.morphologyEx((s>.4).astype('u1'),cv2.MORPH_CLOSE,np.ones((25,25)))).astype('f4'); raw[430:]=0
    hands=[]
    for x0,x1 in ((0,362),(676,W)):
        q=np.zeros_like(raw); q[:,x0:x1]=raw[:,x0:x1]; q[:200]=0; q=(cv2.morphologyEx(q.astype('u1'),cv2.MORPH_OPEN,np.ones((9,9)))); l=cv2.connectedComponentsWithStats(q); q=(l[1]==1+l[2][1:,4].argmax()).astype('u1')
        t=r.mean(-1); c=cv2.erode(((s>.6)&(q>0)).astype('u1'),np.ones((7,7)))>0; base=t.copy(); base[~c]=0; w=G(c.astype('f4'),9); low=G(base,9)/np.maximum(w,1e-3); t=np.where(c,t,low)          # dövme parçaları ten tonuyla dolsun
        ink=G((c).astype('f4'),1.5); t=t*ink+low*(1-ink); g=np.dstack([t,t*.992,t*.98]); ys,xs=np.where(q>0); hands.append((g,np.clip((G(cv2.erode(q,np.ones((3,3))),1.)-.2)/.6,0,1),(xs[ys<ys.min()+25].mean(),ys.min())))
    # elin kapattığı kalça: kenarı doğru çizgiyle tamamla, dokuyu yandan yansıt
    jr=r.copy(); ja=np.where(raw>.3,0,a); yb=476; NEW=r.copy(); M=np.zeros_like(a); Yb=np.arange(yb,yb+240)
    dl=cv2.dilate((raw>.1).astype('u1'),np.ones((19,19)))
    for side in (0,1):
        ed=np.array([np.where(a[y]>.5)[0][0 if side==0 else -1] for y in Yb]); ed=gaussian_filter1d(ed.astype('f4'),6); sl=np.polyfit(Yb[:90],ed[:90],1)[0]
        yt=236; q=np.where((a[yt]>.5)&(raw[yt]<.5)&(np.abs(np.arange(W)-515)<260))[0]; xt=q[0] if side==0 else q[-1]; e0=ed[0]
        ys=np.arange(175,yb); t=np.clip((yb-ys)/(yb-yt),0,1.3); E=e0+(-sl*(yb-yt))*0+ (xt-e0)*t   # kenar: bacaktan bele düz
        w=150; new=np.zeros((len(ys),w,3),'f4')
        for i,y in enumerate(ys):
            yy=min(2*yb-y,yb+239); x0=ed[yy-yb]; X=(x0+np.arange(w)*(1 if side==0 else -1)).astype('f4'); new[i]=cv2.remap(r,X[None],np.full((1,w),yy,'f4'),cv2.INTER_LINEAR)[0]
        ms=[]; gs=[]
        for i,y in enumerate(ys):
            X=np.round(E[i]+np.arange(w)*(1 if side==0 else -1)).astype(int); inn=np.where(dl[y,X]>0)[0]; m0=inn.max()+1 if len(inn) else 0
            ms.append(m0); gs.append(r[y,X[m0:m0+30]].mean(0)/np.maximum(new[i,m0:m0+30].mean(0),1) if 0<m0<w-30 else np.ones(3)*np.nan)
        gs=np.array(gs); ok=~np.isnan(gs[:,0]); gs=np.stack([gaussian_filter1d(np.interp(np.arange(len(ys)),np.where(ok)[0],gs[ok,c]),14,mode='nearest') for c in range(3)],1); fade=np.clip((yb-ys)/70.,0,1)[:,None]; gs=1+(gs-1)*fade
        for i,y in enumerate(ys):
            X=np.round(E[i]+np.arange(w)*(1 if side==0 else -1)).astype(int); NEW[y,X]=new[i]*gs[i]
            if ms[i]: M[y,X[:ms[i]]]=1
            elif y>300: M[y,X[:max(0,int((yb-y)*1.6))]]=np.clip((yb-y)/40.,0,1)
            ja[y,X]=1
            if side==0: ja[y,:X[0]]=0
            else: ja[y,X[0]+1:]=0
    M=np.maximum(M*(dl>0),G(cv2.dilate(M,np.ones((13,13))),9)); jr=NEW*M[...,None]+r*(1-M[...,None])
    # satır satır kazanç titremesini gider
    ja[:178]=0; ja=np.where(np.arange(H)[:,None]<466,np.clip((G(ja,1.0)-.3)/.55,0,1),ja)
    return jr,ja,hands
def figur(u,S=2.):
    rgb,al=kes(u['on'],u['ac'],S,u.get('golge',False)); rgb,al,u=yatir(rgb,al,u,S); H0,W0=al.shape; ys,xs=np.where(al>.5); mid=np.median(np.array([p for p in u['V']][len(u['V'])//2]))
    cx=u['V'][len(u['V'])//2][0]*S; col=np.where(al[:,int(cx)-20*2:int(cx)+40].min(1)>.5)[0]; hem=col.max()
    row=al[hem-30]>.5; l=int(cx); 
    while row[l]: l-=1
    r=int(cx)
    while row[r]: r+=1
    k=(r-l)/492.; yuk=u.get('boyun',0)*k; U_=max(0,int(yuk+500*k*.965-max(y for _,y in u['V'])*S-62*k+12)); rgb=np.pad(rgb,((U_,0),(0,0),(0,0))); al=np.pad(al,((U_,0),(0,0))); hem+=U_; H0+=U_; H=int(hem+1320*k); pad=lambda q:np.pad(q,((0,H-H0),(0,0))+((0,0),)*(q.ndim-2)) if H>H0 else q[:H]
    rgb,al=pad(rgb),pad(al); jr,ja,hands=jean_el(u['jean']); c0=515 if u['jean']=='buz' else 521
    jr,ja=aff(jr,ja,k,cx-c0*k,hem-214*k,W0,H); ja[:hem-20]=0
    sd=G(np.roll(al,int(18*k),0),12*k)*.6; jr=jr*(1-sd[...,None]); B,A=jr,ja
    for j,(g,ha,(wx,wy)) in enumerate(hands):
        side=al[:, :l-8] if j==0 else al[:, r+8:]; o=0 if j==0 else r+8; yy=np.where((side>.5).sum(1)>8)[0].max(); xx=np.where(side[yy-int(26*k)]>.5)[0]+o; sx=(xx.min()+xx.max())/2; w=xx.max()-xx.min()
        hs=k*.86; ang=np.deg2rad((9,-9)[j]); R=np.float32([[np.cos(ang)*hs,-np.sin(ang)*hs,0],[np.sin(ang)*hs,np.cos(ang)*hs,0]]); p=np.array([wx,wy+22]); R[:,2]=np.array([sx,yy-14*k])-R[:,:2]@p
        g2=cv2.warpAffine(g.astype('f4'),R,(W0,H),flags=cv2.INTER_CUBIC); h2=np.clip(cv2.warpAffine(ha.astype('f4'),R,(W0,H)),0,1); h2[:yy-int(40*k)]=0
        g2=g2*(1-.45*G(np.roll(al,int(10*k),0),9*k)[...,None]); B,A=over(B,A,g2,h2)
    B,A=over(B,A,rgb,al); V=[(x*S,y*S+U_) for x,y in u['V']]; hz=500*k; hr,ha=boyunlu(u.get('boyun',0)/500*760); s=hz/760; vy=max(y for _,y in V); hr,ha=aff(hr,ha,s,cx-hz/2,vy+62*k-hz*.965-yuk,W0,H)
    mk=poly((H,W0),[(0,0),(0,V[0][1])]+V+[(W0,V[-1][1]),(W0,0)],1.); cs=G(np.roll(mk,-int(10*k),0),9*k); sh=G(ha*mk,14*k)*.45*mk; B=B*(1-sh[...,None]); B,A=over(B,A,hr*(.55+.45*cs[...,None]),ha*mk)
    return crop(B,A)
def yap(no):
    import y,d; u=U[no]; Z=d.Z
    d.I.update({'on':crop(*kes(u['on'],u['ac'],golge=u.get('golge',False))),'ar':crop(*kes(u['ar'],u.get('aca',u['ac']),golge=u.get('golge',False))),'F2':figur(u)})
    B=d.bg(222,(3,1,-4),.79,13,9); y.logo(B,64,232,952); h=lambda k,w:w*d.I[k].height/d.I[k].width; w=404; gap=48; t=500+max(0,(970-h('ar',w)-h('on',w)-gap)/2)
    d.put(B,'ar',266,t,w=w); d.put(B,'on',266,t+h('ar',w)+gap,w=w); fh=u.get('fh',1160); d.put(B,'F2',794+u.get('dx',0),1460-fh,h=fh,fig=True)
    y.yaz(B,64,1540,u['ad'],y.F('i',30,100,600)); y.yaz(B,1016,1540,y.SITE,y.F('i',27,100,400),y.SOFT,'rs'); B.convert('RGB').save(f'k/{no}.png',compress_level=3); print(no,h('ar',w),h('on',w),t)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p: p.map(yap,sys.argv[1:])
    S=Image.new('RGB',(1640,1440))
    for i,k in enumerate(sys.argv[1:3]): S.paste(Image.open(f'k/{k}.png').resize((810,1440),3),(i*830,0))
    S.save('k/son.png')
    b=Image.new('RGB',(1900,1400))
    for i,k in enumerate(sys.argv[1:3]): b.paste(Image.open(f'k/{k}.png').crop((780,380,1620,1620)).resize((945,1395),3),(i*950,0))
    b.save('k/yakin.png')
