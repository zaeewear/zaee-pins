import re,sys,json,io,subprocess,concurrent.futures as cf
from PIL import Image
S=sys.argv[1]; U=json.load(open(S+'/site/u.json'))
tr=str.maketrans('ıİşŞğĞüÜöÖçÇéÉÀà','iissgguuoocceeaa'); low=lambda s:s.translate(tr).lower()
def R(t):
    o=set()
    for x in t.split(','):
        a,_,b=x.partition('-'); o|=set(range(int(a),int(b or a)+1))
    return o
DROP={1,37,169,143,152,266,274,302,185,245,288,351,315,318,271,341,427,291}
CH=R('5,21,55,77,107,117,153,154,156,161-166,168,207,209,215,219,258-260,303,325,326')
BACK=R('6-11,13-14,16,18,20,97,136,327,15,25,31,35,40,41,43,48-50,58,68,71-73,78,85,104,108,112,128,130,151,170,172-174,178,179,186,198,199,201,228-234,237,240,243,244,249,277,278,281,282,307,308,310,314,324,356,358,367,370,377,380,389,397,398,400,402-405,408,410,412,414-417,424,426,428,429')
SIDE={22,47,24,38,76,99,36,91,96,190,213}
PRI=R('5-14,16,18,20-23,25-27,46,47,51,55,59,60,70,73,76,77,81,88,91,97,98,103,107,111,114-117,119,120,123,130,136,153,154,156-159,161-166,168,175,203,204,207,209,213-217,219,258-263,278,294,300,301,303,325-327,342,353,385')
WOM={69,75,114,115,157,158,159,181,331,332,345,285}
MEN={95,118,133,422,286,406}
M=["short curly dark hair","shaved head and short beard","wavy blond hair","long black hair tied back","freckles and copper hair","dark buzz cut and strong jaw","shoulder-length brown hair and light stubble","short afro","slicked-back black hair and moustache","messy light brown hair","bleached short hair","short dreadlocks"]
W=["long straight black hair","blond bob","curly dark brown hair","red hair in a low ponytail","very short dark pixie cut","long braids","light brown wavy hair","black bob with fringe","natural afro hair","long platinum hair","freckles and auburn hair","dark hair in a sleek bun"]
AG=[24,29,26,32,27,25,31,28]
P={'front':["full-length front pose, relaxed stance, weight on one leg","walking toward the camera, caught mid-step","leaning one shoulder on a white studio wall, body facing the camera","sitting on a white cube, leaning slightly forward, product fully visible","standing with feet apart, chin slightly raised, hands relaxed at the sides","three-quarter front pose, looking off to the side"],
'back':["back to the camera, looking over one shoulder","walking away from the camera, caught mid-step","three-quarter back view, head in profile","standing straight, seen fully from behind, arms relaxed","seated on a white cube with the back turned to the camera, product fully visible","leaning one shoulder on a white studio wall, seen from three-quarter back"],
'side':["clean side profile, standing","walking past the camera in side profile, mid-step","three-quarter pose, the decorated side turned to the camera","leaning back on a white studio wall, decorated side turned to the camera"]}
P2={'front':["standing shoulder to shoulder, both facing the camera","walking side by side toward the camera","he stands, she sits on a white cube in front of him, both facing the camera"],
'back':["he shows the back of the product, she looks over her shoulder beside him, also seen from behind","both walking away from the camera side by side"],'side':["standing close together, both in three-quarter pose with the decorated side visible"]}
def kind(l):
    if re.search(r'takim|hoodie ve|ceket &',l): return 'set'
    if re.search(r'\bsort|jort',l): return 'short'
    if re.search(r'pantolon|esofman|jean(?!.*ceket)|sweatpants',l): return 'pants'
    if re.search(r'ceket|mont\b',l): return 'jacket'
    if re.search(r'hoodie|zipp|sweat|kazak|triko(?!.*(tisort|polo))',l): return 'hoodie'
    if re.search(r'gomlek|shirt$',l) and 't-shirt' not in l: return 'shirt'
    return 'tee'
