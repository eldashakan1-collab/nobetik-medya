# Sorumlunun Masasi · Liste hemen degisti (2 Ocak 2027, revize 31 Aralik) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P2=BU+'../p2/'; E=BU+'../e2/'; E1=BU+'../e1/'; Yz=BU+'yazi/'
SD=plaka(P2+'sabah-duvar.png'); SB=plaka(P2+'sabah-duvar.png',bul=11); ST=Plaka(P2+'sabah-tezgah.png')
S={k:Sprite(Yz+k+'.png') for k in 'seri h1 h2 b1 b2 b3 b4 s4 n2 n3 t1 k1 k2 ok'.split()}
N={k:Sprite(E+k+'.png') for k in 'pano cay'.split()}; DU=[Sprite(E1+f'duman{i}.png') for i in (1,2)]; PN=[Sprite(BU+f'e/pano{i}.png') for i in range(6)]
AGZ={}
for k,t0 in CUE:
    a,_=k.split('-',1)
    if a!='nergis': AGZ.setdefault(a,{}).update(agiz_izi(SES+k+'.wav',t0))
def agz(n,i): return AGZ.get(n,{}).get(i,0)
SK=dict(kaz=(.95,1.,1.03))
def yk(n,k,o): return Kukla(n+'-ana',o,isle=yorgun(n,k),agiz=yorgun_agiz(n,k),faz={'zeynep':.3,'mert':1.6,'ela':.9,'burak':2.4}[n],**SK)
K={n:yk(n,0,.40) for n in ('mert','zeynep','ela','burak')}
def koy(im,Kk,t,x,y,o,c=1,g=(50,30,34,.32),**kw):
    es=kw.pop('es',(1,1)); kw['yaw']=kw.get('yaw',0)*c; k=Kk.katman(t,x,y,o,es=(es[0]*c,es[1]),**kw); golge(im,k,*g); return bas(im,k)
def spr(im,sp,x,y,o,**kw): k=sp.katman(x,y,o,**kw); golge(im,k,10,16,18,.40); return bas(im,k)
YER=[150,420,690,935]
YENI=[False]
def kisiler(im,km,t,i,gor,nese=0.,uz=420):
    T=t; t=t if YENI[0] else min(t,9.)
    sira=['zeynep','mert','ela','burak'] if t>=SW1 else ['mert','zeynep','ela','burak']
    if t>=SW2: sira=[sira[0],sira[1],'burak','ela']
    yon={'mert':1,'zeynep':1,'ela':-1,'burak':-1}
    if t>=SW2: yon.update(burak=-1,ela=-1)
    ciz=[1,0,3,2]                                        # once arkadakiler: sol kesik kenarlar onundekinin arkasinda kalir
    t=T; cek=0 if YENI[0] else 1                        # cekingen: bas onde, omuz dusuk, yavas
    for j in ciz:
        n=sira[j]; g=gor.get(n,1)
        if g<=0: continue
        x,y,q=km.nok(YER[j]+(-uz if j==0 else uz)*(1-g),1560+18*abs(math.sin(t*9))*nese)
        c=1 if j<2 else -1
        if n=='ela' and j==3: c=-1
        if n=='burak' and j==2: c=-1
        ya,pi=bakis(t+j*.3,((0,.5,0),(2.0,.8,0),(5.0,.6,.05),(9.5,.7,0),(14.0,.6,.12))); kn=agz(n,i)>0; ya=ya*(1-.55*cek*(math.sin(t*1.5+j)>.1)); pi+=.15*cek
        koy(im,K[n],t,x,y,.40*q,c,yaw=ya,pit=pi,goz=2 if nese>.5 else kirpma(t,(1.3+j*.9,4.4+j*.7,8.8+j*.5,15.2+j*.4)),agz=agz(n,i),egim=(-3+.6*math.sin(t*3))*cek+2*nese*math.sin(t*6+j))
