# Kimse Görmeden · 1. video (9 Ocak 2027) — 24 Aralık: kanca açılış, 3D yazılar, bakışan karakterler (kural 14 ve 15)
# python3 film.py --kare 1.5,5.0,... kontrol.png  |  python3 film.py --video sessiz.mp4  |  ses: python3 ses.py (ses.wav), sonra ffmpeg ile birlestir
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU+'../../../tools/canlandir')
from motor import *
sys.path.insert(0,next(p for p in(BU+'../../../tools/sahne3d','/home/claude/b3d') if os.path.isdir(p)))
import filmort as F3
Y=BU+'yazi/'
SON=33.0; N=int(SON*FPS)
LAC=(48,20,11); GECE=(30,14,7)
# ---------- yardimcilar
def eo(x): x=min(max(x,0),1); return 1-(1-x)**3
def eio(x): x=min(max(x,0),1); return x*x*(3-2*x)
class Perde:                       # alttan yukari renk gecisi
    def __init__(s,y0,y1,renk,ust): a8=(gec(y0,y1,0,ust)*255).astype(np.uint8); s.y=max(0,int(y0)); a3=cv2.merge([a8]*3)[s.y:]; s.ia=255-a3; c=np.empty_like(a3); c[:]=renk; s.c=cv2.multiply(c,a3,scale=1/255)
    def __call__(s,im): r=im[s.y:]; im[s.y:]=cv2.add(cv2.multiply(r,s.ia,scale=1/255),s.c); return im
class Yazi:
    def __init__(s,ad):
        d=premul(oku(Y+ad+'.png')); ys=np.where(d[...,3].any(1))[0]; xs=np.where(d[...,3].any(0))[0]; s.y0,s.y1,s.x0,s.x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1; s.d=d[s.y0:s.y1,s.x0:s.x1]
    def ciz(s,im,a=1.,dy=0,olc=1.):
        if a<=.004: return im
        d=s.d
        if olc!=1.: d=cv2.resize(d,None,fx=olc,fy=olc,interpolation=cv2.INTER_LINEAR)
        if a<1: d=cv2.convertScaleAbs(d,alpha=a)
        h,w=d.shape[:2]; x=int(s.x0); y=int(round(s.y0+dy+(s.d.shape[0]-h)/2)); w=min(w,W-x); h2=min(h,H-y); d=d[:h2,:w]
        r=im[y:y+h2,x:x+w]; im[y:y+h2,x:x+w]=cv2.add(cv2.multiply(r,cv2.merge([255-d[...,3]]*3),scale=1/255),d[...,:3]); return im
Yz={k:Yazi(k) for k in ('z1a','z1b','z2a','z2b','m1a','m1b','m2a','m2b','b1a','b1b','b2a','b2b','e1a','e1b','e2a','e2b','baslik','sor','sor2','son','son2')}
def yaz_a(im,k,t,t0): u=(t-t0)*FPS/9; return Yz[k].ciz(im,eo(u),26*(1-eo(u))) if u>0 else im
def yaz_b(im,k,t,t0): u=(t-t0)*FPS/6; return Yz[k].ciz(im,min(1,u*1.6),0,1.10-.10*eo(u)) if u>0 else im
def bgk(b,z,dx,dy,cx=540,cy=900):  # genis arka plandan pencere
    x=(b.shape[1]-W)/2-dx; y=min(60,(b.shape[0]-H)/2)-dy; M=np.float32([[z,0,cx-z*(cx+x)],[0,z,cy-z*(cy+y)]]); return cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
