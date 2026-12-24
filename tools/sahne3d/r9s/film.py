# Hemsire Sozlugu · Hemen (13 Ocak 2027) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P=BU+'../p2/'; E=BU+'../e2/'; E6=BU+'e/'; Yz=BU+'yazi/'; E1=BU+'../e1/'
DUV=plaka(P+'gece-duvar.png',kaz=(1.10,1.12,1.16)); DUVB=plaka(P+'gece-duvar.png',bul=10,kaz=(1.10,1.12,1.16)); TEZ=Plaka(P+'gece-tezgah.png',kaz=(1.02,1.06,1.10))
S={k:Sprite(Yz+k+'.png') for k in 'seri h1 h2 b1 b2 b3 b4 e1 e2 e3 zil m0 k1 k2'.split()}
N={k:Sprite(E+k+'.png') for k in 'cay cay2 saat-0317 saat-0324 saat-0326 saat-0341 dosya1 pano'.split()}
KT={k:Sprite(E6+'kitap-'+k+'.png') for k in ('taban','a','b','c')}
DU=[Sprite(E1+f'duman{i}.png') for i in (1,2)]
AGZ={}
for k,t0 in CUE:
    a,_=k.split('-',1)
    if a!='nergis': AGZ.setdefault(a,{}).update(agiz_izi(SES+k+'.wav',t0))
def agz(n,i): return AGZ.get(n,{}).get(i,0)
GK=dict(kaz=(1.04,.95,.90),doy=.95)
BUR=[Kukla('ela-ana',.80,isle=yorgun('ela',k),agiz=yorgun_agiz('ela',k),faz=.9,**GK) for k in range(4)]
GEL={'mert':Kukla('mert-ana',.52,faz=1.6,**GK),'zeynep':Kukla('zeynep-ana',.52,faz=.3,**GK),'burak':Kukla('burak-ana',.52,faz=2.4,**GK)}
def evre(t):
    k=0
    for a,e in EVRE:
        if t>=a: k=e
    return k
def oturma(t):                      # 0 ayakta .. 1 oturmus (yaylanarak)
    v=0.; son=None
    for a,s in OTUR:
        if t>=a: son=(a,s)
    if son is None: return 0.
    a,s=son; prv=0 if s==1 else 1; q=min(1,(t-a)/.28); q=yay(q) if s==1 else eo(q); return prv+(s-prv)*q
GL=[('zeynep',3.70,6.75,1,880,1690,.43),('mert',6.85,9.95,-1,208,1690,.44),('burak',10.25,12.25,1,880,1690,.44)]
def burak(im,km,t,i,olc=.475,dx=0):
    e=evre(t); o=oturma(t); bk=[(0,0,.05),(1.0,.4,0),(2.1,0,.1),(3.8,.7,-.05),(6.1,0,.15),(6.95,-.7,-.05),(9.25,0,.2),(10.3,.7,-.05),(12.3,0,.25),(13,0,.3)]; ya,pi=bakis(t,bk)
    g=kirpma(t,(1.4,3.2,5.6,8.4,11.0,13.2,19.7))
    if e==3: g=max(g,1 if math.sin(t*2.1)>.8 else 0)
    X0,Y0,q=km.nok(566+dx,1764+(0,10,24,40)[e]+150*o,1.); zp=1 if any(0<=t-z<.25 for z in ZIL) else 0
    k=BUR[e].katman(t*(1-.1*e),X0+5*zp*math.sin(t*90),Y0,olc*q,yaw=ya,pit=pi+.07*e,egim=(0,-1,-2.4,-4)[e],goz=g,agz=agz('ela',i),sal=.9); golge(im,k,54,30,34,.34); bas(im,k)
def gelen(im,km,t,i):
    for (n,a,b,d,x,y,o) in GL:
        if not(a<=t<b): continue
        v=eo((t-a)/.30); w=ei((t-(b-.24))/.24); XX,Yy,q=km.nok(x+d*(620*(1-v)+640*w),y,1.0); kon=agz(n,i)>0; ya,pi=bakis(t,((a,.3,0),(a+.35,.9,.05),(a+1.4,.6,-.05))); k=GEL[n].katman(t,XX,Yy,o*q,es=(-d,1),rot=d*(-5*(1-v)+6*w)+(1.0*math.sin(t*9) if kon else 0),yaw=ya,pit=pi,goz=kirpma(t,(a+.9,a+2.1)),agz=agz(n,i)); golge(im,k,46,28,32,.34); bas(im,k)
