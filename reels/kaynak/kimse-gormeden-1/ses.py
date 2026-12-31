# Ses: anlatim (ElevenLabs, Nergis) + piyano + anahtar sesi + ortam. Once: python3 tools/piyano.py 34 piyano.wav --aydinlik=27.6
import numpy as np,subprocess,wave
SR=48000; S=33.0; N=int(SR*S); rng=np.random.default_rng(11)
def al(cmd): return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.float32)
vo=al(['ffmpeg','-v','error','-i','vo.mp3','-af','highpass=f=75,atempo=1.05,acompressor=threshold=-20dB:ratio=2.4:attack=8:release=140:makeup=1,equalizer=f=3200:t=q:w=1.1:g=1.6,equalizer=f=220:t=q:w=1:g=-1.2','-ac','1','-ar',str(SR),'-f','f32le','-'])
pi=al(['ffmpeg','-v','error','-i','piyano.wav','-ac','2','-ar',str(SR),'-f','f32le','-']).reshape(-1,2)[:N]
def rms(x): return float(np.sqrt(np.mean(x*x))+1e-9)
def filt(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); m=1/(1+(lo/np.maximum(f,1))**6)*1/(1+(f/hi)**6); return np.fft.irfft(X*m,len(x))
def klik(kuv=1.,ton=1.):
    n=int(.12*SR); t=np.arange(n)/SR; y=np.zeros(n); g=filt(rng.standard_normal(n),1700*ton,7000)
    for d,a,h in ((0,1.,1.),(.031,.62,1.25)):
        k=int(d*SR); tt=t[:n-k]; y[k:]+=a*(g[:n-k]*np.exp(-tt/.0042)*.9+.55*np.sin(2*np.pi*1150*ton*h*tt)*np.exp(-tt/.006)+.8*np.sin(2*np.pi*185*tt)*np.exp(-tt/.016))
    return y/np.abs(y).max()*kuv
def floresan(sure,a0,a1,f=100):          # balastin kisa viziltisi
    n=int(sure*SR);t=np.arange(n)/SR; e=np.linspace(a0,a1,n)*np.minimum(1,t/.01)*np.minimum(1,(sure-t)/.03); y=sum(np.sin(2*np.pi*f*k*t+k)/k**.8 for k in (1,2,3,4,6,8)); return y*e*.2
yan=np.zeros((N,2)); 
def koy(y,t,g,pan=0.):
    i=int(t*SR); y=y[:max(0,N-i)]; yan[i:i+len(y),0]+=y*g*np.sqrt((1-pan)/2)*1.414; yan[i:i+len(y),1]+=y*g*np.sqrt((1+pan)/2)*1.414
