# Kukla: konusan agiz, goz kirpma, 3B bas donusu, nefes (karakterlerin kendi gorsellerinden)
import cv2,numpy as np,math,sys,os
_b=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,next(p for p in(_b+'/../canlandir','/home/claude/nobetik-medya/tools/canlandir') if os.path.isdir(p)))
from motor import *
import agiz as _ag
AGIZ={ # x, dudak cizgisi (alt dudagin ust kenari), (cene x,y), azami acilma
 'ela-ana':([614,645,670,700,735,750,768,784,800,830,850],[950,956,955,949,943,942,940,934,921,905,887],(745,1097),60),
 'burak-ana':([476,500,530,560,590,620,650,670,688],[884,893,895,898,903,908,913,919,915],(610,1095),56),
 'zeynep-ana':([682,700,730,760,790,820,850,875,890,900],[752,760,765,764,760,755,742,722,705,690],(800,893),53),
 'mert-ana':([477,500,530,560,590,620,650,670,685,698],[712,729,736,742,748,755,765,776,780,778],(640,938),54),
 'zeynep-ifade2':([340,352,365,380,400,412,424,432],[402,401,398,394,392,389,388,386],(385,474),22),
 'mert-ifade2':([163,175,190,205,220,235,248,260],[411,419,421,425,431,438,444,445],(200,512),24),
 'ela-ifade1':([108,125,145,165,180,193],[684,690,693,694,694,691],(150,767),17),
 'burak-ifade1':([248,265,290,315,340,350,357],[698,705,713,719,726,727,723],(300,812),21),
}
UST={ # ust dudagin alt kenari (AGIZ ile ayni x noktalari); yazilmayan gorselde dudaklar kapalidir
 'ela-ana':[948,954,953,947,938,934,929,923,918,905,887],'burak-ana':[882,890,891,892,897,903,906,914,912],'zeynep-ana':[751,752,755,748,739,730,720,707,699,690],'mert-ana':[711,726,735,741,744,753,760,769,776,776],
 'zeynep-ifade2':[402,398,390,384,381,382,387,386],'mert-ifade2':[411,412,411,414,420,429,439,444],'burak-ifade1':[697,702,709,715,723,725,722]}
YAN={'zeynep-ana':(1.,.42)}        # dudak kosesinin buzulme payi (sol, sag); yanaga sac degen gorselde elle verilir
BAS={ # bas elipsi (cx,cy,rx,ry), burun (x,y)
 'ela-ana':(605,614,417,504,715,820),'burak-ana':(487,570,430,504,632,790),'zeynep-ana':(667,504,386,440,807,627),'mert-ana':(496,482,430,474,605,650),
 'zeynep-ifade2':(318,275,250,263,394,334),'mert-ifade2':(301,263,227,258,241,358),'ela-ifade1':(321,498,241,283,154,633),'burak-ifade1':(279,515,236,288,339,645)}
