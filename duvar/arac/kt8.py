import sys;_v=sys.argv;sys.argv=['kt4.py','-'];_s=open('kt4.py').read();_i=_s.index("    if k=='k':");exec(compile(_s.replace("    else:dergi('d92'","    elif 0:dergi('d92'"),'k','exec'))
def tam(ad,S,sol,sag,T,no,ters=False,r=(1560,2080)):
    pw,ph=2700,3700;q=Image.new('RGB',(2*pw,ph),(244,243,240));d=ImageDraw.Draw(q);X0=270 if ters else pw+270
    def fo_(i,w,h,dy):
        a=Image.fromarray(al(S,i)[...,:3]);rr=w/h;W_,H_=a.size;cw=min(W_,H_*rr);ch=cw/rr;x=(W_-cw)/2;y=(H_-ch)*dy;return a.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((w,h),3)
    q.paste(fo_(sol[0],pw,ph,sol[1]),(pw if ters else 0,0));q.paste(fo_(sag[0],*r,sag[1]),(X0,900))
    for t,y,z,w_ in T:d.text((X0,y),t,font=fo('Jost.ttf',z,w_),fill=(20,20,24),spacing=int(z*.30))
    l=lg.resize((380,int(lg.height*380/lg.width)),Image.LANCZOS);q.paste(Image.new('RGB',l.size,(18,18,22)),((pw if ters else 2*pw)-650,ph-300),l.point(lambda v:255-v));d.text((270 if ters else 2*pw-270,250 if not ters else ph-270),str(no),font=fo('Jost.ttf',50,500),fill=(22,22,26),anchor='la' if ters else 'ra')
    g=np.array(q).astype('f4');X=np.mgrid[:ph,:2*pw][1];v=np.abs(X-pw)/pw;g*=(1-.12*np.exp(-(v/.045)**2))[...,None];q=Image.fromarray(np.uint8(g));q.save(f'tex/{ad}.png');q.resize((1080,740),3).save(f'{ad}_k.jpg')
T_=sys.argv
def _f(k):
    if k==0:tam('d97',bul('premium-kadife-dokulu'),(5,.25),(0,.2),[('Kadife Dokulu Ceket',250,150,600),('Denim kalıp, yer yer aşınmış\nkadife yüzey.',500,66,400),('Gri, siyah ve bordo.',3040,60,500)],41)
    elif k==1:tam('d98',bul('leopar'),(2,.35),(0,.2),[('Desenli Ceket',250,180,600),('Kısa yaka, boydan düğme.\nDesen kollarda da sürer.',500,66,400),('Geometrik ya da leopar.',3040,60,500)],56,True)
    else:tam('d99',bul('crop-boy'),(5,.25),(8,.2),[('Crop Boy Yağmurluk',250,150,600),('Astarlı, kapüşonlu.\nBeli kısa, kolu geniş.',500,66,400),('Buğday ve siyah.',3040,60,500)],63)
from multiprocessing import Pool
with Pool(3) as p:p.map(_f,range(3))
