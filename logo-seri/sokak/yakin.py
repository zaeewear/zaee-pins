import sys
from PIL import Image
S='/tmp/claude-0/s/162512435947/scratchpad/n/';o=Image.new('RGB',(2400,1800))
for i,a in enumerate(sys.argv[1:]):
    k,x,y=a.split(',');o.paste(Image.open(S+k+'.jpg').crop((int(x),int(y),int(x)+800,int(y)+900)),(i%3*800,i//3*900))
o.save(S+'y.png')