def konus(d,ad,a,A=None):
    """a 0-1: agzi acar, cene iner; BGRA kopya dondurur"""
    if a<=.01: return d
    X,L,(cx,cy),Hm=A or AGIZ[ad]; x0,x1=X[0],X[-1]; w=x1-x0; m=int(w*.42); X0,X1=max(0,x0-m),min(d.shape[1],x1+m); Y0,Y1=int(max(0,min(L)-int(w*.12))),min(d.shape[0],cy+int(w*.42))
    xs=np.arange(X0,X1,dtype=np.float32); yl=np.interp(xs,X,L).astype(np.float32); yl=cv2.GaussianBlur(yl.reshape(1,-1),(0,0),max(1,w*.012),borderType=cv2.BORDER_REPLICATE).ravel()
    s=np.clip((xs-x0)/w,0,1); P=np.maximum(np.sin(np.pi*s),0)**.62*(xs>x0)*(xs<x1); gap=a*Hm*P                     # dudak araligi
    ce=np.exp(-((xs-(.55*cx+.45*(x0+x1)/2))/(w*.62))**2)*a*Hm*.92                                      # cene kaymasi (genis)
    yy=np.arange(Y0,Y1,dtype=np.float32)[:,None]; kay=np.maximum(gap,0)[None]*0+0
    def kayma(y):   # kaynak y icin asagi kayma: dudakta gap, asagida cene, boyunda 0
        u=np.clip((y-yl)/np.maximum(cy-yl,1),0,1.6); k=np.clip(u/.35,0,1); k=k*k*(3-2*k); g=gap*(1-k)+ce*k; return g*(1-ss(.86,1.5,u))
    src=np.repeat(yy,len(xs),1)
    for _ in range(4): src=yy-kayma(np.maximum(src,yl))
    alt=yy>=yl+gap*.999; src=np.where(alt,src,yy); mx=np.repeat(xs[None],len(yy),0)
    R=cv2.remap(d,mx,src.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    # agiz ici
    t=np.clip((yy-yl)/np.maximum(gap,1e-3),0,1); ic=np.clip(yy-yl+.6,0,1)*np.clip(yl+gap-yy+.6,0,1)*(gap>.8)
    kol=np.stack([18+26*t,14+18*t,46+48*t],-1)                                                       # koyu bordo (BGR)
    dil=np.clip((t-.62)/.2,0,1)*np.clip(1-((s-.5)/.36)**2,0,1); dil=np.sqrt(np.maximum(dil,0))*np.clip((gap-.28*Hm)/(.2*Hm),0,1); kol=kol*(1-dil[...,None])+np.array([92,88,196.])*dil[...,None]
    dh=np.minimum(gap*.34,Hm*.20)*np.clip(1-((s-.5)/.43)**4,0,1); dis=(np.clip((yl+dh-yy)/1.6+.5,0,1)*np.clip((gap-.22*Hm)/(.18*Hm),0,1) if ad not in DISVAR else 0*ic); kol=kol*(1-dis[...,None])+np.array([214,224,232.])*(1-.10*t[...,None])*(1-.35*np.abs(2*s-1)[None,:,None]**3)*dis[...,None]
    R[...,:3]=R[...,:3]*(1-ic[...,None])+kol*ic[...,None]; R[...,3]=R[...,3]*(1-ic)+255*ic
    o=d.copy(); o[Y0:Y1,X0:X1]=np.clip(R,0,255).astype(np.uint8); return o
# ---------- Kukla: tek karakterin tum canli halleri (agiz, goz, bas donusu, nefes, sac, esneme) ve ekrana cizimi
BOYUN={'zeynep-ana':(770,1010),'ela-ana':(700,1200),'mert-ana':(560,1030),'burak-ana':(540,1180),'zeynep-ifade2':(330,540),'mert-ifade2':(250,560),'ela-ifade1':(285,800),'burak-ifade1':(270,800),'ela-ifade2':(330,640),'ela-ifade3':(330,640),'zeynep-ifade1':(330,820),'zeynep-ifade3':(250,660),'mert-ifade1':(290,800),'mert-ifade3':(640,500),'burak-ifade2':(330,560),'burak-ifade3':(560,520)}
OMUZ={'zeynep-ana':1130,'ela-ana':1320,'mert-ana':1120,'burak-ana':1290}
TEPE={'zeynep-ana':(650,205),'ela-ana':(600,262),'mert-ana':(520,175),'burak-ana':(560,222)}   # sapka yeri (basin ust ortasi)
DISVAR={'zeynep-ana','zeynep-ifade2','mert-ifade2'}                                          # ust disleri zaten gorunen gorseller
SACF={'zeynep':sac_zeynep,'ela':sac_ela,'burak':sac_erkek(540,620),'mert':sac_erkek(600,560)}
def yorgun_agiz(n,k):            # yorulunca agiz kosesi duser
    X,L,c,h=AGIZ[n+'-ana']; w=X[-1]-X[0]; return X,[l+_kay(_agizd(x,X,k),w*.20) for x,l in zip(X,L)],c,h
def _kay(d,s_):                   # yorgun() bukmesinde cizginin gercekte indigi yer: s=d*exp(-(s/s_)^2)
    s=d*.7
    for _ in range(40): s=.5*s+.5*d*float(np.exp(-(s/s_)**2))
    return s
def _agizd(x,X,k): p=np.clip((x-X[0])/(X[-1]-X[0]),0,1); q=4*(p-.5)**2; return k*(14.5*q-5.5*(1-q))
def yorgun(n,k,tohum=4):          # kademeli yorgunluk 0-3: goz kapagi, goz alti, solgunluk, dagilan sac, dusen agiz
    def f(d):
        if k<=0: return d
        d=d.copy(); H0,W0=d.shape[:2]
        if n+'-ana' in AGIZ:       # agiz
            X,L,(cx,cy),h=AGIZ[n+'-ana']; w=X[-1]-X[0]; x0,x1=int(X[0]-w*.4),int(X[-1]+w*.4); y0,y1=int(min(L)-w*.5),int(max(L)+w*.55); xs=np.arange(x0,x1,dtype=np.float32); yl=np.interp(xs,X,L); dy=_agizd(xs,X,k)*np.clip(np.minimum(xs-x0,x1-xs)/(w*.36),0,1); yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); g=np.exp(-((yy-yl[None])/(w*.20))**2); d[y0:y1,x0:x1]=cv2.remap(d,xx,(yy-dy[None]*g).astype(np.float32),cv2.INTER_LINEAR)
        d=kazanc(d,(1-.010*k,1-.022*k,1-.034*k),doy=1-.075*k)
        for X,T,B,C,h in GOZ[n]:   # goz alti
            x0,x1=X[0]-14,X[-1]+14; y0=int(min(B)-10); y1=int(max(B)+110); xs=np.arange(x0,x1,dtype=np.float32); yb=cv2.GaussianBlur(np.interp(xs,X,B).astype(np.float32).reshape(1,-1),(0,0),9,borderType=cv2.BORDER_REPLICATE).ravel(); yy=np.arange(y0,y1,dtype=np.float32)[:,None]; uc=np.sin(np.pi*np.clip((xs-x0)/(x1-x0),0,1))**.55; ol=(X[-1]-X[0])/150
            m=np.exp(-((yy-yb-(24+5*k)*ol)/((13+4*k)*ol))**2)*uc*np.clip((yy-yb-2)/6,0,1); c=np.exp(-((yy-yb-(42+7*k)*ol)/(2.6*ol))**2)*uc**2; r=d[y0:y1,x0:x1,:3].astype(np.float32); r*=1-m[...,None]*np.array([.085,.150,.115],np.float32)*k; r*=1-c[...,None]*np.array([.05,.075,.06],np.float32)*k; d[y0:y1,x0:x1,:3]=np.clip(r,0,255).astype(np.uint8)
        d=kirp(d,GOZ[n],(0,.20,.36,.50)[k])
        a=cv2.morphologyEx((d[...,3]>150).astype(np.uint8),cv2.MORPH_OPEN,np.ones((25,25),np.uint8)); K=max(cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0]; r=np.random.default_rng(tohum); bx,by=BAS[n+'-ana'][:2]; K=K[K[:,1]<by-30]
        for i in range((0,9,20,36)[k]):   # dagilan sac telleri
            x,y=K[int(r.integers(len(K)))]; v=np.array([x-bx,y-by],np.float32); v/=np.linalg.norm(v); t_=np.array([-v[1],v[0]])*r.choice([-1,1]); L_=r.uniform(60,120+42*k); p0=np.array([x,y])-v*26; p1=p0+v*L_*.7+t_*L_*.25; p2=p0+v*L_*.75+t_*L_*.95+np.array([0,L_*.30]); u=np.linspace(0,1,18)[:,None]; P=((1-u)**2*p0+2*u*(1-u)*p1+u*u*p2); q=r.uniform(0,1); c=(int(34+26*q),int(52+46*q),int(92+62*q))
            for j in range(17):
                kl=max(1,int(round(5.4*(1-j/19)))); A_,B_=tuple(int(z*16) for z in P[j]),tuple(int(z*16) for z in P[j+1]); q3=d[...,:3].copy() if False else None; cv2.line(d,A_,B_,(*c,255),kl,cv2.LINE_AA,4)
        return d
    return f
