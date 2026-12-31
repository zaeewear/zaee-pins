import json,glob
from datetime import datetime as D,timedelta as T
p=lambda s:D.fromisoformat(s.replace('Z','+00:00'))
j=json.load(open(glob.glob('/root/.claude/projects/-home-user-zaee-pins/*/tool-results/mcp-Pinbridge-list_schedules-jcyl*.txt')[0]))
R=sorted(p(i['run_at']) for i in j['items']);print(j['total'],R[-1])
P=json.load(open('duvar/numune/pinler.json'));J=json.load(open('duvar/gunluk/sira.json'));ix=list(range(10))+list(range(11,20))+[10]
P=[P[i] for i in ix];J=[J[i] for i in ix]
t0=D.fromisoformat('2027-01-02T05:00:00+00:00');son=None
for k,(q,s) in enumerate(zip(P,J)):
    c=[t0+T(hours=k,minutes=m) for m in sorted(range(60),key=lambda m:abs(m-25))];al=lambda x:min(abs((x-r).total_seconds())/60 for r in R)
    ok=[x for x in c if al(x)>=10 and (son is None or (x-son).total_seconds()>=2400)]
    x=ok[0] if ok else max(c,key=al);son=x;q['run_at']=s['saat_utc']=x.strftime('%Y-%m-%dT%H:%M:00Z');s['gun']='2027-01-02'
    print(k,s['konsept'],q['run_at'],round(al(x)),q['title'][:40])
for o,f in((P,'numune/pinler.json'),(J,'gunluk/sira.json')):open('duvar/'+f,'w').write(json.dumps(o,ensure_ascii=False,indent=1)+'\n')