rng=np.random.default_rng(5)
# ---------- toz
class Toz:
    def __init__(s,n,seed,renk=(255,225,190)):
        g=np.random.default_rng(seed); s.p=[(g.uniform(40,1040),g.uniform(200,1350),g.uniform(-9,9),g.uniform(-16,-4),int(g.choice([5,7,9,13])),g.uniform(.12,.34),g.uniform(0,6)) for _ in range(n)]; s.sp={}
        for r in (5,7,9,13):
            y,x=np.mgrid[-r:r+1,-r:r+1]; m=np.clip(1-np.sqrt(x*x+y*y)/r,0,1)**1.6; s.sp[r]=(m[...,None]*np.array(renk)).astype(np.float32)
    def __call__(s,im,t):
        for x,y,vx,vy,r,a,f in s.p:
            X=int(x+vx*t+6*math.sin(t*.7+f));Yy=int(y+vy*t); 
            if r<X<W-r-1 and r<Yy<H-r-1:
                k=a*(.6+.4*math.sin(t*1.3+f)); q=im[Yy-r:Yy+r+1,X-r:X+r+1]; im[Yy-r:Yy+r+1,X-r:X+r+1]=cv2.add(q,(s.sp[r]*k).astype(np.uint8))
        return im
GR=[cv2.GaussianBlur(np.random.default_rng(i).normal(0,3.6,(H,W)).astype(np.float32),(0,0),.8) for i in range(5)]
GRP=[cv2.merge([np.clip(g,0,20).astype(np.uint8)]*3) for g in GR]; GRN=[cv2.merge([np.clip(-g,0,20).astype(np.uint8)]*3) for g in GR]
def gren(im,i): return cv2.subtract(cv2.add(im,GRP[i%5]),GRN[(i)%5])
# ---------- isik gecisi
def sonus(f):  return {0:.16,1:.52,2:.20,3:.78,4:.58,5:.90}.get(f,1.0)
def yanis(f):  return {0:1.55,1:1.32,2:1.15,3:1.06}.get(f,1.0)
def poz(im,k): return im if k==1 else cv2.convertScaleAbs(im,alpha=k,beta=14*max(0,k-1))
# ---------- karakterler (aydinlik)
SAC={'zeynep':sac_zeynep,'ela':sac_ela,'burak':sac_erkek(540,620),'mert':sac_erkek(600,560)}
BOY={'zeynep':(770,1010),'ela':(700,1200),'mert':(560,1030),'burak':(540,1180)}
OM={'zeynep':1130,'ela':1320,'mert':1120,'burak':1290}
class Aydin:
    def __init__(s,n,x0,y0,k=.92,faz=0.):
        d=kesim(n+'-ana'); d=d.copy(); d[...,3][d[...,3]<6]=0
        s.v=[premul(kirp(d,GOZ[n],b)) for b in (0,.5,1.)]; s.k=Kisi(s.v[0],BOY[n],OM[n],2456,nefes=6,sal=.85,faz=faz,sac=SAC[n]); s.x0,s.y0,s.o=x0,y0,k
        b=aydinlik_bg(n); s.bg=cv2.resize(b,None,fx=.88,fy=.88,interpolation=cv2.INTER_AREA); s.p=Perde(1080,1560,DERIN[n],.96)
    def goz(s,t,anlar):
        for a in anlar:
            f=round((t-a)*FPS)
            if 0<=f<=4: return s.v[(1,2,2,2,1)[f]]
        return s.v[0]
    def ciz(s,t,u,anlar=(),sarsi=0.,yon=1):
        im=bgk(s.bg,1.0+.035*eio(u),-10*yon*u,0); z=1.015+.055*eio(u)
        f=s.k.ciz(t,s.o,s.x0+10*yon*u,s.y0,z=z,cx=560,cy=700,src=s.goz(t,anlar),sarsi=sarsi); return s.p(ustune(im,f))
