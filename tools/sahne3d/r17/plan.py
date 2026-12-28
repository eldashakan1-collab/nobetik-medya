# 20 Ocak · Hemsire Sozlugu · Bir sey yok (revize 28 Aralik: isler ust uste yigilir, Zeynep altinda kalir, sonda Mert'e kizar) : replik zamanlari
import os
SES=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/ses/h/'
CUE=[('mert-birseyyok',.25),('nergis-damaryollari',3.05),('nergis-pansuman',4.80),('nergis-araba',6.35),('nergis-dosya',8.20),('zeynep-hanimert',11.00),('nergis-neler',17.70)]
SON=21.8; C=[0,2.9,13.3,17.6,SON]
# (sprite, dusus ani, x, y, olcek, donme, patlama: 0 kalir / 1 savrulur)
DUS=[('serum',3.00,390,1520,.62,-10,0),('serum',3.25,720,1500,.60,8,0),('gazli',4.75,470,1400,.62,5,0),('gazli',5.00,690,1330,.60,-6,0),('araba',6.30,560,1330,.92,0,0),
     ('dosya1',8.15,430,1010,.62,-10,1),('dosya2',8.40,660,960,.62,8,1),('dosya3',8.65,520,860,.62,-4,1),('dosya4',8.90,610,760,.62,6,1)]
PAT=10.75                     # ust yigin savrulur, Zeynep cikar
EVRE=[(3.1,1),(4.85,2),(6.4,3)]
