# Hemsire Sozlugu · Bakivermek (2 Ocak 2027) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P=BU+'../p2/'; E=BU+'../e2/'; Yz=BU+'yazi/'
DUV=plaka(P+'gece-duvar.png',kaz=(1.10,1.12,1.16)); DUVB=plaka(P+'gece-duvar.png',bul=10,kaz=(1.10,1.12,1.16)); TEZ=Plaka(P+'gece-tezgah.png',kaz=(1.02,1.06,1.10))
S={k:Sprite(Yz+k+'.png') for k in 'seri h1 h2 h3 b1 b2 b3 b4 b5 b6 b7 k1 k2 z'.split()}
N={k:Sprite(E+k+'.png') for k in 'saat-0317 saat-0326 saat-0341 saat-0352 saat-0357 kadran akrep yelkovan tasB tasK tasS dosya1 dosya2 dosya3 dosya4 koli pano cay cay2 kitap-taban kitap-a kitap-b kitap-c'.split()}
AGZ={}
for k,t0 in CUE:
    a,_=k.split('-',1)
    if a!='nergis': AGZ.setdefault(a,{}).update(agiz_izi(SES+k+'.wav',t0))
def agz(n,i): return AGZ.get(n,{}).get(i,0)
GK=dict(kaz=(1.04,.95,.90),doy=.95)                              # gece isigi
ELA=[Kukla('ela-ana',.80,isle=yorgun('ela',k),agiz=yorgun_agiz('ela',k),faz=.9,**GK) for k in range(4)]
UYU=Kukla('ela-ifade2',1.1,faz=.4,uzat=300,**GK)
GEL={'mert':Kukla('mert-ana',.52,faz=1.6,**GK),'zeynep':Kukla('zeynep-ana',.52,faz=.3,**GK),'burak':Kukla('burak-ana',.52,faz=2.4,**GK)}
def evre(t): 
    k=0
    for a,e in EVRE:
        if t>=a: k=e
    return k
# ---------- kanca: dev saat, hizla yorulan Ela, gizli kelime taslari
def kanca(t,i):
    u=t/2.95; im=zemin(DUVB,Kam(1.34+.06*u,0,40),.8); z=1+.05*u+.09*(1-eo(t/.32)); cx,cy=540,1035; s=.90*z
    k=N['kadran'].katman(cx,cy,s,rot=0); golge(im,k,40,46,40,.42); bas(im,k)
    h=eio(min(1,t/2.5)); yel=-60+240*h+1080*eio(min(1,t/1.35))*0; dk=17+40*h; bas(im,N['akrep'].katman(cx,cy,s*.943,rot=(3+dk/60)*30)); kb=N['yelkovan'].katman(cx,cy,s*.943,rot=dk*6,bul=0); golge(im,kb,6,12,8,.35); bas(im,kb)
    R=int(1.955*249*s); a0=17*6-90; a1=dk*6-90; o=im.copy(); cv2.ellipse(o,(cx,cy),(R,R),0,a0,a1,(60,52,226),int(38*s),cv2.LINE_AA); cv2.ellipse(o,(cx-2,cy-3),(R,R),0,a0,a1,(120,116,252),int(12*s),cv2.LINE_AA); im=o
    for aa in(a0,a1): cv2.circle(im,(int(cx+R*math.cos(math.radians(aa))),int(cy+R*math.sin(math.radians(aa)))),int(19*s),(60,52,226),-1,cv2.LINE_AA)
    e=0 if t<.62 else 1 if t<1.02 else 2 if t<1.95 else 3; g=0
    for a in (.62,1.02,1.95):
        f=round((t-a)*FPS)+2
        if 0<=f<=4: g=(1,2,2,2,1)[f]
    y0=2052+30*e+12*math.sin(t*2.2); ya,pi=bakis(t,((0,.2,0),(.7,.5,-.1),(1.2,-.2,.25),(2.1,.0,.7)))
    k=ELA[e].katman(t*1.3,560,y0+230,.70*z,yaw=ya,pit=pi+.10*e,egim=-1.5*e,goz=g,sal=1.1); golge(im,k,40,34,34,.42); bas(im,k)
    im=pop(S['seri'],im,t+1,540,248,.94); im=pop(S['h1'],im,t+.30,540,352,.92,faz=0); im=pop(S['h2'],im,t-.55,540,498,1.0,faz=1); im=pop(S['h3'],im,t-.98,540,655,.86,faz=2)
    for j in range(10):
        n='tasB' if j==0 else 'tasK' if j==9 else 'tasS'; x=540+(j-4.5)*102; yy=1552+.9*(j-4.5)**2+7*math.sin(t*3.2+j*.8); im=pop(N[n],im,t+.05-j*.045 if t<3 else 9,x,yy,.50,rot=(j-4.5)*1.6+2.*math.sin(t*2.6+j),faz=j)
    return im
