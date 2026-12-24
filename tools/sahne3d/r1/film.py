# Sorumlunun Masasi · Yilbasi gonullusu (26 Aralik 2026) — 3D
import os,sys
BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU); sys.path.insert(0,BU+'..')
from filmort import *
from plan import *
P=BU+'../p1/'; E=BU+'../e1/'; Yz=BU+'yazi/'
DUV=plaka(P+'duvar.png'); tk=plaka(P+'takvim.png'); 
_g=(0,0,tk); DUVT=DUV.copy(); golge(DUVT,_g,16,26,18,.34); bas(DUVT,_g)
DUVB=plaka(P+'duvar.png',bul=9)          # kanca icin yumusak arka plan
TEZ=Plaka(P+'tezgah.png')
S={k:Sprite(Yz+k+'.png') for k in 'seri h1 h2 h3 s1a s1b n2 b1 b2 b3 b4 n4 c1 c2 c3 c4 g1 g2 k1 k2 t1 t2 t3 t4'.split()}
DU=[Sprite(E+f'duman{i}.png') for i in (1,2)]; KON=[Sprite(E+f'konf{i}{j}.png') for i in range(6) for j in (0,1)]
SAP={'mert':Sprite(E+'sapka3.png'),'zeynep':Sprite(E+'sapka1.png'),'ela':Sprite(E+'sapka4.png'),'burak':Sprite(E+'sapka2.png')}; PAS=Sprite(E+'pasta.png'); KVN=Sprite(E+'kavanoz.png')
YAK=Sprite(P+'yakin.png'); T31=Sprite(P+'t31b.png')
AGZ={}
for k,t0 in CUE:
    a,_=k.split('-',1)
    if a!='nergis': AGZ.setdefault(a,{}).update(agiz_izi(SES+k+'.wav',t0))
def agz(n,i): return AGZ.get(n,{}).get(i,0)
# ---------- yakin kadro (kanca ve kacislar): ad, olcek, x, alt y, sira
YK={'mert':('mert-ifade2',.86,190,1371,1),'burak':('burak-ana',.46,796,1748,-1),'zeynep':('zeynep-ifade2',.98,364,1762,1),'ela':('ela-ifade1',.87,792,1812,1)}; UZ={'mert':300}; YY={'mert':900,'burak':900,'zeynep':1250,'ela':1300}
SIRA=('burak','mert','ela','zeynep')
KY={n:Kukla(a,o,faz=i*1.3,uzat=UZ.get(n,0)) for i,(n,(a,o,x,y,c)) in enumerate(YK.items())}
GN={'mert':(.385,496,1448,1),'burak':(.395,858,1514,-1),'zeynep':(.385,184,1640,1),'ela':(.392,702,1652,1)}   # genis kadro (ana)
SIRA2=('mert','burak','zeynep','ela')
KG={n:Kukla(n+'-ana',o*1.28,faz=i*1.3) for i,(n,(o,x,y,c)) in enumerate(GN.items())}
YONU={'mert':-1,'zeynep':-1,'ela':1,'burak':1}
def yakin(im,t,i,kac,km,bk,kirp,ek=None,konus=True):
    """karakterleri yakin kadroda ciz; kac: {ad:kacis ani}"""
    for n in SIRA:
        a,o,x,y,c=YK[n]; X,Yy,q=km.nok(x,y,1.0); dx=dy=rot=0; es=(1.,1.); bul=0; al=1.; yaw,pit=bakis(t,bk.get(n,()))
        tk_=kac.get(n); d=YONU[n]
        if tk_ is not None and t>=tk_-.17:
            u=(t-tk_)
            if u<0: v=(u+.17)/.17; dx=-d*46*eio(v); es=(1-.06*eio(v),1+.03*eio(v)); rot=-d*3.5*eio(v)
            else:
                v=u/.17
                if v>=1: continue
                dx=-d*46*(1-v)+d*1500*v**1.7; es=(1+.62*v,1-.10*v); rot=d*7; bul=int(40+190*v); yaw=d*1.0
        if ek and n in ek: a_,b_,c_=ek[n]; dx+=a_; dy+=b_; rot+=c_
        k=KY[n].katman(t,X+dx,Yy+dy,o*q,rot=rot,yaw=yaw*c,pit=pit,agz=agz(n,i) if konus else 0,es=(es[0]*c,es[1]),sal=.7,goz=kirpma(t,kirp.get(n,())))
        if k is None: continue
        if bul>2: k=(k[0],k[1],cv2.blur(k[2],(bul|1,1)))
        golge(im,k,46,30,30,.30); bas(im,k,al)
    return im
