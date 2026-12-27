"""Repliklerin harf zamanlari: agiz hareketi her harfe gore yapilir (kural 27).
  python3 ses/harf.py [ad ad ...]      # ad verilmezse metin.json'daki, harf.json'da olmayan butun replikler
ses/metin.json: {"mert-telefon": "telefonum çalıyor", ...}  (soylendigi gibi, rakamlar yaziyla, noktalama yok)
Cikti ses/harf.json: {"mert-telefon": [["t",0.05,0.11],["e",...], ...]}  (saniye, wav basina gore; "_" = duraklama)
Model: onnx-community/wav2vec2-base-760-turkish-ONNX (Apache 2.0, ~95 MB); ilk calismada /home/claude/model altina iner. Ucretsiz, kredi harcamaz.
"""
import json,os,sys,wave,subprocess,numpy as np
B=os.path.dirname(os.path.abspath(__file__)); M='/home/claude/model'; U='https://huggingface.co/onnx-community/wav2vec2-base-760-turkish-ONNX/resolve/main/'
def indir():
    os.makedirs(M,exist_ok=True)
    for y,a in(('vocab.json','vocab.json'),('onnx/model_quantized.onnx','m.onnx')):
        if not os.path.exists(f'{M}/{a}'): subprocess.run(['curl','-fsSL','-o',f'{M}/{a}',U+y],check=True)
def oku(p):
    with wave.open(p) as f: sr=f.getframerate(); x=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(np.float32)/32768
    k=max(1,sr//16000); h=np.hanning(2*k+3); y=np.convolve(x,h/h.sum(),'same'); n=int(len(x)*16000/sr); return x,sr,np.interp(np.arange(n)*sr/16000,np.arange(len(y)),y).astype(np.float32)
def olasilik(S,x):
    PAY=3200; x=np.concatenate([np.zeros(PAY,np.float32),x,np.zeros(PAY,np.float32)]); x=(x-x.mean())/(x.std()+1e-7); o=S.run(None,{S.get_inputs()[0].name:x[None]})[0][0]; o=o-o.max(-1,keepdims=True); return o-np.log(np.exp(o).sum(-1,keepdims=True)),PAY/16000
def hizala(L,ids,bos):                      # CTC zorunlu hizalama (Viterbi): her harfin kareleri
    D=[bos]
    for i in ids: D+=[i,bos]
    T,N=len(L),len(D); C=np.full((T,N),-1e9); G=np.zeros((T,N),np.int8); C[0,0]=L[0,bos]; C[0,1]=L[0,D[1]]
    for t in range(1,T):
        a=C[t-1]; b=np.concatenate([[-1e9],a[:-1]]); c=np.concatenate([[-1e9]*2,a[:-2]]); izin=np.array([j>=2 and D[j]!=bos and D[j]!=D[j-2] for j in range(N)]); c=np.where(izin,c,-1e9); m=np.stack([a,b,c]); k=m.argmax(0); C[t]=m[k,np.arange(N)]+L[t,D]; G[t]=k
    j=N-1 if C[-1,-1]>=C[-1,-2] else N-2; y=[]
    for t in range(T-1,-1,-1): y.append(j); j-=G[t,j]
    y=y[::-1]; return [[t for t,j in enumerate(y) if j==2*i+1] for i in range(len(ids))]
def isle(S,V,ad,metin):
    x,sr,y=oku(f'{B}/h/{ad}.wav'); L,pay=olasilik(S,y); bos=V['<s>'] if L[:, V['<s>']].mean()>L[:, V['<pad>']].mean() else V['<pad>']; s=metin.lower().replace(' ','|'); K=hizala(L,[V[c] for c in s],bos); kt=len(y)/16000; dt=.02; Z=[(np.mean(k)+.5)*dt-pay for k in K]
    # ses siniri: enerji
    n=int(.01*sr); e=np.array([np.sqrt(np.mean(x[i:i+n]**2)+1e-10) for i in range(0,len(x)-n,n)]); e=np.convolve(e,np.ones(3)/3,'same'); es=max(e.max()*.045,.003); son=len(e)*.01; ses=np.where(e>es)[0]; bas_,bit=ses[0]*.01,(ses[-1]+1)*.01
    H=[]; h=[(c,z) for c,z in zip(s,Z) if c!='|']; kel=[]; w=0
    for c in s:
        if c=='|': w+=1
        else: kel.append(w)
    for i,(c,z) in enumerate(h):
        a=bas_ if i==0 else (h[i-1][1]+z)/2; b=bit if i==len(h)-1 else (z+h[i+1][1])/2
        if i and kel[i]!=kel[i-1]:                                      # kelime arasi: sessizlik varsa duraklama
            q=np.arange(int(h[i-1][1]*100),max(int(h[i-1][1]*100)+1,int(z*100))); q=q[(q>=0)&(q<len(e))]; sus=q[e[q]<es] if len(q) else []
            if len(sus)>=9: a=(sus[-1]+1)*.01; H[-1][2]=round(sus[0]*.01,3); H.append(['_',H[-1][2],round(a,3)])
        H.append([c,round(max(a,H[-1][2] if H else 0),3),round(b,3)])
    return H,float(np.mean([L[k,V[c]].mean() if k else -9 for c,k in zip(s,K)]))
if __name__=='__main__':
    import onnxruntime as ort
    indir(); S=ort.InferenceSession(M+'/m.onnx',providers=['CPUExecutionProvider']); V=json.load(open(M+'/vocab.json')); T=json.load(open(B+'/metin.json',encoding='utf-8')); P=B+'/harf.json'; O=json.load(open(P,encoding='utf-8')) if os.path.exists(P) else {}
    for ad in sys.argv[1:] or [a for a in T if a not in O]:
        O[ad],g=isle(S,V,ad,T[ad]); print(f'{ad:22s} {O[ad][0][1]:.2f}-{O[ad][-1][2]:.2f} guven {g:6.2f}','  << KONTROL ET: metin sese uymuyor olabilir' if g<-6 else '')
    open(P,'w',encoding='utf-8').write('{\n'+',\n'.join(json.dumps(k,ensure_ascii=False)+': '+json.dumps(O[k],ensure_ascii=False,separators=(',',':')) for k in sorted(O))+'\n}')