class Kukla:
    def __init__(s,ad,olc,kaz=(1,1,1),doy=1.,isikm=None,yuvarla=None,faz=0.,ek=(0,0,0),uzat=0,isle=None,agiz=None,yan=(0,0),dik=.45):
        """olc: ekrandaki en buyuk olcek (kaynak piksel -> ekran). Kaynak buna gore kucultulur."""
        s.ad=ad; n=ad.split('-')[0]; d=kesim(ad); d=d.copy(); d[...,3][d[...,3]<6]=0
        if isle: d=isle(d)
        us=np.where(d[1,:,3]>120)[0]                     # ust kenarda duz kesilmis sac: kubbe gibi yuvarla
        if len(us)>30:
            c0=(us[0]+us[-1])/2; hw=(us[-1]-us[0])/2+10; xs=np.arange(d.shape[1],dtype=np.float32); lim=3+min(34,hw*.34)*np.clip(np.abs(xs-c0)/hw,0,1.6)**2.2; yy=np.arange(80,dtype=np.float32)[:,None]; m=np.where(np.abs(xs-c0)[None]<hw*1.5,np.clip((yy-lim[None])/3+.5,0,1),1); d[:80,:,3]=(d[:80,:,3]*m).astype(np.uint8)
        s.hs=d.shape[0]; s.wo=d.shape[1]; s.ox=ox=int(yan[0])
        if max(yan)>0:                                   # yanda kesilmis omuzu/kolu yuvarlayarak tamamla
            def ek_(p,n):                                # p: kenar seridi, 0. sutun = kesik kenar. Kumas rengi temizlenir (stetoskop, kirisik tekrar etmez), ust kenarin isigi surer
                H0,m=p.shape[:2]; f3=p[...,:3].astype(np.float32); dol=p[...,3]>200; med=np.median(f3[dol],0) if dol.any() else np.zeros(3,np.float32); kum=dol&(np.abs(f3-med).max(-1)<46); dl=np.median(p[:,1:5,3],1)>60; kn=np.flatnonzero(np.diff(np.r_[0,dl.astype(np.int8),0])); om_=[(b,a) for a,b in zip(kn[::2],kn[1::2]) if b-a>=40 and b>=.85*H0]; tepe=int(max(om_)[1]) if om_ else (H0-1 if len(kn) else 0); ust=tepe+int(np.argmax(p[tepe:,2,3]>128)); ys=np.where(kum.sum(1)>3)[0]
                if len(ys)<8: ys=np.arange(H0); kol=f3[:,2]
                else: v=np.array([np.median(f3[y][kum[y]],0) for y in ys]); kol=np.stack([np.interp(np.arange(H0),ys,v[:,c]) for c in range(3)],1)
                kol=cv2.GaussianBlur(np.repeat(kol[:,None].astype(np.float32),3,1),(3,0),sigmaX=1,sigmaY=26)[:,1]
                g=np.clip((np.arange(H0)-ust-10)/22,0,1)[:,None]; ks=np.median(f3[:,1:7],1); kol=ks*(1-g)+kol*g                   # ustteki isik seridi kaynaktan
                j=np.arange(n,dtype=np.float32); f=dik*j+.9*n*(1-np.sqrt(np.clip(1-(j/n)**2,0,1)))*1.6+(j/n)**14*H0*.25; yy=np.arange(H0,dtype=np.float32)[:,None]; al=np.median(p[:,1:5,3],1); al[:tepe]=0                      # yalniz omuz uzar; kenara degen sac telleri uzamaz
                e=np.repeat(np.dstack([kol[:,None],al[:,None,None]]).astype(np.uint8),n,1); o=cv2.remap(e,np.repeat(j[None],H0,0),(yy-f[None]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0); o[...,:3]=(o[...,:3]*(1-.50*(j/n)**1.9)[None,:,None]).astype(np.uint8)
                G=min(m,44); w=((1-np.arange(G)/G)**1.4)[None,:,None]*g[:,None]*(p[:,:G,3:]>200); q=p[:,:G].copy(); q[...,:3]=(q[...,:3]*(1-w)+kol[:,None]*w).astype(np.uint8); return o,q                       # dikis izi kalmasin diye kaynakla kaynastir
            if yan[0]: L_,q=ek_(d[:,:60],yan[0]); d[:,:q.shape[1]]=q; L_=L_[:,::-1]
            else: L_=d[:,:0]
            if yan[1]: R_,q=ek_(d[:,::-1][:,:60],yan[1]); d[:,d.shape[1]-q.shape[1]:]=q[:,::-1]
            else: R_=d[:,:0]
            d=np.hstack([L_,d,R_])
        if uzat:                                         # govdeyi asagi uzat: kumas dikey akar, V yaka kapanir
            r0=cv2.GaussianBlur(d[-6:],(0,0),1.2)[2]; W0=d.shape[1]; c=r0.astype(np.int32); ten=(c[:,2]-c[:,0]>45)&(c[:,2]>120)&(c[:,3]>200); en=(0,0,0); i=0
            while i<W0:
                if ten[i]:
                    j=i
                    while j<W0 and ten[j]: j+=1
                    en=max(en,(j-i,i,j)); i=j
                else: i+=1
            xs=np.arange(W0,dtype=np.float32); mx=np.empty((uzat,W0),np.float32); L,a,b=en; q=(a+b)/2; a0,b0=a,b; hh=max(L/2,1)
            for k in range(uzat):
                f=max(0.,1-(k+1)/max(60,L*.9)) if L>2 else 1.
                if L<=2: mx[k]=xs; continue
                a=max(1,a0-12*(1-f)); b=min(W0-2,b0+12*(1-f))
                w=max(f*hh,.01) if f>.04 else 0; mx[k]=np.where(xs<q-w,xs*(a/(q-w)),np.where((xs>=q+w) if w==0 else (xs>q+w),b+(xs-q-w)*((W0-1-b)/(W0-1-q-w)),q+(xs-q)/max(f,.01)))
            e=cv2.remap(r0[None],mx,np.zeros_like(mx),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); al=np.repeat(r0[None,:,3],uzat,0); g=np.linspace(1,.70,uzat,dtype=np.float32)[:,None,None]; e=np.dstack([(e[...,:3]*g).astype(np.uint8),al]); d=np.vstack([d,e])
        if kaz!=(1,1,1) or doy!=1. or ek!=(0,0,0): d=kazanc(d,kaz,ekle=ek,doy=doy)
        if isikm: d=carp(d,isik(d.shape[0],d.shape[1],*isikm))
        if yuvarla:                                      # kesik omuz kenarini yumusat: (x0,x1,y0)
            for (x0,x1,y0) in yuvarla:
                xs=np.arange(d.shape[1],dtype=np.float32); q=np.clip((xs-x0)/(x1-x0),0,1); lim=y0+(1-np.sqrt(np.clip(1-(1-q)**2,0,1)))*abs(x1-x0)*1.25; yy=np.arange(d.shape[0],dtype=np.float32)[:,None]; m=np.clip((yy-lim[None])/3+.5,0,1); d[...,3]=(d[...,3]*np.where((yy>y0-5)&(xs[None]<max(x0,x1))&(xs[None]>=min(x0,x1)-1e6 if x0<x1 else xs[None]>-1),m,1)).astype(np.uint8)
        s.q=q=min(1.,olc*1.12); f=lambda v:premul(v if q>=.999 else cv2.resize(v,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)); s.b=f(d); s.h0,s.w0=d.shape[:2]; s.geo=None
        if ad in AGIZ:                                   # agiz: her karede harfe gore cizilir (agiz.py)
            _a=agiz or AGIZ[ad]; u_=UST.get(ad); u_=u_ and [u+(y-y0) for u,y,y0 in zip(u_,_a[1],AGIZ[ad][1])]; s.geo=_ag.geo(_a,u_,q,ox); s.ham=d if q>=.999 else cv2.resize(d,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)
            s.hamg={0:s.ham}
            if ad in YAN: s.geo['yan']=list(YAN[ad])
        s.goz=[None]*3
        def yama(v):
            v=f(v); e=np.abs(v.astype(np.int16)-s.b).max(-1)>1; ys=np.where(e.any(1))[0]; xs=np.where(e.any(0))[0]
            if len(ys)==0: return None
            y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1; return y0,y1,x0,x1,v[y0:y1,x0:x1].copy()
        if ad.endswith('ana'): 
            for i,b in ((1,.5),(2,1.)):
                kd=kirp(d,[([x+ox for x in g_[0]],*g_[1:]) for g_ in GOZ[n]],b); s.goz[i]=yama(kd)
                if s.geo: s.hamg[i]=kd if q>=.999 else cv2.resize(kd,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)      # agiz yamasi goze tasar: goz kirparken kapakli hali kullanilir
        s.boy=BOYUN.get(ad,(s.wo/2,s.h0*.6)); s.boy=(s.boy[0]+ox,s.boy[1]); s.om=OMUZ.get(ad,s.boy[1]+90); s.bas=BAS.get(ad); s.bas=s.bas and (s.bas[0]+ox,*s.bas[1:4],s.bas[4]+ox,s.bas[5]); s.faz=faz; s.sac=(lambda f_:(lambda u,v,t:f_(u-ox,v,t)))(SACF[n]) if ad.endswith('ana') else None; s.kk=s.b.copy(); s.son=None
        s.olcu=(s.boy[1]/1000.)
    def kaynak(s,goz,agz):
        p=_ag.seviye(agz) if (agz and s.geo) else None; k=(goz,p and tuple(round(v,3) for v in p))
        if k==(0,None): return s.b
        if k!=s.son:
            np.copyto(s.kk,s.b)
            if s.goz[goz] is not None: y0,y1,x0,x1,v=s.goz[goz]; s.kk[y0:y1,x0:x1]=v
            if p: y0,y1,x0,x1,v=_ag.ciz(s.hamg.get(goz,s.ham),s.geo,p); s.kk[y0:y1,x0:x1]=premul(v)
            s.son=k
        return s.kk
    def alan(s,u,v,t,yaw,pit,egim,nefes,sal,sac,bakis=0):  # hedefteki (u,v) icin kaynak kaymasi
        O=s.olcu; nef=math.sin(2*math.pi*t/3.7+s.faz)*nefes; g=ss(s.hs,s.om,v); dy=-6*O*nef*g; dx=(u-s.boy[0])*.0045*nef*np.exp(-((v-(s.om+s.hs)/2)/((s.hs-s.om)*.45))**2)
        th=math.radians(sal*(.75*math.sin(2*math.pi*t/5.3+s.faz*1.7)+.25*math.sin(2*math.pi*t/2.3+1+s.faz))+egim); wh=ss(s.boy[1]+70*O,s.boy[1]-170*O,v); rx,ry=u-s.boy[0],v-s.boy[1]
        dx=dx-ry*th*wh; dy=dy+rx*th*wh
        if s.bas and (yaw or pit):
            cx,cy,ax,ay,nx,ny=s.bas; r2=((u-cx)/(ax*1.12))**2+((v-cy)/(ay*1.10))**2; d=np.maximum(1-r2,0); d=d*(1.55-.55*d); b=.34*np.exp(-(((u-nx)/(ax*.30))**2+((v-ny)/(ay*.26))**2)); A=ax*.115
            dx=dx+yaw*A*(d+b); dy=dy+pit*A*(d+b)
        if s.sac and sac: a,b=s.sac(u,v,t); dx=dx+a*sac; dy=dy+b*sac
        return dx,dy
    def nokta(s,u,v,t,x,y,olc,rot=0,yaw=0,pit=0,egim=0,nefes=1,sal=.9,es=(1,1),kok=None,**_):   # kaynak noktasi -> ekran (x,y,aci)
        u=u+s.ox; dx,dy=s.alan(np.float32(u),np.float32(v),t,yaw,pit,egim,nefes,sal,0); ku,kv=(kok[0]+s.ox,kok[1]) if kok else (s.ox+s.wo/2,s.hs); a,b=(u+dx-ku)*olc*es[0],(v+dy-kv)*olc*es[1]; r=math.radians(rot); aci=rot+(1 if es[0]>0 else -1)*(sal*(.75*math.sin(2*math.pi*t/5.3+s.faz*1.7)+.25*math.sin(2*math.pi*t/2.3+1+s.faz))+egim)
        return x+a*math.cos(r)-b*math.sin(r),y+a*math.sin(r)+b*math.cos(r),aci
    def katman(s,t,x,y,olc,rot=0,yaw=0,pit=0,egim=0,goz=0,agz=0,nefes=1,sal=.9,sac=1,es=(1,1),kok=None,w=W,h=H):
        """(x,y): kok noktasinin (varsayilan alt orta) ekrandaki yeri. Doner: (x0,y0,premult BGRA)"""
        ku,kv=(kok[0]+s.ox,kok[1]) if kok else (s.ox+s.wo/2,s.hs); r=math.radians(rot); c,q=math.cos(r),math.sin(r); K=[((-ku)*olc*es[0],(-kv)*olc*es[1]),((s.w0-ku)*olc*es[0],(-kv)*olc*es[1]),((-ku)*olc*es[0],(s.h0-kv)*olc*es[1]),((s.w0-ku)*olc*es[0],(s.h0-kv)*olc*es[1])]
        X=[x+a*c-b*q for a,b in K]; Y=[y+a*q+b*c for a,b in K]; p=int(30*olc+14); x0,x1,y0,y1=int(max(0,min(X)-p)),int(min(w,max(X)+p)),int(max(0,min(Y)-p)),int(min(h,max(Y)+p))
        if x1-x0<4 or y1-y0<4: return None
        ww,hh=x1-x0,y1-y0; gX,gY=np.meshgrid(np.arange(0,ww+AD*2,AD,dtype=np.float32)+x0-x,np.arange(0,hh+AD*2,AD,dtype=np.float32)+y0-y); u=(gX*c+gY*q)/(olc*es[0])+ku; v=(-gX*q+gY*c)/(olc*es[1])+kv
        dx,dy=s.alan(u,v,t,yaw,pit,egim,nefes,sal,sac); k=s.q; mu=((u-dx)*k+(k-1)/2).astype(np.float32); mv=((v-dy)*k+(k-1)/2).astype(np.float32)
        return x0,y0,cv2.remap(s.kaynak(goz,agz),tam(mu,ww,hh),tam(mv,ww,hh),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
def bas(im,k,a=1.):               # katmani yerinde bas: k=(x0,y0,bgra)
    if k is None or a<=.004: return im
    x0,y0,d=k; H_,W_=im.shape[:2]; h,w=d.shape[:2]; X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W_,x0+w),min(H_,y0+h)
    if X1<=X0 or Y1<=Y0: return im
    d=d[Y0-y0:Y1-y0,X0-x0:X1-x0]
    if a<1: d=cv2.convertScaleAbs(d,alpha=a)
    r=im[Y0:Y1,X0:X1]; al=d[...,3]; im[Y0:Y1,X0:X1]=cv2.add(cv2.multiply(r,cv2.merge([255-al]*3),scale=1/255),d[...,:3]); return im
def golge(im,k,dx,dy,bul=26,guc=.42,renk=(70,20,28),bcm=1.):   # duvara/tezgaha dusen yumusak golge
    if k is None or guc<=0: return im
    x0,y0,d=k; q=.25; a=cv2.resize(d[...,3],None,fx=q,fy=q,interpolation=cv2.INTER_AREA); p=int(bul*q*2.5)+2; a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT); a=cv2.GaussianBlur(a,(0,0),bul*q); a=cv2.resize(a,None,fx=1/q,fy=1/q,interpolation=cv2.INTER_LINEAR); a=cv2.convertScaleAbs(a,alpha=guc)
    X=int(x0+dx-p/q); Y=int(y0+dy-p/q); g=np.empty(a.shape+(4,),np.uint8); a3=cv2.merge([a]*3); c=np.empty_like(a3); c[:]=renk; g[...,:3]=cv2.multiply(c,a3,scale=1/255); g[...,3]=a; return bas(im,(X,Y,g))