KAP=[6.55,12.62,17.86,23.36]; AC=[3.95,10.20,15.90,20.82]
for t in KAP: koy(klik(),t-.012,.30); koy(floresan(.26,.9,.0),t+.01,.10)
for t in AC: koy(klik(1,1.12),t-.012,.24); koy(floresan(.18,.2,.7,100),t+.01,.06)
for t,p in ((2.24,-.5),(2.58,.5),(2.92,-.5),(3.26,.5)): koy(klik(1,1.05),t-.012,.21,p)
for t,p in ((27.78,-.5),(28.18,.5),(28.58,-.5),(28.98,.5)): koy(klik(1,1.18),t-.012,.21,p); koy(floresan(.16,.2,.6),t+.01,.04,p)
# kagit hisirtisi (resim cekmeceden cikarken)
n=int(.55*SR); t=np.arange(n)/SR; k=filt(rng.standard_normal(n),1400,7800)*np.exp(-((t-.2)/.13)**2)*(.6+.4*np.sin(2*np.pi*23*t)**2); koy(k/np.abs(k).max(),7.24,.03,.4)
# ortam: aydinlikta hafif hava, karanlikta derin ugultu
hava=filt(rng.standard_normal(N),180,1500); hava/=rms(hava); t=np.arange(N)/SR
der=np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*82.5*t+1)+.35*np.sin(2*np.pi*110.3*t+2); der/=rms(der)
kar=np.zeros(N)
for a,b in ((2.9,3.95),(6.55,10.2),(12.62,15.9),(17.86,20.82),(23.36,27.8)): kar[int(a*SR):int(b*SR)]=1
w=int(.25*SR); kar=np.convolve(kar,np.hanning(w)/np.hanning(w).sum(),'same')
ort=hava*(10**(-55/20))*(1-.6*kar)+der*(10**(-41/20))*kar
# piyano: karanlikta tizleri kis, konusmada hafif geri cek
pk=np.stack([filt(pi[:,c],20,1250) for c in (0,1)],1); pi2=pi*(1-kar[:,None])+pk*1.15*kar[:,None]
V=np.zeros(N); i=int(.2*SR); V[i:i+len(vo)]=vo[:N-i]
V[:int(4.0*SR)]=0
r1=np.sqrt(np.mean(vo[np.abs(vo)>.02]**2))
for a,b in ((6.45,10.22),(12.55,15.95),(17.80,20.95),(23.30,33.0)): V[int(a*SR):int(b*SR)]=0      # 31 Aralik: karanlik cumleler yeniden (is hayati)
for ad,t0,hz in (('z',6.80,1.05),('m',12.78,1.10),('b',18.00,1.10),('e',23.52,1.10),('s',27.30,1.05)):
    y=al(['ffmpeg','-v','error','-i',f'yeni-{ad}.wav','-af',f'highpass=f=75,atempo={hz},acompressor=threshold=-20dB:ratio=2.4:attack=8:release=140:makeup=1,equalizer=f=3200:t=q:w=1.1:g=1.6,equalizer=f=220:t=q:w=1:g=-1.2','-ac','1','-ar',str(SR),'-f','f32le','-']); y=y*(r1/np.sqrt(np.mean(y[np.abs(y)>.02]**2))); i=int(t0*SR); y=y[:N-i]; V[i:i+len(y)]+=y; print(ad,t0,round(t0+len(y)/SR,2))
yeni=al(['ffmpeg','-v','error','-i','kanca.wav','-af','highpass=f=75,atempo=1.05,acompressor=threshold=-20dB:ratio=2.4:attack=8:release=140:makeup=1,equalizer=f=3200:t=q:w=1.1:g=1.6','-ac','1','-ar',str(SR),'-f','f32le','-']); r0=np.sqrt(np.mean(vo[np.abs(vo)>.02]**2)); yeni=yeni*(r0/np.sqrt(np.mean(yeni[np.abs(yeni)>.02]**2))); i=int(.12*SR); V[i:i+len(yeni)]+=yeni   # 24 Aralik: yeni ilk cumle
def lufs(x):
    x=np.atleast_2d(x.T).T.astype(np.float32); p=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac',str(x.shape[1]),'-i','-','-af','ebur128=framelog=quiet','-f','null','-'],input=x.tobytes(),capture_output=True); import re; return float(re.findall(rb'I:\s+(-?[\d.]+) LUFS',p.stderr)[-1])
V*=10**((-16.2-lufs(V))/20); zarf=np.sqrt(np.convolve(V*V,np.ones(4800)/4800,'same')); zarf=np.clip(zarf/.05,0,1); zarf=np.convolve(zarf,np.hanning(9600)/np.hanning(9600).sum(),'same')
pi2*=10**((-27.0-lufs(pi2))/20); 
M=V[:,None]*np.array([[1,1]])*.985+pi2*(1-.42*zarf[:,None])+yan+ort[:,None]
bit=np.ones(N); k=int(.55*SR); bit[-k:]=np.linspace(1,0,k)**1.2; M*=bit[:,None]
M*=10**((-15.0-lufs(M))/20)
tp=np.abs(M).max(); 
if tp>.84: M=np.where(np.abs(M)>.6,np.sign(M)*(.6+.24*np.tanh((np.abs(M)-.6)/.24)),M)
print('LUFS',lufs(M),'tepe',20*np.log10(np.abs(M).max()))
o=(np.clip(M,-1,1)*32767).astype(np.int16)
with wave.open('ses.wav','wb') as f: f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes(o.tobytes())
