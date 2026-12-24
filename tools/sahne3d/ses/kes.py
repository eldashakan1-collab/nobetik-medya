# Uzun kayitlari cumlelere boler; sinirlari sessizlige gore oturtur
import subprocess,numpy as np,wave,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR=48000
L={'nergis':[('sordum',0,3.12),('bostu',4.1,8.2),('gonullu',8.6,10.7),('kura',11.1,13.6),('dortkisi',14.2,16.95),('kimtutuyor',17.45,20.1),('kelime40',20.55,23.2),('sozlukte',23.7,26.98),('serviste',27.35,30.35),('enuzun',30.75,33.98),('nedenkosuyor',34.55,37.75),('yedidk',38.25,39.6),('ondort',40.1,43.35),('ilkan',43.95,46.95),('sakliyor',47.45,49.6)],
'mert':[('telefon',0,1.3),('sapka',2.45,3.95),('bakiver',4.85,6.9),('sonbir',7.8,9.1),('cay',9.85,11.75),('benmi',12.8,13.6),('tekseferde',14.45,17.15),('hikaye',17.9,22.6),('buarada',23.3,25.68)],
'zeynep':[('ilac',0,1.45),('pasta',2.75,3.98),('gelmisken',4.6,6.4),('damar',7.25,9.0),('biliyoruz',9.5,10.88)],
'burak':[('seye',0,2.75),('olmaz',3.55,6.15),('hazir',6.65,9.35),('dene',10.1,12.15),('gordum',12.55,14.56)],
'ela':[('duydum',0,1.35),('beniyaz',2.2,3.05),('tabii',3.75,4.95),('demistim',5.6,7.6)]}
def oku(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout; return np.frombuffer(r,np.int16).astype(np.float32)/32768
for k,S in L.items():
    x=oku(f'ham/{k}.mp3'); n=int(.02*SR); e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'))
    for ad,a,b in S:
        i,j=int(a*SR),min(len(x),int(b*SR)); s=e[i:j]; es=max(.006,s.max()*.03); w=np.where(s>es)[0]
        p,q=max(0,i+w[0]-int(.03*SR)),min(len(x),i+w[-1]+int(.09*SR)); y=x[p:q].copy(); f=int(.012*SR); y[:f]*=np.linspace(0,1,f); g=int(.05*SR); y[-g:]*=np.linspace(1,0,g)
        rms=np.sqrt(np.mean(y[np.abs(y)>.01]**2)); y*=.11/rms; y=np.tanh(y*1.1)/1.1
        with wave.open(f'{k}-{ad}.wav','wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes())
        print(f'{k}-{ad}: {len(y)/SR:.2f}s  ({p/SR:.2f}-{q/SR:.2f})')
