KE=(238,234,226);GR=(170,167,160);BO=(206,36,62)
def y(t,a,b,x,yy,sz,**k):return dict(t=t,a=a,b=b,x=x,y=yy,sz=sz,**k)
ET=dict(wg=600,wd=112,tr=.10,m='sil2')   # kucuk etiket
def bol(no,ad,a,W=1):
  return [y(no,a,a+5,.03,.045,.021 if W else .030,**ET,c=BO),y(ad,a,a+5,.055 if W else .10,.045,.021 if W else .030,**ET)]
DEV=dict(wg=900,wd=(62,125),tr=-.012)
YW=[y('ANKARA',1.4,8.4,.03,.925,.021,**ET),y('39°55′K  32°51′D',1.9,8.4,.97,.925,.021,an='r',**ET),
 y('2022',20.6,23.7,.022,.56,.44,**DEV),
 y('FARKINI GİY,',44.3,47.6,.265,.455,.052,an='r',wg=800,wd=100),y('TARZINI YANSIT.',45.1,47.6,.735,.455,.052,wg=800,wd=100),
 *bol('01','ATÖLYE',48.2),y('ATÖLYE',48.3,51.7,.026,.70,.20,wg=900,wd=(62,104),tr=-.01),
 y('NAKIŞ',64,65.85,.02,.44,.50,st=0,wt=1.5,**DEV),y('TAŞ',66,67.85,.02,.44,.50,st=0,wt=1.5,**DEV),y('KUMAŞ',68,69.85,.02,.47,.46,st=0,wt=1.5,wg=900,wd=(62,118),tr=-.012),
 *bol('02','MAĞAZA',80.4),
 y('KIZILAY',88.1,91.2,.022,.60,.33,**DEV),y('Mithatpaşa Cd. 34/A, Çankaya',88.6,91.2,.03,.915,.036,wg=650,m='sil2',gl=1),
 y('ULUS',92.6,96.2,.022,.60,.33,**DEV),y('Ulus Şehir Çarşısı, 4. kat',93.1,96.2,.03,.915,.036,wg=650,m='sil2',gl=1),
 y('GÜNEŞEVLER',96.6,99.7,.022,.62,.30,wg=900,wd=(62,98),tr=-.012),y('Şht. Hasan Cevher Cd. 17/B',97.1,99.7,.03,.915,.036,wg=650,m='sil2',gl=1),
 *bol('03','İNSAN',112.4),
 y('BİR TASARIM.',126.5,129.6,.235,.86,.08,an='c',wg=800,wd=100),y('DÖRT KİŞİ.',127.3,129.6,.765,.86,.08,an='c',wg=800,wd=100),
 *bol('04','EKRAN',144.4),y('zaeegiyim',144.8,147.2,.5,.43,.066,an='c',wg=800,wd=100),y('.com.tr',145.2,147.2,.5,.505,.066,an='c',wg=800,wd=100),
 y('SİPARİŞLERİN ÇOĞU',152.6,155.7,.03,.80,.060,wg=800,wd=100),y('24 SAAT İÇİNDE YOLDA.',153.2,155.7,.03,.868,.060,wg=800,wd=100),
 y('BE DIFFERENT WITH ZAEE',203.2,213.9,.5,.475,.024,an='c',wg=600,wd=112,tr=.22,m='sil2'),
 *[q for x,ad,ad2,ad3 in ((.2,'KIZILAY','Mithatpaşa Cd. 34/A','Çankaya'),(.5,'ULUS','Ulus Şehir Çarşısı, 4. kat','Anafartalar Cd.'),(.8,'GÜNEŞEVLER','Şht. Hasan Cevher Cd. 17/B','Ankara')) for q in
   (y(ad,204,213.9,x,.615,.044,an='c',wg=800,wd=100),y(ad2,204.4,213.9,x,.68,.030,an='c',wg=500,c=GR,m='sil2'),y(ad3,204.5,213.9,x,.722,.030,an='c',wg=500,c=GR,m='sil2'))],
 y('zaeegiyim.com.tr',205.2,213.9,.5,.835,.044,an='c',wg=700),y('444 3706',205.6,213.9,.5,.90,.032,an='c',wg=500,c=GR,m='sil2')]
YV=[y('ANKARA',1.4,8.4,.06,.075,.032,**ET),y('39°55′K  32°51′D',1.9,8.4,.94,.075,.032,an='r',**ET),
 y('2022',20.6,23.7,.035,.52,.36,wg=900,wd=(62,112),tr=-.012),
 y('FARKINI GİY,',44.3,47.6,.06,.10,.10,wg=900,wd=90),y('TARZINI YANSIT.',45.1,47.6,.06,.165,.10,wg=900,wd=90),
 *bol('01','ATÖLYE',48.2,0),
 y('NAKIŞ',64,65.85,.03,.50,.33,st=0,wt=1.5,wg=900,wd=(62,92),tr=-.012),y('TAŞ',66,67.85,.03,.50,.42,st=0,wt=1.5,wg=900,wd=(62,112),tr=-.012),y('KUMAŞ',68,69.85,.03,.50,.30,st=0,wt=1.5,wg=900,wd=(62,86),tr=-.012),
 *bol('02','MAĞAZA',80.4,0),
 y('KIZILAY',88.1,91.2,.035,.60,.25,wg=900,wd=(62,88),tr=-.012),y('Mithatpaşa Cd. 34/A, Çankaya',88.6,91.2,.055,.745,.042,wg=650,m='sil2',gl=1),
 y('ULUS',92.6,96.2,.035,.565,.36,wg=900,wd=(62,98),tr=-.012),y('Ulus Şehir Çarşısı, 4. kat',93.1,96.2,.055,.745,.042,wg=650,m='sil2',gl=1),
 y('GÜNEŞEVLER',96.6,99.7,.035,.65,.178,wg=900,wd=(62,78),tr=-.012),y('Şht. Hasan Cevher Cd. 17/B',97.1,99.7,.055,.745,.042,wg=650,m='sil2',gl=1),
 *bol('03','İNSAN',112.4,0),
 y('BİR TASARIM. DÖRT KİŞİ.',126.5,129.6,.5,.486,.056,an='c',wg=800,wd=100),
 *bol('04','EKRAN',144.4,0),y('zaeegiyim.com.tr',144.8,147.2,.06,.10,.085,wg=800,wd=100),
 y('SİPARİŞLERİN ÇOĞU',152.6,155.7,.06,.62,.080,wg=900,wd=92),y('24 SAAT İÇİNDE YOLDA.',153.2,155.7,.06,.67,.080,wg=900,wd=92),
 y('BE DIFFERENT WITH ZAEE',203.2,213.9,.5,.385,.032,an='c',wg=600,wd=112,tr=.16,m='sil2'),
 *[q for yy,ad,ad2 in ((.47,'KIZILAY','Mithatpaşa Cd. 34/A, Çankaya'),(.56,'ULUS','Ulus Şehir Çarşısı, 4. kat, Anafartalar Cd.'),(.65,'GÜNEŞEVLER','Şht. Hasan Cevher Cd. 17/B')) for q in
   (y(ad,204,213.9,.5,yy,.062,an='c',wg=800,wd=100),y(ad2,204.4,213.9,.5,yy+.04,.036,an='c',wg=500,c=GR,m='sil2'))],
 y('zaeegiyim.com.tr',205.2,213.9,.5,.765,.062,an='c',wg=700),y('444 3706',205.6,213.9,.5,.81,.038,an='c',wg=500,c=GR,m='sil2')]
