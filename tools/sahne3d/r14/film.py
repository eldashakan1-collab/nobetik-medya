# Vardiya Devri · Damar yolu calisiyor notu (24 Ocak 2027) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P2=BU+'../p2/'; E=BU+'../e2/'; E1=BU+'../e1/'; Yz=BU+'yazi/'
SD=plaka(P2+'sabah-duvar.png'); SB=plaka(P2+'sabah-duvar.png',bul=11); ST=Plaka(P2+'sabah-tezgah.png')
S={k:Sprite(Yz+k+'.png') for k in 'seri h1 h2 b1 b4 not0 not1 not2 k1 k2'.split()}
N={k:Sprite(E+k+'.png') for k in 'saat-0730 cay pano'.split()}
KON=[Sprite(E1+f'konf{i}{j}.png') for i in range(6) for j in (0,1)]
AGZ={}
for k,t0 in CUE:
    a,_=k.split('-',1); AGZ.setdefault(a,{}).update(agiz_izi(SES+k+'.wav',t0))
def agz(n,i): return AGZ.get(n,{}).get(i,0)
SK=dict(kaz=(.95,1.,1.03)); FZ={'zeynep':.3,'mert':1.6}
def yk(n,k,o,g): return Kukla(n+'-ana',o,isle=yorgun(n,k),agiz=yorgun_agiz(n,k),faz=FZ[n],**g)
M3=yk('mert',3,.66,dict(SK,yan=(150,0),dik=.30)); MM=yk('mert',3,.52,SK)
Z0=yk('zeynep',0,.75,dict(SK,yan=(150,0),dik=.24)); ZG=Kukla('zeynep-ifade1',1.1,faz=.3,uzat=380,**SK)
def koy(im,K,t,x,y,o,c=1,g=(50,30,34,.32),**kw):
    es=kw.pop('es',(1,1)); kw['yaw']=kw.get('yaw',0)*c; k=K.katman(t,x,y,o,es=(es[0]*c,es[1]),**kw); golge(im,k,*g); return bas(im,k)
def spr(im,sp,x,y,o,**kw): k=sp.katman(x,y,o,**kw); golge(im,k,10,16,18,.40); return bas(im,k)
# ---------- kanca: Mert fisildar, not elinde
def kanca(t,i):
    km=Kam(1.10+.05*t/3.3,0,-40); im=zemin(SB,km,.8); ya,pi=bakis(t,((0,.3,.05),(.9,-.2,0),(1.9,.4,.08),(2.8,.1,0)))
    koy(im,M3,t,560+14*math.sin(t*1.3),2190,.66,1,yaw=ya,pit=pi,goz=kirpma(t,(1.2,2.6)),agz=agz('mert',i),egim=1.2*math.sin(t*7)*(agz('mert',i)>0))
    u=eo(t/.55); spr(im,S['not0'],760-40*u,1950-560*u+14*math.sin(t*3),.95,rot=-8+14*(1-u)+3*math.sin(t*2.2),yaw=-30*(1-u)+6*math.sin(t*1.7))
    im=pop(S['seri'],im,t+1,540,226,.94); im=pop(S['h1'],im,t+.30,540,400,1.0,faz=0); return pop(S['h2'],im,t+.12,540,560,1.0,faz=1)
