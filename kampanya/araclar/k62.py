from katalog import *
def g(d,im):
    d.ellipse((190,620,1810,2240),fill=255)
S_=lambda s:F('BodoniModa',s)
bas=[('Baskılı Kısa',S_(170),0,66),('Kollu Gömlek',S_(170),0,62)]
o=dict(baslik=bas,grafik=g,beden='Beden: S, M, L, XL')
if __name__=='__main__':
    n=json.load(open('n62.json'))
    kare(dict(o,foto='62/04',detay='62/00',kirp=(.22,.2,.62),ton=(196,186,172),gton=(181,168,151),**n),'k62s.jpg')
    kare(dict(o,foto='62/08',wb=.45,detay='62/05',kirp=(.22,.2,.62),ton=(150,163,180),gton=(134,149,168),**n),'k62b.jpg')