def tezgah(im,km,t):
    TEZ.ciz(im,km,1.05); sog=t>9.2
    cx,cy,q=km.nok(330,1560,1.05); k=(N['cay2'] if sog else N['cay']).katman(cx,cy,.62*q,kok=(.5,.93)); golge(im,k,10,10,10,.36); bas(im,k)
    z='0317'
    for a,s_ in SAAT:
        if t>=a: z=s_
    x,y,q=km.nok(810,1545,1.05); k=N['saat-'+z].katman(x,y,.62*q,rot=-3); golge(im,k,10,14,12,.36); bas(im,k)
def kanca(t,i):
    u=t/2.2; km=Kam(1.22-.10*eio(u),0,-40*(1-eio(u))); im=zemin(DUVB,km,.8); burak(im,km,t,i); tezgah(im,km,t)
    im=cizgiler(im,t-.05,540,1100,1,ser=3)
    im=pop(S['seri'],im,t+1,540,250,.94); im=pop(S['h1'],im,t+.35,540,380,1.0,faz=0); return pop(S['h2'],im,t+.15,540,540,1.0,faz=1)
def desko(t,i):
    foc=[(2.2,0,0,1.04),(3.8,30,0,1.06),(6.1,0,-10,1.08),(6.9,-30,0,1.06),(9.25,0,-10,1.10),(10.3,30,0,1.07),(12.3,0,-30,1.16)]; X=Yk=0; Z=1.02
    for (b,x,y,zz) in foc:
        if t>=b: q=eio((t-b)/.38); X+=(x-X)*q; Yk+=(y-Yk)*q; Z+=(zz-Z)*q
    sar=sum(8*math.sin((t-z)*70)*math.exp(-(t-z)*9) for z in ZIL if t>z); km=Kam(Z,X,Yk+sar); im=zemin(DUV,km,.8)
    burak(im,km,t,i); gelen(im,km,t,i); tezgah(im,km,t)
    for a,s in OTUR[:-1]:
        if s==1: im=dumanla(im,DU,t-a,840,1500,.45,int(a))
    for z in ZIL: im=pop(S['zil'],im,t-z,800,330,1.0,rot=8,cik=.9)
    for (b,c,n,x,y,o) in ((2.4,3.7,'b1',540,560,1.0),(3.95,6.0,'b2',600,560,1.0),(6.1,6.85,'e1',540,560,1.05),(7.05,9.1,'b3',470,560,1.0),(9.25,10.3,'e2',540,560,1.05),(10.45,12.2,'b4',600,560,1.0),(12.3,13.8,'e3',540,560,1.05)): im=pop(S[n],im,t-b,x,y,o,cik=c-b)
    return pop(S['m0'],im,t-12.8,540,330,1.0)
def sozluk(t,i):
    a=t-13.9; im=zemin(DUVB,Kam(1.5+.05*a/5.8,-60,-120),.8); cv2.addWeighted(im,.72,np.full_like(im,(60,24,16)),.28,0,im); v=eo(a/.55); km=1+.055*eio(a/5.8)+.06*eio((t-16.1)/.5); x=540-14*eio((t-16.1)/.6); y=1010+900*(1-v)-26*eio((t-16.1)/.6); r=-9*(1-v)-1.2+.5*math.sin(a*.8)
    k=KT['taban'].katman(x,y,1.02*km,rot=r); golge(im,k,30,56,40,.50); bas(im,k)
    for n,t0,ton in(('a',14.1,0),('b',14.4,0),('c',16.1,1)):
        w=t-t0
        if w<=0: continue
        s=1+(.09 if ton else .05)*math.exp(-w*8)*math.cos(w*22); al=min(1,w/.10); bas(im,KT[n].katman(x,y-24*(1-eo(w/.22)),1.02*km*s,rot=r),al)
    return im
def son(t,i):
    a=t-18.0; km=Kam(1.02+.03*a/3,0,-70); im=zemin(DUVB,km,.8); burak(im,km,t,i); tezgah(im,km,t)
    im=pop(S['k1'],im,t-18.1,540,450,.96); im=pop(S['k2'],im,t-19.4,540,1628,.92); return logo(im,eo((t-19.8)/.35),1712)
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6)
    im=(kanca,desko,sozluk,son)[s](t,i); return gren(vinyet(im,.30),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
