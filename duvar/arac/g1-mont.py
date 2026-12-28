from gercek import *
random.seed(7)
def foto(slug,i,w,h,b=(0,0,1,1),k=70,bias=.3):im=Image.new('RGB',(w,h),(246,245,241));im.paste(crop(slug,i,w-2*k,h-2*k,b,bias),(k,k));return im
L=[('a0','puffer-premium-oversize-mont',2,-.300,.215,.270,-1.1),('a1','kapusonlu-oversize-premium-puffer-mont',2,.012,.232,.270,.7),('a2','desenl-ozel-seri-yuksek-kalite-pelus-mont',0,.318,.205,.270,-.5),
('a3','rainguard-oversize-ceket',3,-.312,-.205,.270,.9),('a4','oversize-premium-pelus-ceket',2,.000,-.190,.270,-1.3),('a5','oversize-bol-kesim-sisme-mont',5,.316,-.212,.270,.6)]
duvar('plastered_wall_04',1.25,(.13,.31),.55,1.25,1.4)
for k,(n,s,i,x,y,w,r) in enumerate(L):
    baski(n,foto(s,i,1800,2400),x,y,w,r,(R(0,.004),R(0,.004),R(.004,.016),R(.004,.016)));h=w*4/3
    if k%2==0:maske(n+'t',x+R(-.02,.02),y+h/2-.002,R(.075,.095),r+R(-5,5),seed=k)
    else:
        for q in(-1,1):maske(n+f't{q}',x+q*(w/2-.012),y+h/2-.010,R(.050,.062),r-q*45+R(-6,6),seed=k*3+q+1)
# başlık: düz kâğıda basılmış
im=Image.new('RGB',(3300,900),(243,241,235));d=ImageDraw.Draw(im);d.text((150,470),'MONT',font=F('Anton_400Regular.ttf',700),fill=(22,21,22),anchor='lm');l=logob(760);im.paste((22,21,22),(2390,180),l)
f=F('SpaceMono_400Regular.ttf',74)
for j,t in enumerate(('kış 26/27','altı parça','çekim duvarı 1')):d.text((2390,480+j*108),t,font=f,fill=(22,21,22),anchor='lm')
baski('bas',im,-.085,.560,.660,.5,(.002,.002,.010,.008))
maske('bt0',-.400,.640,.062,38,seed=31);maske('bt1',.228,.646,.058,-42,seed=32)
isik('brown_photostudio_02',float(os.environ.get('ST','.36')),float(os.environ.get('RZ','.6')))
area((-1.75,.75,.95),(.1,-.05,0),.75,1.3,40,(1,.945,.89),False)
cek((.06,-.03,2.05),(-.002,.150,0),35.5,roll=.5,exp=float(os.environ.get('EX','0')),f=5.6)
