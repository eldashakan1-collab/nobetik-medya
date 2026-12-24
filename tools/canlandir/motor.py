"""2.5B canlandirma motoru (22 Aralik 2026): karakterlerin kendi gorsellerinden nefes, bas salinimi, sac hareketi, goz kirpma,
isik acma/kapama, derinlik ve kamera hareketi. Kling kredisi gerekmez. Ornek: reels/kaynak/kimse-gormeden-1/film.py
Kaynaklar: karakterler/kesim/<ad>.webp (saydam), karakterler/arkaplan/<ad>.jpg, karakterler/<ad>.jpg + karakterler/maske/<ad>.png (sahne).
"""
import cv2,numpy as np,sys,math,subprocess
W,H=1080,1920; FPS=30
import os
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'; KR=REPO+'karakterler/'
cv2.setNumThreads(2)
TINT={'ela':(255,217,199),'burak':(222,196,184),'zeynep':(208,198,249),'mert':(220,227,181)}   # BGR acik
DERIN={'ela':(138,58,30),'burak':(77,31,15),'zeynep':(58,29,127),'mert':(74,79,15)}             # BGR koyu
def oku(p):
    if p.endswith('.png') and not os.path.exists(p) and os.path.exists(p[:-4]+'.webp'): p=p[:-4]+'.webp'
    d=cv2.imread(p,-1); assert d is not None,p; return d
