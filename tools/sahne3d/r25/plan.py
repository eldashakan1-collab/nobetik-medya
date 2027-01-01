# 2 Ocak · Sorumlunun Masasi · Dopamin kurgusu: risk > soru > hizli akan 15 dk sayaci > istekler > "bitti" > sessizlik > "vazgectim"
import os
SES=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/ses/h/'
CUE=[('nergis-risk2',.05),('nergis-kacdakika',2.85),('mert-degiselim2',4.95),('zeynep-degisebilir2',7.75),('ela-birdeben',10.25),('burak-ayip2',11.65),('nergis-birgun',14.05),('nergis-tamamdegis',16.25),('mert-vazgectim',18.75),('nergis-bastan',21.80)]
S0=3.0; S1=4.75; REV=6.0            # sayac hizli sarar: 0 dk -> 15 dk (Mert gelince durur); REV: "15 DAKIKA!"
SW1=14.55; SW2=15.5; BIT=17.0; VAZ=18.75; BAS=21.80
CZ=[SW1+.1,SW2+.1,21.95,22.2,22.45]; GIT=[22.75,22.9,23.05,23.2]; KAP=23.75; SON=25.6
C=[0,7.72,14.05,18.35,21.72,KAP,SON]
