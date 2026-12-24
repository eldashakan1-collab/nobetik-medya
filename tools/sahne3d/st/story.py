# Reels kapagindan Story duyuru karesi: python3 st/story.py (once yazi3d.py st/yazi.json st)
import sys,os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; sys.path.insert(0,B); sys.path.insert(0,B+'r1'); sys.argv=['x']
import importlib.util
sp=importlib.util.spec_from_file_location('film1',B+'r1/film.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
import cv2,numpy as np
im=m.kare(45); s=m.Sprite(B+'st/cmt.png'); im=m.pop(s,im.copy(),9,540,1592,1.0); cv2.imwrite('/tmp/story2.png',im); print(im.shape)
f=np.full((400,1080,3),0,np.uint8); f[:]=(10,200,10); g=m.logo(np.vstack([f,f,f,f,f])[:1920].copy(),1,216)      # logo kartini ayri ciz, sola al
d=np.abs(g.astype(int)-np.array((10,200,10))).max(-1)>3; ys=np.where(d.any(1))[0]; xs=np.where(d.any(0))[0]; y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1; w=x1-x0
k=im[y0:y1,72:72+w]; m.logo; t=im.copy(); t2=np.roll(im,(x0-72),1); t2=m.logo(t2,1,216); im[y0:y1,72:72+w]=t2[y0:y1,x0:x1]
cv2.imwrite('/tmp/story2.png',im); cv2.imwrite('/tmp/story2k.png',im[120:420])