def kesim(ad): return oku(KR+f'kesim/{ad}.webp')
def arkaplan(n): return oku(KR+f'arkaplan/{n}.jpg')
def sahne(ad): return np.dstack([oku(KR+ad+'.jpg'),oku(KR+f'maske/{ad}.png')])
def premul(d):
    a=d[...,3:].astype(np.uint16); return np.dstack([(d[...,:3].astype(np.uint16)*a//255).astype(np.uint8),d[...,3]])
def kazanc(d,g,ekle=(0,0,0),doy=1.0):   # renk kazanci (BGR) + doygunluk
    f=d[...,:3].astype(np.float32)
    if doy!=1: l=f@np.array([.114,.587,.299],np.float32); f=l[...,None]+(f-l[...,None])*doy
    f=np.clip(f*np.array(g,np.float32)+np.array(ekle,np.float32),0,255).astype(np.uint8)
    return np.dstack([f,d[...,3]]) if d.shape[2]==4 else f
def isik(h,w,cx,cy,rx,ry,alt,ust):     # yumusak isik havuzu carpani
    y,x=np.mgrid[0:h:4,0:w:4].astype(np.float32); r=np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2); m=np.clip(1-r,0,1); m=m*m*(3-2*m)
    return cv2.resize(alt+(ust-alt)*m,(w,h),interpolation=cv2.INTER_LINEAR)
def carp(d,m):
    f=np.clip(d[...,:3].astype(np.float32)*m[...,None],0,255).astype(np.uint8); return np.dstack([f,d[...,3]]) if d.shape[2]==4 else f
def gec(y0,y1,renk,ust=1.0):            # alttan yukari sonen renk (BGRA premult, float maske)
    yy=np.arange(H,dtype=np.float32); a=np.clip((yy-y0)/(y1-y0),0,1); a=a*a*(3-2*a)*ust
    a=np.repeat(a[:,None],W,1); return a
def karistir(im,a,renk):               # im uint8, a float32 0-1, renk BGR
    a8=(a*255).astype(np.uint8); a3=cv2.merge([a8]*3); c=np.empty_like(im); c[:]=renk
    return cv2.add(cv2.multiply(im,255-a3,scale=1/255),cv2.multiply(c,a3,scale=1/255))
def ustune(im,k):                      # k: premult BGRA, tam kare
    a=k[...,3]; ia=cv2.merge([255-a]*3); return cv2.add(cv2.multiply(im,ia,scale=1/255),k[...,:3])
def yerlestir(src,s,x,y,w=W,h=H,rot=0,piv=(0,0)):
    c,sn=math.cos(math.radians(rot))*s,math.sin(math.radians(rot))*s
    px,py=piv; M=np.float32([[c,-sn,x+px*s-c*px+sn*py],[sn,c,y+py*s-sn*px-c*py]])
    return cv2.warpAffine(src,M,(w,h),flags=cv2.INTER_LINEAR if s>.75 else cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
# ---------- canli karakter
GOZ={ # x, ust kenar, alt kenar, kapak kivrimi ; h: kirpik bandi
 'ela':[([455,475,500,530,560,590,610,625],[765,738,722,710,708,725,748,770],[785,797,802,800,792,783,776,771],[735,702,682,672,676,696,726,758],20),
        ([757,765,780,800,820,845,865,880,892],[722,695,665,648,643,648,662,690,706],[731,739,740,737,732,730,722,712,707],[690,664,632,612,604,606,618,646,680],20)],
 'burak':[([403,415,435,460,490,515,535,546],[612,604,592,587,590,600,615,640],[614,626,641,648,650,650,649,647],[600,590,577,571,574,583,596,622],9),
          ([667,680,700,720,740,757,768,777],[648,630,626,625,630,640,655,663],[660,672,682,687,687,685,672,664],[632,614,608,607,611,620,634,650],9)],
 'zeynep':[([530,545,560,580,600,625,645,665,682],[602,570,553,542,538,540,548,572,595],[612,628,634,635,632,625,618,608,598],[562,530,514,503,499,503,518,548,582],22),
           ([797,805,820,840,855,875,888,897],[508,486,475,466,467,480,500,521],[530,549,563,562,558,550,540,524],[474,454,440,431,431,441,462,492],20)],
 'mert':[([429,445,465,490,515,535,550,561],[501,487,478,474,479,490,508,536],[504,517,527,530,533,538,540,540],[486,470,460,455,459,469,488,518],9),
         ([676,685,700,715,735,750,762,769],[562,545,537,537,545,555,575,591],[568,577,586,591,596,599,598,593],[546,530,521,520,526,536,553,574],9)],
}
def kirp(d,gozler,b,kadin=None):
    if b<=0: return d
    d=d.copy(); kadin=gozler[0][4]>12 if kadin is None else kadin
    for gi,(X,T,B,C,h) in enumerate(gozler):
        x0,x1=X[0]-6,X[-1]+6; y0,y1=min(C)-26,max(B)+16; xs=np.arange(x0,x1+1)
        ip=lambda V:cv2.GaussianBlur(np.interp(xs,X,V).astype(np.float32).reshape(1,-1),(17,1),0,borderType=cv2.BORDER_REPLICATE).ravel()
        t,bb,c=ip(T),ip(B),ip(C); L=t+b*(bb-t); c=np.minimum(c,L)
        roi=d[y0:y1,x0:x1+1,:3].astype(np.float32); yy=np.arange(y0,y1,dtype=np.float32)[:,None]
        # kapak rengi: kivrimin hemen ustundeki ten
        ust=np.stack([np.median([roi[np.clip((c-y0-k).astype(int),0,roi.shape[0]-1),np.arange(len(xs))] for k in (5,8,11,14)],axis=0)[:,i] for i in range(3)],-1)
        med=np.median(ust,axis=0); ust=np.where(np.abs(ust-med).sum(-1,keepdims=True)>70,med,ust); ust=cv2.GaussianBlur(ust[None],(61,1),0,borderType=cv2.BORDER_REPLICATE)[0]
        v=np.clip((yy-c)/np.maximum(L-c,1),0,1); golge=(1-.13*np.exp(-((yy-c)/7)**2)-.10*v**2+.05*np.sin(np.pi*v))
        renk=ust[None]*golge[...,None]
        uc=np.clip(np.minimum(xs-X[0]+3,X[-1]+3-xs)/7,0,1)[None]
        al=np.clip((yy-c+3)/6,0,1)*np.clip(L-yy+.5,0,1)*uc
        roi=roi*(1-al[...,None])+renk*al[...,None]
        # kirpik cizgisi: dis kosede kalin
        dis=(X[-1]-xs)/(X[-1]-X[0]) if gi==0 else (xs-X[0])/(X[-1]-X[0]); dis=np.clip(dis,0,1)
        kal=((5+11*dis**1.2) if kadin else (4+3.4*dis))*np.clip(np.minimum(xs-X[0]+6,X[-1]+6-xs)/16,.12,1)
        k=np.clip(kal/2-np.abs(yy-(L-kal*.30))+.6,0,1)
        roi=roi*(1-k[...,None])+np.array((26,18,24),np.float32)*k[...,None]
        d[y0:y1,x0:x1+1,:3]=np.clip(roi,0,255).astype(np.uint8)
    return d
AD=8
gx,gy=np.meshgrid(np.arange(0,W+AD*2,AD,dtype=np.float32),np.arange(0,H+AD*2,AD,dtype=np.float32))
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def tam(m,w=W,h=H):
    k=cv2.resize(m,(m.shape[1]*AD,m.shape[0]*AD),interpolation=cv2.INTER_LINEAR); o=AD//2; return k[o:o+h,o:o+w]
class Kisi:
    """src: premult BGRA; boyun=(x,y) mafsal; omuz: nefes agirligi baslangici; alt: sabit alt; sac: fonksiyon(u,v,t)->(dx,dy)"""
    def __init__(s,src,boyun,omuz,alt,nefes=5,sal=.9,per=(3.6,5.3),faz=0,sac=None,ilk=None): s.src=src;s.b=boyun;s.o=omuz;s.alt=alt;s.n=nefes;s.sal=sal;s.per=per;s.faz=faz;s.sac=sac;s.ilk=ilk
    def ciz(s,t,olc,x0,y0,z=1.,cx=540,cy=800,src=None,ek=None,w=W,h=H,sarsi=0.):
        X=gx[:h//AD+2,:w//AD+2];Y=gy[:h//AD+2,:w//AD+2]
        u=((X-cx)/z+cx-x0)/olc; v=((Y-cy)/z+cy-y0)/olc
        nef=math.sin(2*math.pi*(t/s.per[0])+s.faz); g=ss(s.alt,s.o,v); dy=-s.n*nef*g-sarsi*g; dx=(u-s.b[0])*.0045*nef*np.exp(-((v-(s.o+s.alt)/2)/((s.alt-s.o)*.45))**2)
        th=math.radians(s.sal*(math.sin(2*math.pi*t/s.per[1]+s.faz*1.7)*.75+.25*math.sin(2*math.pi*t/2.3+1+s.faz))); wh=ss(s.b[1]+70,s.b[1]-170,v)
        rx,ry=u-s.b[0],v-s.b[1]; dx=dx-ry*th*wh; dy=dy+rx*th*wh
        if s.sac: a,b=s.sac(u,v,t); dx=dx+a; dy=dy+b
        return cv2.remap(src if src is not None else s.src,tam((u-dx).astype(np.float32),w,h),tam((v-dy).astype(np.float32),w,h),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
def sac_zeynep(u,v,t): w=np.clip((470-u)/420,0,1)*ss(250,1100,v)*(v<1600); return 13*np.sin(2*math.pi*t/2.5-v/330)*w,3*np.cos(2*math.pi*t/2.5-v/330)*w
def sac_ela(u,v,t):
    r=np.sqrt(((u-690)/1.0)**2+((v-640)/1.15)**2); w=ss(330,560,r)*(v<1360); return 5.5*np.sin(2*math.pi*t/2.2+v/170+u/400)*w,2.5*np.cos(2*math.pi*t/2.6+u/190)*w
def sac_erkek(cx,cy,R=360):
    def f(u,v,t): r=np.sqrt((u-cx)**2+(v-cy)**2); w=ss(R,R+230,r)*(v<cy+80); return 3.6*np.sin(2*math.pi*t/2.4+u/150)*w,2.2*np.cos(2*math.pi*t/2.8+u/130)*w
    return f
# ---------- isik ve zemin
def aydinlik_bg(n):
    b=arkaplan(n); t=np.empty_like(b); t[:]=TINT[n]; b=cv2.addWeighted(b,.55,t,.52,0)
    return carp(b,isik(b.shape[0],b.shape[1],b.shape[1]*.62,760,900,1150,.80,1.16))
def karanlik_bg(n,cx=.5,cy=800):
    b=arkaplan(n); b=kazanc(b,(.46,.30,.21),doy=.5); return carp(b,isik(b.shape[0],b.shape[1],b.shape[1]*cx,cy,900,1100,.42,1.35))
def kar_kesim(ad,isikm=None,g=(.86,.62,.50),doy=.72):
    d=kesim(ad); d=kazanc(d,g,doy=doy)
    if isikm: d=carp(d,isik(d.shape[0],d.shape[1],*isikm))
    return premul(d)
def sahne_ayir(ad):      # sahneyi kisi + arka plan olarak ayir
    d=sahne(ad); im=d[...,:3]; m=d[...,3].astype(np.float32)/255
    M=cv2.GaussianBlur(cv2.dilate((m>.05).astype(np.uint8),np.ones((25,25),np.uint8)).astype(np.float32),(0,0),4)
    k=.5; s=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype(np.float32); w=(1-cv2.resize(M,(s.shape[1],s.shape[0])))[...,None]
    A=np.zeros_like(s);B=np.zeros_like(w)
    for g in (6,18,60,150):
        b=cv2.GaussianBlur(s*w,(0,0),g); bw=cv2.GaussianBlur(w,(0,0),g)[...,None]; q=np.clip(bw*5,0,1)*(1-np.clip(B,0,1)); A+=b/(bw+1e-4)*q; B+=q
    F=cv2.resize(A/(B+1e-4),(im.shape[1],im.shape[0])); bg=np.clip(im*(1-M[...,None])+F*M[...,None],0,255).astype(np.uint8); return bg,d
