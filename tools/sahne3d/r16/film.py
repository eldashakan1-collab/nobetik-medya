# Kimse Gormeden · Burak herkese yardim eder (17 Ocak 2027, revize 28 Aralik) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P=BU+'../p2/'; E=BU+'../e2/'; Yz=BU+'yazi/'; E1=BU+'../e1/'
DUV=plaka(P+'gece-duvar.png',kaz=(1.10,1.12,1.16)); DUVB=plaka(P+'gece-duvar.png',bul=10,kaz=(1.10,1.12,1.16)); TEZ=Plaka(P+'gece-tezgah.png',kaz=(1.02,1.06,1.10))
S={k:Sprite(Yz+k+'.png') for k in 'seri h1 h2 y1 y2 s1 s2 s3 r1 r2 r3 yarim not gordu k1 k2'.split()}
N={k:Sprite(E+k+'.png') for k in 'cay cay2 saat-0317 dosya1 dosya2 dosya3'.split()}; DU=[Sprite(E1+f'duman{i}.png') for i in (1,2)]
GK=dict(kaz=(1.04,.95,.90),doy=.95)
BUR=[Kukla('burak-ana',.80,isle=yorgun('burak',k),agiz=yorgun_agiz('burak',k),faz=2.4,yan=(150,0),dik=.30,**GK) for k in range(4)]
BG=Kukla('burak-ifade2',1.1,faz=2.4,uzat=380,**GK)
GEL={'mert':Kukla('mert-ana',.52,faz=1.6,**GK),'zeynep':Kukla('zeynep-ana',.52,faz=.3,**GK),'ela':Kukla('ela-ana',.52,faz=.9,**GK)}
def karart(im,g):                         # isiklar soner: koyu mavi
    if g<=0: return im
    return cv2.addWeighted(im,1-.55*g,np.full_like(im,(70,28,10)),.55*g,0)
def burak(im,km,t,e,bk,olc=.475,dx=0):
    ya,pi=bakis(t,bk); g=kirpma(t,(1.4,4.2,7.9,10.3,16.4))
    X0,Y0,q=km.nok(566+dx,1764+(0,10,24,40)[e],1.); k=BUR[e].katman(t*(1-.1*e),X0,Y0,olc*q,yaw=ya,pit=pi+.07*e,egim=(0,-1,-2.4,-4)[e],goz=g,sal=.9); golge(im,k,54,30,34,.34); bas(im,k)
YX=[(300,1585),(318,1545),(300,1505)]
def yigin(im,km,t,hepsi=False,git=None,goster=True):
    if not goster: return
    for j,(a,n,r) in enumerate(YIG):
        if not hepsi and t<a: continue
        f=1 if hepsi else min(1,(t-a)/.30); x,y=YX[j]; y=y-700*(1-eo(f)); dx=0
        if git is not None and t>git: dx=1000*ei((t-git)/.40)
        X,Y,q=km.nok(x+dx,y,1.05); k=N[n].katman(X,Y,.46*q,rot=r); golge(im,k,10,14,12,.36); bas(im,k)
def tezgah(im,km,t,cay=None,yeni=0.,hepsi=False,git=None,goster=True):
    TEZ.ciz(im,km,1.05); yigin(im,km,t,hepsi,git,goster)
    x,y,q=km.nok(820,1545,1.05); k=N['saat-0317'].katman(x,y,.55*q,rot=-3); golge(im,k,10,14,12,.36); bas(im,k)
    if cay: cx,cy,q=km.nok(330,1560,1.05); k=N[cay].katman(cx,cy,.62*q,kok=(.5,.93)); golge(im,k,10,10,10,.36); bas(im,k)
    if yeni>0:
        s=max(.05,yay(yeni,1.6,1.4)); cx,cy,q=km.nok(560,1575,1.05); k=N['cay'].katman(cx,cy,.66*q*s,kok=(.5,.93)); golge(im,k,10,10,10,.36); bas(im,k)
    return im