class Sprite:                      # 3D render edilmis esya/yazi
    def __init__(s,yol,olc=1.):
        d=premul(oku(yol)); 
        if olc!=1.: d=cv2.resize(d,None,fx=olc,fy=olc,interpolation=cv2.INTER_AREA if olc<1 else cv2.INTER_LINEAR)
        s.d=d; s.h,s.w=d.shape[:2]
    def katman(s,x,y,olc=1.,rot=0,es=(1,1),yaw=0.,pit=0.,kok=(.5,.5),bul=0):
        """merkez (x,y); yaw/pit: 3B donus izlenimi (perspektif, derece)"""
        w,h=s.w,s.h; ku,kv=kok[0]*w,kok[1]*h; P=np.float32([[-ku,-kv],[w-ku,-kv],[w-ku,h-kv],[-ku,h-kv]]); P[:,0]*=olc*es[0]; P[:,1]*=olc*es[1]
        if yaw or pit:
            D=max(w,h)*olc*2.6; a,b=math.radians(yaw),math.radians(pit); X=P[:,0]*math.cos(a); Z=P[:,0]*math.sin(a); Yv=P[:,1]*math.cos(b)-Z*0; Z=Z+P[:,1]*math.sin(b); m=D/(D+Z); P=np.stack([X*m,Yv*m],1).astype(np.float32)
        r=math.radians(rot); c,q=math.cos(r),math.sin(r); P=np.stack([P[:,0]*c-P[:,1]*q+x,P[:,0]*q+P[:,1]*c+y],1).astype(np.float32); x0,y0=int(math.floor(P[:,0].min()))-2,int(math.floor(P[:,1].min()))-2; x1,y1=int(math.ceil(P[:,0].max()))+2,int(math.ceil(P[:,1].max()))+2
        ww,hh=x1-x0,y1-y0
        if ww<3 or hh<3 or ww>4000 or hh>4000: return None
        S=np.float32([[0,0],[w,0],[w,h],[0,h]]); M=cv2.getPerspectiveTransform(S,P-np.float32([x0,y0])); o=cv2.warpPerspective(s.d,M,(ww,hh),flags=cv2.INTER_LINEAR if olc>.55 else cv2.INTER_AREA)
        if bul: o=cv2.blur(o,bul)
        return x0,y0,o
