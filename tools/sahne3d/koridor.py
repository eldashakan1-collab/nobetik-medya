# Set 3: gece koridoru. python koridor.py cikti kos,kapali,acik,kapi [yuzde]
from ortak import *
def malzeme():
    return dict(ust=mat('#8580F0',.7),alt=mat('#5F58D0',.65),zemin=mat('#3A3590',.16,.5),tavan=mat('#8E89F2',.8),beyaz=mat('#F1EFFF',.4,.3),kapi=mat('#A9A4FF',.42,.3),isik=mat('#FFF0D2',.6,isik=5.),cam=mat('#FFE2A0',.3,.5,isik=1.3),metal=mat('#D7DBE6',.22,0,1.),sari=mat('#FBBF24',.35,.4),yes=mat('#22C98B',.3,isik=1.7),kir=mat('#FF3B30',.3,isik=1.7),koyu=mat('#1B1850',.4,.3),turuncu=mat('#FB923C',.4,.3))
GEN,YUK=2.7,2.75
def modul(M,y,L,i):
    for s in(-1,1):
        kutu((.1,L,YUK-1.05),(s*(GEN/2+.05),y+L/2,1.05+(YUK-1.05)/2),M['ust'],0,ad='du'); kutu((.1,L,1.05),(s*(GEN/2+.04),y+L/2,.525),M['alt'],0,ad='da'); kutu((.06,L,.07),(s*(GEN/2-.03),y+L/2,1.06),M['beyaz'],.02,2,ad='tr'); kutu((.05,L,.12),(s*(GEN/2-.01),y+L/2,.06),M['koyu'],.01,2,ad='su')
        yk=y+(L*.30 if s<0 else L*.72)
        kutu((.12,1.14,2.26),(s*(GEN/2-.01),yk,1.13),M['beyaz'],.02,2,ad='ka'); kutu((.12,.98,2.14),(s*(GEN/2-.035),yk,1.07),M['kapi'],.02,2,ad='kp'); kutu((.13,.30,.52),(s*(GEN/2-.04),yk+.12,1.62),M['cam'],.03,3,ad='cm'); kure(.045,(s*(GEN/2-.12),yk-.36,1.03),M['metal'],seg=16,ad='kl')
        kure(.05,(s*(GEN/2-.06),yk,2.42),M['yes'] if (i+(s>0))%2 else M['kir'],seg=16,ad='lm')
    kutu((GEN,L,.1),(0,y+L/2,-.05),M['zemin'],0,ad='ze'); kutu((GEN,L,.1),(0,y+L/2,YUK+.05),M['tavan'],0,ad='ta'); kutu((.95,L*.42,.05),(0,y+L*.5,YUK-.01),M['isik'],.02,2,ad='pn'); kutu((.10,L*.5,.004),(0,y+L*.5,.002),M['sari'],0,ad='cz')
def kos(K,N=14,yuzde=38,ornek=14):
    import time; temiz(); M=malzeme(); L=3.2
    for i in range(-2,9): modul(M,i*L,L,0)
    son=kutu((GEN,.1,YUK),(0,0,YUK/2),mat('#FFE9C4',.6,isik=1.7),0,ad='son'); ortam('#B4AEFF',.95); k=kamera((0,0,1.42),(0,10,1.30),mm=22); k.data.sensor_height=36
    for f in range(N):
        t=time.time(); y=-L*f/N+L; k.location.y=y; son.location.y=y+7.2*L; ayar(1080,1920,ornek,False,yuzde,.05); cek(K+f'kos-{f:02d}.png'); print('kos',f,round(time.time()-t,1),flush=True)
