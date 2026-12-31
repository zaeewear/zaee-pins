import pickle
from PIL import Image,ImageDraw
R=pickle.load(open('paket.pkl','rb'));print(len(R));n=16;c=118;O=Image.new('RGB',(n*c,(len(R)//n+1)*(c+12)),'white');d=ImageDraw.Draw(O)
for k,((s,i),q) in enumerate(R):q=q.copy();q.thumbnail((c,c));O.paste(q,(k%n*c,k//n*(c+12)+12));d.text((k%n*c,k//n*(c+12)),str(k),fill=(200,0,0))
O.save('p3.jpg');open('paket.txt','w').write('\n'.join(f'{k} {i} {s[:70]}' for k,((s,i),q) in enumerate(R)))
