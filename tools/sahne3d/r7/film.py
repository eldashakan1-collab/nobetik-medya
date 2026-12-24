# Sorumlunun Masasi · 06:10 telefonu (9 Ocak 2027) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P2=BU+'../p2/'; E=BU+'../e2/'; E1=BU+'../e1/'; E7=BU+'e/'; Yz=BU+'yazi/'
SD=plaka(P2+'sabah-duvar.png'); SB=plaka(P2+'sabah-duvar.png',bul=11); ST=Plaka(P2+'sabah-tezgah.png')
S={k:Sprite(Yz+k+'.png') for k in 'seri h1 h2 bz n1 b1 n2 b2 n3 b3 t1 k1 k2'.split()}
N={k:Sprite(E+k+'.png') for k in 'cay pano'.split()}; TEL=Sprite(E7+'telefon.png'); SA={z:Sprite(E7+'saat-'+z+'.png') for _,z in SAAT}
DU=[Sprite(E1+f'duman{i}.png') for i in (1,2)]; KON=[Sprite(E1+f'konf{i}{j}.png') for i in range(6) for j in (0,1)]
AGZ={}
for k,t0 in CUE:
    a,_=k.split('-',1)
    if a!='nergis': AGZ.setdefault(a,{}).update(agiz_izi(SES+k+'.wav',t0))
def agz(n,i): return AGZ.get(n,{}).get(i,0)
SK=dict(kaz=(.95,1.,1.03)); FZ={'zeynep':.3,'mert':1.6,'ela':.9,'burak':2.4}
def yk(n,k,o): return Kukla(n+'-ana',o,isle=yorgun(n,k),agiz=yorgun_agiz(n,k),faz=FZ[n],**SK)
KZ=yk('zeynep',3,.52); KM=yk('mert',3,.52); KE=yk('ela',0,.52); KB=yk('burak',0,.52); KB2=yk('burak',0,.40); KE2=yk('ela',0,.40)
KK={'mert':KM,'ela':KE,'burak':KB}
def titrer(t): return any(a<=t<b for a,b in TIT)
def saat(t):
    z='0610'
    for a,s_ in SAAT:
        if t>=a: z=s_
    return z
def tezgah(im,km,t,tx=330,ty=1585,to=.62):
    ST.ciz(im,km,1.05)
    x,y,q=km.nok(800,1590,1.05); k=SA[saat(t)].katman(x,y,.62*q,rot=-3); golge(im,k,10,12,12,.36); bas(im,k)
    sw=titrer(t); dx=7*math.sin(t*95) if sw else 0; r=2.2*math.sin(t*80) if sw else 0
    x,y,q=km.nok(tx,ty,1.05); k=TEL.katman(x+dx,y,to*q,rot=-8+r); golge(im,k,10,12,12,.36); bas(im,k)
    if sw: im=cizgiler(im,t,tx,ty-60,1,ser=int(t*3))
    return im
def kanca(t,i):
    u=t/2.4; km=Kam(1.20-.10*eio(u),0,-40*(1-eio(u))); im=zemin(SD,km,.8)
    im=tezgah(im,km,t,400,1470,.95)
    im=pop(S['seri'],im,t+1,540,250,.94); im=pop(S['h1'],im,t+.35,540,400,1.0,faz=0); return pop(S['h2'],im,t+.15,540,560,1.0,faz=1)
def mesaj(t,i):
    a=t-2.5; km=Kam(1.10-.04*eio(a/3),0,-20); im=zemin(SD,km,.8); g=eo((t-2.55)/.30)
    x,y,q=km.nok(215-560*(1-g),1690,1.0); ya,pi=bakis(t,((2.5,.4,.1),(3.6,.7,.15))); k=KZ.katman(t*.85,x,y,.46*q,yaw=ya,pit=pi+.12,egim=-3,goz=kirpma(t,(3.3,4.6)),agz=agz('zeynep',i)); golge(im,k,46,28,32,.34); bas(im,k)
    im=tezgah(im,km,t,560,1500,.95)
    return pop(S['bz'],im,t-2.55,560,520,1.05,cik=2.9)
