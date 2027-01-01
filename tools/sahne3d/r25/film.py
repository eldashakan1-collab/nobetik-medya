# Sorumlunun Masasi · Liste 15 dakika dayandi (2 Ocak 2027, dopamin kurgusu) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P2=BU+'../p2/'; E=BU+'../e2/'; E1=BU+'../e1/'; Yz=BU+'yazi/'
SD=plaka(P2+'sabah-duvar.png'); ST=Plaka(P2+'sabah-tezgah.png')
S={k:Sprite(Yz+k+'.png') for k in 'seri b1 b2 b3 b4 k2 ok r1 r2 q1 u3 i2 i3 i4 n3 bt vz hb kp'.split()+[f'd{i:02d}' for i in range(16)]}
CAY=Sprite(E+'cay.png'); DU=[Sprite(E1+f'duman{i}.png') for i in (1,2)]; PN=[Sprite(BU+f'e/pano{i}.webp') if os.path.exists(BU+f'e/pano{i}.webp') else Sprite(BU+f'e/pano{i}.png') for i in range(6)]
AGZ={}
for k,t0 in CUE:
    a,_=k.split('-',1)
    if a!='nergis': AGZ.setdefault(a,{}).update(agiz_izi(SES+k+'.wav',t0))
def agz(n,i): return AGZ.get(n,{}).get(i,0)
SK=dict(kaz=(.95,1.,1.03))
K={n:Kukla(n+'-ana',.40,isle=yorgun(n,0),agiz=yorgun_agiz(n,0),faz={'zeynep':.3,'mert':1.6,'ela':.9,'burak':2.4}[n],**SK) for n in ('mert','zeynep','ela','burak')}
YER=[150,420,690,935]; GEL={'mert':4.15,'zeynep':7.5,'ela':9.95,'burak':11.35}; CIK=dict(zip(('burak','ela','mert','zeynep'),GIT))
def kisiler(im,km,t,i):
    sira=['zeynep','mert','ela','burak'] if t>=SW1 else ['mert','zeynep','ela','burak']
    if t>=SW2: sira=[sira[0],sira[1],'burak','ela']
    for j in (1,0,3,2):
        n=sira[j]; g=eio((t-GEL[n])/.6); uz=420
        if t>CIK[n]-.01: g=1-ei((t-CIK[n])/.42); uz=1150
        if g<=0: continue
        mutlu=BIT-.1<t<VAZ-.3; zip_=18*abs(math.sin(t*9)) if mutlu else 0
        x,y,q=km.nok(YER[j]+(-uz if j<2 and uz>500 or j==0 else uz)*(1-g),1560-zip_); c=1 if j<2 else -1
        ya,pi=bakis(t+j*.3,((0,.5,0),(5.0,.8,0),(9.5,.6,.05),(14.0,.7,0),(17.0,.4,0)))
        if t>=VAZ+.25:                                  # herkes yavasca Mert'e doner, Mert one bakar
            w=eio((t-20.25-.18*j)/.5); ya,pi=(.15,.10) if n=='mert' else (ya*(1-w)+(1.0 if j<1 else 1.05)*w,.05)
        else: ya*=1-.5*(math.sin(t*1.5+j)>.1)
        im=koy(im,K[n],t,x,y,.40*q,c,yaw=ya,pit=pi+.10,goz=2 if mutlu else kirpma(t,(1.3+j*.9,5.4+j*.7,9.8+j*.5,15.2+j*.4,20.9+j*.1)),agz=agz(n,i),egim=-3+.6*math.sin(t*3+j))
    return im
def koy(im,Kk,t,x,y,o,c=1,g=(50,30,34,.32),**kw):
    kw['yaw']=kw.get('yaw',0)*c; k=Kk.katman(t,x,y,o,es=(c,1),**kw); golge(im,k,*g); return bas(im,k)
def buyuk(im,t):                                       # acilis: liste yuzumuze gelir, "cope" derken bir an cizilmis hali gorunur, sonra masaya iner
    w=eio((t-2.55)/.45); tit=7*math.sin(t*70)*(1.75<=t<2.45); k=PN[5 if 1.75<=t<2.45 else 0].katman(540+tit,1080+530*w,1.75-(1.75-.66)*w,rot=-5+2.5*math.sin(t*2)+tit*.25); golge(im,k,16,30,30,.45); return bas(im,k)
