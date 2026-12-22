import cv2,sys,numpy as np
sys.path.insert(0,'/home/claude/ai')
from cut2 import maske
k=cv2.imread('out/kunye-x4.png')
Q={'ela':(0,0),'burak':(606,0),'zeynep':(0,649),'mert':(606,649)}
def kes(ad,x0,y0,x1,y1):
    im=k[y0*4:y1*4,x0*4:x1*4]; m=maske(im); cv2.imwrite(f'par/{ad}.png',np.dstack([im,(m*255).astype(np.uint8)]),[cv2.IMWRITE_PNG_COMPRESSION,2]); print(ad,im.shape,flush=True)
for n,(qx,qy) in Q.items():
    kes(n+'-ana',qx+1,qy+1,qx+345,qy+647)
    # sagdaki uc kucuk ifade
    P={'ela':[(448,1,605,266),(448,271,605,449),(448,454,605,645)],
       'burak':[(460,1,605,251),(460,257,605,449),(368,454,605,645)],
       'zeynep':[(448,3,605,248),(448,253,605,448),(448,453,605,645)],
       'mert':[(460,3,605,252),(460,258,605,455),(326,461,605,645)]}[n]
    for i,(a,b,c,d) in enumerate(P): kes(f'{n}-ifade{i+1}',qx+a,qy+b,qx+c,qy+d)