def arama(t,i):
    foc=[(5.5,0,0,1.04),(7.3,-30,0,1.07),(9.9,30,0,1.05),(10.5,30,0,1.08),(12.9,30,0,1.05),(13.5,30,-10,1.09)]; X=Yk=0; Z=1.02
    for (b,x,y,zz) in foc:
        if t>=b: q=eio((t-b)/.38); X+=(x-X)*q; Yk+=(y-Yk)*q; Z+=(zz-Z)*q
    km=Kam(Z,X,Yk); im=zemin(SD,km,.8)
    for (n,a,b,d,x,y,o,ev) in GL:
        if not(a<=t<b): continue
        v=eo((t-a)/.30); w=ei((t-(b-.24))/.24); XX,YY,q=km.nok(x+d*(620*(1-v)+640*w),y,1.0); kon=agz(n,i)>0
        ya,pi=bakis(t,((a,.3,0),(a+.35,.9,.05),(a+1.4,.6,-.05)))
        es=(-d,1) if n!='mert' else (1,1)
        k=KK[n].katman(t*(.8 if ev else 1),XX,YY,o*q,es=es,rot=d*(-5*(1-v)+6*w)+(1.0*math.sin(t*9) if kon else 0),yaw=ya,pit=pi+(.14 if ev else 0),egim=-3 if ev else 0,goz=(1 if (ev and math.sin(t*1.7)>.55) else kirpma(t,(a+.9,a+2.1))),agz=agz(n,i))
        golge(im,k,46,28,32,.34); bas(im,k)
    im=tezgah(im,km,t,330,1585,.62)
    for b in (5.55,9.9,12.9): im=dumanla(im,DU,t-b,540,1500,.45,int(b))
    for (b,c,n,x,y,o) in ((5.6,7.3,'n1',540,330,1.0),(7.4,9.8,'b1',470,600,1.05),(9.95,10.5,'n2',540,330,1.0),(10.55,12.8,'b2',600,600,1.05),(12.95,13.5,'n3',540,330,1.0),(13.55,15.8,'b3',580,600,1.05)): im=pop(S[n],im,t-b,x,y,o,cik=c-b)
    return im
K1=Konfeti(KON,60,15,patla=[(300,1300),(800,1300)])
def sonuc(t,i):
    a=t-15.95; km=Kam(1.04+.05*eio(a/2.4),0,-20*eio(a/2.4)); im=zemin(SD,km,.8); n_=eo((t-16.2)/.3)
    for (kk,x,es_,j) in ((KB2,190,(1,1),0),(KE2,890,(-1,1),1)):
        XX,YY,q=km.nok(x,1580+16*abs(math.sin(t*8+j))*n_); ya,pi=bakis(t+j*.3,((16,.5,0),(17,.7,-.05))); k=kk.katman(t,XX,YY,.42*q,es=es_,yaw=ya,pit=pi,goz=2 if n_>.5 else 0,egim=2*n_*math.sin(t*6+j)); golge(im,k,46,28,32,.32); bas(im,k)
    im=tezgah(im,km,t,540,1600,.62); K1.ciz(im,t-16.1)
    return pop(S['t1'],im,t-16.05,540,350,1.0*(1+.05*math.exp(-abs(t-16.4)*9)))
def bitis(t,i):
    a=t-18.35; km=Kam(1.03+.03*a/3,0,-60); im=zemin(SB,km,.8); im=tezgah(im,km,t,540,1260,.55)
    im=pop(S['k1'],im,t-18.45,540,450,.96); im=pop(S['k2'],im,t-19.6,540,1628,.92); return logo(im,eo((t-19.9)/.35),1712)
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6); im=(kanca,mesaj,arama,sonuc,bitis)[s](t,i); return gren(vinyet(im,.28),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