def masa(im,km,t):
    ST.ciz(im,km,1.05); x,y,q=km.nok(880,1585,1.05); k=CAY.katman(x,y,.55*q,kok=(.5,.93)); golge(im,k,10,10,10,.36); bas(im,k)
    if t<3.: buyuk(im,t); return
    x,y,q=km.nok(540,1610,1.05); v=max([0]+[1-(t-c)/.18 for c in CZ if 0<=t-c<.18]); k=PN[sum(t>=c for c in CZ)].katman(x,y,(.62+.05*v)*q,rot=-4+2*math.sin(t*1.1)+5*v); golge(im,k,10,16,18,.40); bas(im,k)
def kamera(t):
    if t<2.8: return Kam(1.16-.10*eio(t/2.6),0,-30*(1-eio(t/2.6)))
    if t<7.72: w=eio((t-5.95)/.22); return Kam(1.05+.15*w,-70*w,0)              # sayac durunca sert yakinlasma
    if t<10.1: return Kam(1.05+.04*eio((t-7.72)/2),0,0)
    if t<11.55: return Kam(1.10,40,0)
    if t<14.05: return Kam(1.04,0,0)
    if t<18.35: v=sum(.03*math.exp(-(t-a)/.18) for a in (SW1,SW2,BIT) if t>=a); return Kam(1.04+v,0,0)
    if t<21.72: w=eio((t-18.5)/2.4); return Kam(1.05+.17*w,-95*w,0)               # sessizlikte yavas yaklasma
    return Kam(1.14-.10*eio((t-21.72)/1.6),0,90*(1-eio((t-21.72)/1.6)))
def kare(i):
    t=i/FPS; km=kamera(t); im=zemin(SD,km,.8)
    im=kisiler(im,km,t,i); masa(im,km,t)
    if t<7.72:
        if t<2.95:
            im=pop(S['seri'],im,t+1,540,226,.94); im=pop(S['r1'],im,t+.5,540,410,1.,cik=3.3); im=pop(S['r2'],im,t+.35,540,570,1.,cik=3.15,faz=1)
        im=pop(S['q1'],im,t-2.9,540,390,1.,cik=2.95)
        n=int(np.clip((t-S0)/(S1-S0)*15+1e-6,0,15)); im=pop(S[f'd{n:02d}'],im,t-2.95,800,640,1.15+.06*(n==15)*abs(math.sin(t*9)))
        im=pop(S['u3'],im,t-REV,540,390,1.,cik=1.6); im=pop(S['b1'],im,t-4.95,430,900,1.05)
    elif t<14.05:
        im=pop(S['b2'],im,t-7.8,690,560,1.05,cik=2.35); im=pop(S['b3'],im,t-10.3,660,540,1.15,cik=1.3); im=pop(S['b4'],im,t-11.7,620,600,1.05)
        im=pop(S['i2'],im,t-7.75,540,330,1.1,cik=2.4); im=pop(S['i3'],im,t-10.25,540,330,1.25,cik=1.3); im=pop(S['i4'],im,t-11.65,540,330,1.4)
    elif t<18.35:
        im=dumanla(im,DU,t-(SW1-.18),285,1350,1.15,4,.85); im=dumanla(im,DU,t-(SW2-.18),812,1350,1.15,5,.85)
        im=pop(S['ok'],im,t-(SW1-.25),285,1180,1.,cik=.9); im=pop(S['ok'],im,t-(SW2-.25),812,1180,1.,cik=.9)
        im=pop(S['n3'],im,t-14.1,540,430,1.05,cik=2.05); im=pop(S['bt'],im,t-BIT,540,430,1.,cik=1.2)
    elif t<21.72: im=pop(S['vz'],im,t-18.8,590,470,1.1)
    else:
        im=pop(S['hb'],im,t-22.3,540,360,.9,cik=KAP-.16-22.3)
        im=pop(S['kp'],im,t-KAP,540,520,1.); im=pop(S['k2'],im,t-KAP-.35,540,1400,1.); im=logo(im,eo((t-KAP-.3)/.3),1712)
    return gren(vinyet(im,.28),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
