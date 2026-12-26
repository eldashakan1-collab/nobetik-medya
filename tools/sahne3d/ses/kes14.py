# 24 Ocak Vardiya Devri (damar yolu calisiyor notu) replikleri
import importlib.util,os,numpy as np
import os
src=open('kes13.py').read().split("b=oku('ham/r7b-burak.mp3')")[0]; g={'__file__':os.path.abspath('kes13.py')}; exec(src,g); SR,oku,yaz=g['SR'],g['oku'],g['yaz']
z=oku('ham/r14-zeynep.mp3'); yaz('zeynep-damaryok',z[int(.14*SR):int(1.98*SR)].copy()); yaz('zeynep-aglayacagim',z[int(3.2*SR):].copy())
m=oku('ham/r14-mert.mp3'); yaz('mert-damarnot',m[int(.14*SR):].copy())
