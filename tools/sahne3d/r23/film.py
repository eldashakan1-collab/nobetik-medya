# Hemsire Sozlugu · Hemen (13 Ocak 2027, revize 31 Aralik) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P=BU+'../p2/'; E=BU+'../e2/'; E6=BU+'e/'; Yz=BU+'yazi/'; E1=BU+'../e1/'
DUV=plaka(P+'gece-duvar.png',kaz=(1.10,1.12,1.16)); DUVB=plaka(P+'gece-duvar.png',bul=10,kaz=(1.10,1.12,1.16)); TEZ=Plaka(P+'gece-tezgah.png',kaz=(1.02,1.06,1.10))
S={k:Sprite(Yz+k+'.png') for k in 'seri h1 h2 b1 b2 b3 b4 e1 e2 z1 z2 zil m0 k1 k2'.split()}
N={k:Sprite(E+k+'.png') for k in 'cay cay2 saat-0317 saat-0324 saat-0326 saat-0341 dosya1 pano'.split()}
KT={k:Sprite(E6+'kitap-'+k+'.png') for k in ('taban','a','b','c')}
TEL=Sprite(BU+'../r13/e/telefon.png'); DU=[Sprite(E1+f'duman{i}.png') for i in (1,2)]
AGZ={}
for k,t0 in CUE:
    a,_=k.split('-',1)
    if a!='nergis': AGZ.setdefault(a,{}).update(agiz_izi(SES+k+'.wav',t0))
