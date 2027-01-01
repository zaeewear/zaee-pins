import os
S='/tmp/claude-0/s/221426258431/scratchpad/';G=S+'src/gorseller/kendi-cekim-2026-12-31/';M=S+'src/magaza/';P=S+'pr/pr-videolari/'
F=24
# (bitis, kaynak, kaynak_sn, hiz, cx, cy, zoom0, zoom1, isik, ek)   kaynak None = siyah
C=[
(1.6,None),
(7.0,G+'IMG_2454.mp4',.3,2.15,.5,.50,1.0,1.10,.85,'ac'),
(7.8,None),
(10.7,G+'3eb2357a.mp4',13.1,1.0,.5,.42,1.02,1.10,.72,'ac'),
(12.9,S+'src/kendi-cekimler/v1-godbless.mp4',1.7,1.0,.42,.30,1.35,1.45,.78,''),
(15.6,G+'bant-dokuma.mp4',.6,.9,.5,.60,1.05,1.14,.75,''),
(18.6,G+'929c78c5.jpg',0,0,.84,.63,1.65,1.80,1.0,'kap'),
(20.5,'y/cadde.mp4',0,1.0,.5,.36,1.10,1.13,.85,'ac'),
(22.4,S+'rl/415.mp4',3.0,.95,.5,.5,1.0,1.05,.85,''),
(24.2,P+'15.mp4',8.4,.8,.5,.55,1.0,1.03,.85,''),
(25.4,P+'32.mp4',9.3,.8,.5,.55,1.0,1.04,.80,''),
(29.0,G+'IMG_9171.jpg',0,0,.5,.60,1.25,1.42,.9,'kap'),
(32.8,'y/ekip.mp4',0,.72,.5,.62,1.05,1.12,.88,'ac'),
(36.0,'y/kopru.mp4',0,.55,.5,.58,1.0,1.10,.85,''),
(38.5,'y/yuru.mp4',0,.80,.5,.5,1.0,1.06,.92,''),
(41.6,'y/kos.mp4',0,.62,.5,.5,1.0,1.05,.88,'kap'),
(42.3,None),
(44.8,'y/meydan.mp4',.2,.40,.5,.235,1.70,1.72,.85,'ac'),
(47.6,S+'src/magaza-reels/03-kizilay-ic-tur.mp4',5.24,.77,.5,.5,1.0,1.04,.95,''),
(49.7,M+'U-008_2.jpg',0,0,.5,.45,1.06,1.16,.85,''),
(51.8,S+'src/magaza-reels/06-kizilay-ustten.mp4',1.0,.8,.5,.5,1.0,1.06,1.0,''),
(54.2,M+'video/DgI31_PO1iz.mp4',27.6,1.0,.5,.45,1.0,1.05,.85,'kap'),
(59.3,'y/siluet.mp4',0,.62,.5,.36,1.10,1.15,1.15,'ac'),
(63.4,'LOGO')]
# (ses, bas, son, film_zamani, altyazi)
V=[
('0_2',0,.97,2.5,"Ankara'da gece."),('0_2',.98,2.05,4.3,'Son kepenk iniyor.'),
('1_2',0,2.75,7.95,'Bizim hikâye ise makinenin başında başlıyor.'),
('2_2',0,.82,11.3,'İğne iniyor,'),('2_2',.82,2.3,13.1,'kumaşa bir isim yazıyor.'),
('3_1',.38,2.4,15.9,"2022'den beri aynı isim."),
('4_2',0,2.1,19.3,'Sonra o isim sokağa çıkıyor.'),
('5_2',0,.9,22.6,'Bir otoparkta.'),('5_2',.95,3.8,24.35,''),
('6_1',0,1.38,30.0,'Bazen kalabalığız.'),('6_1',1.38,2.75,33.5,'Bazen tek başımıza.'),
('b',0,2.6,37.2,''),
('8_2',0,1.7,42.9,'Sabah olunca kapılar açılıyor.'),('8_2',1.7,2.23,48.1,'Ulus.'),('8_2',2.23,2.82,50.1,'Kızılay.'),('8_2',2.82,3.75,52.2,'Güneşevler.'),
('9_1',0,1.45,56.6,"Biz Ankara'dan geliyoruz.")]
EK=[('',0,.75,24.35,'Bir dans salonunda.'),('',0,1.8,25.45,'Hiç tanımadığımız birinin sırtında.'),('',0,.85,37.25,'Kimimiz yürüyor,'),('',0,1.1,38.5,'kimimiz koşuyor.')]
