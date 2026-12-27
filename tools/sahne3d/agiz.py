"""Konusan agiz (kural 27): her Turkce harfin kendi agiz sekli vardir ve ses kaydindaki yerine oturur.
- iz(dosya, t0): ses/harf.json'daki harf zamanlarindan kare kare agiz degerleri (Deger). Harf yoksa sesin gucunden tahmin eder.
- ciz(d, G, p): agzi karakterin kendi gorselinde cizer. p=(ac, en, dis, dil, bas, fv)
  ac 0-1 acilma · en -1 (o, u: buzulmus) .. +1 (i, e: gerilmis) · dis 0-1 (s, z, i: disler gorunur) · dil 0-1 (l, n, t, d) · bas 0-1 (m, b, p: dudaklar kapanir) · fv 0-1 (f, v: alt dudak ust dise degir)
"""
import cv2,numpy as np,json,os,math
_B=os.path.dirname(os.path.abspath(__file__))
#        ac   en   dis  dil  bas  fv   baskinlik
HARF={'a':(.88,.05,.25,0,0,0,1.),'e':(.56,.50,.45,0,0,0,1.),'ı':(.34,.15,.40,0,0,0,.9),'i':(.30,.85,.70,0,0,0,1.),
 'o':(.62,-.80,.05,0,0,0,1.),'ö':(.50,-.85,.05,0,0,0,1.),'u':(.36,-1.,0,0,0,0,1.),'ü':(.33,-1.,0,0,0,0,1.),
 'm':(0,-.05,0,0,1,0,1.),'b':(0,-.05,0,0,1,0,1.),'p':(0,-.05,0,0,1,0,1.),'f':(.10,.10,.6,0,0,1,.95),'v':(.12,.05,.5,0,0,.9,.9),
 's':(.09,.40,1.,0,0,0,.95),'z':(.10,.35,1.,0,0,0,.95),'ş':(.20,-.55,1.,0,0,0,.8),'j':(.20,-.55,1.,0,0,0,.8),'ç':(.20,-.45,1.,0,0,0,.8),'c':(.20,-.40,1.,0,0,0,.8),
 't':(.11,.15,.8,.6,0,0,.85),'d':(.13,.12,.7,.7,0,0,.85),'n':(.13,.10,.6,.8,0,0,.80),'l':(.22,.10,.4,1.,0,0,.80),'r':(.16,.05,.5,.5,0,0,.75),
 'k':(.18,.05,.3,0,0,0,.60),'g':(.19,.05,.3,0,0,0,.60),'ğ':(.40,.0,.2,0,0,0,.08),'h':(.38,.05,.25,0,0,0,.15),'y':(.16,.55,.6,0,0,0,.70),'_':(0,0,0,0,0,0,.9)}
UNLU=set('aeıioöuü')
class Deger(float):
    """float: konusurken hep > 0 (agz>0 kosullari bozulmaz); .p: agiz parametreleri"""
    def __new__(c,p): s=float.__new__(c,max(.01,float(p[0]))); s.p=tuple(float(v) for v in p); return s
def seviye(k):                    # eski usul 0-4 duzeyi (ses olmadan konusuyormus gibi yapan yerler)
    if isinstance(k,Deger): return k.p
    k=max(0,min(4,k)); return (k/4*.75,(0,-.25,.35,-.45,.1)[int(k)],.3,0,0,0,0) if k else None
_H=None
def _harf():
    global _H
    if _H is None: p=_B+'/ses/harf.json'; _H=json.load(open(p,encoding='utf-8')) if os.path.exists(p) else {}
    return _H
def _ses(dosya):
    import wave
    with wave.open(dosya) as f: sr=f.getframerate(); x=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(np.float32)/32768
    return x,sr
