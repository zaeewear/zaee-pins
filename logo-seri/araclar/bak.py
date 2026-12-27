import sys
from PIL import Image
a=Image.open(sys.argv[1]);x,y=int(sys.argv[3]),int(sys.argv[4]);c=Image.new('RGB',(1760,1050));c.paste(a.resize((700,1050),1),(0,0));c.paste(a.crop((x,y,x+780,y+1040)),(715,5));c.paste(a.resize((236,354),1),(1510,5));c.save(sys.argv[2])
