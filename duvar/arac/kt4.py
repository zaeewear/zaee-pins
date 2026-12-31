import re
s=open('kt.py').read();a=s.index('P=[[');b=s.index('W,H=2480')
X='ekose-oversize-ic';RD='r-drop-premium-keten';FL='flame-nakisli';EY='eye-of-horus';M2='2m-motive';YD='yildiz-desenli';CH='cheetah';SA='star-arc'
US='zaee-usa-flag';LO='on-siparis-london';FU='on-siparis-ful';KU='on-siparis-kamuflaj-uzun';KI='on-siparis-kirmizi-nakis';DA='on-siparis-dantel';ZE='zaee-edition-nakisli';SC='star-nakisli-premium-oversize-cropped';VN='vnm-nakisli-premium';TK='tasli-kanat-oversize';BZ='baskili-oversize-zipp-hoodie';RB='rb-nakisli';DD='desenli-oversize-triko-kazak'
P=[[(TK,7,'Zaeestudio Tişört','Önü baskılı'),('cherry-kiss',0,'Cherry Kiss Tişört','Siyah, taş işlemeli'),(TK,8,'Kanat Tişört','Sırtı taş işlemeli'),(CH,3,'Cheetah Tişört','Siyah, baskılı'),(KU,0,'Kamuflaj Uzun Kol','Kolları yazılı'),('hrdstudios',2,'HrdStudios Tişört','Sırtı baskılı'),('tribal-heart',0,'Tribal Heart Tişört','Siyah, taş işlemeli'),(KI,3,'Kamuflaj Uzun Kol','Kırmızı nakışlı'),('vnm-premium-tasli',2,'VNM Tişört','Taş işlemeli')],
[(FL,5,'Flame Eşofman','Lacivert, nakışlı'),(EY,7,'Eye of Horus Eşofman','Pembe, nakışlı'),(FL,0,'Flame Eşofman','Siyah, nakışlı'),('dino-nakisli',6,'Dino Eşofman','Bordo, nakışlı'),(EY,0,'Eye of Horus Eşofman','Gri, nakışlı'),('dino-nakisli',5,'Dino Eşofman','Lacivert, nakışlı'),(FL,7,'Flame Eşofman','Pembe, nakışlı'),('dino-nakisli',4,'Dino Eşofman','Siyah, nakışlı'),(EY,6,'Eye of Horus Eşofman','Bordo, nakışlı')],
[(US,8,'USA Hoodie','Yazısı taş işlemeli'),(DA,6,'Dantel Kanat Hoodie','Sırtı dantelli'),(LO,2,'London Hoodie','Bayrağı taş işlemeli'),('zs-sirt-baskili',0,'ZAEESTUDIO Hoodie','Sırtı baskılı'),(FU,2,'Full Taşlı Hoodie','Siyah, taş işlemeli'),('zaee-camo-nakisli-oversize-premium',0,'Camo Hoodie','Nakış detaylı'),('desert-soul-premium-d',3,'Desert Soul Zip','Sırtı nakışlı'),(BZ,7,'Tribal Zip Hoodie','Krem kahverengi'),(BZ,5,'Tribal Zip Hoodie','Siyah antrasit')],
[(DD,0,'Desenli Kazak','Siyah gri'),(RB,7,'R Nakışlı Kazak','Bordo triko'),('graffiti-desenli',0,'Graffiti Kazak','Siyah beyaz'),(RB,6,'R Nakışlı Kazak','Kahverengi triko'),(YD,5,'Yıldız Kazak','Pembe desenli'),('vintage-grafik-desenli',4,'Vintage Grafik Kazak','Bordo triko'),('dis-desenli-oversize-triko-kazak',3,'Diş Desenli Kazak','Bordo triko'),(RB,0,'R Nakışlı Kazak','Siyah triko'),(YD,3,'Yıldız Kazak','Mor desenli')],
[(ZE,0,'ZAEE Edition Zip','Cropped, nakışlı'),(SC,0,'STAR Cropped Zip','Nakışlı'),(VN,0,'VNM Cropped Zip','Nakışlı'),(SC,4,'STAR Cropped Zip','Nakışlı'),('star-her-mevsim',5,'STAR Double Zip','Siyah, nakışlı'),(ZE,4,'ZAEE Edition Zip','Cropped, nakışlı'),(VN,4,'VNM Cropped Zip','Nakışlı'),('her-mevsim-giyilebilen-double',6,'ZAEÉ Double Zip','Siyah, nakışlı'),(SC,5,'STAR Cropped Zip','Nakışlı')]]
s=s[:a]+s[b:];s=s.replace("tex/n5{n}","tex/d7{n}").replace("700 if n==2","700 if n==1")
c=s.index("def dergi");e=s.index("if __name__")
D='''
def dergi(ad,U,T,no,ton,FT_):
    pw,ph=2700,3700;Y,X=np.mgrid[:ph,:2*pw].astype('f4');u=(X%pw)/pw;v=np.where(X<pw,1-u,u);g=.93-.05*np.clip(Y/ph-.3,0,1)-.10*np.exp(-(v/.05)**2);g+=cv2.resize(np.random.default_rng(3).normal(0,.007,(12,18)).astype('f4'),(2*pw,ph),interpolation=cv2.INTER_CUBIC);im=np.repeat(g[...,None],3,2)*np.array(ton,'f4')
    for S_,i,cx,cy,w,r in U:
        a=al(bul(S_),i)[...,:3].astype('f4');bg=np.median(a[:20].reshape(-1,3),0);m=(np.abs(a-bg).max(2)>16);from scipy import ndimage as nd
        m=cv2.morphologyEx(np.uint8(m),cv2.MORPH_OPEN,np.ones((5,5),np.uint8));n_,l_,st_,_=cv2.connectedComponentsWithStats(m);m=np.uint8(nd.binary_fill_holes(l_==1+st_[1:,4].argmax()));m=cv2.erode(m,np.ones((3,3),np.uint8));ys,xs=np.where(m);y0,x0=max(0,ys.min()-20),max(0,xs.min()-20);a=a[y0:ys.max()+20,x0:xs.max()+20];m=m[y0:ys.max()+20,x0:xs.max()+20]
        k=w/a.shape[1];M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),r,k);M[0,2]+=cx-a.shape[1]/2;M[1,2]+=cy-a.shape[0]/2
        A=cv2.warpAffine(a/255,M,(2*pw,ph),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);al_=cv2.GaussianBlur(cv2.warpAffine(m.astype('f4'),M,(2*pw,ph)),(0,0),1.3);q_=cv2.resize(np.roll(al_,(34,22),(0,1)),None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA);sh=cv2.resize(cv2.GaussianBlur(q_,(0,0),6),(2*pw,ph));im*=(1-.24*sh*(1-al_))[...,None];im=im*(1-al_[...,None])+A*al_[...,None]
    q=Image.fromarray(np.uint8(im.clip(0,1)*255));d=ImageDraw.Draw(q)
    for t,x,y,z,w_ in T:d.text((x,y),t,font=fo(FT_,z,w_),fill=(20,20,24),spacing=int(z*.30))
    l=lg.resize((380,int(lg.height*380/lg.width)),Image.LANCZOS);k=Image.new('RGB',l.size,(18,18,22));q.paste(k,(2*pw-270-380,ph-300),l.point(lambda v:255-v));d.text((270,ph-270),str(no),font=fo('Jost.ttf',50,500),fill=(22,22,26));d.text((2*pw-270,250),str(no+1),font=fo('Jost.ttf',50,500),fill=(22,22,26),anchor='ra');q.save(f'tex/{ad}.png');q.resize((1080,740),3).save(f'{ad}_k.jpg')
'''
Mn='''
if __name__=='__main__':
    k=sys.argv[1]
    if k=='k':
        with PX(2) as p:list(p.map(sayfa,range(5)))
        O=Image.new('RGB',(2000,570),(90,90,90))
        for n in range(5):q=Image.open(f'tex/d7{n}.png');q.thumbnail((395,560));O.paste(q,(n*400,0))
        O.save('kt4.jpg')
    elif k=='e':dergi('d91',[('ekose-oversize-ic',4,1350,2130,2150,-4),('ekose-oversize-ic',0,2700+930,1270,1330,5),('ekose-oversize-ic',5,2700+1760,2290,1330,-5)],[('Ekose Gömlek',270,240,190,600),('İç tişört detaylı gömlek.\\nBalon kol, lastikli etek.',270,500,66,400),('Bordo',270,3230,60,500),('Gri',2700+270,1960,60,500),('Haki',2700+1100,2980,60,500)],36,(1.,.985,.955),'Jost.ttf')
    elif k=='b':dergi('d93',[('baskili-oversize-zipp-hoodie',7,1350,1990,1880,-3),('baskili-oversize-zipp-hoodie',5,2700+1350,1900,1850,4)],[('Tribal Zip',270,240,190,600),('Göğüsten kola akan tribal baskı.\\nÖnde boydan fermuar.',270,500,66,400),('Krem ve kahverengi',270,3230,60,500),('Siyah ve antrasit',2700+270,3230,60,500)],44,(1.,.988,.965),'Jost.ttf')
    elif k=='t':
        pw,ph=2700,3700;q=Image.new('RGB',(2*pw,ph),(244,243,240));d=ImageDraw.Draw(q);S='falling-detail-oversize-triko-kazak'
        def fo_(i,w,h,dy):
            a=Image.fromarray(al(S,i)[...,:3]);r=w/h;W_,H_=a.size;cw=min(W_,H_*r);ch=cw/r;x=(W_-cw)/2;y=(H_-ch)*dy;return a.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((w,h),3)
        q.paste(fo_(4,pw,ph,.25),(0,0));q.paste(fo_(5,1560,2080,.2),(pw+270,900))
        for t,x,y,z,w_ in(('Falling Triko',pw+270,250,190,600),('Bordo ve siyah, örgüde iki renk.\\nDesen önden kollara taşar.',pw+270,520,66,400),('Arkada desen devam ediyor.',pw+270,3040,60,500)):d.text((x,y),t,font=fo('Jost.ttf',z,w_),fill=(20,20,24),spacing=int(z*.30))
        l=lg.resize((380,int(lg.height*380/lg.width)),Image.LANCZOS);q.paste(Image.new('RGB',l.size,(18,18,22)),(2*pw-650,ph-300),l.point(lambda v:255-v));d.text((2*pw-270,250),'61',font=fo('Jost.ttf',50,500),fill=(22,22,26),anchor='ra')
        g=np.array(q).astype('f4');X=np.mgrid[:ph,:2*pw][1];v=np.abs(X-pw)/pw;g*=(1-.12*np.exp(-(v/.045)**2))[...,None];q=Image.fromarray(np.uint8(g));q.save('tex/d94.png');q.resize((1080,740),3).save('d94_k.jpg')
    else:dergi('d92',[('desert-soul-premium-d',3,1350,2080,2250,3),('desert-soul-premium-d',2,2700+1350,2080,1900,-3)],[('Desert Soul',270,240,190,600),('Sırtta deve, süvari ve kuşlar.\\nHepsi nakış.',270,500,66,400),('Önü düz, çift fermuarlı.',2700+270,250,66,400)],52,(.99,.985,.97),'Jost.ttf')
'''
exec(compile(s[:c]+D+Mn,'kt3','exec'))
