# Ses motoru: pizzicato/marimba muzik, efektler, seslendirme isleme ve karisim (tamami sentez, telifsiz)
import numpy as np,subprocess,wave,re,os
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
SR=48000
def nf(n): return 440*2**((n-69)/12)
NOT={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nn(s):   # 'C#4' -> midi
    k=NOT[s[0]]+(1 if '#' in s else 0)-(1 if 'b' in s[1:] else 0); return k+12*(int(s[-1])+1)
def bant(x,lo,hi,o=2): return sosfilt(butter(o,[lo/(SR/2),min(.99,hi/(SR/2))],'band',output='sos'),x)
def alcak(x,f,o=2): return sosfilt(butter(o,f/(SR/2),'low',output='sos'),x)
def yuksek(x,f,o=2): return sosfilt(butter(o,f/(SR/2),'high',output='sos'),x)
class Ses:
    def __init__(s,sure,tohum=3): s.N=int(sure*SR); s.m=np.zeros((s.N,2)); s.e=np.zeros((s.N,2)); s.v=np.zeros((s.N,2)); s.r=np.random.default_rng(tohum); s.on={}
    def koy(s,hat,y,t,g=1.,pan=0.):
        h=getattr(s,hat); i=int(t*SR); 
        if i<0: y=y[-i:]; i=0
        y=y[:max(0,s.N-i)]
        if y.ndim==1: h[i:i+len(y),0]+=y*g*np.sqrt((1-pan)/2)*1.414; h[i:i+len(y),1]+=y*g*np.sqrt((1+pan)/2)*1.414
        else: h[i:i+len(y)]+=y*g
    # --- calgilar
    def pizz(s,n,sure=.55,par=.5):
        k=('p',n,round(sure,2),par)
        if k in s.on: return s.on[k]
        f=nf(n); L=int(sure*SR); P=SR/f; Ni=int(P); fr=P-Ni; x=np.zeros(L); b=s.r.uniform(-1,1,Ni+1); b=alcak(b,900+par*5200,1); b-=b.mean(); x[:Ni+1]=b/np.abs(b).max(); g=.5**(1/(f*(.16 if n>60 else .28))); a=np.zeros(Ni+3); a[0]=1; a[Ni]=-g*(1-fr)*.5; a[Ni+1]=-g*.5; a[Ni+2]=-g*fr*.5; y=lfilter([1],a,x); t=np.arange(L)/SR
        y=y*np.exp(-t/(.17 if n>60 else .26)); go=bant(y,180,900)*.7; y=y+go; y[-400:]*=np.linspace(1,0,400); y/=np.abs(y).max(); s.on[k]=y; return y
    def marimba(s,n,sure=.6):
        k=('m',n)
        if k in s.on: return s.on[k]
        f=nf(n); t=np.arange(int(sure*SR))/SR; y=np.sin(2*np.pi*f*t)*np.exp(-t/.20)+.34*np.sin(2*np.pi*3.93*f*t)*np.exp(-t/.045)+.12*np.sin(2*np.pi*9.2*f*t)*np.exp(-t/.016); y+=.10*bant(s.r.standard_normal(len(t)),800,4000)*np.exp(-t/.006); y[:40]*=np.linspace(0,1,40); y[-600:]*=np.linspace(1,0,600); y/=np.abs(y).max(); s.on[k]=y; return y
    def can(s,n,sure=1.6):
        f=nf(n); t=np.arange(int(sure*SR))/SR; y=sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/d) for r,a,d in ((1,1,.55),(2.0,.5,.35),(2.76,.36,.22),(5.4,.16,.10))); y[:30]*=np.linspace(0,1,30); return y/np.abs(y).max()
    def sinek(s):   # parmak siklatma
        L=int(.16*SR); t=np.arange(L)/SR; y=bant(s.r.standard_normal(L),1500,3600)*(np.exp(-t/.010)+.35*np.exp(-((t-.012)/.004)**2)); return y/np.abs(y).max()
    def calkala(s,g=1.): L=int(.07*SR); t=np.arange(L)/SR; y=yuksek(s.r.standard_normal(L),5200)*np.exp(-((t-.018)/.016)**2); return y/np.abs(y).max()*g
    def tek(s): L=int(.22*SR); t=np.arange(L)/SR; y=np.sin(2*np.pi*(52*t+34*.03*(1-np.exp(-t/.03))*1.6))*np.exp(-t/.085); return y/np.abs(y).max()
    def zil(s): L=int(.22*SR); t=np.arange(L)/SR; y=sum(np.sin(2*np.pi*f*t+f) for f in (5230,6480,7310,8120,9340))*np.exp(-t/.05); return y/np.abs(y).max()
    # --- efektler
    def vus(s,sure=.34,lo=300,hi=3800,yon=1):
        L=int(sure*SR); t=np.arange(L)/L; x=s.r.standard_normal(L); y=np.zeros(L); n=12
        for i in range(n): c=lo*(hi/lo)**((i+.5)/n if yon>0 else 1-(i+.5)/n); w=np.exp(-((t-(i+.5)/n)/.12)**2); y+=bant(x,c*.7,c*1.5,1)*w
        y*=np.sin(np.pi*np.clip(t,0,1))**1.2; return y/np.abs(y).max()
    def puf(s): L=int(.42*SR); t=np.arange(L)/SR; y=alcak(s.r.standard_normal(L),900)*np.exp(-t/.085)+.5*np.sin(2*np.pi*(70*t+2.2*(1-np.exp(-t/.05))))*np.exp(-t/.09); y[:60]*=np.linspace(0,1,60); return y/np.abs(y).max()
    def pop(s,f=520): L=int(.11*SR); t=np.arange(L)/SR; y=np.sin(2*np.pi*(f*t+f*.55*.02*(1-np.exp(-t/.02))*-1+f*1.1*t*t*4))*np.exp(-t/.026); y[:30]*=np.linspace(0,1,30); return y/np.abs(y).max()
    def boing(s,f=170,sure=.55): L=int(sure*SR); t=np.arange(L)/SR; ff=f*(1+.9*np.exp(-t/.06))*(1+.16*np.sin(2*np.pi*11*t)*np.exp(-t/.25)); p=2*np.pi*np.cumsum(ff)/SR; y=(np.sin(p)+.4*np.sin(2*p)+.18*np.sin(3*p))*np.exp(-t/.17); y[:60]*=np.linspace(0,1,60); y[-500:]*=np.linspace(1,0,500); return y/np.abs(y).max()
    def tik(s,ton=1.): L=int(.09*SR); t=np.arange(L)/SR; y=np.sin(2*np.pi*2100*ton*t)*np.exp(-t/.006)+.6*np.sin(2*np.pi*880*ton*t)*np.exp(-t/.016)+.5*bant(s.r.standard_normal(L),1800,6000)*np.exp(-t/.003); return y/np.abs(y).max()
    def horn(s,sure=.62): L=int(sure*SR); t=np.arange(L)/SR; f=290+190*np.clip(t/.09,0,1)+14*np.sin(2*np.pi*27*t); p=np.cumsum(f)/SR; y=(2*(p%1)-1)+.4*(2*((p*1.006)%1)-1); y=bant(y,350,3600); e=np.minimum(1,t/.03)*np.minimum(1,(sure-t)/.07); y*=e; return y/np.abs(y).max()
    def simli(s,n=16,sure=1.3): 
        y=np.zeros(int((sure+1)*SR)); 
        for i in range(n): c=s.can(int(s.r.choice([84,86,88,91,93,96,98,100])),.7)*s.r.uniform(.25,1); k=int(s.r.uniform(0,sure)**1.2*SR); y[k:k+len(c)]+=c[:len(y)-k]
        return y/np.abs(y).max()
    def telefon(s,sure=.62): L=int(sure*SR); t=np.arange(L)/SR; g=((t*22)%1<.5); y=(np.sin(2*np.pi*1318*t)*g+np.sin(2*np.pi*1568*t)*(~g))*np.minimum(1,(sure-t)/.02); return y/np.abs(y).max()
    def fircir(s,sure=1.4): # cirit bocegi
        L=int(sure*SR); t=np.arange(L)/SR; y=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*33*t)>0)*((t%.62)<.24); y=bant(y,3500,5200); return y/np.abs(y).max()
    def alarm(s,n=88,tekrar=2,ara=.42):
        y=np.zeros(int((tekrar*ara+.6)*SR))
        for i in range(tekrar):
            for j,m in enumerate((n,n-4)): c=s.can(m,.5); k=int((i*ara+j*.16)*SR); y[k:k+len(c)]+=c[:len(y)-k]
        return y/np.abs(y).max()
    def adim(s,ton=1.): L=int(.12*SR); t=np.arange(L)/SR; y=np.sin(2*np.pi*(95*ton*t))*np.exp(-t/.022)+.5*bant(s.r.standard_normal(L),400,2400)*np.exp(-t/.010); return y/np.abs(y).max()
    # --- seslendirme
    def soyle(s,dosya,t,g=1.,pan=0.,anlatici=False,kapi=False):
        af='highpass=f=80,acompressor=threshold=-21dB:ratio=2.6:attack=6:release=130:makeup=1.2,equalizer=f=3300:t=q:w=1.1:g=1.8,equalizer=f=230:t=q:w=1:g=-1.4' if not kapi else 'highpass=f=120,lowpass=f=1500'
        y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',dosya,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64); a=np.abs(y)>.02; y=y*(.115/np.sqrt(np.mean(y[a]**2)))
        s.koy('v',y,t,g,pan); return len(y)/SR
    def ritim(s,t0,t1,bpm,desen,g=1.):
        """desen(adim, t, s): her onaltilikta cagrilir"""
        d=60/bpm/4; i=0
        while t0+i*d<t1-1e-6: desen(i,t0+i*d+(.012 if i%2 else 0)); i+=1
    def lufs(s,x):
        p=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=framelog=quiet','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True); return float(re.findall(rb'I:\s+(-?[\d.]+) LUFS',p.stderr)[-1])
    def bitir(s,yol,muzik=-25.5,efekt=1.,ort=None,hedef=-15.,kis=.45,sus=.6,oda=.13):
        L=int(.42*SR); t=np.arange(L)/SR; ir=np.stack([alcak(s.r.standard_normal(L),5200)*np.exp(-t/.085) for _ in range(2)],1); ir/=np.sqrt((ir**2).sum(0)); cek=lambda x,g:x+g*np.stack([fftconvolve(x[:,c],ir[:,c])[:s.N] for c in (0,1)],1)
        v=cek(s.v,oda); z=np.sqrt(np.convolve(v.mean(1)**2,np.ones(4800)/4800,'same')); z=np.clip(z/.03,0,1); h=np.hanning(9600); z=np.convolve(z,h/h.sum(),'same')
        m=cek(s.m,.20); m*=10**((muzik-s.lufs(m))/20) if np.abs(m).max()>0 else 1; v*=10**((-16.0-s.lufs(v))/20); M=v+m*(1-kis*z[:,None])+s.e*efekt*(1-.25*z[:,None])
        if ort is not None: M=M+ort[:,None]
        b=np.ones(s.N); k=int(sus*SR); b[-k:]=np.linspace(1,0,k)**1.2; M*=b[:,None]
        for _ in range(3):
            M*=10**((hedef-s.lufs(M))/20); M=np.where(np.abs(M)>.60,np.sign(M)*(.60+.22*np.tanh((np.abs(M)-.60)/.22)),M)
        print('LUFS',s.lufs(M),'tepe dB',round(20*np.log10(np.abs(M).max()),2)); o=(np.clip(M,-1,1)*32767).astype(np.int16)
        with wave.open(yol,'wb') as f: f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes(o.tobytes())
