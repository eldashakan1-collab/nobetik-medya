# Reels kapağı (1080x1920 JPG): videodan ayrı, kanca başlıklı. python3 kapak.py <ad> <çıktı.jpg>   Yazılar: yazi3d.py kp/yazi.json kp/yazi
# Kurallar: yüz ve başlık y 240-1680 (profil ızgarası 3:4 kırpar); en fazla 7 kelime; beyaz + marka sarısı 3D yazı; karakterde beyaz kontur; 200 px'te okunmalı.
import sys; sys.path.insert(0,'/home/claude/b3d')
from kukla import *
W,H=1080,1920; KS='/home/claude/nobetik-medya/karakterler/kesim/'
hx=lambda s:tuple(int(s[i:i+2],16) for i in(5,3,1))
def isin(ic,dis,cx=540,cy=1080,n=22,guc=.10,faz=.0):          # ışın demetli zemin (marka renkleri)
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot(X-cx,(Y-cy)*.8)/1150; d=np.clip(d,0,1)[...,None]; z=np.float32(hx(ic))*(1-d)+np.float32(hx(dis))*d
    a=np.arctan2(Y-cy,X-cx)+faz; s=np.clip(np.sin(a*n)*9,-1,1)[...,None]*guc*np.clip(1.15-d,0,1); return np.clip(z*(1+s)+s*26,0,255).astype(np.uint8)
def yukle(ad,gen,cx,alt,rot=0,ayna=False,kaz=(1,1,1),kes=None):   # kesimi genişliğe göre büyüt, alt ortası (cx,alt)
    a=cv2.imread(KS+ad+'.webp',-1)
    if kes: a=a[:int(a.shape[0]*kes)]
    a=a[:,::-1] if ayna else a; o=gen/a.shape[1]; a=np.float32(a); a[...,:3]*=a[...,3:]/255; h,w=a.shape[:2]
    M=cv2.getRotationMatrix2D((w/2,h),rot,o); M[0,2]+=cx-w/2; M[1,2]+=alt-h; r=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderValue=0); r=np.clip(r,0,255)
    y=cv2.GaussianBlur(r[...,:3],(0,0),2.2); r[...,:3]=np.clip(r[...,:3]*1.55-y*.55,0,255)*np.float32(kaz); r[...,:3]=np.minimum(r[...,:3],r[...,3:]); return 0,0,r.astype(np.uint8)
def sil(k,x0=0,y0=None,x1=W,y1=H):
    d=k[2].copy(); m=np.zeros((H,W),np.uint8); m[(y0 or 0):y1,x0:x1]=1; return 0,0,d*m[...,None]
def kontur(im,k,kal=11,renk='#FFFFFF',g=.5):                    # gölge + çıkartma konturu + karakter
    golge(im,k,0,26,44,g,renk=(48,20,8)); a=k[2][...,3]; a=np.where(a>110,255,0).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41))); e=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*kal+1,)*2)); e=cv2.GaussianBlur(e,(0,0),1.6); hl=cv2.convertScaleAbs(cv2.GaussianBlur(e,(0,0),22),alpha=.55); e=cv2.max(e,hl)
    c=np.float32(hx(renk)); l=np.dstack([np.float32(e)*c[i]/255 for i in range(3)]+[np.float32(e)]).astype(np.uint8); bas(im,(k[0],k[1],l)); bas(im,k)
Yz=lambda n:Sprite('kp/yazi/'+n+'.png')
def yaz(im,n,x,y,o=1.,rot=0): k=Yz(n).katman(x,y,o,rot=rot); golge(im,k,0,16,20,.6,renk=(40,14,4)); bas(im,k)
def alt_koyu(im,y0=1500,renk='#0B1430',g=.85):
    m=(np.clip((np.arange(H)-y0)/(H-y0),0,1)**1.2*g)[:,None,None]; im[:]=(im*(1-m)+np.float32(hx(renk))*m).astype(np.uint8)
def a():
    im=isin('#3B82F6','#1E3A8A',cy=1150); 
    kontur(im,yukle('burak-ifade1',760,900,1990,rot=6)); kontur(im,yukle('mert-ifade2',800,205,2010,rot=-5,)); kontur(im,yukle('zeynep-ifade2',1040,555,2110),13)
    yaz(im,'sa',540,262); yaz(im,'a1',540,380,1.05,-3); yaz(im,'a2',540,690,.86,-3); return im
