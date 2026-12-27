# Gece 03:17 · Tek seferde (16 Ocak 2027) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P2=BU+'../p2/'; P3=BU+'../p3/'; E=BU+'../e2/'; E1=BU+'../e1/'; Yz=BU+'yazi/'
GD=plaka(P2+'gece-duvar.png',kaz=(1.10,1.12,1.16)); GT=Plaka(P2+'gece-tezgah.png',kaz=(1.02,1.06,1.10)); SD=plaka(P2+'sabah-duvar.png'); SB=plaka(P2+'sabah-duvar.png',bul=11); ST=Plaka(P2+'sabah-tezgah.png')
KK=plaka(P3+'kapi-kapali2.png'); KA=plaka(P3+'kapi-acik.png')
KOS=[]
for f in range(14):
    d=cv2.resize(oku(P3+f'kos-{f:02d}.png'),(W,H),interpolation=cv2.INTER_CUBIC); a=d.astype(np.uint16)          # merkezden disa hareket bulanikligi
    for z in (1.018,1.036,1.055): a+=cv2.warpAffine(d,np.float32([[z,0,540*(1-z)],[0,z,860*(1-z)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    KOS.append((a//4).astype(np.uint8))
S={k:Sprite(Yz+k+'.png') for k in 'seri h1 h2 s1 b1 b2 b3 t1 b4 b5 b6 b7 n1 n6 n11 n14 b8 b9 k1 k2'.split()}
N={k:Sprite(E+k+'.png') for k in 'saat-0317 saat-0324 saat-0540 saat-0730 kupa cay'.split()}; KON=[Sprite(E1+f'konf{i}{j}.png') for i in range(6) for j in (0,1)]; DU=[Sprite(E1+f'duman{i}.png') for i in (1,2)]
AGZ={}
for k,t0 in CUE:
    a,_=k.split('-',1)
    if a!='nergis': AGZ.setdefault(a,{}).update(agiz_izi(SES+k+'.wav',t0))
_r=np.random.default_rng(8)
AGZ['mert'].update({i:v for i,v in agiz_izi(SES+'mert-hikaye.wav',21.45).items() if 21.5*FPS<=i<24.4*FPS and i not in AGZ['mert']})         # anlatici konusurken Mert anlatmaya devam eder
def agz(n,i): return AGZ.get(n,{}).get(i,0)
GK=dict(kaz=(1.04,.95,.90),doy=.95); SK=dict(kaz=(.95,1.,1.03))
KOSAN=Kukla('mert-ifade2',1.55,faz=.2,uzat=220,kaz=(1.03,.98,.95),yan=(150,0),dik=.24)
M=Kukla('mert-ana',.62,faz=1.6,yan=(150,0),dik=.30,**GK); MS=Kukla('mert-ifade2',.95,faz=1.6,uzat=700,**GK); MM=Kukla('mert-ana',.52,faz=1.6,**SK); MG=Kukla('mert-ifade1',1.0,faz=.7,uzat=420,**SK); B=Kukla('burak-ana',.60,faz=2.4,**GK); BS=Kukla('burak-ana',.50,faz=2.4,**SK)
def yk(n,k,o,g): return Kukla(n+'-ana',o,isle=yorgun(n,k),agiz=yorgun_agiz(n,k),faz=.3 if n=='zeynep' else .9,**g)
Zs=[yk('zeynep',k,.56,GK) for k in range(4)]; Es=[yk('ela',k,.56,GK) for k in range(4)]; Z3,E3,B3=yk('zeynep',3,.5,SK),yk('ela',3,.5,SK),yk('burak',2,.5,SK)
def koy(im,K,t,x,y,o,c=1,g=(50,30,34,.32),**kw):
    es=kw.pop('es',(1,1)); kw['yaw']=kw.get('yaw',0)*c; k=K.katman(t,x,y,o,es=(es[0]*c,es[1]),**kw); golge(im,k,*g); return bas(im,k)
def cihaz(im,n,t,x,y,o,v=9.): k=N['saat-'+n].katman(x+6*math.sin(v*80)*math.exp(-v*9),y,o*(1+.16*math.exp(-v*9)*math.cos(v*30)),yaw=3*math.sin(t*1.1),pit=2*math.sin(t*.9)); golge(im,k,12,24,18,.42); return bas(im,k)
# ---------- kanca: koridorda kosan Mert
_ci=[(np.random.default_rng(j).uniform(0,6.283),np.random.default_rng(j+40).uniform(0,1),np.random.default_rng(j+80).uniform(.6,1.4)) for j in range(34)]
def kanca(t,i):
    f=t*2*math.pi*1.45; adim=abs(math.sin(f)); son=ei((t-2.72)/.48); sx,sy=7*math.sin(f),-10*adim; b=KOS[i%14]; im=cv2.warpAffine(b,np.float32([[1.04,0,-21+sx],[0,1.04,-38+sy]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    o=im.copy()
    for a,p,h in _ci:            # merkezden disa hiz cizgileri
        u=(t*1.9*h+p)%1; r0=330+900*u; r1=r0+120+260*u; c_,s_=math.cos(a),math.sin(a); k=2+6*u; A=np.array([[540+c_*r0,900+s_*r0*1.35],[540+c_*r1-s_*k,900+(s_*r1)*1.35+c_*k],[540+c_*r1+s_*k,900+(s_*r1)*1.35-c_*k]]); cv2.fillPoly(o,[(A*16).astype(np.int32)],(255,244,232),cv2.LINE_AA,4)
    im=cv2.addWeighted(o,.55,im,.45,0); z=1.+.05*t/3.2+.10*(1-eo(t/.3))+1.5*son; ya,pi=bakis(t,((0,.2,0),(.8,-.5,.05),(1.7,.4,0),(2.3,0,-.1)))
    k=KOSAN.katman(t*1.6,540+30*math.sin(f)-40*son,1888-54*adim+640*son,1.36*z,rot=4.6*math.sin(f),yaw=ya,pit=pi+.25*adim,egim=-3*math.sin(f),es=(1+.02*adim,1-.02*adim),agz=(2,3,2,1)[int(t*9)%4],nefes=2)
    if son>0 and k: k=(k[0],k[1],cv2.blur(k[2],(int(1+70*son)|1,int(1+50*son)|1)))
    golge(im,k,30,40,50,.30); bas(im,k)
    for j in range(5):           # ter damlalari
        u=(t*1.5+j*.21)%1; sg=(-1,1)[j%2]; x=540+sg*(270+240*u); y=905+60*j-150*math.sin(u*2.6)+190*u*u; r=int(17*(1-.4*u)); al=1-u; oo=im.copy(); cv2.circle(oo,(int(x),int(y)),r,(255,226,170),-1,cv2.LINE_AA); cv2.circle(oo,(int(x-r*.3),int(y-r*.35)),max(2,r//3),(255,255,255),-1,cv2.LINE_AA); im=cv2.addWeighted(oo,al,im,1-al,0) if al>.02 else im
    g=1-son; im=pop(S['seri'],im,t+1,540,226,.94*max(.01,g)); 
    if g>.05: im=cihaz(im,'0324',t,540,346,.58*g)
    im=pop(S['h1'],im,t-.40,540,520,.96*max(.01,g),faz=0); return pop(S['h2'],im,t-.80,540,684,1.0*max(.01,g),faz=1)
# ---------- 7 dakika once
def once(t,i):
    foc=[(3.2,0,0,1.02),(4.7,-34,0,1.06),(6.62,6,-6,1.16),(7.44,44,0,1.08)]; X=Yk=0; Z=1.02
    for (b,x,y,zz) in foc:
        if t>=b: q=eio((t-b)/.36); X+=(x-X)*q; Yk+=(y-Yk)*q; Z+=(zz-Z)*q
    km=Kam(Z,X,Yk); im=zemin(GD,km,.8); sok=6.50<=t<7.70
    x,y,q=km.nok(856,1604); ya,pi=bakis(t,((3.2,.3,0),(6.7,.8,0),(7.5,.9,.05),(9.0,.5,-.05))); koy(im,B,t,x,y,.43*q,-1,yaw=ya,pit=pi,goz=kirpma(t,(5.4,7.1,9.1)),agz=agz('burak',i))
    if sok: v=t-6.50; x,y,q=km.nok(518,908); s=.80*(1+.06*math.exp(-v*8)*math.cos(v*24)); koy(im,MS,t,x-9*s,y+525*s*q,s*q,1,yaw=-.2,pit=-.1,agz=agz('mert',i))
    else: x,y,q=km.nok(600,1738); ya,pi=bakis(t,((3.2,.1,0),(4.9,-.8,0),(7.7,.7,0),(8.6,.5,.35),(9.0,.4,-.1))); koy(im,M,t,x,y,.42*q,1,yaw=ya,pit=pi,goz=kirpma(t,(3.9,5.9,8.3)))
    x,y,q=km.nok(206,1668); ya,pi=bakis(t,((3.2,.2,0),(4.7,.8,.05),(6.7,.5,0),(7.6,1.,0))); koy(im,Zs[0],t,x,y,.41*q,1,yaw=ya,pit=pi,goz=kirpma(t,(4.4,6.2,8.4)),agz=agz('zeynep',i),egim=1.2*math.sin(t*9)*(agz('zeynep',i)>0)); GT.ciz(im,km,1.05)
    x,y,q=km.nok(690,1560,1.05); k=N['cay'].katman(x,y,.58*q,kok=(.5,.93)); golge(im,k,10,10,10,.36); bas(im,k)
    if t<4.66: im=cihaz(im,'0317',t,540,560,.92,t-3.25); im=pop(S['s1'],im,t-3.28,560,330,.98,cik=1.30)
    else: im=cihaz(im,'0317',t,540,300,.80)
    for (b,c,n,x,y,o) in ((4.70,6.52,'b1',430,540,1.0),(6.70,7.42,'b2',560,560,1.05),(7.44,9.40,'b3',690,540,1.0)): im=pop(S[n],im,t-b,x,y,o,cik=c-b)
    return im
# ---------- kapinin onunde bekleyis ve cikis
def bekle(t,i):
    a=t-9.4; km=Kam(1.0+.09*eio(a/2.35),0,26*eio(a/2.35)); im=zemin(KK,km,.85); g=.5+.5*math.sin(a*6.5); lx,ly,q=km.nok(540,0,.85); L=np.zeros((60,110,4),np.uint8); cv2.ellipse(L,(55,30),(26,12),0,0,360,(40,40,255,255),-1); L=cv2.GaussianBlur(L,(0,0),8); L=cv2.resize(L,None,fx=6,fy=6); bas(im,(int(540-330),int(LAMY(km)-180),premul(L)),.35+.4*g)
    v=eo(a/.5); e=.5+.5*math.sin(a*2.4)
    koy(im,Es[0],t,128-330*(1-v)+16*e,2050,.50,1,rot=5+2*e,yaw=.9+.2*e,pit=.05,goz=kirpma(t,(10.3,11.3))); koy(im,Zs[0],t,968+330*(1-v)-16*e,2070,.49,-1,rot=-6-2*e,yaw=.8,pit=0,goz=kirpma(t,(9.95,10.9)))
    n,w=('0317',9) if t<11.02 else ('0324',t-11.02); im=cihaz(im,n,t,540,238,.74,w); return im
def LAMY(km): return 960+(1+(km.z-1)*.85)*(LAMP-960)-km.Y*.85
LAMP=419
K1=[Konfeti(KON,62,15,patla=[(120,1500),(960,1500),(540,1250)]),Konfeti(KON,34,19,y0=-60)]
def cikis(t,i):
    a=t-11.75; p=t-PAT; km=Kam(1.03+.05*math.exp(-max(0,p)*4),9*math.sin(p*60)*math.exp(-max(0,p)*6),26); im=zemin(KA,km,.85); zp=lambda f:max(0,math.sin((t-12.0)*f))
    isi=np.zeros((240,135),np.float32); yy,xx=np.mgrid[0:240,0:135]; an=np.arctan2(yy-120,xx-67.5); r=np.hypot(yy-120,xx-67.5); isi=(np.cos(an*9+t*1.2)>.25)*np.clip(1-r/150,0,1)*.42; im=cv2.add(im,cv2.resize(cv2.GaussianBlur((isi[...,None]*np.array([150,215,255],np.float32)).astype(np.float32),(0,0),1.2),(W,H)).astype(np.uint8))
    K1[1].ciz(im,t-12.3,on=False); g2=eo((t-14.45)/.35); bk1=bakis(t,((11.8,.9,0),(12.6,.7,-.1),(14.8,.9,0)))
    koy(im,Es[0],t,128-70*eo(p*4)*(p>0)+30*eo((p-.5)*2),2050-42*zp(8.4)*(12.3<t<14.6),.50,1,rot=-3,yaw=bk1[0],pit=bk1[1],goz=kirpma(t,(13.4,15.4)),agz=2 if 12.35<t<13.2 else 0)
    if g2<1: koy(im,Zs[0],t,968+70*eo(p*4)*(p>0)-30*eo((p-.5)*2)+460*g2,2070-42*zp(9.1)*(12.3<t<14.6),.49,-1,rot=3,yaw=.8,pit=-.05,goz=kirpma(t,(12.9,)),agz=2 if 12.45<t<13.3 else 0)
    s=yay(p/.45,1.5,1.35) if p>0 else 0; hop=zp(9.5)*(1-eo((t-14.4)/.4)); mx=540-120*g2; ya,pi=bakis(t,((11.8,0,-.1),(12.8,-.5,-.1),(13.7,.4,-.1),(14.9,.9,.05),(16.0,.5,-.2)))
    if s>.05: koy(im,M,t,mx,2045+(1-s)*200-70*hop,.56*(.35+.65*s),1,es=(1-.03*hop,1+.04*hop),rot=2.4*math.sin(t*9.5)*(1-g2),yaw=ya,pit=pi,egim=1.6*math.sin(t*10)*(agz('mert',i)>0),goz=kirpma(t,(13.0,14.5,15.6)),agz=agz('mert',i))
    if g2>0: ya,pi=bakis(t,((14.4,.6,0),(15.2,.8,.1),(16.1,.7,-.05))); koy(im,B,t,866+520*(1-g2),2055,.555,-1,yaw=ya,pit=pi,goz=kirpma(t,(15.0,16.2)),agz=agz('burak',i))
    K1[0].ciz(im,t-12.02); K1[1].ciz(im,t-12.3,on=True)
    if a<.20: f=1-a/.2; im=cv2.addWeighted(im,1-.85*f,np.full_like(im,(214,240,255)),.85*f,0)
    if t<14.62: v=t-12.02; im=pop(S['t1'],im,v,540,440,.98*(1+.05*math.exp(-abs(t-13.05)*9)),cik=2.45)
    return pop(S['b4'],im,t-14.70,700,500,1.05)
# ---------- ayni hikaye, 14 kez
def anlat(t,i):
    j=0 if t<18.35 else 1 if t<19.93 else 2; t0=(16.75,18.35,19.93)[j]; a=t-t0; v=eo(a/.24); km=Kam(1.06+.02*a,(16,20,0)[j],0); im=zemin(GD,km,.8); mx=(240,250,214)[j]
    if t>=21.5: j=3
    ya,pi=bakis(t,((16.7,.6,0),(17.7,.9,-.1),(18.4,.7,0),(20.0,.5,-.15),(20.9,.9,0),(22.4,.4,-.1),(23.4,.9,0),(24.7,.9,.1)))
    def dinle(K,x,y,o,**k): X,Yy,q=km.nok(x+60*(1-v),y); koy(im,K,t,X,Yy,o*q,-1,**k)
    if j==0: dinle(Zs[1],812,1668,.43,yaw=.7,pit=.0,goz=kirpma(t,(17.5,)))
    elif j==1: dinle(Es[2],800,1700,.44,yaw=.6,pit=.1,egim=-2,goz=kirpma(t,(18.9,19.5)))
    else:
        dal=max(0,math.sin(t*2.0))*(j==3); dinle(Zs[3],882,1548,.42,yaw=.7,pit=.25,egim=-3+3*dal,goz=max(kirpma(t,(20.6,22.0,24.5)),1 if dal>.7 else 0),agz=agz('zeynep',i)); dinle(Es[3],626,1800,.43,yaw=.5,pit=.35,egim=-4-2*dal,goz=max(kirpma(t,(20.9,23.0)),2 if 22.3<t<22.9 or t>24.0 else 1 if dal>.5 else 0))
    X,Yy,q=km.nok(mx-60*(1-v),1700-16*abs(math.sin(t*7))*(agz('mert',i)>0)); koy(im,M,t,X,Yy,.45*q,1,yaw=ya,pit=pi,egim=2.0*math.sin(t*8)*(agz('mert',i)>0),goz=kirpma(t,(17.4,19.2,21.2,23.5,25.3)),agz=agz('mert',i)); GT.ciz(im,km,1.05)
    x,y,q=km.nok(520,1562,1.05); k=N['cay'].katman(x,y,.58*q,kok=(.5,.93)); golge(im,k,10,10,10,.36); bas(im,k)
    if j<3: im=pop(S[('n1','n6','n11')[j]],im,a+(.0 if j else -.05),540,300,1.1,rot=(-3,2,-2)[j]); im=pop(S[('b5','b6','b7')[j]],im,a-.08,(420,452,410)[j],505,1.0,cik=1.48 if j<2 else 1.40)
    else:
        if t<23.28: im=pop(S['n11'],im,9,540,300,1.1,rot=-2,cik=9.01 if t>23.22 else None)
        else: im=pop(S['n14'],im,t-23.28,540,320,1.0+.06*math.exp(-(t-23.28)*4)*math.cos((t-23.28)*22))
        im=cihaz(im,'0540',t,540,520,.66,t-21.55) if t<24.55 else im; im=pop(S['b8'],im,t-24.66,600,530,1.05)
    return im
# ---------- sabah devri
def sabah(t,i):
    a=t-26.1; km=Kam(1.03+.05*eio(a/2.6),0,0); im=zemin(SD,km,.8); kap=2 if t>27.45 else 0
    def d(K,x,y,o,c,**k): X,Yy,q=km.nok(x,y); koy(im,K,t,X,Yy,o*q,c,**k)
    d(B3,868,1520,.395,-1,yaw=.5,pit=.1,goz=max(kap if t>27.62 else 0,kirpma(t,(26.8,))),egim=-2-3*eio((t-27.5)/.4)); d(MM,488,1492,.40,1,yaw=bakis(t,((26.1,-.3,0),(26.9,.6,0),(27.6,0,-.2)))[0],pit=-.12*eio((t-27.4)/.3),goz=kirpma(t,(26.3,28.4)),agz=agz('mert',i),egim=1.4*math.sin(t*8)*(agz('mert',i)>0))
    d(Z3,190,1640,.385,1,yaw=.6,pit=.2,goz=max(kap,kirpma(t,(26.7,))),egim=2+4*eio((t-27.4)/.4)); d(E3,748,1735,.392,1,yaw=-.7,pit=.25,goz=max(kap if t>27.54 else 0,kirpma(t,(27.0,))),egim=-3-4*eio((t-27.5)/.4)); ST.ciz(im,km,1.05); im=cihaz(im,'0730',t,540,300,.86,a); return pop(S['b9'],im,t-26.42,500,520,1.0)
def bitis(t,i):
    a=t-28.85; km=Kam(1.04+.03*a/4.5,0,-60); im=zemin(SB,km,.8); X,Yy,q=km.nok(520,1600); koy(im,MG,t*.9,X-30,Yy+44*q,.94*q,1,egim=1.6*math.sin(a*1.6),pit=-.05); ST.ciz(im,km,1.05); x,y,q=km.nok(842,1566,1.05); v=a-.35
    if v>0: s=yay(v/.4,1.5,1.4); k=N['kupa'].katman(x,y,.92*q*s,kok=(.5,.97),yaw=5*math.sin(a*1.4)); golge(im,k,14,12,14,.36); bas(im,k)
    im=pop(S['k1'],im,t-29.02,540,436,.96); im=pop(S['k2'],im,t-31.4,540,1628,.92); return logo(im,eo((t-31.7)/.35),1712)
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6); im=(kanca,once,bekle,cikis,anlat,sabah,bitis)[s](t,i); return gren(vinyet(im,.28),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
