# Vardiya Devri · Cikolata notu (27 Aralik 2026) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P2=BU+'../p2/'; E=BU+'../e2/'; Yz=BU+'yazi/'
SD=plaka(P2+'sabah-duvar.png'); SB=plaka(P2+'sabah-duvar.png',bul=11); ST=Plaka(P2+'sabah-tezgah.png')
S={k:Sprite(Yz+k+'.png') for k in 'seri h1 h2 b1 b2 b3 b4 not0 not1 not2 k1 k2'.split()}
N={k:Sprite(E+k+'.png') for k in 'saat-0730 cay pano'.split()}
AGZ={}
for k,t0 in CUE:
    a,_=k.split('-',1); AGZ.setdefault(a,{}).update(agiz_izi(SES+k+'.wav',t0))
def agz(n,i): return AGZ.get(n,{}).get(i,0)
SK=dict(kaz=(.95,1.,1.03))
def yk(n,k,o,g): return Kukla(n+'-ana',o,isle=yorgun(n,k),agiz=yorgun_agiz(n,k),faz=.3 if n=='zeynep' else .9,**g)
M3=yk('mert',3,.66,SK); MM=yk('mert',3,.52,SK); Z0=yk('zeynep',0,.75,SK); ZG=Kukla('zeynep-ifade1',1.1,faz=.3,uzat=380,**SK)
def koy(im,K,t,x,y,o,c=1,g=(50,30,34,.32),**kw):
    es=kw.pop('es',(1,1)); kw['yaw']=kw.get('yaw',0)*c; k=K.katman(t,x,y,o,es=(es[0]*c,es[1]),**kw); golge(im,k,*g); return bas(im,k)
def spr(im,sp,x,y,o,**kw): k=sp.katman(x,y,o,**kw); golge(im,k,10,16,18,.40); return bas(im,k)
# ---------- kanca: Mert fisildar, not elinde
def kanca(t,i):
    km=Kam(1.10+.05*t/3.3,0,-40); im=zemin(SB,km,.8); ya,pi=bakis(t,((0,.3,.05),(.9,-.2,0),(1.9,.4,.08),(2.8,.1,0)))
    koy(im,M3,t,560+14*math.sin(t*1.3),2130,.66,1,yaw=ya,pit=pi,goz=kirpma(t,(1.2,2.6)),agz=agz('mert',i),egim=1.2*math.sin(t*7)*(agz('mert',i)>0))
    u=eo(t/.55); spr(im,S['not0'],760-40*u,1950-560*u+14*math.sin(t*3),.95,rot=-8+14*(1-u)+3*math.sin(t*2.2),yaw=-30*(1-u)+6*math.sin(t*1.7))
    im=pop(S['seri'],im,t+1,540,226,.94); im=pop(S['h1'],im,t+.30,540,400,1.0,faz=0); return pop(S['h2'],im,t+.12,540,560,1.0,faz=1)
