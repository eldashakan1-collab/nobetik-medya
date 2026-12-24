# Set 2: gece deskosu (lacivert, ay isigi, masa lambasi) ve sabah hali. python deskogece.py cikti gece|sabah duvar,tezgah
from ortak import *
import random
def kur(tema='gece'):
    temiz(); G=tema=='gece'; random.seed(3)
    duvar=mat('#4256A8' if G else '#7FA6F5',.75); alt=mat('#2B3A80' if G else '#5C82E0',.7); beyaz=mat('#E9EEFF',.45,.2); koyu=mat('#141B4D',.5); ahsap=mat('#E2A869',.42,.35); sari=mat('#FBBF24',.35,.4); kirm=mat('#EF4444',.38,.4); yes=mat('#10B981',.4,.4); siyah=mat('#1A1C38',.35,.4); metal=mat('#D7DBE6',.22,.0,1.); mavi=mat('#3B82F6',.38,.4)
    kutu((9,.1,5),(0,2.25,2),duvar,0,ad='d_duvar'); kutu((9,.05,1.05),(0,2.18,.52),alt,.01,ad='d_alt'); kutu((9,.09,.07),(0,2.16,1.07),beyaz,.015,ad='d_cita'); kutu((9,6,.1),(0,0,-.05),mat('#8FA2E8',.35,.2),0,ad='d_zemin')
    # pencere
    X,Z=.22,1.98; w,h=1.12,1.14
    gok=mat('#0B1650' if G else '#FFB37A',.9,isik=.55 if G else .95); kutu((w,.02,h),(X,2.195,Z),gok,0,ad='d_gok')
    if not G:
        for i,(c,z0,z1) in enumerate((('#FF9A6B',-.57,-.18),('#FFC07F',-.18,.12),('#FFDFA6',.12,.34),('#BFE0FF',.34,.57))): kutu((w,.012,z1-z0),(X,2.182-i*.0005,Z+(z0+z1)/2),mat(c,.9,isik=.95),0,ad='d_gokb')
    kure(.125 if G else .17,(X+.27 if G else X-.18,2.17,Z+.27 if G else Z-.10),mat('#FFF3C9' if G else '#FFF1B8',.8,isik=2.6 if G else 6.),ad='d_ay',olc=(1,.10,1))
    if G:
        for (dx,dz,r) in ((-.04,.05,.024),(.05,.0,.017),(.0,-.055,.02),(-.06,-.02,.013)): kure(r,(X+.27+dx,2.156,Z+.27+dz),mat('#F2DE9E',.9,isik=1.7),ad='d_krater',olc=(1,.12,1))
        for i in range(34): kure(random.choice((.005,.007,.010)),(X+random.uniform(-.52,.52),2.178,Z+random.uniform(-.1,.53)),mat('#FFFFFF',.5,isik=5.),ad='d_yildiz',seg=10)
    x=X-w/2
    while x<X+w/2-.02:                      # sehir silueti
        bw=random.uniform(.09,.17); bh=random.uniform(.16,.42); bw=min(bw,X+w/2-x); kutu((bw,.012,bh),(x+bw/2,2.172-random.uniform(0,.006),Z-h/2+bh/2),mat('#080E33' if G else '#C66A63',.9,isik=.0 if G else .35),0,ad='d_bina')
        for a in range(int(bw/.032)):
            for b in range(int(bh/.045)):
                if random.random()<(.34 if G else .0): kutu((.013,.004,.018),(x+.02+a*.032,2.160,Z-h/2+.03+b*.045),mat('#FFD98A',.6,isik=3.2),0,ad='d_isikp')
        x+=bw
    for (bx,bz,kx,kz) in ((w+.12,.085,0,h/2+.02),(w+.20,.10,0,-h/2-.03)): kutu((bx,.136+.01*(kz<0),bz),(X+kx,2.129,Z+kz),beyaz,.02,ad='d_cer')
    for kx in (-w/2-.02,w/2+.02): kutu((.085,.13,h+.02),(X+kx,2.13,Z),beyaz,.02,ad='d_cer')
    kutu((.04,.07,h+.02),(X,2.14,Z),beyaz,.01,ad='d_cer'); kutu((w+.02,.062,.04),(X,2.14,Z+.04),beyaz,.01,ad='d_cer')
    # saksi pencere onunde
    silindir(.06,.10,(X-.40,2.02,Z-h/2+.07),mat('#F97316',.45,.3),.012,ad='d_saksi')
    for i in range(9): q=i*.7; kure(.05,(X-.40+math.cos(q)*.06,2.02+math.sin(q)*.04,Z-h/2+.17+(i%3)*.035),yes,ad='d_yap',olc=(.55,.55,1.35),seg=18)
    # kapi
    kx=-1.02; kutu((.98,.12,2.32),(kx,2.17,1.14),beyaz,.02,ad='d_kasa'); kutu((.82,.1,2.18),(kx,2.12,1.08),mat('#6F86DA' if G else '#A9C1FF',.45,.25),.02,ad='d_kapi'); silindir(.17,.06,(kx,2.06,1.62),beyaz,.01,(90,0,0),ad='d_cam1'); silindir(.135,.07,(kx,2.055,1.62),mat('#FFE7A8',.2,.6,isik=1.4),.005,(90,0,0),ad='d_cam2'); kure(.035,(kx+.32,2.03,1.05),metal,ad='d_kol')
    # cagri paneli (kapinin sag ustunde, saat yerinde)
    kutu((.30,.05,.38),(-.665,2.15,2.55),siyah,.03,6,ad='d_panel')
    for i in range(3):
        for j in range(3): kure(.027,(-.665-.082+i*.082,2.115,2.55+.105-j*.105),mat('#34D399' if (i+j*2)%4 else '#FFB020',.3,isik=2.2),ad='d_led',seg=18,olc=(1,.6,1))
    # tezgah
    kutu((3.4,.62,.085),(0,-.05,1.0),ahsap,.03,6,ad='t_ust'); kutu((3.3,.5,.95),(0,-.02,.5),mat('#C9D4FF',.5,.2),.02,ad='t_on')
    for i in range(23): kutu((.05,.03,.9),(-1.6+i*.145,-.285,.49),mat('#8FA6F5',.5,.2),.02,ad='t_cita')
    # masa lambasi
    lx,ly=-.50,-.02; silindir(.085,.022,(lx,ly,1.054),kirm,.008,ad='t_lt'); silindir(.012,.30,(lx,ly,1.21),metal,ad='t_ld',v=24); cevir([(.035,.0),(.05,.0),(.115,-.13),(.108,-.13),(.04,-.012),(.0,-.012)],(lx,ly,1.44),kirm,ad='t_abajur'); kure(.045,(lx,ly,1.345),mat('#FFE9B0',.4,isik=16. if G else 2.),ad='t_ampul')
    # monitor arkasi yok; telefon ve kalem
    kutu((.10,.19,.014),(.40,-.20,1.052),siyah,.012,6,(0,0,-14),ad='t_tel'); kutu((.086,.172,.004),(.40,-.20,1.0605),mat('#60A5FA',.2,isik=1.2),.008,4,(0,0,-14),ad='t_ek')
    if G: ortam('#93A3FF',.50); alan((-1.9,-2.6,3.2),(0,.4,1.4),1.6,92,'#FFE3BC'); alan((2.4,-2.0,2.6),(0,.8,1.3),1.8,80,'#8FA8FF'); alan((X,1.6,2.1),(0,-.4,1.0),.9,34,'#A9BEFF'); nokta((lx,ly-.02,1.30),7,'#FFCF8A',.05); alan((0,-3.2,1.2),(0,0,.8),2.,14,'#C9D4FF')
    else: ortam('#CFE0FF',.72); alan((-1.9,-2.6,3.4),(0,.4,1.4),1.6,150,'#FFF1DC'); alan((2.4,-2.2,2.4),(0,.6,1.3),1.8,70,'#FFD9B8'); alan((X,1.5,2.0),(0,-.6,1.0),1.0,70,'#FFC58F'); alan((0,-3.2,1.2),(0,0,.8),2.,24,'#FFFFFF')
KAM=((0,-4.3,1.72),(0,.3,1.62),2.12*1.1,4.55)
if __name__=='__main__':
    import time; K=sys.argv[1].rstrip('/')+'/'; os.makedirs(K,exist_ok=True); T=sys.argv[2]; sec=sys.argv[3].split(',') if len(sys.argv)>3 else ['duvar','tezgah']; y=int(sys.argv[4]) if len(sys.argv)>4 else 100; kur(T); kamera(*KAM)
    for a in sec:
        t=time.time(); ayar(1188,2112,40 if y==100 else 24,a!='duvar',y,.03); cek(K+f'{T}-{a}.png',goster=(('d_',) if a=='duvar' else ('t_',)) if a!='hepsi' else None,saydam=a not in('duvar','hepsi')); print(a,round(time.time()-t,1),flush=True)
