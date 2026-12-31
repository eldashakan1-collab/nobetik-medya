# 2 Ocak · Sorumlunun Masasi · Liste hemen degisti (revize 31 Aralik 2: istekler cekingen, "daha bir gun bile olmadi")
import os
SES=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/ses/h/'
D=4.3                          # degisim sahnesinden sonrasi r18'e gore bu kadar kayar
CUE=[('nergis-astim',.12),('mert-degiselim2',1.90),('nergis-surdu',4.72),('zeynep-degisebilir',6.30),('ela-birdeben',9.35),('burak-ayip',11.00),('nergis-ugrastim',9.50+D),('nergis-birgun',11.85+D),('nergis-bastan',14.15+D)]
SON=20.4+D; C=[0,6.05,9.4+D,13.9+D,17.4+D,SON]
SW1=10.35; SW2=12.45; GIT=[15.35,15.55,15.75,15.95]      # r18 saatiyle (t-D)
