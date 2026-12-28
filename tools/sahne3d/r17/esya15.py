# 20 Ocak (bir sey yok, revize 28 Aralik) esyalari: bos tedavi arabasi, serum torbasi, gazli bez paketi
import sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from esya2 import *
def araba():
    g=mat('#F1F5FF',.35,.3); m=mat('#1D4ED8',.4,.3); a=mat('#C9CFDD',.25,0,.9)
    kutu((1.6,1.0,1.7),(0,0,.95),g,.06,5,ad='govde')
    for j in range(3): kutu((1.42,.06,.42),(0,-.52,1.45-j*.5),m,.04,4,ad='cekmece'); kutu((.5,.05,.07),(0,-.57,1.45-j*.5+.08),a,.02,3,ad='kulp')
    kutu((1.66,1.06,.08),(0,0,1.84),mat('#E2E8F0',.3,.3),.03,4,ad='ust')         # bos ust tabla
    for s in(-1,1): silindir(.035,.5,(s*.70,.40,2.08),a,rot=(0,0,0),v=20,ad='direk')
    silindir(.035,1.40,(0,.40,2.33),a,rot=(0,90,0),v=20,ad='tutamak')
    for x in(-.62,.62):
        for y in(-.36,.36): silindir(.13,.10,(x,y,.07),mat('#1F2937',.6),rot=(90,0,0),v=32,ad='teker')
def serum():
    b=mat('#E8F1FF',.05,cam=.75); kutu((.9,.18,1.5),(0,0,.4),b,.16,8,ad='torba'); kutu((.6,.02,.5),(0,-.10,.55),mat('#1D4ED8',.4,.2,isik=.08),.03,3,ad='etiket')
    kutu((.4,.03,.05),(0,-.12,.62),mat('#FFFFFF',.4),.01,2,ad='s1'); kutu((.3,.03,.05),(0,-.12,.48),mat('#FFFFFF',.4),.01,2,ad='s2')
    silindir(.05,.25,(0,0,-.45),mat('#CBD5E1',.3),v=20,ad='uc'); silindir(.12,.06,(0,0,1.2),mat('#FFFFFF',.4),rot=(90,0,0),v=24,ad='halka')
def gazli():
    w=mat('#FFFFFF',.55,.1,isik=.04); kutu((1.5,.9,.32),(0,0,0),w,.06,4,ad='paket'); kutu((1.52,.25,.33),(0,-.20,0),mat('#10B981',.45,.2,isik=.06),.03,3,ad='bant')
    kutu((.5,.02,.12),(-.35,-.46,.05),mat('#1D4ED8',.4,.2),.01,2,ad='et')
E15={'araba':(araba,620,(8,0,0)),'serum':(serum,360,(10,0,-8)),'gazli':(gazli,420,(20,0,6))}
if __name__=='__main__':
    K=sys.argv[1].rstrip('/')+'/'; os.makedirs(K,exist_ok=True)
    for ad in E15:
        t=time.time(); temiz(); f,en,eg=E15[ad]; f(); T=mesh(); kok(T,eg); w,h,D=cerceve(T,en,.03)
        isiklar(D*.62); ayar(w,h,48,True,100,.03); cek(K+ad+'.png'); print(ad,w,h,round(time.time()-t,1),flush=True)
