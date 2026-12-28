# Uzun kayitlari cumlelere boler; sinirlari sessizlige gore oturtur
import subprocess,numpy as np,wave,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR=48000
L={'nergis':[('durmak',0,2.13),('bitensey',3.82,5.56),('sondinlenme',6.94,9.5),('herkesyardim',10.42,13.5),('yarimkalir',13.98,17.12),('sanakim',17.9,19.76),('damaryollari',20.38,22.16),('pansuman',22.7,24.17),('araba',24.66,26.56),('dosya',27.05,29.6)],'burak':[('dinleneyim',.14,2.0)],'ela':[('mavikod',.13,2.32)],'zeynep':[('hanimert',.15,2.32)]}
def oku(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout; return np.frombuffer(r,np.int16).astype(np.float32)/32768
for k,S in L.items():
    x=oku(f'ham15/{k}.mp3'); n=int(.02*SR); e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'))
    for ad,a,b in S:
        i,j=int(a*SR),min(len(x),int(b*SR)); s=e[i:j]; es=max(.002,s.max()*.03); w=np.where(s>es)[0]
        p,q=max(0,i+w[0]-int(.03*SR)),min(len(x),i+w[-1]+int(.09*SR)); y=x[p:q].copy(); f=int(.012*SR); y[:f]*=np.linspace(0,1,f); g=int(.05*SR); y[-g:]*=np.linspace(1,0,g)
        rms=np.sqrt(np.mean(y[np.abs(y)>.01]**2)); y*=.11/rms; y=np.tanh(y*1.1)/1.1
        with wave.open(f'h/{k}-{ad}.wav','wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes())
        print(f'{k}-{ad}: {len(y)/SR:.2f}s  ({p/SR:.2f}-{q/SR:.2f})')