def eo(x): x=min(max(x,0),1); return 1-(1-x)**3
def ei(x): x=min(max(x,0),1); return x**3
def eio(x): x=min(max(x,0),1); return x*x*(3-2*x)
def yay(x,s=1.9,f=2.6):            # sicrayarak oturma (0->1)
    if x<=0: return 0.
    if x>=1.6: return 1.
    return 1-math.exp(-s*2.6*x)*math.cos(f*math.pi*x)
def agiz_izi(dosya,t0,sr=48000,fps=FPS,son=None): return _ag.iz(dosya,t0,fps)      # kare -> agiz.Deger (harf harf, kural 27)
if __name__=='__main__':
    r=[]
    for ad in AGIZ:
        d=kesim(ad); X,L,(cx,cy),h=AGIZ[ad]; w=X[-1]-X[0]; x0,x1,y0,y1=max(0,int(X[0]-w*1.1)),int(X[-1]+w*1.1),max(0,int(min(L)-w*2.0)),int(cy+w*.6); q=[]
        for a in (0,.35,.7,1.): v=konus(d,ad,a); al=v[...,3:]/255.; v=(v[...,:3]*al+np.array([216,86,106])*(1-al)).astype(np.uint8)[y0:y1,x0:x1]; q.append(cv2.resize(v,(300,int(300*v.shape[0]/v.shape[1])),interpolation=cv2.INTER_AREA)[:330])
        r.append(np.hstack(q))
    hh=[x.shape[0] for x in r]; S=[np.hstack([cv2.copyMakeBorder(r[i],0,330-r[i].shape[0],0,6,cv2.BORDER_CONSTANT),cv2.copyMakeBorder(r[i+1],0,330-r[i+1].shape[0],0,0,cv2.BORDER_CONSTANT)]) for i in range(0,8,2)]; cv2.imwrite('/tmp/konus.png',np.vstack(S))