def kanca(t,i):
    u=t/2.4; km=Kam(1.22-.10*eio(u),0,-40*(1-eio(u))); im=zemin(DUVB,km,.8); burak(im,km,t,0,((0,.2,.05),(1.2,.5,0)))
    im=tezgah(im,km,t,hepsi=True)
    im=pop(S['seri'],im,t+1,540,250,.94); im=pop(S['h1'],im,t+.35,540,380,1.0,faz=0); return pop(S['h2'],im,t+.15,540,540,1.0,faz=1)
def herkes(t,i):
    km=Kam(1.04,0,0); im=zemin(DUV,km,.8); burak(im,km,t,0,((2.4,.6,0),(3.1,.9,.05),(4.9,-.8,.05),(6.8,.9,.05)))
    for (n,a,b,d,x,y,o) in GL:
        if not(a<=t<b): continue
        v=eo((t-a)/.30); w=ei((t-(b-.24))/.24); XX,YY,q=km.nok(x+d*(620*(1-v)+640*w),y,1.0); ya,pi=bakis(t,((a,.3,0),(a+.35,.9,.05)))
        k=GEL[n].katman(t,XX,YY,o*q,es=(-d,1),rot=d*(-5*(1-v)+6*w),yaw=ya,pit=pi,goz=2 if t>a+.6 else kirpma(t,(a+.3,))); golge(im,k,46,28,32,.34); bas(im,k)
    im=tezgah(im,km,t)
    for (b,n,x) in ((3.1,'r1',600),(5.0,'r2',470),(6.9,'r3',600)): im=pop(S[n],im,t-b,x,600,1.0,cik=1.05)
    for (b,n,x) in ((4.2,'s1',640),(6.1,'s2',420),(8.0,'s3',640)): im=pop(S[n],im,t-b,x,600,1.0,cik=.55)
    return pop(S['y1'],im,t-2.5,540,330,1.0)
def karanlik(t,i):
    a=t-8.6; km=Kam(1.04+.06*eio(a/4),0,-10*eio(a/4)); im=zemin(DUV,km,.8); burak(im,km,t,2,((8.6,.2,.15),(11.6,.2,.2),(11.9,.8,0)))
    im=tezgah(im,km,t,hepsi=True,git=11.45)
    im=karart(im,eo(a/.6)*(1-.35*eo((t-11.85)/.5)))
    im=pop(S['y2'],im,t-8.7,540,330,1.0); im=pop(S['yarim'],im,t-9.6,540,520,1.0,cik=2.1)
    return pop(S['not'],im,t-12.05,700,1330,.9,rot=-6)
def tepki(t,i):
    a=t-12.6; km=Kam(1.06+.04*math.exp(-a*5),0,0); im=zemin(DUVB,km,.8); im=karart(im,.35)
    s=.80*(1+.06*math.exp(-a*8)*math.cos(a*24)); k=BG.katman(t,560,1230+525*s,s*1.15,yaw=.1*math.sin(t*2),pit=-.05); golge(im,k,46,28,32,.34); bas(im,k)
    im=pop(S['not'],im,t-12.65,780,1500,.85,rot=6); return pop(S['gordu'],im,t-12.6,540,420,1.0)
def bitis(t,i):
    a=t-14.6; km=Kam(1.03+.03*a/3,0,-60); im=zemin(DUVB,km,.8); burak(im,km,t,0,((14.6,.3,.05),))
    im=tezgah(im,km,t,hepsi=True,goster=(t>17.9))
    im=pop(S['k1'],im,t-14.7,540,450,.96); im=pop(S['k2'],im,t-16.0,540,1628,.92); return logo(im,eo((t-16.3)/.35),1712)
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6); im=(kanca,herkes,karanlik,tepki,bitis)[s](t,i); return gren(vinyet(im,.30),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
