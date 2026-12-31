from katalog import *
def g(d,im):   # uc dugmeli polo pati
    d.rounded_rectangle((250,760,1690,2150),60,fill=255);
U=lambda s,w=700:F('Bricolage',s,None)
bas=[('Dökümlü Kalıp',U(166),-2,62),('Yüksek Kalite',U(88),0,44),('Polo Yaka Tişört',U(88),0,60)]
o=dict(baslik=bas,grafik=g,beden='Beden: S, M, L, XL',nbas='Akışkan döküm',**{'not':'Yumuşak, nefes alan kumaş vücuda yapışmadan düşüyor. Klasik polo yaka, üç düğme, rahat kalıp.'})
Z=dict(nil=(.88,60),latte=(.86,100),beyaz=(1,0),siyah=(.86,0),bordo=(.88,60),gece=(.86,60))
R={'nil':('01','02',(.3,.2,.42),(190,196,184),(170,179,164)),'latte':('07','08',(.12,.05,.86),(204,190,174),(188,171,152)),'beyaz':('13','17',(.1,.05,.86),(158,163,160),(141,147,144)),
'siyah':('20','19',(.3,.2,.42),(192,188,182),(174,169,162)),'bordo':('28','27',(.3,.2,.42),(200,182,176),(184,163,156)),'gece':('34','33',(.3,.2,.42),(172,182,194),(154,166,181))}
if __name__=='__main__':
    for k in sys.argv[1:] or R:
        f,dn,kr,t,gt=R[k];kare(dict(o,foto='64/'+f,detay='64/'+dn,kirp=kr,ton=t,gton=gt,olcek=Z[k][0],dx=Z[k][1]),f'k64{k}.jpg')