def kanca(t,i):
    u=t/3.05; z=1.30+.05*u+.10*(1-eo(t/.32)); km=Kam(z,0,-20); im=zemin(DUVB,km,.8)
    tit=0
    if 2.40<t<2.75: tit=10*(1-(t-2.40)/.35)*math.sin(t*90)
    km.X+=tit; bk={'mert':((.0,.55,-.1),(.95,.9,.05),(1.7,.2,.0)),'zeynep':((0,-.25,.05),(1.05,.8,.0),(1.75,-.5,.1)),'ela':((0,.1,0),(.80,-.8,.05),(1.75,.35,0)),'burak':((0,-.3,0),(1.2,.55,.1),(1.9,-.2,0))}
    km2=Kam(1.0+.03*u,km.X,0); yakin(im,t,i,KAC,km2,bk,{},konus=False)
    for j,n in enumerate(('mert','zeynep','ela','burak')):
        x,y=YK[n][2],YY[n]; X,Yy,q=km2.nok(x,y); im=cizgiler(im,t-KAC[n],X,Yy,YONU[n],ser=j,boy=480,yay_=250); dumanla(im,DU,t-KAC[n]-.02,X,Yy+60,1.05,ser=j*3+1,sure=.85)
    TEZ.ciz(im,Kam(1.30+.04*u,km.X,62),1.0)
    im=pop(S['seri'],im,t+1,540,248,.94); im=pop(S['h1'],im,t+.30,540,366,.90,faz=0); im=pop(S['h2'],im,t-.62,540,503,.95,faz=1); s3=1.0
    x3=540+(9*math.sin(t*70)*max(0,1-(t-2.3)/.4) if t>2.3 else 0); im=pop(S['h3'],im,t-1.02,x3,650,.90*(1+.10*max(0,1-abs(t-2.42)/.16)),faz=2)
    return im