A={'zeynep':Aydin('zeynep',-44,170,faz=.3),'mert':Aydin('mert',-44,170,faz=1.6),'burak':Aydin('burak',-44,130,faz=2.4),'ela':Aydin('ela',-64,110,faz=.9)}
# ---------- karanlik sahneler
PK=Perde(1040,1440,GECE,.985)
class Karan:
    def __init__(s,n,ad,o,x0,y0,isikm,boyun,omuz,alt,sal,faz=0,nefes=5,bgcx=.5):
        s.k=Kisi(kar_kesim(ad,isikm,g=(.95,.74,.62)),boyun,omuz,alt,nefes=nefes,sal=sal,per=(4.4,6.1),faz=faz); s.o,s.x0,s.y0=o,x0,y0
        s.bg=cv2.resize(karanlik_bg(n,bgcx),None,fx=.88,fy=.88,interpolation=cv2.INTER_AREA)
    def ciz(s,t,u,toz=None):
        im=bgk(s.bg,1.0+.04*u,8*u,0); im=toz(im,t) if toz else im; s.k.sal,eski=s.k.sal,s.k.sal; f=s.k.ciz(t,s.o,s.x0,s.y0,z=1.02+.06*eio(u),cx=540,cy=760); return ustune(im,f)
Z2=Karan('zeynep','zeynep-ifade3',1.75,-10,240,(280,300,460,560,.42,1.45),(250,660),520,768,.40,faz=.5)
M2=Karan('mert','mert-ifade3',1.80,-930,250,(860,400,430,470,.36,1.55),(640,500),470,736,.70,faz=1.2)
E2=Karan('ela','ela-ifade3',1.80,-26,250,(330,330,420,480,.36,1.45),(330,640),500,764,.40,faz=2.)
class Sahne:
    def __init__(s,ad,n,o,x0,y0,g1,l1,g2,l2,ust,boyun,omuz,alt,sal,nefes=3.5,faz=0,sac=None):
        bg,d=sahne_ayir(ad); h,w=bg.shape[:2]; b=carp(kazanc(bg,g1,doy=.55),isik(h,w,*l1)); yy=np.arange(h); a=np.clip((yy-ust[0])/ust[1],0,1); a=(a*a*(3-2*a)*255).astype(np.uint8)[:,None].repeat(w,1)
        s.b=premul(np.dstack([b,a])); s.k=Kisi(premul(carp(kazanc(d,g2,doy=.75),isik(h,w,*l2))),boyun,omuz,alt,nefes=nefes,sal=sal,per=(4.6,6.4),faz=faz,sac=sac); s.o,s.x0,s.y0=o,x0,y0
        s.bg=cv2.resize(karanlik_bg(n,.55,860),None,fx=.88,fy=.88,interpolation=cv2.INTER_AREA)
    def ciz(s,t,u,cx=600,cy=760,toz=None):
        im=bgk(s.bg,1.0+.02*u,0,0); zb=1.0+.035*eio(u); M=np.float32([[s.o*zb,0,cx+(s.x0-cx)*zb],[0,s.o*zb,cy+(s.y0-cy)*zb]])
        im=ustune(im,cv2.warpAffine(s.b,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)); im=toz(im,t) if toz else im
        return ustune(im,s.k.ciz(t,s.o,s.x0,s.y0,z=1.0+.055*eio(u),cx=cx,cy=cy))
B2=Sahne('burak-oturan','burak',1.30,-190,300,(.62,.44,.33),(700,420,760,760,.34,1.30),(.92,.70,.58),(740,330,620,720,.40,1.45),(10,230),(690,430),420,980,.55,faz=.4)
E1=Sahne('ela-arka','ela',1.72,-4,110,(.66,.47,.35),(316,330,420,640,.30,1.45),(.90,.68,.56),(316,250,300,620,.38,1.35),(6,150),(316,240),260,760,.5,faz=1.)
CAY=F3.Sprite(next(p for p in(BU+'../../../tools/sahne3d/e2/','/home/claude/b3d/e2/') if os.path.isdir(p))+'cay2.png')     # 31 Aralik: sir is hayatindan, masada soguyan cay
def resim(im,t):
    u=(t-7.28)/.62
    if u<=0: return im
    e=eo(u); k=CAY.katman(850+420*(1-e),1190,.80,kok=(.5,.93)); k=(k[0],k[1],cv2.convertScaleAbs(k[2],alpha=1.)); k[2][...,:3]=cv2.multiply(k[2][...,:3],np.full_like(k[2][...,:3],(205,180,165)),scale=1/255); F3.golge(im,k,14,16,18,.5); return F3.bas(im,k)
