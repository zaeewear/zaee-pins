from o3 import *
O='/tmp/claude-0/s/162512435947/scratchpad/o/'
def foto(n,cx,cy,w,arka=0.):
    a=cv2.imread(O+n+'.png')[...,::-1].astype('f4')/255;k=w/a.shape[1];M=np.array([[k,0,cx-w/2],[0,k,cy-k*a.shape[0]/2]],'f4');return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderValue=(arka,)*3).clip(0,1)
def yerel(g,r=60,k=1.):
    b=cv2.resize(gf(cv2.resize(g,(600,750),interpolation=cv2.INTER_AREA),r/4),(W,H));s=cv2.resize(np.sqrt(gf(cv2.resize((g-b)**2,(600,750),interpolation=cv2.INTER_AREA),r/4)),(W,H));return (g-b)/(s+.06)*k
def fotokopi(g,t=.42,sert=5.,gren=.30,yer=.12,seed=3):
    """yüksek kontrast fotokopi baskı: ince gren, keskin siyah-beyaz"""
    q=g-t+yer*yerel(g,40);q=q+gren*.5*noise(2.2,seed)*.55+gren*.25*noise(4.5,seed+1);return aa(q*sert,1.)
def kirik(seed=5):
    """katlanmış kâğıt izi"""
    r=np.random.default_rng(seed);m=np.zeros((H,W),'f4')
    for i in range(16):
        x,y=r.uniform(0,W),r.uniform(0,H);a=r.uniform(0,3.14);L=r.uniform(300,1300);P=[(x+np.cos(a)*t+r.normal(0,14),y+np.sin(a)*t+r.normal(0,14)) for t in np.linspace(0,L,9)];m=np.maximum(m,blade(spline(P),r.uniform(2,5)))
    return m*np.clip(.5+.5*noise(30,seed,2),0,1)*np.clip(.6+.5*noise(5,seed+2),0,1)
def yazi_blok(m,L,x,y,h,al=0,f='michroma'):
    for i,s in enumerate(L):
        g=text(s,f,200);w=h*g.shape[1]/g.shape[0];m=put(g,x+(w/2 if al==0 else -w/2),y+i*h*2.0,w,h,m=m)
    return m
def kaplan():
    a=foto('kaplan',1200,1830,1950);g=a.mean(-1);l=np.clip((g-.045)/.80,0,1)**.85;l=np.clip(l+.07*yerel(g,30),0,1)
    ton=np.stack([np.interp(l,[0,.25,.55,.85,1],v) for v in([.02,.42,.86,.97,1],[.02,.13,.40,.80,.95],[.02,.05,.15,.58,.86])],-1).astype('f4');c=np.clip(a*.35+ton*.65,0,1);gr=noise(2.2,3)*.10+noise(4,5)*.05;c=np.clip(c+gr[...,None]*(.25+l[...,None]),0,1)
    al=np.clip((g-.05)*9,0,1)*np.clip(1-((np.hypot((X-1200)/1010,(Y-1830)/1120)-.86)/.14),0,1);im=zemin('#070606')
    f=lambda x,y:(x,y+110*np.cos((x-1200)/980*np.pi/2)*(y>700)*((y-700)/300).clip(0,1)*-1)
    B=[(250,330,540,700),(780,340,500,640),(1270,340,430,640),(1690,330,460,700)];ms=kelime('ZAEe','dis',B,f,yum=2);m=ust(ms,8)
    v,_=vor(120,9,1.6);cat=np.exp(-(v/3.6)**2)*np.clip(.55+.8*noise(160,4,2),0,1);t=np.clip((Y-300)/800,0,1)[...,None];lc=hx('#8E1512')*(1-t)+hx('#C22A12')*t;lc=lc*(1+.20*noise(26,8,3)[...,None]);kn=np.clip(aa(sdf(m))-aa(sdf(m)-7),0,1)
    lc=np.clip(lc+cat[...,None]*hx('#FFA62B')*1.0,0,1);lc=over(lc.astype('f4'),full('#F2861E'),kn*.9);im=over(im,lc,m*worn(6,-.7,1,4));gl=cv2.resize(gf(cv2.resize(m*cat,(600,750),interpolation=cv2.INTER_AREA),9),(W,H));im=im+gl[...,None]*hx('#FF5A10')*.6
    im=im*(1-al[...,None])+c*al[...,None];d=np.zeros((H,W),'f4');d=yazi_blok(d,['ZAEEHUNTER'],200,2700,30);d=yazi_blok(d,['QUIET UNTIL IT MOVES.','NOTHING LEFT TO PROVE.'],200,2760,17);d=yazi_blok(d,['ZAEE STUDIO'],2200,2700,30,1);d=yazi_blok(d,['DRAWN FOR THE STREET.','WORN AFTER DARK.'],2200,2760,17,1);im=over(im,full('#E9E4DA'),d)
    save(im,'kaplan')
def eldiven():
    a=foto('eldiven',1200,1400,2000,1.);g=a.mean(-1);b=1-fotokopi(g,.40,4.,.26,.10);im=full('#F1F0ED')*np.ones((H,W,3),'f4')*(1+.012*noise(4,2))[...,None];k=np.clip((.94-g)*14,0,1);b=b*np.clip(k*1.6,0,1);im=over(im,full('#101012'),b);t=put(text('ZAEE','dela-gothic-one',400,.02),1200,2700,420);im=over(im,full('#101012'),t);save(im,'eldiven')
def maske():
    a=foto('maske',1200,1500,2100);g=a.mean(-1);b=fotokopi(np.clip(g*1.15,0,1),.36,4.5,.30,.13);b*=np.clip((g-.06)*14,0,1);im=zemin('#070707');im=over(im,full('#3A3A3C'),kirik()*.55);im=over(im,full('#ECEBE7'),b)
    r=yc(820,1990,300,74,4);im=over(im,full('#B3151B'),r);im=over(im,full('#F4F2EE'),put(text('ZAEE','knewave',300,.02),820,1990,190));save(im,'maske')
def kartal():
    a=foto('kartal',1200,1450,2300);g=a.mean(-1);b=fotokopi(np.clip(g*1.2,0,1),.34,4.5,.28,.13);b*=np.clip((g-.06)*14,0,1);save(over(zemin(),full('#F2F1EC'),b),'kartal')
if __name__=='__main__':globals()[sys.argv[1]]()
