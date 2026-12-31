import sys,numpy as np,cv2;sys.argv=['x','yok']+sys.argv[1:]
src=open('kap7.py').read().split("if sys.argv[1]=='studyo'")[0].replace("if len(sys.argv)>2: MD","if 0: MD");exec(src)
for k in sys.argv[2:]:
    t,sub=MD[k][:2];im=cv2.imread(f'd7/{k}_o.png');h,w=2000,1500;Z0=0 if k=='i527' else 1;m0=Z0*cv2.resize(np.load(f'd7/{k}.npy').astype('f'),(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
    top=slice(0,620);g3=im[top].astype('f')/255;f=cv2.ximgproc.guidedFilter(g3,m0[top],4,2e-5)
    # ince kenar: once sert ic cekirdek, disinda yalniz filtreyi dar aralikta kullan
    m=m0.copy();m[top]=np.clip((np.minimum(f,m0[top]*1.15)-.52)/.4,0,1)
    # zemin rengi sizmasini gider: yari saydam piksellerde renk = (goruntu - (1-a)*zemin)/a
    bg=cv2.inpaint(cv2.resize(im[top],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(cv2.resize(m0[top],None,fx=.25,fy=.25)>.03).astype('uint8')*255,5,cv2.INPAINT_TELEA);bg=cv2.resize(bg,(w,620)).astype('f')
    A=m[top][...,None];FG=np.where(A>.02,(im[top]-(1-A)*bg)/np.maximum(A,.25),im[top]).clip(0,255);FG=np.where((A>.02)&(A<.98),FG,im[top])
    G=np.zeros((h,w),'f');G[62:62+lh,62:62+lw]=np.asarray(logo)/255.;gr=cv2.cvtColor(im,6)[62:62+lh].astype('f');b=m0[62:62+lh]<.2;c=255. if k=='i527' else 18. if gr[b].mean()>140 else 255.
    o2=im.astype('f');Z=o2[top]*(1-G[top][...,None])+c*G[top][...,None];on=(G[top]>0)[...,None];o2[top]=np.where(on,Z*(1-A)+FG*A,o2[top])
    q=np.zeros((h,1,1),'f');q[-560:,0,0]=np.linspace(0,1,560)**1.35*.72;o2=o2*(1-q)
    p=Image.fromarray(o2.clip(0,255).astype('uint8')[...,::-1]);yazi(p,t,sub,'white');p.save(f'kap7/{k}.jpg',quality=95)
