# 9 Ocak revize (27 Aralik): Burak gelemiyor, eksik calisma
import subprocess,numpy as np,wave,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR=48000
def oku(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout; return np.frombuffer(r,np.int16).astype(np.float32)/32768
def yaz(ad,y,hiz=1.0):
    if hiz!=1.0:
        p='/tmp/_h.wav'
        with wave.open(p,'wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes())
        y=oku_af(p,hiz)
    f=int(.012*SR); y[:f]*=np.linspace(0,1,f); g=int(.05*SR); y[-g:]*=np.linspace(1,0,g)
    rms=np.sqrt(np.mean(y[np.abs(y)>.01]**2)); y=y*.11/rms; y=np.tanh(y*1.1)/1.1
    with wave.open(f'h/{ad}.wav','wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes())
    print(ad,round(len(y)/SR,2))
def oku_af(p,h):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-af',f'atempo={h}','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout; return np.frombuffer(r,np.int16).astype(np.float32)/32768
b=oku('ham/r7b-burak.mp3'); yaz('burak-sehirdisi',b[int(.2*SR):].copy())
n=oku('ham/r7b-nergis.mp3'); y=np.concatenate([n[int(1.36*SR):int(3.0*SR)],n[int(4.5*SR):]]); yaz('nergis-eksik',y,1.06)
