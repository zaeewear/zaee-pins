from ortak import *
random.seed(220)
duvar('concrete_wall_004',2.0,(.2,.3),.6,1.05,1.,kab=.5)
V='her-mevsim-giyilebilen-vnm-nakisli-ayarlanabilir-paca-baggy-esofman-alti'
C=[(226,120,40),(240,238,230)]
for k,i in enumerate((8,10,15,13,9,11,12,14)):
    c,r=k%4,k//4;kart(k,V,i,(c-1.5)*.232+R(-.003,.003),(.352,-.362)[r]+(.010 if (c+r)%2 else -.010),.222,R(-1.6,1.6),1.72,(0,.01,1,1),C[(c+r)%2],ww=.022)
im=Image.new('RGB',(3700,940),(232,112,36));d=ImageDraw.Draw(im);W=(22,20,20);d.text((130,480),'BAGGY',font=F('Anton_400Regular.ttf',760),fill=W,anchor='lm');l=logob(860);im.paste(W,(2700,210),l);f=F('SpaceMono_700Bold.ttf',84)
for j,t in enumerate(('eşofman altı','sekiz renk')):d.text((2700,570+j*118),t,font=f,fill=W,anchor='lm')
baski('bas',im,0,-.004,.900,.6,(.004,.008,.008,.006),.0012,.5)
area((-1.7,.9,.95),(.05,0,0),.7,1.3,42,(1,.95,.88),False);isik('photo_studio_loft_hall',.5,1.0)
cek((.05,-.05,2.05),(.0,-.004,0),35.5,roll=.4,exp=float(os.environ.get('EX','0')),f=5.6)
