from PIL import Image,ImageDraw,ImageFont,ImageFilter
import subprocess
def F(style,s):
    p=subprocess.run(['fc-match','-f','%{file}|%{index}',f'Inter Display:style={style}'],capture_output=True,text=True).stdout.split('|')
    return ImageFont.truetype(p[0],s,index=int(p[1])&0xffff)
def width(t,f,tr): return sum(f.getlength(c) for c in t)+tr*(len(t)-1)
def line(d,cx,y,t,f,tr,fill=255):
    # kerning korunur: ikili ilerleme
    adv=[f.getlength(t[i:i+2])-f.getlength(t[i+1]) if i<len(t)-1 else f.getlength(t[i]) for i in range(len(t))]
    adv=[a+(f.size*.05 if c==' ' and f.size>100 else 0) for c,a in zip(t,adv)]
    x=cx-(sum(adv)+tr*(len(t)-1))/2
    for c,a in zip(t,adv): d.text((x,y),c,font=f,fill=fill,anchor='ls');x+=a+tr
def make(out,lines,sub,size,y,lead,st,ss,gap,trs):
    b=Image.open('base.png').convert('RGB');m=Image.new('L',b.size,0);d=ImageDraw.Draw(m)
    f=F('ExtraBold',size)
    for k,l in enumerate(lines): line(d,1080,y+k*lead,l,f,st)
    line(d,1080,y+(len(lines)-1)*lead+gap,sub,F('Regular',ss),trs)
    sh=m.filter(ImageFilter.GaussianBlur(46)).point(lambda v:int(v*.14))
    b.paste((38,26,20),(0,0),sh); b.paste((250,247,242),(0,0),m)
    b.save(out+'.png');b.resize((1080,1350),Image.LANCZOS).save(out+'.jpg',quality=95,subsampling=0)

make('tB',['EVERYDAY DRAPE'],'CHOCOLATE BROWN',216,1385,0,-5,56,108,14)
