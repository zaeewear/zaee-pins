import json,subprocess,re
from multiprocessing.pool import ThreadPool
J=json.load(open('web/J2.json'))
def g(s):
    r=subprocess.run(['curl','-sL','--max-time','40','-w','\n%{http_code}','https://zaeegiyim.com.tr/'+s],capture_output=True,text=True).stdout
    i=r.find('__NEXT_DATA__');return s,r[-3:],r.count('schema.org/InStock'),r.count('schema.org/OutOfStock')
R=ThreadPool(10).map(g,J);json.dump(R,open('stok.json','w'));print(len(R),sum(x[2]>0 for x in R),[x for x in R if x[1]!='200'][:5])