CZ=[SW1+.10,SW2+.10,14.25,14.55,14.85]
def cizik(t): return 0 if not YENI[0] else sum(t>=c for c in CZ) if t<17.4 else 5
def masa(im,km,t):
    ST.ciz(im,km,1.05); x,y,q=km.nok(540,1610,1.05); spr(im,PN[cizik(t)],x,y,.62*q,rot=-4+2*math.sin(t*1.1)); x,y,q=km.nok(880,1585,1.05); k=N['cay'].katman(x,y,.55*q,kok=(.5,.93)); golge(im,k,10,10,10,.36); bas(im,k)
# ---------- kanca
def kanca(t,i):
    km=Kam(1.12-.06*eio(t/1.8),0,-30*(1-eio(t/1.8))); im=zemin(SD,km,.8); g=eio((t-.80)/.85)
    kisiler(im,km,t,i,{'mert':g,'zeynep':0,'ela':0,'burak':0}); masa(im,km,t)
    im=pop(S['seri'],im,t+1,540,226,.94); im=pop(S['h1'],im,t+.30,540,400,1.0,faz=0); im=pop(S['h2'],im,t+.12,540,560,1.0,faz=1)
    return pop(S['b1'],im,t-1.95,380,860,1.1,cik=2.75)
# ---------- herkes gelir
def gelir(t,i):
    km=Kam(1.06-.03*eio((t-6.05)/6),0,0); im=zemin(SD,km,.8); gz=eio((t-6.0)/.7); ge=eio((t-8.75)/.75); gb=eio((t-10.35)/.75)
    kisiler(im,km,t,i,{'zeynep':gz,'ela':ge,'burak':gb}); masa(im,km,t)
    im=pop(S['b2'],im,t-6.35,690,560,1.05,cik=2.9); im=pop(S['b3'],im,t-9.4,660,520,1.15,cik=1.5); im=pop(S['b4'],im,t-11.05,640,620,1.05,cik=2.5)
    return pop(S['s4'],im,t-11.9,540,330,1.0)
# ---------- degisim
def degis(t,i):
    km=Kam(1.04,0,0); im=zemin(SD,km,.8); kisiler(im,km,t,i,{}); masa(im,km,t)
    im=dumanla(im,DU,t-(SW1-.18),285,1350,1.15,4,.85); im=dumanla(im,DU,t-(SW2-.18),812,1350,1.15,5,.85)
    im=pop(S['ok'],im,t-(SW1-.25),285,1180,1.0,cik=1.4); im=pop(S['ok'],im,t-(SW2-.25),812,1180,1.0,cik=1.4)
    im=pop(S['n2'],im,t-9.6,540,420,1.05,cik=2.2); return pop(S['n3'],im,t-11.9,540,420,1.05,cik=2.2)
# ---------- sonuc
def sonuc(t,i):
    a=t-13.9; w=eio((t-15.7)/1.1); km=Kam(1.04+.24*w,0,150*w); im=zemin(SD,km,.8)
    sr=('burak','ela','mert','zeynep'); kisiler(im,km,t,i,{n:1-ei((t-g)/.42) for n,g in zip(sr,GIT)},uz=1150); masa(im,km,t)
    return pop(S['t1'],im,t-14.35,540,440,1.0)
# ---------- kapanis (basa baglanir: Mert yine gelir)
def bitis(t,i):
    a=t-17.4; km=Kam(1.03+.03*a/3,0,-60); im=zemin(SB,km,.8); g=eo((t-19.55)/.3)
    if g>0: x,y,q=km.nok(150-420*(1-g),1560); koy(im,K['mert'],t,x,y,.40*q,1,yaw=.8,pit=0)
    masa(im,km,t); im=cizgiler(im,t-19.5,320,1300,-1,ser=7)
    im=pop(S['k1'],im,t-17.5,540,470,.96); im=pop(S['k2'],im,t-18.7,540,1628,.92); return logo(im,eo((t-19.0)/.35),1712)
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6); YENI[0]=s>=2; t=t-D if s>=2 else t; im=(kanca,gelir,degis,sonuc,bitis)[s](t,i); return gren(vinyet(im,.28),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
