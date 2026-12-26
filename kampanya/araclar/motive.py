"""Motive 2M serisi: sirttaki dev tas yildiz ana kare, yuvarlak mercekte on yuz ve kalp-22 detayi."""
import sys
from ortak import *
D='u7/'
# h: arka kare(foto,x0,x1 govde), f: on kare (foto, merkez x,y, cap), d: detay
K={
'siyah':dict(h=('00',-.02,.60),f=('02',.52,.34,.80),d=('02',.515,.385,.20),t=('AFTER','HOURS'),s='BLACK',bg=(150,154,164),clip=.555,sag=1),
'beyaz':dict(h=('04',.02,.97),f=('05',.50,.36,.86),d=('05',.53,.385,.26),t=('WHITE','LIE'),s='WHITE',bg=(126,140,160)),
'mavi':dict(h=('07',.09,.98),f=('13',.53,.34,.80),d=('15',.655,.46,.62),t=('BLUE','HOUR'),s='BLACK / BLUE',bg=(96,122,206)),
'kirmizi':dict(h=('16',.06,.98),f=('20',.50,.36,.80),d=('18',.47,.385,.22),t=('RED','ALERT'),s='BLACK / RED',bg=(196,62,66)),
'pembe':dict(h=('23',.02,.98),f=('24',.50,.36,.84),d=('24',.475,.395,.22),t=('PINK','NOISE'),s='BLACK / PINK',bg=(224,150,172)),
'bebek-pembesi':dict(h=('27',.12,.88),f=('26',.44,.34,.74),d=('26',.40,.365,.22),t=('SUGAR','RUSH'),s='BABY PINK',bg=(196,120,140)),
'kirmizi-mercan':dict(h=('29',.06,.96),f=('31',.50,.36,.84),d=('30',.50,.66,.62),t=('CORAL','CRUSH'),s='WHITE / CORAL',bg=(222,120,104),sag=1),
'seker-pembesi':dict(h=('33',.02,.98),f=('34',.48,.36,.86),d=('35',.50,.70,.60),t=('CANDY','COAT'),s='WHITE / CANDY PINK',bg=(214,140,176),sag=1),
'bordo':dict(h=('38',.02,.96),f=('40',.50,.36,.86),d=('40',.40,.40,.24),t=('SLOW','BURN'),s='BURGUNDY',bg=(206,150,140)),
'saks-mavi':dict(h=('44',.04,.94),f=('45',.50,.38,.86),d=('45',.50,.435,.26),t=('TRUE','BLUE'),s='ROYAL BLUE',bg=(170,192,228)),
'baby-blue':dict(h=('51',.02,.98),f=None,d=('51',.50,.475,.24),t=('CLOUD','NINE'),s='BABY BLUE',bg=(92,128,178)),
'lacivert':dict(h=('52',.02,.98),f=None,d=('52',.51,.50,.24),t=('NORTH','STAR'),s='WHITE / NAVY',bg=(44,58,110)),
}
def cut(I,M,bg,box,w,h):
    i=np.clip(crop0(I,*box,w,h),0,1);m=np.clip(crop0(M,*box,w,h),0,1);m=np.clip((cv2.erode(m,np.ones((5,5)))-.15)/.8,0,1);return i,m
def lens(C,cx,cy,r,p,ring=5*S):
    yy,xx=np.mgrid[0:H,0:W].astype('f4');d=np.hypot(xx-cx,yy-cy)
    sh=np.clip(1-(d-r)/(26*S),0,1)**2*.35*(d>r);C*=(1-sh)[...,None]
    a=np.clip(r+ring-d,0,1)[...,None];C[:]=C*(1-a)+a*np.array([.98,.98,.97],'f4')
    x,y=int(cx-r),int(cy-r);n=int(2*r);L=np.zeros_like(C);L[y:y+n,x:x+n]=p
    a=np.clip(r-d,0,1)[...,None];C[:]=C*(1-a)+a*L
def square(D_,q,n,bg,flat):
    f,cx,cy,w=q;I,M=load(D_,f,not flat);A=I.shape[1]/I.shape[0];b=(cx-w/2,cy-w*A/2,w)
    if flat: return np.clip(comp.crop(I,*b,n,n),0,1)
    i,m=cut(I,M,bg,b,n,n);B=np.array(bg,'f4')/255*1.12;return i*m[...,None]+np.minimum(B,1)*(1-m[...,None])
def run(n):
    k=K[n];f,x0,x1=k['h'];I,M=load(D,f)
    if k.get('clip'): M=M*(np.arange(M.shape[1])<k['clip']*M.shape[1])
    ys=np.where(M.max(1)>.5)[0];top=ys[0]/M.shape[0];w=(x1-x0)*1.12;A=I.shape[1]/I.shape[0]
    hh=w*A*H/W;ty=.19 if k['f'] else .215;box=(x0-(w-(x1-x0))/2,top-ty*hh,w)
    i,m=cut(I,M,k['bg'],box,W,H)
    yy,xx=np.mgrid[0:H,0:W].astype('f4');r=np.hypot((xx-W/2)/W,(yy-H*.45)/H*.9);B=np.array(k['bg'],'f4')/255
    bg=np.clip(B*(1.22-.62*r)[...,None],0,1)
    F1=fit('Syne.ttf',k['t'][0],W-72*S,[800]);t=Image.new('L',(W,H),0);d=ImageDraw.Draw(t)
    f1=fit('Syne.ttf',k['t'][0],W-76*S,[800]);f2=fit('Syne.ttf',k['t'][1],W-76*S,[800]);sz=min(f1.size,f2.size,270*S);ff=font('Syne.ttf',sz,[800])
    cap=sz*.70;y1=100*S+cap;d.text((38*S,y1),k['t'][0],font=ff,fill=255,anchor='ls');d.text((W-38*S,y1+cap+26*S),k['t'][1],font=ff,fill=255,anchor='rs')
    a=np.asarray(t,'f4')[...,None]/255;bg=bg*(1-a)+a*np.array([.985,.98,.97],'f4')
    ms=np.roll(m,16*S,0);ms[:16*S]=0;sh=cv2.GaussianBlur(ms,(0,0),24*S)[...,None];bg=bg*(1-.32*sh);C=(i*m[...,None]+bg*(1-m[...,None])).astype('f4')
    y=np.linspace(0,1,H)[:,None,None];C*=1-.45*np.clip((y-.86)/.14,0,1)
    if k['f']: lens(C,(W-194*S if k.get('sag') else 194*S),1118*S,150*S,square(D,k['f'],300*S,k['bg'],False))
    r2=102*S if k['f'] else 108*S;lens(C,W-r2-46*S,(820 if k.get('sag') else 1166 if k['f'] else 478)*S,r2,square(D,k['d'],int(2*r2),k['bg'],k['d'][0] in('15','30','35','51','52') or True))
    def draw(im):
        F=txt.F;dark=sum(k['bg'])>330
        def top(d): txt.line(d,40*S,60*S,'MOTIVE 2M OVERSIZE HOODIE',F('Bold',17*S),2.6*S,'l');txt.line(d,1040*S,60*S,k['s'],F('Bold',17*S),3.6*S,'r')
        text(im,top,(26,24,28) if dark else (250,249,247),0)
        text(im,lambda d:(txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,540*S,1318*S,'S   M   L   XL',F('Medium',16*S),3*S,'c'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),shadow=1.4,r=7)
    finish(C,f'motive-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