KN={'pants':'Eşofman ve pantolon','short':'Şort','hoodie':'Hoodie ve kazak','jacket':'Ceket ve mont','tee':'Tişört','shirt':'Gömlek','set':'Takım'}
ST={'pants':["plain white oversized t-shirt with no print","plain black fitted t-shirt with no print","plain grey crewneck sweatshirt with no print"],
'hoodie':["loose washed blue jeans","loose washed grey jeans","plain black wide-leg trousers"],
'jacket':["plain white t-shirt underneath, loose washed grey jeans","plain black t-shirt underneath, loose blue jeans"],
'tee':["loose light blue jeans","plain black wide-leg trousers","loose washed grey jeans"],
'set':["plain white t-shirt underneath if one is visible"]}
ST['short']=ST['pants']; ST['shirt']=ST['tee']
ONLY={'pants':'The product is only the trousers','short':'The product is only the shorts','hoodie':'The product is only the hoodie or knitwear','jacket':'The product is only the jacket','tee':'The product is only the t-shirt or top','shirt':'The product is only the shirt','set':'The product is the complete matching set, top and bottom'}
old=open('/home/user/zaee-pins/studyo/chatgpt/metinler.md').read()
O=[(m,s,d) for m,s,d in re.findall(r'MODEL AND POSE: (.*?)\nSTYLING: (.*?)\nSTUDIO.*?from the sheet\. (.*?) Do not redraw',old,re.S)]
BES=dict(zip([9,14,18,6,8,13,11,16,25,15],O)); assert len(O)==10
def get(u): return subprocess.run(['curl','-s','-m','40',u],capture_output=True).stdout
def sheet(i):
    a=U[i]; ims=a['im'][:5]
    L=[]
    for j,u in enumerate(ims):
        if (i in CH and j==1) or (i==44 and j==1) or (i==45 and j==2) or len(L)==4: continue
        try:
            y=Image.open(io.BytesIO(get(u)))
            if y.mode!='RGB': y=y.convert('RGBA'); b=Image.new('RGBA',y.size,'white'); b.alpha_composite(y); y=b.convert('RGB')
            L.append(y.resize((round(y.width*1000/y.height),1000),Image.LANCZOS))
        except Exception: pass
    w=Image.new('RGB',(sum(y.width for y in L)+16*(len(L)-1),1000),'white'); X=0
    for y in L: w.paste(y,(X,0)); X+=y.width+16
    w.save(f'{S}/page/r/{i:03d}.jpg',quality=80,optimize=True)
    t=L[0].copy(); t.thumbnail((400,420)); t.save(f'{S}/page/k/{i:03d}.jpg',quality=78,optimize=True)
    return i,len(L)
ids=[i for i in range(len(U)) if i not in DROP]
with cf.ThreadPoolExecutor(12) as e: cnt=dict(e.map(sheet,ids))
out=[];cc={}
for n,i in enumerate(ids):
    a=U[i]; l=low(a['n']); k=kind(l); v='back' if i in BACK else 'side' if i in SIDE else 'front'
    if i in BES: m,s,d=BES[i]
    else:
        g='w' if i in WOM else 'm' if i in MEN else 'mwd'[n%3] if n%6!=5 else 'w'
        c=cc[(g,v)]=cc.get((g,v),-1)+1; ag=AG[n%8]
        if g=='d': m=f"man (about {ag}, {M[(n*5)%12]}) and woman (about {AG[(n+3)%8]}, {W[(n*7)%12]}), both wearing this same product, {P2[v][c%len(P2[v])]}"
        else: m=f"{'woman' if g=='w' else 'man'}, about {ag}, {(W if g=='w' else M)[(n*5+n//12)%12]}, {P[v][c%len(P[v])]}"
        s=ST[k][n%len(ST[k])]+', plain white sneakers with no logo'
        d=ONLY[k]+'; ignore any other clothes, people and backgrounds in the sheet, and do not copy the faces.'
        if v=='back': d+=' The main artwork is on the BACK.'
        if v=='side': d+=' The main artwork is on the side or sleeves and must be clearly visible.'
        if cnt[i]==1: d+=' The sheet has only one view: do not invent details for the sides that are not shown.'
    out.append(dict(i=f'{i:03d}',n=re.sub(r'\s+',' ',a['n']).strip(),c=KN[k],p=int(i in PRI),u=a['u'],m=m,s=s,d=d))
out.sort(key=lambda x:-x['p'])
open(S+'/page/urunler.json','w').write('[\n'+',\n'.join(json.dumps(o,ensure_ascii=False) for o in out)+'\n]')
import collections
print(len(out),sum(o['p'] for o in out),collections.Counter(o['c'] for o in out),[i for i in ids if cnt[i]==0])
for o in out:
    if o['c'] in('Takım','Gömlek','Şort','Ceket ve mont'): print(o['c'][:5],o['n'][:50],end=' | ')