def iz(dosya,t0,fps=30,on=.022,son=None):
    """kare -> Deger. on: agiz sesten bu kadar once hareket eder (gercek konusmada oldugu gibi)"""
    x,sr=_ses(dosya); n=sr//100; e=np.array([np.sqrt(np.mean(x[i:i+n]**2)+1e-10) for i in range(0,max(len(x)-n,1),n)]); e=np.convolve(np.pad(e,4,'edge'),np.hanning(9)/np.hanning(9).sum(),'valid'); e=np.clip(e/np.percentile(e,95),0,1.15)
    H=_harf().get(os.path.basename(dosya)[:-4]); S=240; N=int((len(x)/sr+.4)*S); T=np.arange(N)/S-.15          # 240 Hz'de hesapla, sonra kareye indir
    if not H:
        print('UYARI: harf zamani yok, agiz sesin gucunden tahmin ediliyor. Once: ses/metin.json + python3 ses/harf.py',os.path.basename(dosya)); g=np.interp(T,np.arange(len(e))*.01,e,left=0,right=0); A=np.stack([.75*np.clip((g-.12)/.8,0,1)**.8,.35*np.sin(T*11)+.2*np.sin(T*17+1),.35+0*T,0*T,0*T,0*T],1)
    else:
        P=[];
        for i,(c,a,b) in enumerate(H):
            v=list(HARF.get(c,HARF['k'])); m=(a+b)/2
            if c in UNLU:                                           # vurgu: guclu hece daha acik, zayif hece daha kapali
                g=float(np.interp(m,np.arange(len(e))*.01,e)); v[0]*=.62+.45*g; u=b-a; v[0]*=min(1.,.55+u*5.2)
            elif c!='_':                                            # unsuz: komsu unlunun dudak bicimini tasir (birlikte sesletim)
                q=[(abs(j-i),HARF[H[j][0]]) for j in range(max(0,i-2),min(len(H),i+3)) if H[j][0] in UNLU]; q.sort(key=lambda z:z[0])
                if q:
                    k=.65 if v[4]==0 else .55; v[1]=(1-k)*v[1]+k*np.mean([z[1][1] for z in q[:2]])
                    if v[4]==0 and v[5]==0: v[0]=.87*v[0]+.13*np.mean([z[1][0] for z in q[:2]])
            P.append((c,a,b,v))
        P=[('_',P[0][1]-.4,P[0][1]-.02,list(HARF['_']))]+P+[('_',P[-1][2]+.03,P[-1][2]+.5,list(HARF['_']))]
        W=np.zeros(N); A=np.zeros((N,6)); BK=np.zeros(N); FK=np.zeros(N)
        for c,a,b,v in P:
            m=(a+b)/2; y=max((b-a)/2,.028); d=T-m; r=np.where(d<0,np.maximum(-d-y*.55,0)/(.052 if c in UNLU else .042),np.maximum(d-y*.55,0)/(.058 if c in UNLU else .044)); w=v[6]*np.exp(-r**1.5)+1e-9; W+=w; A+=w[:,None]*np.array(v[:6])
            if v[4]>0: BK=np.maximum(BK,np.exp(-(np.maximum(np.abs(d)-min(y*.55,.045),0)/.026)**2))              # m b p: dudaklar kesin kapanir
            if v[5]>0: FK=np.maximum(FK,v[5]*np.exp(-(np.maximum(np.abs(d)-min(y*.5,.04),0)/.030)**2))
        A/=W[:,None]; A[:,0]=np.minimum(A[:,0]*1.30,1.); A[:,1]=np.clip(A[:,1]*1.15,-1,1); A[:,4]=BK; A[:,5]=FK*(1-BK); A[:,0]*=1-BK; A[:,0]=A[:,0]*(1-.75*A[:,5])+.09*A[:,5]; A[:,2]*=1-BK
    k=np.hanning(int(.040*S)|1); k/=k.sum(); A=np.stack([np.convolve(np.pad(A[:,j],len(k)//2,'edge'),k,'valid') for j in range(6)],1); f0=int(round(t0*fps)); o={}; bit=int(math.ceil((len(x)/sr+.12)*fps))
    a0=(H[0][1] if H else 0.)-.02; b0=(H[-1][2] if H else len(x)/sr)+.03; ilk=H[0][0] if H else 'a'
    for i in range(-6,bit+8):
        t=i/fps+on; din=max(1-_ss(a0-.11,a0+.03,t),_ss(b0+.02,b0+.20,t)); p=[float(np.interp(t,T,A[:,j])) for j in range(6)]+[float(din)]
        if din>.985: continue
        o[f0+i]=Deger(p)
    return o
def _ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def geo(A,U=None,q=1.,ox=0):
    """AGIZ kaydi -> olceklenmis geometri. U: ust dudagin alt kenari (agzi hafif acik gorsellerde)"""
    X,L,(cx,cy),Hm=A; X=[(x+ox)*q for x in X]; L=[y*q for y in L]; return dict(X=X,L=L,U=[y*q for y in U] if U else L,cx=(cx+ox)*q,cy=cy*q,Hm=Hm*q,w=X[-1]-X[0])
def ciz(d,G,p):
    """d: BGRA (carpilmamis). Doner: (y0,y1,x0,x1,yama BGRA)"""
    ac,en,dis,dil,bas,fv=p[:6]; din=p[6] if len(p)>6 else 0.; X,L,U,w,cx,cy=G['X'],G['L'],G['U'],G['w'],G['cx'],G['cy']; H0,W0=d.shape[:2]; x0,x1=X[0],X[-1]; mx=(x0+x1)/2; my=float(np.interp(mx,X,L)); buz=max(-en,0); ger=max(en,0)
    X0,X1=int(max(0,x0-.75*w)),int(min(W0,x1+.75*w)); Y0,Y1=int(max(0,min(U)-.62*w)),int(min(H0,cy+.50*w)); s=d[Y0:Y1,X0:X1]; yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(np.float32)
    # 1) yatay: buzulme / gerilme (dudak kosesi iceri ya da disari). hedef x -> kaynak x
    if 'yan' not in G:                                                                                                    # kosenin yuz kenarina uzakligi: profil tarafta dudak kosesi az kayar
        G['yan']=[]
        for x,y,s_ in((X[0],L[0],-1),(X[-1],L[-1],1)):
            r=d[int(min(max(y,0),H0-1)),:,3]>128; i=int(x); n=0
            while 0<=i<W0 and r[i] and n<w: i+=s_; n+=1
            G['yan'].append(float(np.clip(n/(.52*w)-.12,.18,1)))
    kos_=np.where(xx<mx,G['yan'][0],G['yan'][1]); f=1+(-.36*buz*kos_+.07*ger*np.minimum(1,kos_*1.3)-.03*bas)*(1-din); q=np.exp(-(np.abs(xx-mx)/(.78*w))**4-(np.abs(yy-my-.05*w)/(.50*w))**3)
    kn_=cv2.distanceTransform(np.pad((s[...,3]>128).astype(np.uint8),1,constant_values=1),cv2.DIST_L2,5)[1:-1,1:-1]; q=q*cv2.GaussianBlur(_ss(.04*w,.30*w,kn_).astype(np.float32),(0,0),max(1,.05*w))      # yuz kenari yerinde kalir
    xs=mx+(xx-mx)*(1+(1/f-1)*q); xs=np.clip(xs,0,W0-1).astype(np.float32)
    xl=np.arange(int(x0-.8*w),int(x1+.8*w)+1,dtype=np.float32); y_=lambda V:cv2.GaussianBlur(np.interp(xl,X,V).astype(np.float32).reshape(1,-1),(0,0),max(.6,.012*w),borderType=cv2.BORDER_REPLICATE).ravel(); Ls,Us=y_(L),y_(U); al=lambda V:np.interp(xs,xl,V).astype(np.float32); l,u=al(Ls),al(Us); u=np.minimum(u,l); ek=.014*w*_ss(.004*w,.028*w,l-u); u=u-ek; l=l+ek
    sn=np.clip(((xs-x0)/w-.5)/(1-.24*buz)+.5,0,1); P=np.sin(np.pi*sn); P=np.maximum(P,0)**(.62+.02*ger-.16*buz)                               # acikligin bicimi
    O=ac*G['Hm']*(1.50-.10*ger+.12*buz)*P; B=l-u; k_=np.clip((ac-.02)/.10,0,1)                                    # hedef aciklik; B: gorselin kendi acikligi
    C=u+.32*B; egim=buz*.62*(l-np.interp(xs,[x0,x1],[L[0],L[-1]]))*np.clip(P,0,1)   # buzulunce gulumseme egrisi duzlesir
    ut=C-.20*O-egim-.012*w*buz*P; lt=C+.80*O-egim+.010*w*buz*P
    if fv>0: lt=lt*(1-fv)+(ut+(.055*w*P))*fv                                                                      # f v: alt dudak yukari
    ut=ut*(1-din)+u*din; lt=lt*(1-din)+l*din; lt=np.maximum(lt,ut); su=ut-u; sl=lt-l; th=.17*w
    ce=np.exp(-((xx-(.6*cx+.4*mx))/(.66*w))**2)*(ac*(1-fv)*G['Hm']*.86)*(1-.25*buz)
    # 2) dusey: ust dudak yukari, alt dudak + cene asagi. hedef y -> kaynak y
    kal=(.20*buz-.30*bas-.10*ger*ac)                                                                                   # dudak kalinligi
    r=np.maximum(ut-yy,0); du=su*np.exp(-(r/(.36*w))**2); ust=yy-du+(np.minimum(r,th*(1+kal*.9))*(1-1/(1+kal*.9*P)))*np.exp(-(np.maximum(r-th,0)/(.16*w))**2)
    ra=np.maximum(yy-lt,0); uz=np.maximum(cy-l,1); src=yy-sl
    for _ in range(5):
        v=np.clip((src-l)/uz,0,1.8); g=_ss(.18,.75,v); src=yy-(sl*(1-g)+ce*g)*(1-_ss(1.02,1.62,v)); src=np.maximum(src,np.where(yy>=lt,l,-1e9))
    rs=np.maximum(src-l,0); alt=src-(np.minimum(rs,th)*(1-1/(1+kal*P)))*np.exp(-(np.maximum(rs-th,0)/(.16*w))**2)
    ys=np.where(yy>=(ut+lt)/2,alt,ust); R=cv2.remap(d,xs,ys.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    # 3) agiz ici: karanlik bosluk, dil, disler (disler kafatasina baglidir: dudakla birlikte kaymaz)
    Ob=lt-ut; ky=np.clip(yy-ut+.5,0,1)*np.clip(lt-yy+.5,0,1)*_ss(.35,1.6,Ob)*((xs>x0)&(xs<x1))
    if ky.max()>0:
        t=np.clip((yy-ut)/np.maximum(Ob,1e-3),0,1); I=np.stack([20+24*t,15+14*t,42+44*t],-1); X_=(xx-mx)/w; kos=np.clip(1-(np.abs(X_)/.47)**2.6,0,1)
        # dil
        dh=np.maximum(.42*Ob,.05*w)*(1+.75*dil)*(1-.45*np.clip((dis-.6)/.4,0,1)); dy=lt-dh*np.sqrt(np.clip(1-(X_/(.36-.06*buz))**2,0,1)); mD=np.clip((yy-dy)/(.02*w)+.5,0,1)*(np.abs(X_)<.37)*np.clip((ac-.12)/.15,0,1)*(1-.80*buz); h=np.clip((yy-dy)/np.maximum(lt-dy,1e-3),0,1); cd=np.stack([84+18*h,80+16*h,178+30*h],-1); cd=cd*(1-.07*np.exp(-(X_/.022)**2)*h)[...,None]; I=I*(1-mD[...,None])+cd*mD[...,None]
        # ust disler
        dz=(.100*w)*(1-1.05*buz)*np.clip(kos,0,1)**.5; dt=C-.02*w+dz-egim; ay=.5+.5*np.cos(X_*w/(.092*w)*2*np.pi); dt=dt-(.010*w)*(1-ay)**3; mU=np.clip((dt-yy)/(.012*w)+.5,0,1)*np.clip((kos-.10)/.25,0,1)
        go=np.clip((yy-ut)/(.075*w),0,1); par=(.60+.40*go)*(.62+.38*np.clip(kos,0,1)**.6)*(1-.07*(1-ay)**6); cU=np.array([204,216,240.])*np.stack([par**1.35,par**1.18,par**.85],-1)
        I=I*(1-mU[...,None])+cU*mU[...,None]
        # alt disler (s, ş, i: disler birbirine yaklasir)
        ad=np.clip((dis-.45)/.5,0,1); lz=lt-(.050*w)*ad*np.clip(kos,0,1)**.5; mL=np.clip((yy-lz)/(.012*w)+.5,0,1)*np.clip((kos-.25)/.3,0,1)*ad*np.clip((Ob-.04*w)/(.04*w),0,1); pl=(.66+.30*np.clip((lt-yy)/(.05*w),0,1))*(.6+.4*kos); cL=np.array([190,202,228.])*np.stack([pl**1.35,pl**1.18,pl**.85],-1); I=I*(1-mL[...,None])+cL*mL[...,None]
        gl=np.clip((yy-ut)/(.050*w),0,1)*.42+.58; gl*=.76+.24*np.clip((lt-yy)/(.03*w),0,1); I*=np.stack([gl**1.3,gl**1.25,gl**.75],-1)
        if din>0: I=I*(1-din)+cv2.remap(d,xs,np.clip(yy,0,H0-1),cv2.INTER_LINEAR)[...,:3].astype(np.float32)*din                          # dinlenme: gorselin kendi agzina don
        R[...,:3]=R[...,:3]*(1-ky[...,None])+I*ky[...,None]; R[...,3]=np.maximum(R[...,3],255*ky)
        # dudak kenarinda ince golge: kesik gorunmez
        kn=np.exp(-((yy-lt-.012*w)/(.016*w))**2)*(yy>=lt)*np.clip(Ob/(.05*w),0,1); R[...,:3]*=(1-.20*(1-din)*kn)[...,None]; kn=np.exp(-((ut-yy)/(.014*w))**2)*(yy<=ut)*np.clip(Ob/(.05*w),0,1); R[...,:3]*=(1-.16*(1-din)*kn)[...,None]
    # yamanin kenari: kaynakla kaynas
    kx=np.minimum(_ss(0,.10*w,xx-X0) if X0>0 else 1,_ss(0,.10*w,X1-1-xx) if X1<W0 else 1); kk=np.minimum(kx,_ss(0,.08*w,yy-Y0) if Y0>0 else 1); kk=np.minimum(kk,_ss(0,.10*w,Y1-1-yy) if Y1<H0 else 1); kk=np.asarray(kk,np.float32)[...,None] if np.ndim(kk) else 1.
    return Y0,Y1,X0,X1,np.clip(R*kk+s.astype(np.float32)*(1-kk),0,255).astype(np.uint8)
