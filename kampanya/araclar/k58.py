from katalog import *
B=lambda s:F('Shrikhand',s)
def org(d,im):
    for i in range(3): d.rectangle((0,1010+i*190,W,1010+i*190+105),fill=255)
bas=[('Nakışlı',B(215),0,62),('Kalın Kumaş',B(86),0,36),('Oversize Tişört',B(86),0,56)]
o=dict(baslik=bas,beden='Beden: S, M, L, XL',grafik=org,olcek=.98,dx=40,nbas='Forma havasında',**{'not':'Kalın ve tok pamuklu kumaş. V yaka ve kol uçları çizgili ribana, göğüste Original nakışı.'})
kare(dict(o,foto='58/04',detay='58/00',kirp=(.33,.17,.42),dx=90,ton=(150,160,176),gton=(132,143,162)),'k58k.jpg')
kare(dict(o,foto='58/08',detay='58/09',kirp=(.0,.05,.86),ton=(200,192,178),gton=(180,171,155)),'k58s.jpg')
kare(dict(o,foto='58/13',detay='58/14',kirp=(.0,.05,.86),ton=(168,160,148),gton=(150,141,128)),'k58b.jpg')
