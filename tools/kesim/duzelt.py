# Karakter kesimlerini temizler: kunye panelinin tonu, ikonlar, omuz siniri ve sac kenari rengi
import cv2,numpy as np,glob,os
P='par/';O='kes/';os.makedirs(O,exist_ok=True)
def fuzyon(im,a,r):
    k=(r,r);A=a[...,None]
    ba=cv2.blur(a,k)[...,None]
    F=cv2.blur(im*A,k)/(ba+1e-5); B=cv2.blur(im*(1-A),k)/((1-ba)+1e-5)
    return np.clip(F+A*(im-A*F-(1-A)*B),0,1)
def temizle(im,a):
    f=im.astype(np.float32)/255
    F=fuzyon(f,a,90); F=fuzyon(F*0+F,a,6) if False else F
    # ic bolgede orijinal, kenarda tahmini on plan
    w=np.clip((a-.90)/.10,0,1)[...,None]
    return (f*w+F*(1-w))
def yuv(x0,y0,x1,y1,r,h,w):
    m=np.zeros((h,w),np.uint8)
    cv2.rectangle(m,(x0+r,y0),(x1,y1),255,-1); cv2.rectangle(m,(x0,y0),(x0+r,y1-r),255,-1); cv2.circle(m,(x0+r,y1-r),r,255,-1); return m
# panel siniri: sol kenar ve alt kenari omuz icinde kontrasttan bul
def panel_bul(g,ic):
    en=(0,)
    for x in range(1080,1145,2):
        s=ic[1420:1760,x-8:x+8].all(axis=1)
        if s.sum()<60: continue
        d=(g[1420:1760,x+3:x+9].mean(axis=1)-g[1420:1760,x-9:x-3].mean(axis=1))[s]
        v=abs(np.median(d)); 
        if v>en[0]: en=(v,x)
    return en
