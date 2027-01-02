import sys
from PIL import Image
L=sys.argv[1:]; S=Image.new('RGB',(660*len(L),1173)); Y=Image.new('RGB',(700*len(L),1100))
for i,n in enumerate(L):
    m=Image.open(f'k/{n}.png'); S.paste(m.resize((660,1173),3),(i*660,0)); Y.paste(m.crop((840,440,1540,1540)),(i*700,0))
S.save('k/uc.png'); Y.save('k/yakin.png')
