S=/tmp/claude-0/s/162512435947/scratchpad/n
for k in "$@"; do (CIK=$S timeout 115 python3 ${F:-d}.py $k 2>&1|tail -3)& done; wait
python3 -c "
from PIL import Image
import sys
o=Image.new('RGB',(2400,2000))
for i,k in enumerate(sys.argv[1:]):
  try:o.paste(Image.open(f'$S/{k}.jpg').resize((800,1000),1),(i%3*800,i//3*1000))
  except Exception as e:print(e)
o.save('$S/w.png')" "$@"
