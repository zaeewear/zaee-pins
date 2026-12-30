import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='yikamali-script-baskili-oversize-zip-hoodie'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
print(al(S,3).shape)
W,H=2700,3150;z=Kagit(W,H,seed=95);a,m,L,R=hazir(S,3,2350,3,seed=2);h,w=m.shape;gx,gy=(W-w)//2,540;print(R,h,w)
z.gecis(a,m,L,R,gx,gy,b1=.24,b2=.40,eg_=.10,seed=5);z.yazi('script zip',140,90,250,rot=2,kal=700,koyu=1);z.cizgi([(150,370),(500,356),(930,330)],6,.95,tek=2);z.logo(lg,2110,170,410)
z.yazi('el yazısı baskı',300,gy+h+50,140,rot=2,koyu=1);z.cizgi([(980,gy+h+85),(1200,gy+h+60),(1330,gy+h-50)],5,.85,ok=True)
A,F_=z.bas();Image.fromarray(A).save('tex/k15.png');Image.fromarray(F_).save('tex/k15f.png')
# yazı: füme kumaştaki açık gri baskı
g=a.astype('f4').mean(2);me=cv2.erode(m,np.ones((7,7),'u1'));bg=cv2.medianBlur(np.uint8(g),255).astype('f4');ink=np.uint8((g-bg>38)&(me>0));ink=cv2.morphologyEx(ink,cv2.MORPH_OPEN,np.ones((4,4),'u1'))
np.save('v4/k15ink.npy',ink)
o=Image.new('RGB',(2100,1200));o.paste(Image.fromarray(A).resize((1000,1166)),(0,0));o.paste(Image.fromarray(255-ink*255).resize((1080,int(1080*h/w))),(1010,0));o.save('t5.jpg')
