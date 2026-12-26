"""Star Oversize Acid Wash Zipp: yikama ve ham kenarli yildiz; ustte dev detay, altta on ve arka."""
import sys
from ortak import *
D='u9/';HT=610*S
K={
'yesil':dict(m=('20',(.02,.27,.96)),f=('18',.10,.80),b=('23',.10,.80),t='ACID RAIN',s='GREEN',bg=(178,200,186)),
'kul':dict(m=('31',(.235,.36,.49)),f=('31',.12,.72),b=('33',.13,.74),t='SMOKE',s='ASH GREY',bg=(196,198,208)),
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
# tek/iki fotografli renkler: buyuk on kare, baslik basin iki yaninda, sagda ikinci kare
B={
'siyah':dict(h='00',r=('01',(.08,.03,.80),1),t=('HARD','WASH'),s='BLACK',bg=(188,184,178)),
'kahverengi':dict(h='05',r=('05',(.29,.32,.41),0),t=('RAW','EARTH'),s='BROWN',bg=(206,180,154)),
'gece-mavi':dict(h='08',r=('10',(.36,.10,.44),0),t=('COLD','WASH'),s='NIGHT BLUE',bg=(160,180,206)),
}
def run_b(n):
    from motive import cut
    k=B[n];I,M=load(D,k['h']);box=(.045,-.085,.86);i,m=cut(I,M,k['bg'],box,W,H);b=np.array(k['bg'],'f4')/255
    yy,xx=np.mgrid[0:H,0:W].astype('f4');bg=np.clip(b*(1.14-.42*np.hypot((xx-W/2)/W,(yy-H*.4)/H))[...,None],0,1)
    t=Image.new('L',(W,H),0);d=ImageDraw.Draw(t);ff=min((fit('BigShouldersDisplay.ttf',w,392*S,[900]) for w in k['t']),key=lambda f:f.size)
    d.text((38*S,300*S),k['t'][0],font=ff,fill=255,anchor='ls');d.text((W-38*S,300*S),k['t'][1],font=ff,fill=255,anchor='rs')
    g=np.random.default_rng(9).normal(0,1,(H//2,W//2)).astype('f4');g=cv2.resize(cv2.GaussianBlur(g,(0,0),1.3)*3+cv2.GaussianBlur(g,(0,0),14)*22,(W,H))
    a=(np.asarray(t,'f4')/255*np.clip((g+2.6)/.5,0,1))[...,None];bg=bg*(1-a)+a*np.array([.985,.97,.94],'f4')
    ms=np.roll(m,16*S,0);ms[:16*S]=0;bg=bg*(1-.3*cv2.GaussianBlur(ms,(0,0),24*S)[...,None]);C=(i*m[...,None]+bg*(1-m[...,None])).astype('f4')
    y=np.linspace(0,1,H)[:,None,None];C*=1-.5*np.clip((y-.88)/.12,0,1)
    f,q,masked=k['r'];w,h=226*S,286*S;x0,y0=W-w-40*S,H-h-78*S;J,N=load(D,f,bool(masked))
    if masked: p,n_=cut(J,N,k['bg'],q,w,h);p=p*n_[...,None]+b*(1-n_[...,None])
    else: p=np.clip(comp.crop(J,*q,w,h),0,1)
    e=6*S;C[y0-e:y0+h+e,x0-e:x0+w+e]=(.985,.97,.94);C[y0:y0+h,x0:x0+w]=p;F=txt.F
    def draw(im):
        text(im,lambda d:(txt.line(d,40*S,60*S,'STAR OVERSIZE ACID WASH ZIPP',F('Bold',17*S),2.6*S,'l'),txt.line(d,1040*S,60*S,k['s'],F('Bold',17*S),4*S,'r')),(30,28,28),0)
        text(im,lambda d:(txt.line(d,40*S,1318*S,'ZAEE',F('SemiBold',19*S),8*S,'l'),txt.line(d,540*S,1318*S,'XS   S   M   L   XL',F('Medium',16*S),3*S,'c'),txt.line(d,1040*S,1318*S,'zaeegiyim.com.tr',F('SemiBold',18*S),2.5*S,'r')),shadow=1.4,r=7)
    finish(C,f'asit-{n}',draw)
if __name__=='__main__':
    for n in sys.argv[1:]: (run_b if n in B else run)(n)
