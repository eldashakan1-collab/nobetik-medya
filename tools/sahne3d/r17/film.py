# Hemsire Sozlugu · Bir sey yok (20 Ocak 2027, revize 28 Aralik) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P2=BU+'../p2/'; E=BU+'../e2/'; E11=BU+'e/'; Yz=BU+'yazi/'; E1=BU+'../e1/'
SD=plaka(P2+'sabah-duvar.png'); SB=plaka(P2+'sabah-duvar.png',bul=11); ST=Plaka(P2+'sabah-tezgah.png')
S={k:Sprite(Yz+k+'.png') for k in 'seri h1 h2 b1 i1 i2 i3 i4 b2 ofke k1 k2'.split()}
N={k:Sprite(E+k+'.png') for k in 'cay dosya1 dosya2 dosya3 dosya4 saat-0730'.split()}; N.update({k:Sprite(E11+k+'.png') for k in ('serum','gazli','araba')})
KT={k:Sprite(E11+'kitap-'+k+'.png') for k in ('taban','a','b','c')}; DU=[Sprite(E1+f'duman{i}.png') for i in (1,2)]
AGZ={}
for k,t0 in CUE:
    a,_=k.split('-',1)
    if a!='nergis': AGZ.setdefault(a,{}).update(agiz_izi(SES+k+'.wav',t0))
def agz(n,i): return AGZ.get(n,{}).get(i,0)
SK=dict(kaz=(.95,1.,1.03))
ZEY=[Kukla('zeynep-ana',.80,isle=yorgun('zeynep',k),agiz=yorgun_agiz('zeynep',k),faz=.3,yan=(150,0),dik=.30,**SK) for k in range(4)]
MER=Kukla('mert-ana',.52,faz=1.6,**SK)
def evre(t):
    k=0
    for a,e in EVRE:
        if t>=a: k=e
    return k
def zeynep(im,km,t,i,olc=.475):
    e=evre(t); bk=[(0,.5,0),(1.2,.7,0),(2.9,0,.05),(3.1,-.5,.2),(4.85,.6,.2),(6.4,0,.3),(8.2,0,.1),(PAT,-.9,-.05),(13.3,0,0)]; ya,pi=bakis(t,bk); g=kirpma(t,(1.6,4.4,7.2,15.8))
    sar=sum(10*math.sin((t-a)*70)*math.exp(-(t-a)*9) for (_,a,*r) in DUS if t>a+.25)
    cik=(-70*eo((t-PAT)/.25)+12*math.sin((t-PAT)*40)*math.exp(-(t-PAT)*4)) if PAT<=t<C[2] else 0
    X0,Y0,q=km.nok(600,1764+(0,10,24,40)[e],1.); k=ZEY[e].katman(t*(1-.1*e),X0,Y0+sar+cik,olc*q,yaw=ya,pit=pi+.07*e,egim=(0,-1,-2.4,-4)[e],goz=g,agz=agz('zeynep',i),sal=.9); golge(im,k,54,30,34,.34); bas(im,k)
def mert(im,km,t,i,a,b):
    if not(a<=t<b): return
    v=eo((t-a)/.30); w=ei((t-(b-.30))/.30); XX,YY,q=km.nok(208-620*(1-v)-640*w,1690,1.0); ya,pi=bakis(t,((a,.6,0),(a+.5,.9,.05)))
    k=MER.katman(t,XX,YY,.44*q,rot=-5*(1-v)-6*w+(1.0*math.sin(t*9) if agz('mert',i)>0 else 0),yaw=ya,pit=pi,goz=kirpma(t,(a+.9,a+2.1)),agz=agz('mert',i)); golge(im,k,46,28,32,.34); bas(im,k)
