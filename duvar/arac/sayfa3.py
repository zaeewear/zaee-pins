# konsept 2 sayfası: imza, site, notlar, gerçek yakın çekim dairesi
from kagit import *
bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s);W,H=2160,3840
class Sayfa:
    def __init__(z,F,Z=.93,y0=380,dx=0):
        f=cv2.resize(F,None,fx=Z,fy=Z,interpolation=cv2.INTER_AREA);z.p=np.ones((H,W,3),'f4');x0=(W-f.shape[1])//2+dx;n=min(f.shape[0],H-y0);z.p[y0:y0+n,x0:x0+f.shape[1]]=f[:n];z.Z,z.x0,z.y0=Z,x0,y0;z.ov=Image.new('L',(W*2,H*2),0);z.gr=Image.new('L',(W*2,H*2),0);z.d=ImageDraw.Draw(z.ov);z.g=ImageDraw.Draw(z.gr);z.C=[]
    es=None
    def n(z,x,y):
        if z.es and type(x) is int and type(y) is int:
            e,j=z.es;a,b,k=('px','py','k2') if y>2200 else ('ox','oy','k1');x,y=j[a]+(x-e[a])*j[k]/e[k],j[b]+(y-e[b])*j[k]/e[k]
        return z.n_(x,y)
    def n_(z,x,y):return int(z.x0+x*z.Z),int(z.y0+y*z.Z)
    def yz(z,t,x,y,b=92):
        fo=ImageFont.truetype('fonts/Caveat.ttf',b*2);fo.set_variation_by_axes([500])
        for i,s in enumerate(t.split('\n')):z.d.text((x*2,(y+i*b*.92)*2),s,font=fo,fill=255,anchor='mm')
    def cz(z,*P):z.g.line([v*2 for p in P for v in p],fill=255,width=6)
    def daire(z,im,x,y,R):
        c=cv2.resize(im,(2*R,2*R),interpolation=cv2.INTER_AREA if im.shape[0]>2*R else cv2.INTER_LANCZOS4);z.C.append((c,x,y,R))
    def bitir(z,o):
        p=z.p*(1-np.array(z.gr.resize((W,H),3))[...,None]/255*.30);p*=(1-np.array(z.ov.resize((W,H),3))[...,None]/255*.90)
        for c,x,y,R in z.C:
            yy,xx=np.mgrid[:2*R,:2*R];r=np.hypot(yy-R+.5,xx-R+.5);a=np.clip(R-r,0,1)[...,None];s=np.s_[y-R:y+R,x-R:x+R];p[s]=p[s]*(1-a)+c/255.*a;e=np.hypot(np.mgrid[:H,:W][0]-y,np.mgrid[:H,:W][1]-x);p*=(1-.88*np.clip(2.6-np.abs(e-R-1),0,1))[...,None]
        im=cv2.imread('/root/.claude/uploads/7b5979fc-e3f9-59f6-a985-c9da119ac994/0ba3c2b1-image.jpg',0)[20:145,15:170];im=cv2.resize(im,None,fx=16,fy=16,interpolation=cv2.INTER_CUBIC);im=np.uint8(bl(im.astype('f4'),11)<128)*255;im=cv2.resize(im,(330,int(330*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA)/255.;p[110:110+im.shape[0],90:420]*=(1-.97*im)[...,None]
        fo=ImageFont.truetype('fonts/Jost.ttf',132);fo.set_variation_by_axes([700]);o2=Image.new('L',(W*2,H*2),0);dd=ImageDraw.Draw(o2);t='WWW.ZAEEGIYIM.COM.TR';w=sum(dd.textlength(c,font=fo)+10 for c in t);x=(W*2-w)/2
        for c in t:dd.text((x,3665*2),c,font=fo,fill=255,anchor='lm');x+=dd.textlength(c,font=fo)+10
        p*=(1-np.array(o2.resize((W,H),3))[...,None]/255*.93);p*=np.clip(1+gur(91,(H,W),1.)*.004,0,1)[...,None];q=Image.fromarray(np.uint8(p.clip(0,1)*255+.5));q.save(o,quality=97,subsampling=0);q.resize((1080,1920),3).save('p1.jpg')
