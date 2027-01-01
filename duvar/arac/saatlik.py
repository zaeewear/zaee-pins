import json,glob
from datetime import datetime as D,timedelta as T
p=lambda s:D.fromisoformat(s.replace('Z','+00:00'));I={}
for k in('nzrys','awyeb','tgrpv'):
    j=json.load(open(glob.glob(f'/root/.claude/projects/-home-user-zaee-pins/*/tool-results/*{k}*.txt')[0]));print(j['total'],j['has_more'],j['items'][-1]['run_at'])
    for i in j['items']:I[i['id']]=i
j=json.load(open(glob.glob('/root/.claude/projects/-home-user-zaee-pins/*/tool-results/toolu_01MzG5*')[0]))
for i in j['items']:I[i['id']]=i
print('ek',len(j['items']))
S=json.load(open('/home/user/zaee-pins/duvar/gunluk/sira.json'));key={s['image_url'].split('/duvar/')[1]:s for s in S}
M=[]
for i in I.values():
    u=(i['payload'].get('image_url') or '')
    if '/duvar/' in u and u.split('/duvar/')[1] in key:M.append((p(i['run_at']),i['id'],i['payload']['title'],u.split('/duvar/')[1]))

for t,i,n in(('12:25','48a70ab1-c442-4210-b929-aee08a6215db','Kamuflaj Uzun Kollu'),('13:25','561740a4-7683-4718-b29b-ae263008a250','STAR Double Zip'),('14:25','c5c07a95-b8c1-4938-bd77-34fd38095bc3','London'),('15:25','c0258515-bc94-4075-b547-76d0eccfe129','Cherry Kiss'),('16:25','c6c4ea14-15dd-4bfd-8e94-6496879671ab','Falling')):M.append((p(f'2027-01-04T{t}:00Z'),i,n,'gunluk/2027-01-04/x'))
M.sort();ids={m[1] for m in M};print('bizim',len(M))
R=sorted(p(i['run_at']) for i in I.values() if i['id'] not in ids)
first='9dbab730-7f0a-467f-be01-fc30fa2928f7'
M=[m for m in M if m[1]!=first]
start=p('2027-01-01T14:02:00Z')
h=D(2027,1,1,15,tzinfo=start.tzinfo);used={}
for m in M:used.setdefault(m[0].replace(minute=0),[]).append(m)
# sondaki pinler boş saatlere çekilir
pool=[m for m in M if m[3].startswith('gunluk/2027-01-05/')];rest=[m for m in M if m not in pool]
occ={m[0].replace(minute=0) for m in rest};out=[];son=start;left=sorted(rest,key=lambda m:m[0])
n=0
while pool or any(m[0]>=h for m in left):
    if h in occ:
        son=[m for m in left if m[0].replace(minute=0)==h][0][0]
    else:
        if pool:m=pool.pop(0)
        else:
            m=left[-1]
            if m[0]<=h:break
            left.pop();occ.discard(m[0].replace(minute=0))
        c=[h+T(minutes=x) for x in range(60)];al=lambda x:min(abs((x-r).total_seconds())/60 for r in R)
        c=[x for x in c if 40<=(x-son).total_seconds()/60<=85] or c
        x=max(c,key=lambda x:(min(al(x),10),-abs(x.minute-25)));out.append((m[1],x.strftime('%Y-%m-%dT%H:%M:00Z'),al(x),m[2]));son=x
    h+=T(hours=1);n+=1
    if n>100:break
for o in out:print(*o)
print(len(out),'son',h)
json.dump(out,open('tasima.json','w'))
