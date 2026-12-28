from gercek import *
random.seed(66)
duvar('velour_velvet',1.1,(.1,.2),.12,.24,.8,kab=.12)
L=[('2m-motive-tasli-oversize-zip-hoodie',6,(0,.05,1,.95)),('on-siparis-london-tasli-oversize-hoodie',2,(0,.05,1,.95)),('kelebek-pullu-oversize-zip-hoodie',4,(0,0,1,1)),('zaee-usa-flag-tasli-oversize-hoodie',8,(0,.05,1,.95)),('zs-tasli-oversize-double-zip-hoodie',0,(0,.05,1,.95)),('star-oversize-premium-zipp-hoodie',4,(0,.05,1,1))]
for k,(s,i,b) in enumerate(L):
    c,r=k%2,k//2;baski(f'a{k}',foto(s,i,1800,2340,b,60),-.050+c*.322+R(-.006,.006),.385-r*.392+(.012 if c else -.012),.288,R(-2,2),tuple(R(.001,.009) for _ in range(4)),.001+k*.0004,.62)
im=Image.new('RGB',(900,4200),(196,198,202));t=Image.new('L',(4200,900),0);d=ImageDraw.Draw(t);d.text((150,410),'TAŞLI',font=F('Anton_400Regular.ttf',570),fill=255,anchor='lm');l=logob(760);t.paste(l,(3290,250));f=F('SpaceMono_400Regular.ttf',80)
d.text((3290,520),'taş ve pul işleme',font=F('SpaceMono_400Regular.ttf',72),fill=255,anchor='lm');d.text((3290,630),'altı parça',font=F('SpaceMono_400Regular.ttf',72),fill=255,anchor='lm')
t=t.rotate(90,expand=True);im.paste((18,18,20),(0,0),t)
baski('bas',im,-.345,-.005,.235,.8,(.004,.010,.004,.012),.002,.5)
area((2.1,.5,.75),(.0,0,0),.5,1.0,62,(1,.96,.90),False)
isik('studio_small_09',.35,2.2)
cek((-.04,-.10,2.05),(.0,-.005,0),35.5,roll=-.8,exp=float(os.environ.get('EX','.2')),f=5)
