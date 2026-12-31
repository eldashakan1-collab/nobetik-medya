# 6 Ocak · Hemsire Sozlugu · Dinlenme (revize 31 Aralik: servis rahat, hasta dustu) : replik zamanlari
import os
SES=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/ses/h/'
CUE=[('nergis-yaniliyor',.10),('burak-servisrahat',2.00),('zeynep-serum',4.95),('mert-telefon4',8.00),('zeynep-hastadustu',10.60),('ela-mavikod',11.70),('nergis-durmak',14.90),('nergis-bitensey',17.15),('nergis-sondinlenme',19.05)]
SON=22.0; C=[0,2.0,14.5,18.9,SON]
OTUR=[(4.50,1),(5.10,0),(7.55,1),(8.10,0),(10.15,1),(10.70,0),(21.2,1)]   # (an, 1=oturur 0=kalkar)
ZIL=[4.85,7.90]
KOD=11.60                      # mavi kod anonsu
KOS=12.90                      # herkes kosar
EVRE=[(5.10,1),(8.10,2),(10.70,3)]