def b():
    im=isin('#2563EB','#0B1430',cy=1120); k=Kukla('ela-ana',1.35,isle=yorgun('ela',3),agiz=yorgun_agiz('ela',3)).katman(.3,590,2560,.86,goz=0); kontur(im,k,13)
    yaz(im,'sb',540,262); yaz(im,'b1',540,385,1.0,-2); yaz(im,'b2',540,590,1.0,-2)
    for j in range(10): n='tasB' if j==0 else 'tasK' if j==9 else 'tasS'; q=Sprite('e2/'+n+'.png').katman(540+(j-4.5)*103,1590+1.2*(j-4.5)**2,.52,rot=(j-4.5)*1.8); golge(im,q,0,14,14,.6); bas(im,q)
    return im
def c():
    sol=isin('#FBBF24','#F59E0B',cy=1150,guc=.08); sag=isin('#1E3A8A','#0B1430',cy=1150,guc=.05)
    kontur(sol,yukle('zeynep-ifade1',1120,470,2010)); kontur(sag,yukle('zeynep-ifade3',1060,620,1980,ayna=True,kaz=(.82,.60,.50)),13,'#93C5FD')
    X=np.arange(W)[None,:]; Y=np.arange(H)[:,None]; s=X-(540+(960-Y)*.10); m=np.clip(s+.5,0,1)[...,None]; im=(sol*(1-m)+sag*m).astype(np.uint8); l=np.clip(9-np.abs(s),0,1)[...,None]; im=(im*(1-l)+255*l).astype(np.uint8)
    yaz(im,'sc',540,262); yaz(im,'c1',540,385,1.0,-2); yaz(im,'c2',540,1535,.93,-2); return im
def d():
    z=oku('p3/kos-04.png')[...,:3]; z=cv2.resize(z,(W,H),interpolation=cv2.INTER_AREA); h=cv2.cvtColor(z,cv2.COLOR_BGR2HSV); h[...,0]=np.where((h[...,0]>110)&(h[...,0]<160),110,h[...,0]); z=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    im=np.zeros((H,W,3),np.float32); 
    for i in range(12): s=1+.014*i; im+=cv2.warpAffine(z,np.float32([[s,0,540*(1-s)],[0,s,900*(1-s)]]),(W,H))
    im=(im/12*1.08).clip(0,255).astype(np.uint8); kontur(im,yukle('mert-ifade2',1180,560,2010,rot=-7),13)
    k=Sprite('e2/saat-0324.png').katman(540,300,.78,rot=-2); golge(im,k,0,14,18,.6); bas(im,k); yaz(im,'d1',540,455,.86,-3); yaz(im,'d2',540,645,1.0,-3); return im
def e():
    im=isin('#3B82F6','#1E3A8A',cy=1150)
    kontur(im,yukle('mert-ifade1',640,175,1880,rot=-8)); kontur(im,yukle('zeynep-ifade2',940,790,2120,rot=4),13)
    q=Sprite('r4/yazi/not0.png').katman(800,1650,1.0,rot=-8,yaw=8); golge(im,q,0,20,24,.6); bas(im,q)
    yaz(im,'se',540,262); yaz(im,'e1',540,390,1.0,-3); yaz(im,'e2',540,590,1.0,-3); return im
def f():
    im=isin('#2563EB','#0B1430',cy=1120)
    kontur(im,yukle('zeynep-ifade2',720,905,1900,rot=8,ayna=True)); kontur(im,yukle('mert-ifade2',920,390,2140,rot=-5),13)
    q=Sprite('e2/pano.png').katman(840,1640,.9,rot=10,yaw=-8); golge(im,q,0,20,24,.6); bas(im,q)
    yaz(im,'sa',540,262); yaz(im,'f1',540,385,1.0,-3); yaz(im,'f2',540,640,.95,-3); return im
def g():
    im=isin('#3B82F6','#1E3A8A',cy=1150); k=Kukla('burak-ana',1.35,isle=yorgun('burak',3),agiz=yorgun_agiz('burak',3),yan=(150,0),dik=.30).katman(.3,560,2560,.86,goz=0); kontur(im,k,13)
    q=Sprite('e2/cay2.png').katman(870,1660,1.0,kok=(.5,.93)); golge(im,q,0,14,14,.6); bas(im,q)
    q=Sprite('r6/yazi/zil.png').katman(830,840,1.25,rot=10); golge(im,q,0,14,14,.6); bas(im,q)
    yaz(im,'sb',540,262); yaz(im,'g1',540,385,1.0,-3); yaz(im,'g2',540,570,1.0,-3); return im