def agz(n,i): return AGZ.get(n,{}).get(i,0)
GK=dict(kaz=(1.04,.95,.90),doy=.95)
BUR=[Kukla('ela-ana',.80,isle=yorgun('ela',k),agiz=yorgun_agiz('ela',k),faz=.9,**GK) for k in range(4)]
GEL={'mert':Kukla('mert-ana',.52,faz=1.6,**GK),'zeynep':Kukla('zeynep-ana',.52,faz=.3,**GK),'burak':Kukla('burak-ana',.52,faz=2.4,**GK)}
ZK=[Kukla('zeynep-ana',.52,isle=yorgun('zeynep',k),agiz=yorgun_agiz('zeynep',k),faz=.3,**GK) for k in (0,3)]
_yy,_xx=np.mgrid[0:440,0:440].astype(np.float32); _rr=np.hypot(_xx-219.5,_yy-219.5); _ms=np.clip(206-_rr,0,1); _hl=np.clip(219-_rr,0,1)
_bg=np.dstack([(1-_yy/440)*a+_yy/440*b for a,b in ((120,60),(170,110),(232,190))]).astype(np.uint8)
def arama(im,t,i):                    # yuvarlak arama balonu: dinlenme odasindaki arkadas
    for j,(a,b) in enumerate(ARA):
        if not a<=t<b: continue
        k=ZK[j]; g=_bg.copy(); ya,pi=bakis(t,((a,.2,0),(a+.5,-.5,.02 if j==0 else .14))); bas(g,k.katman(t,200,960,.36,yaw=ya,pit=pi,egim=0 if j==0 else -4,goz=kirpma(t,(a+.9,a+2.4)),agz=agz('zeynep',i),w=440,h=440))
        c=N['cay' if j==0 else 'cay2'].katman(345,425,.42,kok=(.5,.93)); 
        if c is not None: bas(g,c) if c[0]>=0 and c[0]+c[2].shape[1]<=440 and c[1]+c[2].shape[0]<=440 else None
        d=np.zeros((440,440,4),np.uint8); d[...,:3]=np.clip(g*_ms[...,None]+255*(_hl-_ms)[...,None],0,255); d[...,3]=_hl*255
        o=yay((t-a)/.32)*(1-ei((t-(b-.18))/.18)); o=max(.02,o)*1.06; q=cv2.resize(d,None,fx=o,fy=o,interpolation=cv2.INTER_AREA if o<1 else cv2.INTER_LINEAR); h=q.shape[0]; cx,cy=800,560
        if h<12: continue
        dal=(t-a)%1.1
        kt=(cx-h//2,cy-h//2,q); golge(im,kt,0,18,24,.45); bas(im,kt)
    return im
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
GL=[('mert',9.0,11.9,-1,208,1690,.44),('burak',12.15,15.1,1,880,1690,.44)]
def burak(im,km,t,i,olc=.475,dx=0):
    e=evre(t); o=oturma(t); bk=[(0,0,.05),(1.0,.4,0),(2.1,0,.1),(2.6,.6,-.05),(5.0,0,.05),(6.6,-.5,-.1),(8.4,0,.12),(9.1,-.7,-.05),(11.3,0,.18),(12.3,.7,-.05),(14.3,0,.22),(15.8,.6,-.02),(17.7,0,.34)]; ya,pi=bakis(t,bk)
    g=kirpma(t,(1.4,3.4,6.0,7.6,10.4,13.2,17.9,24.2))
    if e==3: g=max(g,1 if math.sin(t*2.1)>.8 else 0)
    X0,Y0,q=km.nok(566+dx,1764+(0,10,24,40)[e]+150*o,1.); zp=1 if any(0<=t-z<.25 for z in ZIL) else 0
    k=BUR[e].katman(t*(1-.1*e),X0+5*zp*math.sin(t*90),Y0,olc*q,yaw=ya,pit=pi+.07*e,egim=(0,-1,-2.4,-4)[e],goz=g,agz=agz('ela',i),sal=.9); golge(im,k,54,30,34,.34); bas(im,k)
def gelen(im,km,t,i):
    for (n,a,b,d,x,y,o) in GL:
        if not(a<=t<b): continue
        v=eo((t-a)/.30); w=ei((t-(b-.24))/.24); XX,Yy,q=km.nok(x+d*(620*(1-v)+640*w),y,1.0); kon=agz(n,i)>0; ya,pi=bakis(t,((a,.3,0),(a+.35,.9,.05),(a+1.4,.6,-.05))); k=GEL[n].katman(t,XX,Yy,o*q,es=(-d,1),rot=d*(-5*(1-v)+6*w)+(1.0*math.sin(t*9) if kon else 0),yaw=ya,pit=pi,goz=kirpma(t,(a+.9,a+2.1)),agz=agz(n,i)); golge(im,k,46,28,32,.34); bas(im,k)
def tezgah(im,km,t):
    TEZ.ciz(im,km,1.05); sog=t>9.2
    sw=any(0<=t-z<1.0 for z in CAL); x,y,q=km.nok(270,1600,1.05); k=TEL.katman(x+(7*math.sin(t*95) if sw else 0),y,.34*q,rot=-8+(2.2*math.sin(t*80) if sw else 0)); golge(im,k,10,12,12,.36); bas(im,k)
    z='0317'
    for a,s_ in SAAT:
        if t>=a: z=s_
    x,y,q=km.nok(810,1545,1.05); k=N['saat-'+z].katman(x,y,.62*q,rot=-3); golge(im,k,10,14,12,.36); bas(im,k)
def kanca(t,i):
    u=t/2.2; km=Kam(1.22-.10*eio(u),0,-40*(1-eio(u))); im=zemin(DUVB,km,.8); burak(im,km,t,i); tezgah(im,km,t)
    im=cizgiler(im,t-.05,540,1100,1,ser=3)
    im=pop(S['seri'],im,t+1,540,250,.94); im=pop(S['h1'],im,t+.35,540,380,1.0,faz=0); return pop(S['h2'],im,t+.15,540,540,1.0,faz=1)
def desko(t,i):
    foc=[(2.2,0,0,1.04),(5.0,0,-10,1.07),(6.5,0,0,1.05),(8.4,0,-10,1.08),(9.0,-30,0,1.06),(11.3,0,-10,1.10),(12.2,30,0,1.07),(14.3,0,-10,1.11),(15.7,0,0,1.06),(17.7,0,-30,1.16)]; X=Yk=0; Z=1.02
    for (b,x,y,zz) in foc:
        if t>=b: q=eio((t-b)/.38); X+=(x-X)*q; Yk+=(y-Yk)*q; Z+=(zz-Z)*q
    sar=sum(8*math.sin((t-z)*70)*math.exp(-(t-z)*9) for z in ZIL if t>z); km=Kam(Z,X,Yk+sar); im=zemin(DUV,km,.8)
    burak(im,km,t,i); gelen(im,km,t,i); tezgah(im,km,t)
    for a,s in OTUR[:-1]:
        if s==1: im=dumanla(im,DU,t-a,840,1500,.45,int(a))
    for z in ZIL: im=pop(S['zil'],im,t-z,330,1330,.8,rot=-8,cik=.95)
    im=arama(im,t,i)
    for (b,c,n,x,y,o) in ((2.95,4.95,'z1',330,560,.98),(5.05,6.3,'b1',330,520,.98),(6.55,8.3,'b2',540,470,1.0),(8.4,9.1,'e1',540,560,1.05),(9.3,11.2,'b3',470,560,1.0),(11.3,12.2,'e1',540,560,1.05),(12.5,14.25,'b4',600,560,1.0),(14.35,15.5,'e2',540,560,1.05),(16.4,18.7,'z2',330,560,.98)): im=pop(S[n],im,t-b,x,y,o,cik=c-b)
    return pop(S['m0'],im,t-17.75,540,280,1.0)
def sozluk(t,i):
    a=t-18.9; im=zemin(DUVB,Kam(1.5+.05*a/5.8,-60,-120),.8); cv2.addWeighted(im,.72,np.full_like(im,(60,24,16)),.28,0,im); v=eo(a/.55); km=1+.055*eio(a/5.8)+.06*eio((t-20.7)/.5); x=540-14*eio((t-20.7)/.6); y=1010+900*(1-v)-26*eio((t-20.7)/.6); r=-9*(1-v)-1.2+.5*math.sin(a*.8)
    k=KT['taban'].katman(x,y,1.02*km,rot=r); golge(im,k,30,56,40,.50); bas(im,k)
    for n,t0,ton in(('a',19.1,0),('b',19.35,0),('c',20.7,1)):
        w=t-t0
        if w<=0: continue
        s=1+(.09 if ton else .05)*math.exp(-w*8)*math.cos(w*22); al=min(1,w/.10); bas(im,KT[n].katman(x,y-24*(1-eo(w/.22)),1.02*km*s,rot=r),al)
    return im
def son(t,i):
    a=t-22.6; km=Kam(1.02+.03*a/3,0,-70); im=zemin(DUVB,km,.8); burak(im,km,t,i); tezgah(im,km,t)
    im=pop(S['k1'],im,t-22.7,540,450,.96); im=pop(S['k2'],im,t-23.9,540,1400,.95); return logo(im,eo((t-24.3)/.35),1712)
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6)
    im=(kanca,desko,sozluk,son)[s](t,i); return gren(vinyet(im,.30),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
