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
    if k==0:tam('d103',bul('premium-oversize-deri'),(9,.12),(4,.1),[('Deri Yaka Bomber',250,175,600),('Dik yaka, çapraz kapanan ön,\nlastikli etek.',500,66,400),('Bej ve haki.',3040,60,500)],24)
    elif k==1:tam('d104',bul('dokulu-desenli'),(2,.2),(0,.2),[('Dokulu Gömlek',250,180,600),('Kabartma labirent desen,\ntek cep.',500,66,400),('Krem.',3040,60,500)],41,True)
    else:tam('d105',bul('cerin'),(2,.3),(4,.15),[('CÉRIN Tişört',250,185,600),('Dal deseni etekten yana,\nsırtta omuza çıkıyor.',500,66,400),('Bebek mavisi.',3040,60,500)],59)
from multiprocessing import Pool
with Pool(3) as p:p.map(_f,range(3))
