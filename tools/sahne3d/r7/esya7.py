# 9 Ocak (06:10 telefonu) esyalari: dijital saatler ve titreyen telefon
import sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from esya2 import *
def telefon(ekran=True):
    g=mat('#141A3A',.28,.6); kutu((1.0,.12,2.0),(0,0,0),g,.16,8,ad='govde')
    e=mat('#DCE8FF',.3,.4,isik=1.2 if ekran else 0); kutu((.88,.02,1.82),(0,-.065,0),e,.10,6,ad='ekran')
    kutu((.30,.025,.06),(0,-.07,.84),mat('#141A3A',.3,.5),.02,3,ad='centik')
    b=mat('#FBBF24',.35,.4,isik=.6); kutu((.74,.02,.36),(0,-.08,.52),b,.06,5,ad='bildirim')
    w=mat('#1E3A8A',.35,.4); [kutu((.46-.14*j,.02,.05),(-.08+.07*j,-.095,.58-.11*j),w,.015,3,ad='satir') for j in range(2)]
    kure(.07,(-.27,-.095,.52),mat('#7F1D3A',.4,.3),ad='avatar',seg=20,olc=(1,.4,1))
E7={}
for z in('06:10','06:14','06:19','06:24'): E7['saat-'+z.replace(':','')]=((lambda z=z:saatcihaz(z)),560,(-8,0,0))
E7['telefon']=(telefon,520,(-12,0,8))
if __name__=='__main__':
    K=sys.argv[1].rstrip('/')+'/'; os.makedirs(K,exist_ok=True)
    for ad in E7:
        t=time.time(); temiz(); f,en,eg=E7[ad]; f(); T=mesh(); kok(T,eg); w,h,D=cerceve(T,en,.03)
        isiklar(D*.62); ayar(w,h,48,True,100,.03); cek(K+ad+'.png'); print(ad,w,h,round(time.time()-t,1),flush=True)