def h():
    im=isin('#2563EB','#0B1430',cy=1120)
    kontur(im,yukle('mert-ifade2',1060,470,2120,rot=-5),13)
    q=Sprite('r7/e/telefon.png').katman(900,1640,.80,rot=14,yaw=-8); golge(im,q,0,20,24,.6); bas(im,q)
    yaz(im,'sa',540,262); yaz(im,'h1',540,385,1.0,-3); yaz(im,'h2',540,590,1.0,-3); return im
def i():
    im=isin('#3B82F6','#1E3A8A',cy=1150)
    kontur(im,yukle('burak-ifade2',1000,470,2110,rot=-4),13)
    q=Sprite('r4/yazi/not0.png').katman(820,1640,1.15,rot=-10,yaw=8); golge(im,q,0,20,24,.6); bas(im,q)
    yaz(im,'se',540,262); yaz(im,'i1',540,385,1.0,-3); yaz(im,'i2',540,590,1.0,-3); return im
def j():
    im=isin('#2563EB','#0B1430',cy=1120)
    kontur(im,yukle('ela-ifade1',1040,520,2120,rot=3),13)
    q=Sprite('e2/saat-0341.png').katman(800,1600,1.05,rot=-8); golge(im,q,0,20,24,.6); bas(im,q)
    yaz(im,'sb',540,262); yaz(im,'j1',540,385,1.0,-3); yaz(im,'j2',540,640,.95,-3); return im
def m():
    im=isin('#2563EB','#0B1430',cy=1120)
    kontur(im,yukle('burak-ifade3',1650,470,2000,rot=-3),13,'#93C5FD')
    q=Sprite('e2/cay2.png').katman(880,1760,.95,kok=(.5,.93)); golge(im,q,0,14,14,.6); bas(im,q)
    yaz(im,'sc',540,262); yaz(im,'m1',540,385,1.0,-2); yaz(im,'m2',540,590,1.0,-2); return im
def q():                                  # 17 Ocak (revize 28 Aralik): herkese yardim eder, peki ya ona?
    im=isin('#2563EB','#0B1430',cy=1120)
    kontur(im,yukle('burak-ifade3',1650,470,2000,rot=-3),13,'#93C5FD')
    for j,(n,r) in enumerate((('dosya1',-8),('dosya2',6),('dosya3',-3))): k=Sprite('e2/'+n+'.png').katman(860,1790-j*70,.62,rot=r); golge(im,k,0,14,14,.6); bas(im,k)
    yaz(im,'sc',540,262); yaz(im,'m3',540,385,1.0,-2); yaz(im,'m4',540,590,1.0,-2); return im
def n():
    im=isin('#3B82F6','#1E3A8A',cy=1150)
    kontur(im,yukle('zeynep-ifade2',1250,520,2160,rot=-4),13)
    for (d,x,y,r) in (('dosya1',830,1700,-8),('dosya2',850,1630,6),('dosya3',830,1560,-4)): q=Sprite('e2/'+d+'.png').katman(x,y,.8,rot=r); golge(im,q,0,14,14,.6); bas(im,q)
    yaz(im,'sb',540,262); yaz(im,'n1',540,385,1.0,-3); yaz(im,'n2',540,640,.95,-3); return im
def o():
    im=isin('#2563EB','#0B1430',cy=1120)
    kontur(im,yukle('mert-ifade1',1150,500,2230,rot=-4),13)
    q=Sprite('e2/pano.png').katman(850,1660,.95,rot=10,yaw=-8); golge(im,q,0,20,24,.6); bas(im,q)
    yaz(im,'sa',540,262); yaz(im,'o1',540,385,1.0,-3); yaz(im,'o2',540,640,.95,-3); return im
def p():
    im=isin('#3B82F6','#1E3A8A',cy=1150)
    kontur(im,yukle('zeynep-ifade2',1180,560,2150,rot=-4),13)
    q=Sprite('r4/yazi/not0.png').katman(830,1650,1.15,rot=-10,yaw=8); golge(im,q,0,20,24,.6); bas(im,q)
    yaz(im,'se',540,262); yaz(im,'p1',540,385,1.0,-3); yaz(im,'p2',540,590,1.0,-3); return im
if __name__=='__main__': cv2.imwrite(sys.argv[2],globals()[sys.argv[1]](),[1,93])