def takvimde(t,i):
    a=t-3.05; T5=5.50; v=eio((t-T5)/.62); e=eo(a/.95); im=zemin(DUVB,Kam(1.42+.10*a/3.95+.25*v,0,-140*v),.8)
    yaw=-30*(1-e)+3*math.sin(a*1.1); pit=9*(1-e)+1.5*math.sin(a*.9+1); kok=(.5,.802); o=(.60+.035*a/2.4)*(1-v)+1.02*v; x=540; y=(1330+36*(1-e))*(1-v)+1150*v
    k=YAK.katman(x,y,o,yaw=yaw,pit=pit,kok=kok); golge(im,k,26,44,34,.42); bas(im,k)
    if v>0: cv2.addWeighted(im,1-.50*v,np.full_like(im,(96,26,34)),.50*v,0,im)
    p=yay((t-T5-.10)/.45,1.6,1.6) if t>T5+.10 else 0; nb=.022*math.sin((t-T5)*2*math.pi*1.6)*v; ot=o*(150/ (880*.14/.1985))*1.02
    s=ot*(1+1.05*p+nb); kt=T31.katman(x,y-34*p,s,yaw=yaw*(1-.4*p)+7*p*math.sin(t*2.2),pit=pit-5*p,rot=2.4*p*math.sin(t*2.7)); 
    if p>0: 
        h=np.zeros((1,1)); r=int(210*(1+.10*math.sin((t-T5)*2*math.pi*1.6))*min(1,p)); q=np.zeros((r*2//4+40,r*2//4+40,4),np.uint8); c=q.shape[0]//2; cv2.circle(q,(c,c),r//4,(70,60,240,150),-1); q=cv2.GaussianBlur(q,(0,0),11); q=cv2.resize(q,None,fx=4,fy=4); q=premul(q); bas(im,(int(x-q.shape[1]/2),int(y-34*p-q.shape[0]/2),q),min(1,p)*.8)
    golge(im,kt,10+22*p,14+34*p,10+16*p,.30+.18*p); bas(im,kt)
    im=pop(S['s1a'],im,t-3.28,540,430,1.,faz=0,cik=T5+.02-3.28); im=pop(S['s1b'],im,t-5.62,540,520,1.06,faz=1.4); return im
def genis_kisi(im,t,i,km,cik=None,bk={},kirp={},sapka=False,ek=None,kim=SIRA2):
    for n in kim:
        o,x,y,c=GN[n]; es=(1.,1.); dy=0
        if cik is not None:
            u=t-cik[n]
            if u<0: continue
            s=yay(u/.42,1.55,1.25); dy=760*(1-s); w=max(0,1-u/.30); es=(1-.06*w,1+.09*w)
        if ek and n in ek: dy+=ek[n]
        X,Yy,q=km.nok(x,y,1.); yaw,pit=bakis(t,bk.get(n,())); g=kirpma(t,kirp.get(n,())); kw=dict(yaw=yaw*c,pit=pit,es=(es[0]*c,es[1]),sal=.9)
        a=agz(n,i); kw['egim']=1.2*math.sin(t*9)*(a>0); k=KG[n].katman(t,X,Yy+dy,o*q,agz=a,goz=g,**kw)
        golge(im,k,52,30,34,.30); bas(im,k)
        if sapka:
            v=t-SAPKA[n]
            if v>-.30:
                px,py,aci=KG[n].nokta(*TEPE[n+'-ana'],t,X,Yy+dy,o*q,**kw); w=(v+.30)/.30; dus=-620*(1-w)**1 if v<0 else -46*abs(math.sin(v*11))*math.exp(-v*7); r=(-24*(1-w) if v<0 else 7*math.sin(v*17)*math.exp(-v*5))+EGIM[n]; sq=(1,1) if v<0 else (1+.10*math.exp(-v*9)*math.cos(v*22),1-.14*math.exp(-v*9)*math.cos(v*22))
                bas(im,SAP[n].katman(px,py+dus,SO[n]*q,rot=aci+r,es=sq,kok=(.5,.93)))
    return im
EGIM={'mert':-6,'zeynep':-9,'ela':-12,'burak':9}; SO={'mert':.56,'zeynep':.56,'ela':.54,'burak':.56}
K0=[Konfeti(KON,84,5,patla=[(110,1500),(970,1500)]),Konfeti(KON,56,9,y0=-60)]
def soru(t,i):
    a=t-7.0; km=Kam(1.02+.05*eio(a/2.05),0,0); im=zemin(DUVT,km,.8); bk={'mert':((7.0,.2,0),(8.2,.7,-.05)),'zeynep':((7.0,0,0),(8.05,-.6,.05)),'ela':((7,0,0),(8.1,-.5,0)),'burak':((7,0,0),(8.25,-.7,.05))}
    genis_kisi(im,t,i,km,bk=bk,kirp={'mert':(7.5,8.75),'zeynep':(7.9,8.82),'ela':(7.3,8.7),'burak':(8.0,8.78)}); TEZ.ciz(im,km,1.05); return pop(S['n2'],im,t-7.16,540,1420,.98,kok=(.5,.5))
BAL={'b1':(9.33,10.22,392,452,.98),'b2':(10.12,11.20,500,640,1.0),'b3':(11.10,12.06,372,985,1.0),'b4':(12.06,14.12,690,560,1.12)}
def kacis(t,i):
    a=t-9.05; z=1.30; foc=[(9.05,0,0,1.0),(9.33,-70,-40,1.05),(10.08,-30,30,1.05),(11.06,70,20,1.05),(12.04,90,-30,1.08)]; X=Yk=0; Z=1.
    for (b,x,y,zz) in foc:
        if t>=b: q=eio((t-b)/.30); X+=(x-X)*q; Yk+=(y-Yk)*q; Z+=(zz-Z)*q
    im=zemin(DUVB,Kam(1.30+(Z-1)*.8,X,-20+Yk*.4),.8); km=Kam(Z,X,Yk)
    bk={'mert':((9.05,0,0),(9.12,.8,0),(9.35,-.2,.0)),'zeynep':((9.05,0,0),(9.18,-.7,0),(9.5,-.6,.05),(10.1,.3,-.05)),'ela':((9.05,0,0),(9.2,.6,0),(10.1,-.4,0),(11.05,-.9,-.1)),'burak':((9.05,0,0),(9.2,-.5,0),(10.4,-.7,0),(11.3,-.6,0),(12.0,.5,.05),(12.8,-.5,.1),(13.3,.7,.05))}
    v=eio((t-13.05)/1.45); ek={'burak':(430*v+6*math.sin(t*16)*(0<v<1),-10*abs(math.sin((t-13.05)*8))*(0<v<1),5*v)}
    bir=0
    if a<.30: bir=10*(1-a/.3)
    yakin(im,t,i,KAC2,km,bk,{'burak':(12.35,),'ela':(10.2,)},ek=ek)
    for j,n in enumerate(('mert','zeynep','ela')):
        x,y=YK[n][2],YY[n]; PX,PY,q=km.nok(x,y); im=cizgiler(im,t-KAC2[n],PX,PY,YONU[n],ser=j+7,yay_=260); dumanla(im,DU,t-KAC2[n]-.02,PX,PY+60,1.05,ser=j*5+2,sure=.95)
    TEZ.ciz(im,Kam(1.30+(Z-1)*1.1,X*1.1,62+Yk*1.1),1.0)
    for k,(b,c,x,y,o) in BAL.items(): im=pop(S[k],im,t-b,x-X*.6,y-Yk*.5,o,cik=c-b)
    return im
TOZ=None
def bos(t,i):
    a=t-14.6; km=Kam(1.0+.055*eio(a/3.1),0,0); im=zemin(DUVT,km,.8)
    if a<.8: dumanla(im,DU,a+.42,820,1130,.75,ser=4,sure=1.2)
    TEZ.ciz(im,km,1.05); v=t-KAV
    if v>0: s=yay(v/.40,1.5,1.5); X,Yy,q=km.nok(400,1512,1.05); k=KVN.katman(X,Yy+260*(1-min(1,s)),.60*q*s,rot=2.5*math.sin(v*14)*math.exp(-v*4),kok=(.5,.985)); golge(im,k,16,10,12,.35); bas(im,k)
    return pop(S['n4'],im,t-15.98,720,1180,.98)
CB={'c1':(17.93,18.66,600,520,1.0),'c2':(18.70,20.42,690,500,1.0),'c3':(20.50,21.40,440,520,1.0),'c4':(21.45,22.62,452,418,1.0)}
def donus(t,i):
    foc=[(17.7,95,10,1.24),(18.62,150,0,1.18),(20.38,-60,0,1.16),(21.25,-90,-10,1.14),(22.35,0,0,1.02)]; X,Yk,Z=95,10,1.24
    for (b,x,y,zz) in foc:
        if t>=b: q=eio((t-b)/.42); X+=(x-X)*q; Yk+=(y-Yk)*q; Z+=(zz-Z)*q
    km=Kam(Z,X,Yk); im=zemin(DUVT,km,.8); zp=lambda n:max(0,math.sin((t-22.75)*9))*34*(t>22.75)
    bk={'ela':((17.7,0,0),(18.75,.7,0),(20.6,-.7,0),(21.5,-.9,0),(22.4,0,-.15)),'burak':((18.5,-.6,0),(20.6,-.8,0),(22.4,-.2,-.1)),'zeynep':((20.3,.2,0),(21.4,-.7,0),(22.4,0,-.1)),'mert':((21.2,.3,0),(22.4,.4,-.15))}
    K0[1].ciz(im,t-22.9,on=False); genis_kisi(im,t,i,km,cik=CIK,bk=bk,kirp={'ela':(18.9,20.9,22.55),'burak':(19.9,21.8,22.6),'zeynep':(21.7,22.5)},sapka=True,ek={n:-zp(n)*(1 if j%2 else .7) for j,n in enumerate(SIRA2)}); TEZ.ciz(im,km,1.05)
    X0,Y0,q=km.nok(540,1512,1.05); v=t-(PASTA-.22)
    if v<.22: k=KVN.katman(km.nok(400,0,1.05)[0]+1000*ei(max(0,v)/.22),Y0,.60*q,rot=16*max(0,v)/.22,kok=(.5,.985)); golge(im,k,16,10,12,.35); bas(im,k)
    v=t-PASTA
    if v>0: s=yay(v/.42,1.5,1.4); k=PAS.katman(X0,Y0+14,.80*q*s,kok=(.5,.97),es=(1+.08*math.exp(-v*6)*math.cos(v*20),1-.08*math.exp(-v*6)*math.cos(v*20))); golge(im,k,14,12,14,.35); bas(im,k)
    for k,(b,c,x,y,o) in CB.items(): im=pop(S[k],im,t-b,x,y,o,cik=c-b)
    K0[0].ciz(im,t-KONF); return K0[1].ciz(im,t-22.9,on=True)
def grup(t,i,yazi=True,T0=23.3):
    a=t-23.3; v=eio((t-22.9)/.7) if t<26 else 1.; km=Kam(1.02-.06*v+.012*math.sin(a*.6),0,-120*v if t<26 else -165); im=zemin(DUVB,km,.8); K0[1].ciz(im,t-22.9,on=False); zp=lambda j:max(0,math.sin((t-22.75)*9+j*.5))*26*max(0,1-(t-22.75)/2.2)
    bk={'ela':((22.4,0,-.15),(24.0,.5,0),(27.2,-.6,0),(28.6,.1,-.1)),'burak':((22.4,-.2,-.1),(24.2,-.7,0),(27.6,.1,0)),'zeynep':((22.4,0,-.1),(24.1,.5,0),(27.0,.7,0),(28.4,-.1,-.1)),'mert':((22.4,.4,-.15),(24.0,.8,0),(27.3,.2,0))}
    genis_kisi(im,t,i,km,bk=bk,kirp={'ela':(23.8,26.8,28.9),'burak':(24.4,27.4,29.5),'zeynep':(23.6,27.1,29.2),'mert':(24.2,27.9,29.9)},sapka=True,ek={n:-zp(j) for j,n in enumerate(SIRA2)}); TEZ.ciz(im,km,1.05)
    X0,Y0,q=km.nok(540,1512,1.05); k=PAS.katman(X0,Y0+14,.80*q,kok=(.5,.97)); golge(im,k,14,12,14,.35); bas(im,k); K0[0].ciz(im,t-KONF); K0[1].ciz(im,t-22.9,on=True); return im
def etiketler(t,i):
    a=t-24.86; im=zemin(DUVB,Kam(1.62+.05*a,0,-120),.8); kok=(.5,.802); x,y=540,1130; yaw=-5+4*a; o=1.22+.05*a; k=YAK.katman(x,y,o,yaw=yaw,pit=3,kok=kok); golge(im,k,26,44,34,.42); bas(im,k); cv2.addWeighted(im,.52,np.full_like(im,(96,26,34)),.48,0,im)
    s=.66+.02*math.sin(t*3); kt=T31.katman(x,y-40,s,yaw=yaw*.6,pit=-2,rot=-2); golge(im,kt,34,50,26,.46); bas(im,kt)
    for j,(n,dx,dy,r) in enumerate((('t1',-232,-150,-7),('t2',236,-162,6),('t3',-228,104,5),('t4',234,96,-6))): im=pop(S[n],im,t-24.90-j*.17,x+dx,y+dy,1.02,rot=r,faz=j)
    return pop(S['g2'],im,t-24.86,540,520,1.02)
def kare(i):
    t=i/FPS; s=max(k for k in range(len(C)-1) if t>=C[k]-1e-6)
    if s==0: im=kanca(t,i)
    elif s==1: im=takvimde(t,i)
    elif s==2: im=soru(t,i)
    elif s==3: im=kacis(t,i)
    elif s==4: im=bos(t,i)
    elif s==5: im=donus(t,i)
    elif s==6: im=grup(t,i); im=pop(S['g1'],im,t-23.46,540,420,1.02)
    elif s==7: im=etiketler(t,i)
    else: im=grup(t,i); im=pop(S['k1'],im,t-26.48,540,402,.94); im=pop(S['k2'],im,t-28.7,540,1552,.9); im=logo(im,eo((t-29.0)/.35),1636)
    return gren(vinyet(im),i)
if __name__=='__main__': kosucu(kare,int(SON*FPS),sys.argv)
