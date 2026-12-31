from katalog import *
A=lambda s:F('Anton-Regular',s)
def g05(d,im):
    d.text((880,1720),'05',font=F('Graduate',1080),fill=255,anchor='ms',stroke_width=46,stroke_fill=255)
bas=[('ESCAPE BASKILI',A(200),0,52),('BİYE GEÇİŞLİ',A(98),0,50),('OVERSIZE TİŞÖRT',A(98),0,62)]
ort=dict(baslik=bas,beden='Beden: S, M, L, XL',grafik=g05)
kare(dict(ort,foto='56/05',olcek=1.03,dx=-60,detay='56/01',kirp=(.14,.03,.72),ton=(196,190,181),gton=(178,171,161),nbas='Gerçeklikten kaçış',**{'not':'Göğsünde gotik harflerle “escape from reality”, sırtında 05. Beyaz biye yandan kavis çizip kalıbı ortaya çıkarıyor.'}),'k56s.jpg')
kare(dict(ort,foto='56/09',olcek=.93,dx=0,detay='56/08',kirp=(.2,.1,.6),ton=(150,158,166),gton=(134,142,151),nbas='Gerçeklikten kaçış',**{'not':'Göğsünde gotik harflerle “escape from reality”, sırtında 05. Siyah biye yandan kavis çizip kalıbı ortaya çıkarıyor.'}),'k56b.jpg')
