from gercek import *
random.seed(176)
duvar('wood_table_001',1.4,(.2,.1),.6,.75,.8,kab=.12)
Q=(0,.13,1,.87);T='premium-tasli-cuban-kolye'
# çanta karenin içine boydan boya sığsın
_c=crop
def crop(s,i,w,h,b,bias):
    if s!='zaee-okul-cantasi':return _c(s,i,w,h,b,bias)
    a=getb(s,i);H=int(h*.98);a=a.resize((int(a.width*H/a.height),H),Image.LANCZOS);im=Image.new('RGB',(w,h),a.getpixel((5,5)));im.paste(a,((w-a.width)//2,(h-H)//2));return im
L=[('star-baskili-crossbody-bag',0,Q),(T,0,Q),('round-black-gozluk',5,Q),('zaee-parfume-koleksiyonu',0,Q),('zaee-okul-cantasi',0,(0,.02,1,.98)),('premium-tasli-gumus-bileklik',0,Q),('cap-sapka',7,Q),('north-star-steel-kolye',0,(0,.27,1,.985)),('zaee-parfume-koleksiyonu',6,Q)]
for k,(s,i,b) in enumerate(L):
    # şipşak kart: kare fotoğraf, altta geniş beyaz pay
    c,r=k%3,k//3;P=1700;im=Image.new('RGB',(P,int(P*1.19)),(248,247,243));q=int(P*.055);im.paste(crop(s,i,P-2*q,P-2*q,b,.5),(q,q));w=.254;baski(f'a{k}',im,(c-1)*.300+R(-.010,.010),.418-r*.318+R(-.010,.010),w,R(-5,5),(R(0,.002),R(0,.002),R(.001,.006),R(.001,.006)),.001+k*.0004,.30)
im=Image.new('RGB',(3500,640),(20,20,22));d=ImageDraw.Draw(im);W=(240,236,224);d.text((130,330),'AKSESUAR',font=F('BebasNeue_400Regular.ttf',640),fill=W,anchor='lm');l=logob(700);im.paste(W,(2650,140),l);f=F('SpaceMono_400Regular.ttf',76);d.text((2650,440),'dokuz parça',font=f,fill=W,anchor='lm')
baski('bas',im,.0,-.478,.870,.6,(.003,.006,.004,.006),.0012,.5)
area((1.7,1.0,.95),(-.05,0,0),.7,1.1,44,(1,.94,.86),False)
isik('brown_photostudio_02',.42,.9)
cek((-.04,-.08,2.05),(.0,.0,0),35.5,roll=-.5,exp=float(os.environ.get('EX','0')),f=5)