# ---------- izgara
HB={'zeynep':(0,0,812),'mert':(540,0,812),'burak':(0,1112,808),'ela':(540,1112,808)}
PG={'zeynep':(.505,-62,226),'mert':(.505,-46,226),'burak':(.49,-14,22),'ela':(.49,-70,26)}
KG={'zeynep':(.95,-22,248),'mert':(.98,-560,262),'burak':(1.0,-330,46),'ela':(1.02,-36,40)}
class Hucre:
    def __init__(s,n):
        s.n=n; a=A[n]; q=.62; s.q=q; s.v=[cv2.resize(x,None,fx=q,fy=q,interpolation=cv2.INTER_AREA) for x in a.v]
        def sc(u,v,t,f=SAC[n]): dx,dy=f(u/q,v/q,t); return dx*q*1.15,dy*q*1.15
        s.k=Kisi(s.v[0],tuple(x*q for x in BOY[n]),OM[n]*q,2456*q,nefes=4.6,sal=.95,faz=a.k.faz,sac=sc)
        o,x,y=PG[n]; s.p=(o/q,x,y); s.h=HB[n][2]
        s.bg=cv2.resize(aydinlik_bg(n),None,fx=.52,fy=.52,interpolation=cv2.INTER_AREA)[40:40+s.h,60:600].copy(); s.kbg=cv2.resize(karanlik_bg(n),None,fx=.52,fy=.52,interpolation=cv2.INTER_AREA)[40:40+s.h,60:600].copy()
        L={'zeynep':((280,300,460,560,.42,1.45),(250,660),520,768,.35),'mert':((860,400,430,470,.36,1.55),(640,500),470,736,.6),'burak':((560,300,460,480,.36,1.45),(470,560),430,764,.35),'ela':((330,330,420,480,.36,1.45),(330,640),500,764,.35)}[n]
        s.kk=Kisi(kar_kesim(n+'-ifade3',L[0],g=(.95,.74,.62)),L[1],L[2],L[3],nefes=4,sal=L[4],per=(4.4,6.1),faz=a.k.faz)
    def ciz(s,t,koyu,z,anlar=()):
        w,h=540,s.h
        if koyu: o,x,y=KG[s.n]; f=s.kk.ciz(t,o,x,y,z=z,cx=270,cy=420,w=w,h=h); b=s.kbg
        else:
            src=s.v[0]
            for a in anlar:
                fr=round((t-a)*FPS)
                if 0<=fr<=4: src=s.v[(1,2,2,2,1)[fr]]
            o,x,y=s.p; f=s.k.ciz(t,o,x,y,z=z,cx=270,cy=420,src=src,w=w,h=h); b=s.bg
        return cv2.add(cv2.multiply(b,cv2.merge([255-f[...,3]]*3),scale=1/255),f[...,:3])
HC={n:Hucre(n) for n in HB}
# ---------- kanca: dort hemsire birbirine kacamak bakar (3B bas donusu), sonra isiklar tek tek soner
KU={n:F3.Kukla(n+'-ana',.66,faz=A[n].k.faz) for n in HB}
BK={'zeynep':((0,.1,0),(.55,.9,.05),(1.35,-.5,.1),(1.85,.7,0)),'mert':((0,.5,0),(.75,-.9,.05),(1.55,.5,0),(2.2,-.8,.1)),'burak':((0,-.3,0),(.65,.8,-.1),(1.45,-.6,-.1),(2.3,.6,0)),'ela':((0,.2,0),(.5,-.9,-.05),(1.3,.5,-.1),(2.0,-.9,0))}
def kanca_hucre(n,t,z,anlar):
    c=HC[n]; o,x,y=c.p; o*=c.q; ya,pi=F3.bakis(t,BK[n]); g=F3.kirpma(t,anlar); b=c.bg.copy(); k=KU[n].katman(t,270+z*(x-270),420+z*(y-420),o*z,yaw=ya*1.15,pit=pi,goz=g,kok=(0,0),w=540,h=c.h); F3.golge(b,k,18,14,14,.25); return F3.bas(b,k)