def tezgah(im,km,t,saat=False):
    ST.ciz(im,km,1.05)
    if saat: x,y,q=km.nok(560,300,1.0); k=N['saat-0730'].katman(x,y,.62*q); golge(im,k,10,14,12,.36); bas(im,k)
    cx,cy,q=km.nok(900,1585,1.05); k=N['cay'].katman(cx,cy,.55*q,kok=(.5,.93)); golge(im,k,10,10,10,.36); bas(im,k)
    if t>=C[2] or t<DUS[0][1]: return im
    for j,(n,a,x,y,o,r,uc) in enumerate(DUS):
        f=(t-a)/.30
        if f<0: continue
        yy=y-900*(1-eo(min(f,1))); s=1+.08*math.exp(-max(0,t-a-.3)*10)*math.cos((t-a)*30) if f>=1 else 1; xx=x; rr=r
        if uc and t>PAT:
            g=(t-PAT)/.6; d=(-1,1)[j%2]
            if g>1: continue
            xx=x+d*700*eo(g); yy=y-500*math.sin(math.pi*min(g,1)*.8); rr=r+d*200*g
        X,Y,q=km.nok(xx,yy,1.05); k=N[n].katman(X,Y,o*q*s,rot=rr); golge(im,k,10,14,12,.36); bas(im,k)
        if 0<=t-a-.3<.6: im=dumanla(im,DU,t-a-.3,x,y-40,.35,int(a*10))
    return im
def kanca(t,i):
    u=t/2.4; km=Kam(1.18-.10*eio(u),0,-40*(1-eio(u))); im=zemin(SB,km,.8); zeynep(im,km,t,i); mert(im,km,t,i,0,2.9); im=tezgah(im,km,t)
    im=pop(S['b1'],im,t-.25,380,860,1.05,cik=2.5)
    im=pop(S['seri'],im,t+1,540,250,.94); im=pop(S['h1'],im,t+.35,540,400,1.0,faz=0); return pop(S['h2'],im,t+.15,540,560,1.0,faz=1)
def yigin(t,i):
    km=Kam(1.04+.08*eio((t-2.9)/7.5),0,-20*eio((t-2.9)/7.5)); im=zemin(SD,km,.8); zeynep(im,km,t,i); im=tezgah(im,km,t,True); mert(im,km,t,i,10.55,13.3)
    for (n,b,c,x,y) in (('i1',3.05,4.65,330,420),('i2',4.80,6.2,740,420),('i3',6.35,8.0,540,420),('i4',8.20,10.5,540,420)): im=pop(S[n],im,t-b,x,y,1.0,cik=c-b)
    if t>PAT: im=dumanla(im,DU,t-PAT,560,800,.7,9)
    im=pop(S['ofke'],im,t-PAT-.15,800,560,1.0,rot=10,cik=2.4)
    return pop(S['b2'],im,t-11.0,560,330,1.1,cik=2.2)
def sozluk(t,i):
    a=t-13.3; im=zemin(SB,Kam(1.5+.05*a/4.3,-60,-120),.8); cv2.addWeighted(im,.72,np.full_like(im,(60,24,16)),.28,0,im); v=eo(a/.55); km=1+.055*eio(a/4.3)+.06*eio((t-15.5)/.5); x=540-14*eio((t-15.5)/.6); y=1010+900*(1-v)-26*eio((t-15.5)/.6); r=-9*(1-v)-1.2+.5*math.sin(a*.8)
    k=KT['taban'].katman(x,y,1.02*km,rot=r); golge(im,k,30,56,40,.50); bas(im,k)
    for n,t0,ton in(('a',13.5,0),('b',13.8,0),('c',15.5,1)):
        w=t-t0
        if w<=0: continue
        s=1+(.09 if ton else .05)*math.exp(-w*8)*math.cos(w*22); al=min(1,w/.10); bas(im,KT[n].katman(x,y-24*(1-eo(w/.22)),1.02*km*s,rot=r),al)
    return im
def son(t,i):
    a=t-17.6; km=Kam(1.02+.03*a/3,0,-70); im=zemin(SB,km,.8); zeynep(im,km,t,i); mert(im,km,t,i,21.0,99); im=tezgah(im,km,t)
    im=pop(S['k1'],im,t-17.7,540,450,.96); im=pop(S['k2'],im,t-19.0,540,1628,.92); return logo(im,eo((t-19.3)/.35),1712)
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6); im=(kanca,yigin,sozluk,son)[s](t,i); return gren(vinyet(im,.28),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