# ---------- desko
def yigin(im,km,t,ust=False):        # onundeki evrak yigini
    X=[(-6,0,2),(8,0,-3),(-150,-4,5),(118,-8,-2),(0,0,3),(4,0,-4)]; H={'dosya1':34,'dosya2':34,'pano':20,'koli':0,'dosya3':34,'dosya4':34}; y=0; kon={'dosya1':(560,1552,0,.66),'dosya2':(548,1510,3,.66),'pano':(596,1470,-7,.62),'koli':(822,1470,4,.70),'dosya3':(540,1432,-3,.66),'dosya4':(566,1390,4,.66)}
    for n,a in DUS:
        v=t-a
        if v<0: continue
        x,yy,r,o=kon[n]; XX,Y2,q=km.nok(x,yy,1.05); d=-900*(1-min(1,v/.16))**1.0 if v<.16 else -34*abs(math.sin((v-.16)*13))*math.exp(-(v-.16)*8); sq=1+.10*math.exp(-max(0,v-.16)*10)*math.cos((v-.16)*26) if v>=.16 else 1.
        tit=sum(5*math.sin((t-b)*60)*math.exp(-(t-b-.16)*9) for m,b in DUS if t>b+.16 and b>a)
        k=N[n].katman(XX+tit,Y2+d,o*q,rot=r,es=(1/sq**.5,sq)); golge(im,k,10,14,12,.36); bas(im,k)
    return im
_BH=[(np.random.default_rng(j).uniform(0,6.28),np.random.default_rng(j+9).uniform(.8,1.3)) for j in range(3)]
def buhar(im,x,y,t,g,q=1.):
    if g<=0: return im
    k=np.zeros((300,220,4),np.uint8); m=np.zeros((300,220),np.uint8)
    for f,h in _BH:
        P=[]
        for j in range(24): u=j/23; P.append((110+(f-3.1)*9+16*(.3+u)*math.sin(u*5.5+f-t*2.4*h),290-u*230))
        for j in range(23): cv2.line(m,tuple(int(v*8) for v in P[j]),tuple(int(v*8) for v in P[j+1]),int(210*math.sin(math.pi*j/23)),int(5+11*j/23),cv2.LINE_AA,3)
    m=cv2.GaussianBlur(m,(0,0),6); m=cv2.convertScaleAbs(m,alpha=.62*g); k[...,3]=m; k[...,:3]=m[...,None]; k=cv2.resize(k,None,fx=q,fy=q); return bas(im,(int(x-k.shape[1]/2),int(y-k.shape[0]),k))
def saatci(im,t,x,y,o):
    for j,(a,n) in enumerate(SAAT):
        b=SAAT[j+1][0] if j+1<len(SAAT) else 99
        if a<=t<b: v=t-a; s=1 if j==0 else 1+.16*math.exp(-v*9)*math.cos(v*30); k=N['saat-'+n].katman(x+(6*math.sin(v*80)*math.exp(-v*9) if j else 0),y,o*s,yaw=3*math.sin(t*1.1),pit=2*math.sin(t*.9)); golge(im,k,12,24,18,.42); bas(im,k)
    return im
