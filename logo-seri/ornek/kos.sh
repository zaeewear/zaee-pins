# kos.sh dosya ad...: ikişer ikişer çizer, w.png'ye dizer
cd /home/user/zaee-pins/logo-seri/ornek; S=/tmp/claude-0/s/162512435947/scratchpad/n; f=$1; shift
printf '%s\n' "$@" | CIK=$S xargs -P 3 -I{} sh -c "python3 $f.py {} 2>&1 | grep -v Warn | tail -4"
python3 -c "
from PIL import Image
import sys
n=len(sys.argv)-1;k=min(n,3);o=Image.new('RGB',(k*700,-(-n//3)*875))
for i,a in enumerate(sys.argv[1:]):
  try:o.paste(Image.open(f'$S/{a}.jpg').resize((700,875),1),(i%3*700,i//3*875))
  except Exception as e:print(e)
o.save('$S/w.png')" "$@"