omuz={ # omuz ve kol dis siniri (x4 koordinat)
 'ela':[(1118,1335),(1160,1362),(1200,1400),(1226,1445),(1240,1500),(1249,1550),(1255,1600),(1262,1650),(1270,1700),(1279,1750),(1289,1800),(1299,1850),(1310,1900)],
 'zeynep':[(1163,1557),(1171,1600),(1186,1650),(1194,1692),(1191,1706),(1174,1726),(1150,1748),(1126,1770)],
 'burak':[(1024,1465),(1052,1500),(1074,1535),(1096,1572),(1114,1610),(1141,1690),(1166,1770),(1196,1850),(1232,1905)],
 'mert':[(1056,1398),(1080,1450),(1101,1500),(1115,1550),(1132,1600),(1152,1650),(1172,1700),(1191,1750),(1211,1800),(1231,1850),(1260,1904)],
}
PAN={'ela':(1132,1844,72),'burak':(1089,1852,72),'zeynep':(1134,1840,72),'mert':(1097,1854,72)}
ikon={'ela':[(1168,1405,1254,1494),(1170,1598,1256,1680)],'zeynep':[(1156,1578,1246,1664)],'mert':[(1132,1606,1232,1704)],'burak':[(1126,1605,1228,1702)]}
if __name__=='__main__':
    for n in ('ela','burak','zeynep','mert'):
        d=cv2.imread(P+n+'-ana.png',-1); im=d[...,:3].copy(); a=d[...,3].astype(np.float32)/255; h,w=a.shape
        if n in omuz:
            pts=omuz[n]; ys=np.array([p[1] for p in pts]);xs=np.array([p[0] for p in pts])
            yy=np.arange(ys[0],ys[-1]+1); xx=np.interp(yy,ys,xs); 
            k=cv2.GaussianBlur(xx.astype(np.float32).reshape(-1,1),(1,31),0,borderType=cv2.BORDER_REPLICATE).ravel()
            for y,x in zip(yy,k):
                X=np.arange(w,dtype=np.float32); e=np.clip((x-X)/2.4+.5,0,1)
                sol=int(x)-150
                a[y,sol:]=np.where(X[sol:]<x-3,np.maximum(a[y,sol:],1.0),e[sol:]) if n!='zeynep' else np.where(X[sol:]<x-3,np.maximum(a[y,sol:],(X[sol:]>1120)*1.0),e[sol:])
        for (x0,y0,x1,y1) in ikon[n]:
            sub=im[y0:y1,x0:x1].astype(np.int32); sari=((sub[...,2]-sub[...,0])>28)&(sub[...,2]>120) if n!='zeynep' else ((sub[...,1]>105)&(sub[...,2]>150))
            m=cv2.dilate((sari*255).astype(np.uint8),np.ones((11,11),np.uint8))
            m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8))
            M=np.zeros((h,w),np.uint8); M[y0:y1,x0:x1]=m
            im=cv2.inpaint(im,M,9,cv2.INPAINT_TELEA)
        # panelin tonunu kumastan geri al: sinirin iki yanindaki ayni kumasi esitle
        x0,y1,r=PAN[n]; ic=(a>.985)&(np.arange(w)[None,:]>1000)
        if n=='mert': ic&=~((np.arange(w)[None,:]<1010))
        g=cv2.GaussianBlur(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(5,5),0).astype(np.float32)
        def kontur(x0,y1,r):
            p=[(x0,y,-1,0) for y in range(1380,y1-r,4)]
            p+=[(x0+r-r*np.cos(t),y1-r+r*np.sin(t),-np.cos(t),np.sin(t)) for t in np.linspace(0,np.pi/2,24)]
            p+=[(x,y1,0,1) for x in range(x0+r,1300,4)]
            return np.array(p,np.float32)
        def orn(I,K,d):
            X=np.clip((K[:,0]+K[:,2]*d).round().astype(int),0,w-1);Y=np.clip((K[:,1]+K[:,3]*d).round().astype(int),0,h-1); return I[Y,X],ic[Y,X]
        en=(-1,None)
        for xx in range(x0-14,x0+15,2):
            for yy in range(y1-10,y1+11,2):
                for rr in (r-16,r-8,r,r+8,r+16):
                    K=kontur(xx,yy,rr); di,oi=orn(g,K,-5); do,oo=orn(g,K,5); o=oi&oo
                    if o.sum()<30: continue
                    v=np.median(di[o]-do[o])+.5*np.mean(di[o]-do[o])
                    if v>en[0]: en=(v,(xx,yy,rr))
        x0,y1,r=en[1]; K=kontur(x0,y1,r); B=cv2.GaussianBlur(im,(9,9),0).astype(np.float32); KK=[]
        for c in range(3):
            I=[];D=[]
            for q in (9,13):
                di,oi=orn(B[...,c],K,-q); do,oo=orn(B[...,c],K,q); o=oi&oo; I+=list(di[o]);D+=list(do[o])
            I=np.array(I);D=np.array(D); k,cst=np.polyfit(I,D,1); k=float(np.clip(k,1.0,1.7)); cst=float(np.median(D-k*I)); KK.append((round(k,2),round(cst,1)))
        M=np.zeros((h,w),np.uint8); cv2.rectangle(M,(x0+r,0),(w,y1),255,-1); cv2.rectangle(M,(x0,0),(x0+r+1,y1-r),255,-1); cv2.circle(M,(x0+r,y1-r),r,255,-1)
        M=cv2.GaussianBlur(M,(7,7),0).astype(np.float32)/255*(np.arange(h)[:,None]>1240)
        if n=='zeynep': M*=(np.arange(h)[:,None]>1560)
        f=im.astype(np.float32); t=np.stack([f[...,c]*KK[c][0]+KK[c][1] for c in range(3)],-1); im=np.clip(f*(1-M[...,None])+t*M[...,None],0,255).astype(np.uint8)
        print(n,en,KK)
        S=np.zeros((h,w),np.uint8); cv2.polylines(S,[K[:,:2].round().astype(np.int32).reshape(-1,1,2)],False,255,9); S[~ic]=0
        if n in('mert','burak'): im=cv2.inpaint(im,S,7,cv2.INPAINT_TELEA)
        a2=np.clip((a-.10)/.82,0,1); F=temizle(im,a2)
        cv2.imwrite(O+n+'-ana.png',np.dstack([(F*255).astype(np.uint8),(a2*255).astype(np.uint8)]),[cv2.IMWRITE_PNG_COMPRESSION,2])
    for p in sorted(glob.glob(P+'*-ifade*.png')):
        d=cv2.imread(p,-1); a=d[...,3].astype(np.float32)/255; a2=np.clip((a-.16)/.74,0,1); F=temizle(d[...,:3],a2)
        cv2.imwrite(O+os.path.basename(p),np.dstack([(F*255).astype(np.uint8),(a2*255).astype(np.uint8)]),[cv2.IMWRITE_PNG_COMPRESSION,2])
