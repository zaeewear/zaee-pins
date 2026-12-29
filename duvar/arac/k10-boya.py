import sys;sys.path.insert(0,'.')
from kagit import *
# altı rengin gerçek kumaşı (ürün fotoğrafının göğsünden eteğine), tek dosyada yan yana
S='acid-wash-oversize-sweatshirt';TW,TH=900,2108;at=np.zeros((TH,TW*6,3),np.uint8);rn=[]
for j,(i,y0) in enumerate(((3,.335),(5,.335),(6,.35),(7,.362),(8,.335),(9,.345))):
    a=al(S,i)[...,:3];H,W=a.shape[:2];cx={3:.505,5:.50,6:.51,7:.505,8:.50,9:.51}[i];w=.205*W;h=w*TH/TW;c=a[int(y0*H):int(y0*H+h),int(cx*W-w/2):int(cx*W+w/2)];print(i,(y0*H+h)/H);at[:,j*TW:(j+1)*TW]=cv2.resize(c,(TW,TH),interpolation=cv2.INTER_LANCZOS4);rn.append(np.median(c[int(h*.86):].reshape(-1,3),0).round().tolist())
v=np.linspace(0,1,TH);A=np.clip((.735-v)/.10,0,1);A=A*A*(3-2*A);A=np.repeat(np.uint8(A*255)[:,None],TW*6,1);print(rn);json.dump(rn,open('tex/k10.json','w'))
isl=np.clip((v-.60)/.16,0,1);isl=isl*isl*(3-2*isl);Image.fromarray(np.uint8(np.clip(at*(1-.30*isl[:,None,None]),0,255))).save('tex/k10w.png');Image.fromarray(at).save('tex/k10.png');Image.fromarray(np.dstack([at,A])).save('tex/k10f.png')
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
for j,ad in enumerate(('lacivert','kahve','buz mavisi','turuncu','bej','pembe')):
    z=Kagit(860,330,seed=60+j);z.yazi(ad,50,30,230,rot=1.5,kal=700,koyu=1);z.logo(lg,655,262,160);r=z.bas();Image.fromarray(r[0]).save(f'tex/k10e{j}.png')
Image.fromarray(at).resize((1800,703)).save('t5.jpg')
