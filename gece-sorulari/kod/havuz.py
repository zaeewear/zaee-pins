import csv,re,json,os
from hik import L,M,renkler,dosya
R=list(csv.DictReader(open('/home/user/zaee-pins/pinler.csv')))
ok=set();no=set()
for r in R:
    m=re.search(r'pinterest/(\d{3})-',r['dosya'])
    if m: (ok if r['durum']=='planlandi' else no).add(int(m[1]))
s=json.load(open('/root/.claude/projects/-home-user-zaee-pins/8159ea61-aeae-5c6b-bed4-d210e01b814e/tool-results/mcp-Pinbridge-list_schedules-sghhuphbggfe.txt'))['items']
T={}
for i in s:
    m=re.search(r'esofman-sorulari/pinterest/(\d{3})-',i['payload']['image_url'] or '')
    if m: T[int(m[1])]=(i['payload']['title'],i['payload']['description'],i['run_at'][5:10])
c=0
for n in sorted(ok):
    if n not in M: continue
    ks=[k for k in renkler(n) if dosya(n,k)]
    c+=len(ks)//2
    print(n,L[n][0].split('/')[-1][:50],'|',M[n][1],'|',','.join(ks),'|',T.get(n,('-','-'))[1][:170].replace('\n',' '),T.get(n,('','',''))[2])
print(c)
