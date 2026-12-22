import ncnn, numpy as np, sys, time
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]
M='/home/claude/ai/esrgan/models/realesrgan-x4plus'
net=ncnn.Net(); net.opt.num_threads=2; net.opt.use_vulkan_compute=False
net.load_param(M+'.param'); net.load_model(M+'.bin')
im=np.array(Image.open(src).convert('RGB')); H,W=im.shape[:2]
T,P=192,12; out=np.zeros((H*4,W*4,3),np.uint8); t0=time.time()
pad=np.pad(im,((P,P),(P,P),(0,0)),mode='reflect')
ys=list(range(0,H,T)); xs=list(range(0,W,T)); n=0
import os,pathlib
cache=dst+'.d'; os.makedirs(cache,exist_ok=True)
for y in ys:
    for x in xs:
        h=min(T,H-y); w=min(T,W-x)
        cp=f'{cache}/{y}_{x}.png'
        if os.path.exists(cp):
            out[y*4:(y+h)*4,x*4:(x+w)*4]=np.array(Image.open(cp)); n+=1; continue
        tile=pad[y:y+h+2*P,x:x+w+2*P].astype(np.float32)/255.
        arr=np.ascontiguousarray(tile.transpose(2,0,1)); m=ncnn.Mat(arr).clone()
        ex=net.create_extractor(); ex.input('data',m); r,o=ex.extract('output')
        o=np.array(o,copy=True).transpose(1,2,0)[P*4:(P+h)*4,P*4:(P+w)*4]
        out[y*4:(y+h)*4,x*4:(x+w)*4]=np.clip(o*255+.5,0,255).astype(np.uint8)
        Image.fromarray(out[y*4:(y+h)*4,x*4:(x+w)*4]).save(cp,compress_level=1)
        n+=1; print(n,len(ys)*len(xs),round(time.time()-t0),flush=True)
Image.fromarray(out).save(dst)