SB={k:F3.Sprite(Y+k+'.png') for k in('seri','h1','h2','h3')}
SOND={'zeynep':2.24,'mert':2.58,'burak':2.92,'ela':3.26}       # acilista isiklarin sonme anlari
YAN={'zeynep':27.78,'mert':28.18,'burak':28.58,'ela':28.98}      # finalde yanma anlari
KIRPG={'zeynep':(.75,31.1),'mert':(1.25,30.7),'burak':(.42,31.6),'ela':(1.05,30.35,32.2)}
def izgara(t,acilis):
    im=np.empty((H,W,3),np.uint8); im[:]=LAC
    for n,(x,y,h) in HB.items():
        T=SOND[n] if acilis else YAN[n]; f=int(math.floor((t-T)*FPS+1e-6)); koyu=(t>=T) if acilis else (t<T)
        z=1.0+.03*eio(t/3.95) if acilis else 1.03-.03*eio((t-27.05)/5.9)
        c=kanca_hucre(n,t,z,KIRPG[n]) if acilis and not koyu else HC[n].ciz(t,koyu,z,KIRPG[n]); 
        if t>=T: c=poz(c,sonus(f) if acilis else yanis(f))
        im[y:y+h,x:x+540]=c
    im[:,537:543]=LAC; return im
LG=oku(REPO+'tasarim/nobetik-logo.png')
def logo_hazir():
    h=30; w=int(LG.shape[1]*h/LG.shape[0]); l=cv2.resize(premul(LG),(w,h),interpolation=cv2.INTER_AREA); px,py=20,13; k=np.zeros((h+2*py,w+2*px,4),np.uint8)
    m=np.zeros(k.shape[:2],np.uint8); r=13; cv2.rectangle(m,(r,0),(m.shape[1]-r-1,m.shape[0]-1),255,-1); cv2.rectangle(m,(0,r),(m.shape[1]-1,m.shape[0]-r-1),255,-1)
    for a,b in ((r,r),(m.shape[1]-r-1,r),(r,m.shape[0]-r-1),(m.shape[1]-r-1,m.shape[0]-r-1)): cv2.circle(m,(a,b),r,255,-1,cv2.LINE_AA)
    k[...,3]=m; k[...,:3]=m[...,None]; q=k[py:py+h,px:px+w]; q[...,:3]=cv2.add(cv2.multiply(q[...,:3],cv2.merge([255-l[...,3]]*3),scale=1/255),l[...,:3]); return k
LK=logo_hazir()
def logo(im,a):
    if a<=0: return im
    d=cv2.convertScaleAbs(LK,alpha=min(a,1)); h,w=d.shape[:2]; x=(W-w)//2; y=1112-h//2; r=im[y:y+h,x:x+w]; im[y:y+h,x:x+w]=cv2.add(cv2.multiply(r,cv2.merge([255-d[...,3]]*3),scale=1/255),d[...,:3]); return im