# ---------- devir: Zeynep gelir, kaygili; Mert goz kirpar, notu ucurur
def devir(t,i):
    a=t-3.3; km=Kam(1.02+.04*eio(a/4.1),0,0); im=zemin(SD,km,.8); v=eo(a/.45)
    uc=t-5.9; f=min(max(uc/1.0,0),1)
    ya,pi=bakis(t,((3.3,.5,0),(5.0,.8,0),(5.6,.6,.1),(6.0,.9,-.05)))
    X,Yy,q=km.nok(330,1530); koy(im,MM,t,X,Yy,.40*q,1,yaw=ya,pit=pi,goz=2 if 5.35<t<5.75 else kirpma(t,(4.2,6.9)),agz=agz('mert',i))
    yz,pz=bakis(t,((3.3,.6,.1),(4.6,.8,.05),(6.0,.9,.1),(6.8,.5,.3)))
    X,Yy,q=km.nok(820+520*(1-v),1545); koy(im,Z0,t,X,Yy,.41*q,-1,yaw=yz,pit=pz,goz=kirpma(t,(5.2,6.5)),agz=agz('zeynep',i),egim=1.4*math.sin(t*9)*(agz('zeynep',i)>0)+(-4 if t>6.6 else 0))
    ST.ciz(im,km,1.05); x,y,q=km.nok(430,1580,1.05); spr(im,N['pano'],x,y,.50*q,rot=-6)
    x,y,q=km.nok(700,1560,1.05); k=N['cay'].katman(x,y,.58*q,kok=(.5,.93)); golge(im,k,14,12,14,.36); bas(im,k)
    im=spr(im,N['saat-0730'],540,300,.80)
    if f>0:
        if f<1: x=420+(760-420)*f; y=1380-420*math.sin(math.pi*f)+(1320-1380)*f; im=spr(im,S['not0'],x,y,.55+.10*math.sin(math.pi*f),rot=-8+360*eio(f))
        else: s=max(.05,yay((t-6.9)/.3,1.6,1.4)); im=spr(im,S['not0'],760,1320,.55*s,rot=4)
    return pop(S['b1'],im,t-3.6,640,560,1.0,cik=2.1)
# ---------- not yakindan (Mert fisildar)
def notum(t,i):
    a=t-7.4; km=Kam(1.04+.03*a/4.2,0,0); im=zemin(SB,km,.8); im=(im*.78).astype(np.uint8)
    X,Yy,q=km.nok(540,2380); koy(im,Z0,t,X,Yy,.62*q,-1,yaw=.1,pit=.45,goz=kirpma(t,(8.9,10.6)))
    s=max(.05,yay(a/.42,1.6,1.4))*(1+.05*a/4.2); return spr(im,S['not1'],540,860,1.08*s,rot=-2+1.2*math.sin(t*1.6),yaw=5*math.sin(t*1.2),pit=3*math.sin(t*.9))
# ---------- Zeynep: film sahnesi gibi
K1=Konfeti(KON,50,13,patla=[(300,1150),(800,1150)])
def tepki(t,i):
    a=t-11.6; km=Kam(1.06+.04*math.exp(-a*5)+.03*a/3.2,0,0); im=zemin(SD,km,.8); s=.80*(1+.06*math.exp(-a*8)*math.cos(a*24))
    koy(im,ZG,t,560,1230+525*s,s*1.15,1,yaw=.1*math.sin(t*2),pit=-.05,egim=1.2*math.sin(t*3))
    X,Yy,q=km.nok(150,1640); koy(im,MM,t,X-260*(1-eo((a-.6)/.4)),Yy,.40*q,1,yaw=.7,pit=.05,goz=2)
    ST.ciz(im,km,1.05); im=spr(im,S['not1'],840,1600,.38,rot=8+3*math.sin(t*2)); K1.ciz(im,t-11.7)
    return pop(S['b4'],im,t-11.85,560,600,1.05)
# ---------- kapanis: Zeynep kendi notunu yazar (basa baglanir)
def bitis(t,i):
    a=t-14.8; km=Kam(1.03+.03*a/3.8,0,-60); im=zemin(SB,km,.8); X,Yy,q=km.nok(560,1640); koy(im,Z0,t,X,Yy+40*q,.44*q,-1,yaw=.3,pit=.35,goz=kirpma(t,(15.7,17.3)),egim=1.2*math.sin(a*1.6))
    ST.ciz(im,km,1.05); im=pop(S['not2'],im,t-14.95,540,1250,1.0,rot=-3)
    im=pop(S['k1'],im,t-15.2,540,470,.96); im=pop(S['k2'],im,t-16.7,540,1628,.92); return logo(im,eo((t-17.1)/.35),1712)
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6); im=(kanca,devir,notum,tepki,bitis)[s](t,i); return gren(vinyet(im,.28),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
