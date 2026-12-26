"""Star Oversize Acid Wash Zipp: yikama ve ham kenarli yildiz; ustte dev detay, altta on ve arka."""
import sys
from ortak import *
D='u9/';HT=610*S
K={
'yesil':dict(m=('20',(.02,.27,.96)),f=('18',.10,.80),b=('23',.10,.80),t='ACID RAIN',s='GREEN',bg=(178,200,186)),
'ates':dict(m=('29',(.02,.24,.96)),f=('24',.12,.78),b=('30',.12,.78),t='BURNOUT',s='FIRE',bg=(226,186,178)),
}
def run(n):
    k=K[n];C=np.zeros((H,W,3),'f4');J,_=load(D,k['m'][0],False);C[:HT]=np.clip(comp.crop(J,*k['m'][1],W,HT),0,1)
    for q,x in((k['f'],0),(k['b'],W//2)):
        I,M=load(D,q[0]);A=I.shape[1]/I.shape[0];w=q[2];i=np.clip(comp.crop(I,q[1],0.02,w,W//2,H-HT),0,1);C[HT:,x:x+W//2]=tint(i,np.clip(comp.crop(M,q[1],0.02,w,W//2,H-HT),0,1),k['bg'] if x==0 else [v*.80 for v in k['bg']])
    y=np.linspace(0,1,H)[:,None,None];C*=1-.5*np.clip((y-.9)/.1,0,1)
    def draw(im):
        F=txt.F;ff=fit('BigShouldersDisplay.ttf',k['t'],W-76*S,[900]);b=ff.getbbox(k['t'],anchor='ls');cap=-b[1]
        if cap>250*S: ff=font('BigShouldersDisplay.ttf',ff.size*250*S/cap,[900]);cap=250*S
        # yipranmis baski etkisi: yazinin icinde ince asinma
        m=Image.new('L',im.size,0);ImageDraw.Draw(m).text((W/2,HT+cap*.10),k['t'],font=ff,fill=255,anchor='ms')
        g=np.random.default_rng(9).normal(0,1,(H//2,W//2)).astype('f4');g=cv2.GaussianBlur(g,(0,0),1.3)*3+cv2.GaussianBlur(g,(0,0),14)*22
        g=cv2.resize(g,(W,H));wear=np.clip((g+2.6)/.5,0,1);m2=Image.fromarray((np.asarray(m,'f4')*wear).astype('u1'))
        im.paste((0,0,0),(0,0),m.filter(ImageFilter.GaussianBlur(14*S)).point(lambda v:int(v*.45)));im.paste((250,247,240),(0,0),m2)
        text(im,lambda d:(txt.line(d,40*S,56*S,'STAR OVERSIZE ACID WASH ZIPP',F('Bold',17*S),2.6*S,'l'),txt.line(d,1040*S,56*S,k['s'],F('Bold',17*S),4*S,'r')),shadow=.8)
        text(im,lambda d:(txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,540*S,1318*S,'XS   S   M   L   XL',F('Medium',16*S),3*S,'c'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),shadow=1.4,r=7)
    finish(C,f'asit-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