TZ=[Toz(17,i) for i in range(5)]
C=[0,3.95,6.55,10.20,12.62,15.92,17.86,20.82,23.36,25.52,27.05,SON]
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6); a,b=C[s],C[s+1]; u=(t-a)/(b-a); f=int(round((t-a)*FPS))
    if s==0: im=izgara(t,True); im=Yz['baslik'].ciz(im); v=min(1,max(0,(t-2.2)/.3)); im=F3.pop(SB['seri'],im,t+1,540,250,.94); im=F3.pop(SB['h1'],im,t+.30,540,888-34*F3.eio(v),.90); im=F3.pop(SB['h2'],im,t-.62,540,1034-52*F3.eio(v),1.0,faz=1); im=F3.pop(SB['h3'],im,t-2.30,540,1092,.94,faz=2)
    elif s==1:
        gul=max(0,math.sin((t-4.2)*2*math.pi*3.6))*4.2*eio((t-4.3)/.3)*eio((6.3-t)/.5); im=A['zeynep'].ciz(t,u,(4.75,),sarsi=gul); im=poz(im,yanis(f)); im=yaz_a(im,'z1a',t,4.12); im=yaz_b(im,'z1b',t,5.46)
    elif s==2: im=resim(PK(Z2.ciz(t,u,TZ[0])),t); im=poz(im,sonus(f)); im=yaz_a(im,'z2a',t,6.80); im=yaz_b(im,'z2b',t,8.62)
    elif s==3: im=A['mert'].ciz(t,u,(10.75,12.2)); im=poz(im,yanis(f)); im=yaz_a(im,'m1a',t,10.42); im=yaz_b(im,'m1b',t,11.46)
    elif s==4: im=PK(M2.ciz(t,u,TZ[1])); im=poz(im,sonus(f)); im=yaz_a(im,'m2a',t,12.78); im=yaz_b(im,'m2b',t,14.80)
    elif s==5: im=A['burak'].ciz(t,u,(16.95,)); im=poz(im,yanis(f)); im=yaz_a(im,'b1a',t,16.10); im=yaz_b(im,'b1b',t,16.60)
    elif s==6: im=PK(B2.ciz(t,u,toz=TZ[2])); im=poz(im,sonus(f)); im=yaz_a(im,'b2a',t,18.00); im=yaz_b(im,'b2b',t,19.78)
    elif s==7: im=A['ela'].ciz(t,u,(21.45,23.0)); im=poz(im,yanis(f)); im=yaz_a(im,'e1a',t,21.06); im=yaz_b(im,'e1b',t,22.38)
    elif s==8: im=PK(E1.ciz(t,u,cx=540,cy=620,toz=TZ[3])); im=poz(im,sonus(f)); im=yaz_a(im,'e2a',t,23.58)
    elif s==9: im=PK(E2.ciz(t,u,TZ[4])); im=Yz['e2a'].ciz(im); im=yaz_b(im,'e2b',t,26.22)
    else:
        im=izgara(t,False)
        if t<29.72: im=Yz['sor'].ciz(im); im=yaz_b(im,'sor2',t,28.62)
        else: im=Yz['son'].ciz(im); im=yaz_a(im,'son2',t,30.75); im=logo(im,eo((t-31.1)/.35))
    return gren(im,i)
if __name__=='__main__':
    if sys.argv[1]=='--kare':
        T=[float(x) for x in sys.argv[2].split(',')]; o=float(sys.argv[4]) if len(sys.argv)>4 else .36
        cv2.imwrite(sys.argv[3],np.hstack([cv2.resize(kare(int(round(x*FPS))),None,fx=o,fy=o,interpolation=cv2.INTER_AREA) for x in T]))
    elif sys.argv[1]=='--sure':
        import time; q=time.time(); [kare(i) for i in range(130,150)]; print('kare/sn aydin',20/(time.time()-q)); q=time.time(); [kare(i) for i in range(20,40)]; print('kare/sn izgara',20/(time.time()-q))
    else:
        i0,i1=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,N)
        p=subprocess.Popen(['ffmpeg','-y','-hide_banner','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-maxrate','14M','-bufsize','28M','-tune','animation','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
        for i in range(i0,i1): p.stdin.write(kare(i).tobytes())
        p.stdin.close(); p.wait()
