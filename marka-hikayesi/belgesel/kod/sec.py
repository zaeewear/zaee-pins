# secilen kayitlarin bas/sonlarini enerjiyle ayarla -> sec.json, vo.json
import json,re,subprocess,numpy as np,sys
B=60/76
W={}
for l in open('b1/w.txt').read().splitlines()+(open('b1/w2.txt').read().splitlines() if len(sys.argv)>1 else []):
  if '[' not in l:continue
  W[l.split('/')[-1].split('.wav')[0]]=eval(l[l.index('[('):])
SEC=json.load(open('b1/secim.json'))  # id -> [kayit, vurus] ; c3 -> [kayit,[v,v,v]]
def oku(n):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'b1/ses/{n}.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def e(x,t):i=int(t*16000);return np.sqrt((x[max(0,i-160):i+160]**2).mean()+1e-12)
def uc(x,a,b,son=None,bas=0):
  th=.035*max(e(x,t) for t in np.arange(a,b,.01));s=max(bas,a-.02)
  t=b-.06
  lim=min(b+.45,len(x)/16000-.02,son or 99)
  while t<lim and max(e(x,t+q) for q in(0,.02,.04,.06))>th:t+=.01
  return round(s,3),round(min(lim,t+.05),3)
out={};yaz=[]
for k,(n,v) in SEC.items():
  x=oku(n);w=W[n]
  if k=='c3':
    sn=[w[0][1]]
    for i in range(2):
      g=np.arange(w[i][2]-.06,w[i+1][1]+.08,.005);sn.append(float(g[np.argmin([e(x,t) for t in g])]))
    for i in range(3):
      a,b=uc(x,sn[i]+(.0 if i else 0),w[i][2],sn[i+1] if i<2 else None,sn[i]);out[f'c3{i}']=[f'ses/{n}.wav',a,b,v[i]]
  else:
    a,b=uc(x,w[0][1],w[-1][2]);out[k]=[f'ses/{n}.wav',a,b,v]
json.dump(out,open('b1/sec.json','w'))
for k,(f,a,b,v) in out.items():print(k,f,'%.2f-%.2f'%(a,b),'vurus %.1f -> %.1f'%(v,v+(b-a)/B))
