import cv2,sys,numpy as np
sys.path.insert(0,'/home/claude/ai')
from cut2 import maske
p=cv2.imread('out/pozlar-x4.png');print(p.shape)
R={'ela':(2,310),'burak':(316,625),'zeynep':(631,938),'mert':(944,1252)}
YK={'ela':(359,605),'burak':(359,607),'zeynep':(359,608),'mert':(359,617)}
PR={'ela':(610,793),'burak':(612,793),'zeynep':(613,793),'mert':(622,793)}
for n,(a,b) in R.items():
    B={'boy':(162,353),'yakin':YK[n],'profil':PR[n],'arka':(801,959),'oturan':(968,1252)}
    for k,(x0,x1) in B.items():
        im=p[a*4:b*4,x0*4:x1*4]; cv2.imwrite(f'par/{n}-{k}.png',im,[cv2.IMWRITE_PNG_COMPRESSION,3])
W=[]
for n in R:
    r=[]
    for k in('yakin','boy','profil','arka','oturan'):
        im=cv2.imread(f'par/{n}-{k}.png'); s=300/im.shape[0]; r.append(cv2.copyMakeBorder(cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),0,8,0,8,cv2.BORDER_CONSTANT,value=(255,255,255)))
    W.append(np.hstack(r))
w=max(x.shape[1] for x in W); cv2.imwrite('/tmp/v8.png',np.vstack([cv2.copyMakeBorder(x,0,0,0,w-x.shape[1],cv2.BORDER_CONSTANT,value=(255,255,255)) for x in W]))
