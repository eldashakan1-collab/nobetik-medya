"""Telifsiz fon müziği: yumuşak piyano + ped (tamamen sentez). 22 Aralık 2026
Kullanım: python3 tools/piyano.py <sure_sn> <cikti.wav> [--aydinlik=<sn>]
--aydinlik: bu saniyeden sonra akorlar majöre döner (Reels kapanışı).
"""
import sys, numpy as np, wave
SR=44100
rng=np.random.default_rng(7)
def nota(m): return 440*2**((m-69)/12)
def piyano(m,sure,siddet):
    f=nota(m); n=int(SR*sure); t=np.arange(n)/SR; y=np.zeros(n)
    B=0.00035
    for k in range(1,11):
        fk=f*k*np.sqrt(1+B*k*k)
        if fk>6500: break
        a=siddet**(0.6+0.22*k)/k**1.35                     # yumusak vurusta tizler az
        d=(3.4 if m<55 else 2.5)/(1+0.42*(k-1))             # tiz kismilar cabuk soner
        y+=a*np.exp(-t/d)*np.sin(2*np.pi*fk*t+rng.uniform(0,6.28))*(1 if k>1 else 1.15)
    ata=int(SR*0.012); y[:ata]*=np.linspace(0,1,ata)**1.4
    son=int(SR*0.25); y[-son:]*=np.linspace(1,0,son)
    vurus=rng.standard_normal(int(SR*0.03))*np.exp(-np.arange(int(SR*0.03))/(SR*0.006))*0.012*siddet
    y[:len(vurus)]+=np.convolve(vurus,np.ones(24)/24,'same')
    return y
def ped(ms,sure):
    n=int(SR*sure); t=np.arange(n)/SR; y=np.zeros(n)
    for m in ms:
        for det in (-0.06,0.05):
            f=nota(m+det); y+=np.sin(2*np.pi*f*t+rng.uniform(0,6.28))+0.25*np.sin(2*np.pi*2*f*t+rng.uniform(0,6.28))
    e=np.minimum(1,np.minimum(t/1.6,(sure-t)/1.6)); return y*np.clip(e,0,1)/len(ms)/2
def main():
    S=float(sys.argv[1]); out=sys.argv[2]; ay=None
    for a in sys.argv[3:]:
        if a.startswith('--aydinlik='): ay=float(a.split('=')[1])
    N=int(SR*(S+3)); kuru=np.zeros((N,2)); vurusS=60/68
    # (bas, akor sesleri, ped)
    karanlik=[(45,[60,64,67,71],[57,64]),(41,[57,60,64,67],[53,60]),(48,[55,60,64,67],[55,64]),(43,[55,59,62,69],[55,62])]
    aydin=[(48,[60,64,67,74],[60,67]),(43,[59,62,67,71],[59,67]),(41,[57,60,65,72],[60,65]),(48,[60,64,67,72],[60,64])]
    desen=[(0,0),(1,1),(1.5,2),(2.5,3),(3,2)]
    t0=0.05; i=0; j=0
    while t0<S:
        isik=ay is not None and t0>=ay-0.2
        if isik: bas,ak,pd=aydin[j%4]; j+=1
        else: bas,ak,pd=karanlik[i%4]; i+=1
        L=4*vurusS
        if ay is not None and not isik and t0+L>ay: L=ay-t0      # kapanista akor tam isikla degissin
        def ekle(y,t,pan,g):
            k=int(t*SR); 
            if k<0 or k>=N: return
            y=y[:N-k]; kuru[k:k+len(y),0]+=y*g*np.sqrt(1-pan); kuru[k:k+len(y),1]+=y*g*np.sqrt(pan)
        ekle(piyano(bas,4.8,0.55),t0,0.42,0.50); ekle(piyano(bas+12,4.2,0.42),t0+0.02,0.45,0.22)
        for v,s in desen:
            tt=t0+v*vurusS+rng.uniform(-0.012,0.016)
            if v*vurusS<L-0.1: ekle(piyano(ak[s]+(12 if isik and v==2.5 else 0),3.6,rng.uniform(0.40,0.52)),tt,0.40+0.07*s,0.34)
        ekle(ped(pd,L+1.4),t0-0.2 if t0>0.2 else 0,0.5,0.10)
        t0+=L
    # yankı
    nr=int(SR*2.4); tr=np.arange(nr)/SR; islak=np.zeros_like(kuru)
    for c in (0,1):
        ir=rng.standard_normal(nr)*np.exp(-tr/0.62); ir[:int(SR*0.018)]=0
        Fq=np.fft.rfftfreq(nr,1/SR); IR=np.fft.rfft(ir)*(1/(1+(Fq/2600)**2))*(Fq/(Fq+140)); ir=np.fft.irfft(IR,nr); ir/=np.sqrt((ir**2).sum())
        M=N+nr; islak[:,c]=np.fft.irfft(np.fft.rfft(kuru[:,c],M)*np.fft.rfft(ir,M),M)[:N]
    y=kuru*0.78+islak*0.34
    Y=np.fft.rfft(y,axis=0); Fq=np.fft.rfftfreq(N,1/SR)[:,None]; y=np.fft.irfft(Y*(1/(1+(Fq/5200)**4))*(Fq**2/(Fq**2+38**2)),N,axis=0)
    y=y[:int(SR*S)]; f=int(SR*1.6); y[-f:]*=np.linspace(1,0,f)[:,None]**1.3; f=int(SR*0.4); y[:f]*=np.linspace(0,1,f)[:,None]
    y/=np.abs(y).max()/0.7
    w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype('<i2').tobytes()); w.close()
if __name__=='__main__': main()