def kapi(K,durum,yuzde=100,ornek=40):
    """durum: kapali | acik (duvar plakasi)"""
    import time; t=time.time(); temiz(); M=malzeme(); A=durum=='acik'
    W_=9; ka=1.16; h=2.24
    for s in(-1,1): kutu((W_/2-ka/2,.12,4),(s*(W_/4+ka/4),2.2,2),M['ust'],0,ad='d'); kutu((W_/2-ka/2,.05,1.05),(s*(W_/4+ka/4),2.12,.525),M['alt'],.01,ad='d'); kutu((W_/2-ka/2-.08,.09,.08),(s*(W_/4+ka/4+.04),2.10,1.08),M['beyaz'],.02,3,ad='d')
    kutu((ka+.5,.10,4-h),(0,2.212,h+(4-h)/2),M['ust'],0,ad='d'); kutu((W_,7,.1),(0,-1.2,-.05),M['zemin'],0,ad='z')
    for s in(-1,1): kutu((.11,.22,h+.09),(s*(ka/2+.03),2.14,h/2+.03),M['beyaz'],.025,4,ad='ks')
    kutu((ka+.19,.236,.13),(0,2.14,h+.05),M['beyaz'],.025,4,ad='ks')
    # tabela ve lamba
    kutu((.40,.06,.40),(ka/2+.36,2.10,1.72),M['sari'],.09,6,ad='tb'); yazi('4','Inter-Black',.36,(ka/2+.36,2.055,1.715),M['koyu'],.012,.003,ad='no'); kutu((.30,.12,.13),(0,2.05,h+.27),M['koyu'],.04,4,ad='lk'); kure(.085,(0,1.99,h+.27),M['yes'] if A else M['kir'],ad='lm',olc=(1.35,.7,1))
    # el dezenfektani
    kutu((.17,.12,.30),(-ka/2-.36,2.06,1.36),M['beyaz'],.04,5,ad='dz'); kutu((.09,.10,.06),(-ka/2-.36,2.00,1.19),M['turuncu'],.02,3,ad='dz')
    if A:
        kutu((ka,.02,h),(0,4.2,h/2),mat('#FFF1CC',.8,isik=3.2),0,ad='ic'); kutu((.06,2.0,h),(-ka/2-.02,3.2,h/2),mat('#FFE3A8',.7,isik=.5),0,ad='ic'); kutu((.06,2.0,h),(ka/2+.02,3.2,h/2),mat('#FFE3A8',.7,isik=.5),0,ad='ic'); kutu((ka,2.1,.04),(0,3.2,-.0),mat('#C9A874',.5,.2),0,ad='ic'); kutu((ka+.1,2.1,.04),(0,3.2,h+.02),mat('#FFE9C0',.8,isik=.5),0,ad='ic'); kutu((ka-.02,.07,h-.02),(-ka/2+.03,2.75,h/2),M['kapi'],.02,3,(0,0,84),ad='kp'); alan((0,3.6,1.6),(0,-2,1.0),1.0,160,'#FFE2A6'); alan((0,3.2,2.0),(0,0,0),.9,60,'#FFE2A6')
    else:
        kutu((ka-.03,.08,h-.01),(0,2.17,h/2),M['kapi'],.02,4,ad='kp'); kutu((.30,.10,.62),(.20,2.15,1.60),M['cam'],.04,5,ad='cm'); kutu((.70,.095,.20),(0,2.145,.16),M['metal'],.02,3,ad='tk'); silindir(.030,.30,(ka/2-.17,2.06,1.06),M['metal'],.008,(0,0,0),ad='kl')
    ortam('#A09BFF',.42); alan((-1.8,-2.8,3.3),(0,2,1.4),1.6,150,'#FFE9CC'); alan((2.3,-2.2,2.6),(0,2,1.3),1.7,70,'#C7C4FF'); alan((0,1.2,3.6),(0,2.2,1.6),1.3,40,'#FFEBC9'); alan((0,-3.2,1.2),(0,0,.8),2.,18,'#FFFFFF')
    kamera((0,-4.3,1.52),(0,.3,1.50),2.62*1.1,4.55); ayar(1188,2112,ornek,False,yuzde,.03); cek(K+f'kapi-{durum}.png'); print('kapi',durum,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    K=sys.argv[1].rstrip('/')+'/'; os.makedirs(K,exist_ok=True); y=int(sys.argv[3]) if len(sys.argv)>3 else 100
    for a in sys.argv[2].split(','):
        if a=='kos': kos(K)
        elif a=='kosdene': kos(K,1,50,16)
        else: kapi(K,a,y,40 if y==100 else 20)
