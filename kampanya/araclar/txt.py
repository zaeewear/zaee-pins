from PIL import Image,ImageDraw,ImageFont,ImageFilter
import subprocess,sys
def F(style,s):
    p=subprocess.run(['fc-match','-f','%{file}|%{index}',f'Inter Display:style={style}'],capture_output=True,text=True).stdout.split('|')
    return ImageFont.truetype(p[0],s,index=int(p[1])&0xffff)
def advs(t,f): return [f.getlength(t[i:i+2])-f.getlength(t[i+1]) if i<len(t)-1 else f.getlength(t[i]) for i in range(len(t))]
def line(d,x,y,t,f,tr,align='c',ws=0):
    adv=[a+(ws if c==' ' else 0) for c,a in zip(t,advs(t,f))];w=sum(adv)+tr*(len(t)-1)
    x-={'c':w/2,'l':0,'r':w}[align]
    for c,a in zip(t,adv): d.text((x,y),c,font=f,fill=255,anchor='ls');x+=a+tr
def make(base,out,title,sub,name,sizes,site='zaeegiyim.com.tr',size=216,ink=(250,247,242)):
    b=Image.open(base).convert('RGB');W,H=b.size;m=Image.new('L',b.size,0);d=ImageDraw.Draw(m)
    line(d,1080,1385,title,F('ExtraBold',size),-5,ws=size*.05)
    line(d,1080,1493,sub,F('Regular',56),14)
    f=F('Medium',27)
    # kenarlarda dikey kucuk yazilar (orta sira)
    for t,side in((name,'l'),(sizes,'r')):
        s=Image.new('L',(900,60),0);line(ImageDraw.Draw(s),450,42,t,f,7)
        s=s.rotate(90 if side=='l' else -90,expand=True)
        m.paste(255,(44 if side=='l' else W-44-60,900),s)
    # en altta site adresi ve marka
    line(d,1800,H-62,site,F('Medium',38),5)
    line(d,360,H-62,'ZAEE',F('SemiBold',38),16)
    sh=m.filter(ImageFilter.GaussianBlur(40)).point(lambda v:int(v*.16))
    sum(ink)>380 and b.paste((25,20,17),(0,0),sh);b.paste(ink,(0,0),m)
    b.save(out+'.png');b.resize((1080,1350),Image.LANCZOS).save(out+'.jpg',quality=95,subsampling=0)
if __name__=='__main__': make(*sys.argv[1:7])
