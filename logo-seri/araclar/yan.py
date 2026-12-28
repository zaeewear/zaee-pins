import sys
from PIL import Image
a=[Image.open(p).convert('RGB') for p in sys.argv[2:]];c=Image.new('RGB',(sum(i.width for i in a)+10*len(a),max(i.height for i in a)));x=0
for i in a:c.paste(i,(x,0));x+=i.width+10
c.save(sys.argv[1])