# ---------- devir: Zeynep gelir
def devir(t,i):
    a=t-3.3; km=Kam(1.02+.04*eio(a/5.4),0,0); im=zemin(SD,km,.8); v=eo(a/.45)
    uc=t-7.25; f=min(max(uc/1.0,0),1)                    # notun ucusu
    zs=t>7.9; ya,pi=bakis(t,((3.3,.5,0),(5.1,.8,0),(6.6,.6,.1),(7.3,.9,-.05),(8.1,.7,.15)))
    X,Yy,q=km.nok(330,1530); koy(im,MM,t,X,Yy,.40*q,1,yaw=ya,pit=pi,goz=kirpma(t,(4.2,6.9,8.4)) if t<6.6 or t>7.2 else 2,agz=agz('mert',i))
    yz,pz=bakis(t,((3.3,.6,0),(4.6,.8,-.05),(7.3,.9,.1),(8.0,.5,.3)))
    X,Yy,q=km.nok(820+520*(1-v),1545); koy(im,Z0,t,X,Yy,.41*q,-1,yaw=yz,pit=pz,goz=kirpma(t,(5.6,7.0)),agz=agz('zeynep',i),egim=1.4*math.sin(t*9)*(agz('zeynep',i)>0)+(-4 if zs else 0))
    ST.ciz(im,km,1.05); x,y,q=km.nok(430,1580,1.05); spr(im,N['pano'],x,y,.50*q,rot=-6)
    x,y,q=km.nok(700,1560,1.05); k=N['cay'].katman(x,y,.58*q,kok=(.5,.93)); golge(im,k,14,12,14,.36); bas(im,k)
    im=spr(im,N['saat-0730'],540,300,.80)
    if f>0:
        if f<1: x=420+(760-420)*f; y=1380-420*math.sin(math.pi*f)+(1320-1380)*f; im=spr(im,S['not0'],x,y,.55+.10*math.sin(math.pi*f),rot=-8+360*eio(f))
        else: s=max(.05,yay((t-8.25)/.3,1.6,1.4)); im=spr(im,S['not0'],760,1320,.55*s,rot=4)
    im=pop(S['b1'],im,t-3.55,640,560,1.0,cik=1.45); im=pop(S['b2'],im,t-5.1,420,560,1.0,cik=1.40); return pop(S['b3'],im,t-6.6,470,570,1.0,cik=1.6)
# ---------- not yakindan
def notum(t,i):
    a=t-8.7; km=Kam(1.04+.03*a/3.9,0,0); im=zemin(SB,km,.8); im=(im*.78).astype(np.uint8)
    X,Yy,q=km.nok(540,2380); koy(im,Z0,t,X,Yy,.62*q,-1,yaw=.1,pit=.45,goz=kirpma(t,(10.1,11.8)))
    s=max(.05,yay(a/.42,1.6,1.4))*(1+.05*a/3.9); return spr(im,S['not1'],540,860,1.08*s,rot=-2+1.2*math.sin(t*1.6),yaw=5*math.sin(t*1.2),pit=3*math.sin(t*.9))
# ---------- Zeynep guler
K1=[Konfeti(KON,40,11,patla=[(540,1100)])] if 'KON' in globals() else []
def tepki(t,i):
    a=t-12.6; km=Kam(1.06+.04*math.exp(-a*5),0,0); im=zemin(SD,km,.8); s=.80*(1+.06*math.exp(-a*8)*math.cos(a*24))
    koy(im,ZG,t,560,1230+525*s,s*1.15,1,yaw=.1*math.sin(t*2),pit=-.05,egim=2.4*math.sin(t*11)*(12.9<t<14.4))
    X,Yy,q=km.nok(150,1640); koy(im,MM,t,X-260*(1-eo((a-.6)/.4)),Yy,.40*q,1,yaw=.7,pit=.05,goz=2)
    ST.ciz(im,km,1.05); im=spr(im,S['not0'],840,1600,.62,rot=8+3*math.sin(t*2))
    return pop(S['b4'],im,t-12.85,600,850,1.05)
# ---------- kapanis: Zeynep kendi notunu yazar (basa baglanir)
def bitis(t,i):
    a=t-15.2; km=Kam(1.03+.03*a/3.4,0,-60); im=zemin(SB,km,.8); X,Yy,q=km.nok(560,1640); koy(im,Z0,t,X,Yy+40*q,.44*q,-1,yaw=.3,pit=.35,goz=kirpma(t,(16.1,17.6)),egim=1.2*math.sin(a*1.6))
    ST.ciz(im,km,1.05); im=pop(S['not2'],im,t-15.35,540,1250,1.0,rot=-3)
    im=pop(S['k1'],im,t-15.6,540,470,.96); im=pop(S['k2'],im,t-17.0,540,1628,.92); return logo(im,eo((t-17.4)/.35),1712)
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6); im=(kanca,devir,notum,tepki,bitis)[s](t,i); return gren(vinyet(im,.28),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
