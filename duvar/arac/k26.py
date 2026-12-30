import sys;sys.path.insert(0,'.')
from kagit import *
from scipy import ndimage as nd
S='zaee-usa-flag-tasli-oversize-hoodie'
lg=Image.open('prod/on-siparis-london-tasli-oversize-hoodie-1.png').convert('L');b_=lg.point(lambda v:255*(v<128)).getbbox();lg=lg.crop(b_)
W,H=2700,2900;z=Kagit(W,H,seed=261);a,m,L,R=hazir(S,8,2180,3,seed=2);m=np.uint8(nd.binary_fill_holes(m));L,R=bolge(a,m,3);h,w=m.shape;print(R,h,w)
z.gecis(a,m,L,R,(W-w)//2,480,b1=.11,b2=.215,eg_=.07,seed=6);z.yazi('üç renk taş',150,95,240,rot=2,kal=700,koyu=1);z.cizgi([(160,385),(600,372),(1080,350)],6,.95,tek=2);z.logo(lg,2130,175,410)
A,F_=z.bas();Image.fromarray(A).save('tex/k26.png');Image.fromarray(F_).save('tex/k26f.png')
# ekran: taş haritası. Her taşın yeri fotoğraftan ızgarayla örneklenir
b=al(S,8);H0,W0=b.shape[:2];c=b[int(.36*H0):int(.53*H0),int(.27*W0):int(.73*W0)][110:520,90:1060].astype('f4');f=2.0;c=cv2.resize(c,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);ch,cw=c.shape[:2]
mk=np.uint8(cv2.GaussianBlur(c,(0,0),1.5).max(2)>88);mk=cv2.morphologyEx(mk,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(15,15)));mk=cv2.morphologyEx(mk,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9)));mk=cv2.dilate(mk,np.ones((7,3),'u1'));g=cv2.GaussianBlur(cv2.medianBlur(np.uint8(c.clip(0,255)),17).astype('f4'),(0,0),3);SW,SH=2800,1900;K=3;im=Image.new('RGB',(SW,SH),(44,46,53));d=ImageDraw.Draw(im);k=1.2;ox,oy=(SW-cw*k)/2+90,560
for x in range(int(ox)-100,int(ox+cw*k)+90,56):d.line([(x,oy-110),(x,oy+ch*k+110)],fill=(76,79,90),width=2)
for y in range(int(oy)-110,int(oy+ch*k)+111,56):d.line([(ox-100,y),(ox+cw*k+72,y)],fill=(76,79,90),width=2)
s_=15.6;say={'k':0,'g':0,'m':0};o=Image.new('RGB',(SW*2,SH*2));o.paste(im.resize((SW*2,SH*2)));D=ImageDraw.Draw(o)
for jj in range(int(ch/s_)+1):
    for ii in range(int(cw/s_)+1):
        x,y=(ii+.5)*s_,(jj+.5)*s_+4
        if x>=cw or y>=ch:continue
        r_,g_,b_=g[int(y),int(x)];mx=max(r_,g_,b_)
        if not mk[int(y),int(x)]:continue
        if r_>1.45*b_:q,t='k',(196,10,24)
        elif b_>1.45*r_:q,t='m',(14,40,204)
        elif 1:q,t='g',(226,228,232)
        else:continue
        say[q]+=1;X,Y=(ox+x*k)*2,(oy+y*k)*2;rr=s_*k*.43*2;D.ellipse([X-rr,Y-rr,X+rr,Y+rr],fill=t);hh=rr*.36;D.ellipse([X-rr*.35-hh,Y-rr*.35-hh,X-rr*.35+hh,Y-rr*.35+hh],fill=tuple(int(v+(255-v)*.45) for v in t))
print(say)
im=o.resize((SW,SH),Image.LANCZOS);d=ImageDraw.Draw(im);fo=ImageFont.truetype('fonts/Caveat.ttf',150);fo.set_variation_by_axes([700]);d.text((230,120),'taş haritası',font=fo,fill=(236,236,232));l=ImageOps.invert(lg).resize((330,int(lg.height*330/lg.width)),Image.LANCZOS) if 0 else lg.point(lambda v:255-v).resize((330,int(lg.height*330/lg.width)),Image.LANCZOS);im.paste((236,236,232),(SW-560,160),l)
for q,t in enumerate(((196,10,24),(226,228,232),(14,40,204))):
    y=640+q*190;d.ellipse([70,y,190,y+120],fill=t)
    if q==2:d.ellipse([54,y-16,206,y+136],outline=(236,236,232),width=5)
im.save('tex/k26e.png');u=Image.new('RGB',(2000,1180));u.paste(Image.fromarray(A).resize((1000,1074)),(0,0));u.paste(im.resize((1000,679)),(1000,0));u.save('t5.jpg')