# gelenler: ad, giris, cikis, taraf(-1 sol, 1 sag), x, alt y, olcek
GL=[('mert',3.02,6.35,-1,208,1690,.44),('zeynep',6.68,8.80,1,880,1690,.43),('burak',8.72,11.45,-1,205,1690,.44),('mert',11.45,13.10,1,880,1690,.44),('mert',15.42,17.75,-1,208,1690,.44)]
def desko(t,i):
    e=evre(t); foc=[(2.95,0,0,1.02),(3.9,-20,-10,1.06),(5.2,10,0,1.10),(6.7,30,0,1.04),(8.8,-26,0,1.05),(11.5,30,0,1.05),(13.1,0,-26,1.17),(15.3,-24,8,1.07)]; X=Yk=0; Z=1.02
    for (b,x,y,zz) in foc:
        if t>=b: q=eio((t-b)/.38); X+=(x-X)*q; Yk+=(y-Yk)*q; Z+=(zz-Z)*q
    sar=sum(7*math.sin((t-b)*70)*math.exp(-(t-b-.16)*11) for m,b in DUS if t>b+.16); km=Kam(Z,X,Yk+sar); im=zemin(DUV,km,.8)
    # Ela
    bk=[(2.95,0,0),(3.7,-.7,.05),(5.25,-.3,-.05),(6.9,.6,0),(8.6,.0,.15),(9.1,-.6,.05),(11.3,0,.25),(11.8,.6,.05),(13.1,0,.35),(15.6,-.5,.35),(16.9,.15,.55)]; ya,pi=bakis(t,bk); g=kirpma(t,(4.3,6.2,7.6,8.47,10.2,11.37,12.4,12.87,14.95,16.6))
    if e==3: g=max(g,1 if math.sin(t*2.1)>.72 else 0)
    dus=(0,10,24,44)[e]; X0,Y0,q=km.nok(566,1764+dus,1.); k=ELA[e].katman(t*(1-.12*e),X0,Y0,.475*q,yaw=ya,pit=pi+.08*e,egim=(0,-1.,-2.6,-4.4)[e]+(1.4*math.sin(t*1.2) if e==3 else 0),goz=g,agz=agz('ela',i),sal=.9); golge(im,k,54,30,34,.34); bas(im,k)
    for (n,a,b,d,x,y,o) in GL:
        if not(a<=t<b): continue
        v=eo((t-a)/.30); w=ei((t-(b-.24))/.24); XX,Yy,q=km.nok(x+d*(620*(1-v)+640*w),y,1.0); kon=agz(n,i)>0; ya,pi=bakis(t,((a,.3,0),(a+.35,.9,.05),(a+1.4,.6,-.05))); k=GEL[n].katman(t,XX,Yy,o*q,es=(-d,1),rot=d*(-5*(1-v)+6*w)+(1.0*math.sin(t*9) if kon else 0),yaw=ya,pit=pi,goz=kirpma(t,(a+.9,a+2.1)),agz=agz(n,i)); golge(im,k,46,28,32,.34); bas(im,k)
    TEZ.ciz(im,km,1.05)
    cx,cy,q=km.nok(330,1560,1.05); sog=t>15.55; tt=max(0,t-15.55); k=(N['cay2'] if sog else N['cay']).katman(cx+(5*math.sin(t*55)*math.exp(-tt*1.5) if sog else 0),cy,.62*q,kok=(.5,.93)); golge(im,k,10,10,10,.36); bas(im,k); buhar(im,cx+4*q,cy-168*q,t,max(0,min(1,(1.-(t-6.4)/6.2))),q)
    yigin(im,km,t); saatci(im,t,700 if t>15.3 and False else 540,318,.98)
    for (b,c,n,x,y,o) in ((3.28,5.12,'b1',452,560,.96),(5.26,6.40,'b2',602,560,1.0),(6.93,8.62,'b3',700,560,1.0),(8.98,11.30,'b4',430,560,1.0),(11.73,12.92,'b5',650,560,1.0),(13.40,15.36,'b6',560,560,1.0),(15.68,17.70,'b7',446,560,1.0)): im=pop(S[n],im,t-b,x,y,o,cik=c-b)
    return im
# ---------- sozluk
def sozluk(t,i):
    a=t-17.75; im=zemin(DUVB,Kam(1.5+.05*a/6.4,-60,-120),.8); cv2.addWeighted(im,.72,np.full_like(im,(60,24,16)),.28,0,im); v=eo(a/.55); km=1+.055*eio(a/6.4)+.06*eio((t-21.0)/.5); x=540-14*eio((t-21.0)/.6); y=1010+900*(1-v)-26*eio((t-21.0)/.6); r=-9*(1-v)-1.2+.5*math.sin(a*.8)
    k=N['kitap-taban'].katman(x,y,1.02*km,rot=r); golge(im,k,30,56,40,.50); bas(im,k)
    for n,t0,ton in(('a',18.02,0),('b',19.05,0),('c',21.05,1)):
        w=t-t0
        if w<=0: continue
        s=1+(.09 if ton else .05)*math.exp(-w*8)*math.cos(w*22); al=min(1,w/.10); bas(im,N['kitap-'+n].katman(x,y-24*(1-eo(w/.22)),1.02*km*s,rot=r),al)
    return im
def son(t,i):
    a=t-24.2; km=Kam(1.02+.03*a/5.2,0,-70); im=zemin(DUVB,km,.8); X0,Y0,q=km.nok(560,1560,1.); k=UYU.katman(t*.7,X0-20,Y0+70*q,.98*q,egim=1.8*math.sin(a*1.1),sal=.5,nefes=1.7); golge(im,k,54,30,34,.34); bas(im,k); TEZ.ciz(im,km,1.05)
    cx,cy,q=km.nok(236,1575,1.05); k=N['cay2'].katman(cx,cy,.62*q,kok=(.5,.93)); golge(im,k,10,10,10,.36); bas(im,k)
    for n,x,y,r,o in(('koli',868,1476,4,.62),('dosya2',846,1382,-4,.50),('dosya4',860,1346,3,.50)): XX,Y2,q=km.nok(x,y,1.05); k=N[n].katman(XX,Y2,o*q,rot=r); golge(im,k,10,14,12,.36); bas(im,k)
    for j in range(4):
        f=((a*.42+j*.27)%1.12); 
        if f<1: s=.30+.75*f; al=min(1,f*5)*min(1,(1-f)*3); x=770+150*f+22*math.sin(f*7+j); y=960-260*f; bas(im,S['z'].katman(x,y,s,rot=12*math.sin(f*5+j),yaw=10*math.sin(f*4)),al)
    im=pop(S['k1'],im,t-24.32,540,430,.96); im=pop(S['k2'],im,t-27.1,540,1628,.92); return logo(im,eo((t-27.4)/.35),1712)
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6)
    im=kanca(t,i) if s==0 else desko(t,i) if s in(1,2) else sozluk(t,i) if s==3 else son(t,i)
    return gren(vinyet(im,.30),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
