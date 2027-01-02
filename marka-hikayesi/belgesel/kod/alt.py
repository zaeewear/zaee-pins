import json
T={'a1':"Ankara'ya gri derler.",'a2':"Belki de yanlış\nyere bakıyorlar.",'b1':"Bizim hikâyemiz 2022'de,\nburada başladı.",'b2':"Derdimiz belliydi. Sokakta gördüğünü,|müzikte duyduğunu\nkumaşa taşımak.",'c1':"Önce ekranda bir çizgi var.",'c2':"Sonra iğne devreye giriyor.",
'c4':"Kalıbına, dokusuna,\nduruşuna bakıyoruz.|İçimize sinmeyen,\nrafa çıkmıyor.",'d1':"Ve kepenk kalkıyor.",'d2':"Ankara'da üç kapımız var.",'d3':"İçeri gir. Dokun, dene.\nAcele eden yok.",'e1':"Ama kıyafet,\naskıdayken yarım.",'e2':"Onu giyen tamamlıyor.",'e3':"Kimi arkadaşıyla geliyor,\nkimi tek başına.",'e4':"Aynı parça,\nherkeste başka duruyor.",
'f1':"Yolu Ankara'dan geçmeyenler de\nbu işin içinde.",'f2':"Ekrandan seçiyorlar,\npaket kapılarına geliyor.",'f3':"Gerisi onların hikâyesi.",'g1':"Ankara'ya gri derler.",'g2':"Gel, bir de\nbizim sokaktan bak."}
bol={'b2':.57,'c4':.545}
Y=json.load(open('b1/yer.json'));A=[]
for k,t in T.items():
  a,b=Y[k];p=t.split('|');
  if len(p)>1:m=a+(b-a)*bol[k];A+=[[a-.05,m,p[0].replace('. ','.\n')],[m,b+.35,p[1]]]
  else:A.append([a-.05,b+.35,t])
json.dump(dict(alt=A),open('b1/vo.json','w'),ensure_ascii=False);print(len(A))
