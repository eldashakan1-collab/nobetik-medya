# Film ortak parcalari: kamera, katman, duman, konfeti, hiz cizgisi, gren, logo, kosucu
import os,sys,subprocess,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kukla import *
class Kam:
    def __init__(s,z=1.,X=0.,Y=0.,rot=0.): s.z,s.X,s.Y,s.rot=z,X,Y,rot
    def nok(s,x,y,k=1.): q=1+(s.z-1)*k; return 540+q*(x-540)-s.X*k,960+q*(y-960)-s.Y*k,q
def plaka(yol,bul=0,kaz=None):
    d=oku(yol); 
    if d.shape[2]==4: d=premul(d)
    if kaz is not None: d=np.dstack([cv2.convertScaleAbs(d[...,i],alpha=kaz[i]) for i in range(3)]+([d[...,3]] if d.shape[2]==4 else []))
    if bul: d=cv2.GaussianBlur(cv2.resize(d,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),(0,0),bul/2); d=cv2.resize(d,None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR)
    return d
def _M(d,km,k): q=1+(km.z-1)*k; w,h=d.shape[1],d.shape[0]; return np.float32([[q,0,540-q*w/2-km.X*k],[0,q,960-q*h/2-km.Y*k]])
def zemin(d,km,k=.8): return cv2.warpAffine(d,_M(d,km,k),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
class Plaka:                       # saydam plaka: sadece dolu bolgesi cizilir
    def __init__(s,yol,bul=0,kaz=None,d=None):
        s.t=plaka(yol,bul,kaz) if d is None else d; s.H,s.W=s.t.shape[:2]; a=s.t[...,3]>3; ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]; s.y0,s.y1,s.x0,s.x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1; s.d=s.t[s.y0:s.y1,s.x0:s.x1].copy(); s.t=None
    def ciz(s,im,km,k=1.,a=1.,dx=0,dy=0,golge_=None):
        q=1+(km.z-1)*k; ox=540-q*s.W/2-km.X*k+q*s.x0+dx; oy=960-q*s.H/2-km.Y*k+q*s.y0+dy; X0,Y0=int(max(0,math.floor(ox))),int(max(0,math.floor(oy))); X1,Y1=int(min(W,math.ceil(ox+q*s.d.shape[1]))),int(min(H,math.ceil(oy+q*s.d.shape[0])))
        if X1<=X0 or Y1<=Y0: return im
        l=(X0,Y0,cv2.warpAffine(s.d,np.float32([[q,0,ox-X0],[0,q,oy-Y0]]),(X1-X0,Y1-Y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0))
        if golge_: golge(im,l,*golge_)
        return bas(im,l,a)
def dumanla(im,sp,t,x,y,b=1.,ser=0,sure=.75):      # patlayan cizgi film dumani: hizla buyur, dagilirken kuculup kaybolur
    if t<0 or t>sure: return im
    r=np.random.default_rng(ser); u=t/sure
    for i in range(6):
        a=i*1.05+r.uniform(-.4,.4); g=r.uniform(0,.16); w=min(max((u-g)/(1-g),0),1); d=(40+235*eo(w*1.35))*b*r.uniform(.55,1.); s=r.uniform(.42,.78)*b*min(1,eo(w*5.5))*(1-eio((w-.30)/.70))
        if s*sp[0].w<8: continue
        bas(im,sp[(i+ser)%len(sp)].katman(x+math.cos(a)*d*1.1,y+math.sin(a)*d*.72-90*w*b,s,rot=r.uniform(0,360)+30*w),1. if w<.86 else max(0,(1-w)/.14))
    return im
def cizgiler(im,t,x,y,yon,ser=0,sure=.30,boy=520,yay_=330,renk=(255,255,255)):  # hiz cizgileri
    if t<0 or t>sure: return im
    r=np.random.default_rng(ser+50); u=t/sure; o=im.copy()
    for i in range(11):
        yy=y+r.uniform(-yay_,yay_); L=boy*r.uniform(.5,1.1)*(1-u*.4); xa=x+yon*(r.uniform(-60,160)+900*u); xb=xa+yon*L; k=r.uniform(3,8)*(1-u); P=np.array([[xa,yy],[(xa+xb)/2,yy-k],[xb,yy],[(xa+xb)/2,yy+k]],np.float32); cv2.fillPoly(o,[(P*16).astype(np.int32)],renk,cv2.LINE_AA,4)
    return cv2.addWeighted(o,.85*(1-u),im,1-.85*(1-u),0)
class Konfeti:
    def __init__(s,sprites,n=80,ser=3,y0=-200,patla=None):
        r=np.random.default_rng(ser); s.sp=sprites; s.p=[]
        for i in range(n):
            if patla: x,y=patla[i%len(patla)]; a=r.uniform(-2.5,-.64); v=r.uniform(900,2150); vx,vy=math.cos(a)*v*.75,math.sin(a)*v
            else: x,y=r.uniform(-20,1100),y0-r.uniform(0,1500); vx,vy=r.uniform(-30,30),r.uniform(240,430)
            s.p.append((x,y,vx,vy,int(r.integers(len(sprites))),r.uniform(.35,1.0),r.uniform(0,360),r.uniform(-260,260),r.uniform(2.5,6.),r.uniform(0,6),r.uniform(.5,1.)))
        s.patla=patla
    def ciz(s,im,t,on=None):
        if t<0: return im
        for i,(x,y,vx,vy,k,b,a,va,f,fz,z) in enumerate(s.p):
            if on is not None and (i%2==0)!=on: continue
            if s.patla: d=2.2; e=(1-math.exp(-d*t))/d; X=x+vx*e+26*math.sin(t*f*.6+fz); Y=y+vy*e+330*z*max(0,t-.15)
            else: X=x+vx*t+30*math.sin(t*f*.5+fz); Y=y+vy*t
            if -60<X<1140 and -60<Y<1980: bas(im,s.sp[k].katman(X,Y,b,rot=a+va*t,es=(1,max(.12,abs(math.cos(t*f+fz))))))
        return im
_GR=[cv2.GaussianBlur(np.random.default_rng(i).normal(0,2.6,(H,W)).astype(np.float32),(0,0),.8) for i in range(4)]
_GP=[cv2.merge([np.clip(g,0,20).astype(np.uint8)]*3) for g in _GR]; _GN=[cv2.merge([np.clip(-g,0,20).astype(np.uint8)]*3) for g in _GR]
def gren(im,i): return cv2.subtract(cv2.add(im,_GP[i%4]),_GN[i%4])
_v=None
def vinyet(im,g=.26):
    global _v
    if _v is None or _v[0]!=g: y,x=np.mgrid[0:H:8,0:W:8].astype(np.float32); r=np.sqrt(((x-540)/760)**2+((y-930)/1250)**2); m=1-g*np.clip((r-.55)/.75,0,1)**1.6; m=cv2.resize(m,(W,H)); _v=(g,cv2.merge([(m*255).astype(np.uint8)]*3))
    return cv2.multiply(im,_v[1],scale=1/255)
def _logo(h=30):
    LG=oku(REPO+'tasarim/nobetik-logo.png'); w=int(LG.shape[1]*h/LG.shape[0]); l=cv2.resize(premul(LG),(w,h),interpolation=cv2.INTER_AREA); px,py=20,13; k=np.zeros((h+2*py,w+2*px,4),np.uint8); m=np.zeros(k.shape[:2],np.uint8); r=13
    cv2.rectangle(m,(r,0),(m.shape[1]-r-1,m.shape[0]-1),255,-1); cv2.rectangle(m,(0,r),(m.shape[1]-1,m.shape[0]-r-1),255,-1)
    for a,b in ((r,r),(m.shape[1]-r-1,r),(r,m.shape[0]-r-1),(m.shape[1]-r-1,m.shape[0]-r-1)): cv2.circle(m,(a,b),r,255,-1,cv2.LINE_AA)
    k[...,3]=m; k[...,:3]=m[...,None]; q=k[py:py+h,px:px+w]; q[...,:3]=cv2.add(cv2.multiply(q[...,:3],cv2.merge([255-l[...,3]]*3),scale=1/255),l[...,:3]); return k
_L=None
def logo(im,a,y=1540):
    global _L
    if a<=0: return im
    if _L is None: _L=_logo()
    return bas(im,((W-_L.shape[1])//2,int(y-_L.shape[0]//2),_L),min(1,a))
def pop(sp,im,t,x,y,olc=1.,rot=0,cik=None,g=True,sal=1.,kok=(.5,.5),faz=0.):   # 3B yazi/balon girisi: sicrayarak buyur, hafif 3B salinir
    if t<0: return im
    u=t/.34; s=yay(u,1.7,1.5)*olc; yaw=(1-eo(u))*-38+4.0*sal*math.sin(t*1.7+faz); pit=(1-eo(u))*22+2.2*sal*math.sin(t*1.3+1+faz)
    a=1.
    if cik is not None and t>cik: v=(t-cik)/.14; a=1-v; s*=1-.25*v
    if a<=0 or s<.03: return im
    k=sp.katman(x,y,s,rot=rot,yaw=yaw,pit=pit,kok=kok)
    if g: golge(im,k,10,22,16,.40*a)
    return bas(im,k,a)
def bakis(t,anlar,son=0.):      # bas donusu cizelgesi [(t,yaw,pit)] arasinda yumusak gecis (.22 sn)
    y=p=0.; 
    for (a,b,c) in anlar:
        if t>=a: q=eio((t-a)/.22); y=y+(b-y)*q; p=p+(c-p)*q
    return y,p
def kirpma(t,anlar):
    for a in anlar:
        f=round((t-a)*FPS)
        if 0<=f<=4: return (1,2,2,2,1)[f]
    return 0
def kosucu(kare,N,argv):
    if argv[1]=='--kare':
        T=[float(x) for x in argv[2].split(',')]; o=float(argv[4]) if len(argv)>4 else .34; r=[cv2.resize(kare(int(round(x*FPS))),None,fx=o,fy=o,interpolation=cv2.INTER_AREA) for x in T]; n=int(argv[5]) if len(argv)>5 else len(r)
        while len(r)%n: r.append(np.zeros_like(r[0]))
        cv2.imwrite(argv[3],np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
    elif argv[1]=='--sure': q=time.time(); [kare(i) for i in range(0,N,max(1,N//40))]; print('sn/kare',(time.time()-q)/len(range(0,N,max(1,N//40))))
    elif argv[1]=='--parca':
        i0,i1=int(argv[3]),int(argv[4]); cv2.setNumThreads(1); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','ultrafast','-qp','4','-pix_fmt','yuv444p','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',argv[2]],stdin=subprocess.PIPE)
        for i in range(i0,i1): p.stdin.write(kare(i).tobytes())
        p.stdin.close(); p.wait()
    else:                                    # --video cikti.mp4 : iki surecte uret, sonra tek seferde kodla
        c=argv[2]; k=N//2; t=time.time(); P=[subprocess.Popen([sys.executable,argv[0],'--parca',f'{c}.{j}.mkv',str(a),str(b)]) for j,(a,b) in enumerate(((0,k),(k,N)))]; [p.wait() for p in P]; open(c+'.txt','w').write(''.join(f"file '{os.path.abspath(c)}.{j}.mkv'\n" for j in (0,1)))
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',c+'.txt','-c:v','libx264','-preset','medium','-crf','18','-maxrate','14M','-bufsize','28M','-tune','animation','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',c]); print('video',round(time.time()-t,1),'sn')
