import sys;sys.path.insert(0,'.')
from kagit import *
a=np.asarray(Image.open('prodb/zaee-camo-nakisli-oversize-premium-hoodie-0.png').convert('RGB'));H,W=a.shape[:2];print(W,H);k=W/364.
c=a[int(178*k):int((178+212)*k),int(92*k):int((92+178)*k)];h,w=c.shape[:2];f=2600/w;c=cv2.resize(c,(2600,int(h*f)),interpolation=cv2.INTER_LANCZOS4);h,w=c.shape[:2];print(w,h,f)
# alt köşelerdeki stüdyo fonu: satırı giysinin kendi kenarına hizala
g=cv2.GaussianBlur(c,(0,0),3);bg=(g.min(2)>225);lo=np.zeros(h);hi=np.full(h,w-1.)
for y in range(int(h*.80),h):
    r=~bg[y];m=w//2;l=np.where(~r[:260])[0];q=np.where(~r[w-260:])[0]
    lo[y]=l.max()+14 if len(l) else 0;hi[y]=w-260+q.min()-14 if len(q) else w-1
lo=np.maximum.accumulate(lo);hi=np.minimum.accumulate(hi);lo=cv2.GaussianBlur(lo.reshape(-1,1),(1,0) if 0 else (1,81),20).ravel();hi=cv2.GaussianBlur(hi.reshape(-1,1),(1,81),20).ravel()
print('kenar',lo.max(),hi.min());xx=np.arange(w)[None]/(w-1);mx=(lo[:,None]+(hi-lo)[:,None]*xx).astype('f4');my=np.repeat(np.arange(h,dtype='f4')[:,None],w,1);c=cv2.remap(c,mx,my,cv2.INTER_LANCZOS4)
Image.fromarray(c).save('tex/k11.png')
Y,X=np.mgrid[:h,:w].astype('f4');e=np.minimum(np.minimum(X,w-1-X)/w,np.minimum(Y,h-1-Y)/w);A=np.clip((e-.035)/.07,0,1);A=A*A*(3-2*A);Image.fromarray(np.dstack([c,np.uint8(A*255)])).save('tex/k11f.png')
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
def mask(wd):l=lg.resize((wd,int(lg.height*wd/lg.width)),Image.LANCZOS);return Image.fromarray(255-np.asarray(l))
# kapak içi baskı
L=mask(1500);im=Image.new('RGBA',L.size,(18,18,19,0));im.putalpha(L);im.save('tex/k11l.png');print(L.size)
# askı etiketi: siyah karton, kırık beyaz logo
im=Image.new('RGBA',(600,1000),(17,17,18,255));L=mask(400);im.paste((236,232,222,255),(100,430),L);d=ImageDraw.Draw(im);f_=ImageFont.truetype('fonts/Anton_400Regular.ttf' if os.path.exists('fonts/Anton_400Regular.ttf') else 'fonts/Caveat.ttf',46);d.text((300,860),'L',font=f_,fill=(236,232,222),anchor='mm');d.ellipse((276,70,324,118),fill=(0,0,0,0));im.save('tex/k11e.png')
# yuvarlak çıkartma
im=Image.new('RGBA',(800,800),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((6,6,794,794),fill=(17,17,18,255));L=mask(520);im.paste((240,237,228,255),(140,400-L.height//2),L);im.save('tex/k11s.png')
Image.fromarray(c).resize((1000,int(1000*h/w))).save('t5.jpg')
