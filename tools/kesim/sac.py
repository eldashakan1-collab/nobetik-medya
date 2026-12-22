# Sac kenarinda kalan gri arka plani bastirir, alttaki imzayi keser
import cv2,numpy as np,glob,os
YS={'ela-ana':1330,'burak-ana':1000,'zeynep-ana':1540,'mert-ana':900,'ela-ifade1':880,'ela-ifade2':545,'ela-ifade3':500,'burak-ifade1':690,'burak-ifade2':560,'burak-ifade3':400,'zeynep-ifade1':960,'zeynep-ifade2':600,'zeynep-ifade3':700,'mert-ifade1':650,'mert-ifade2':520,'mert-ifade3':330}
for ad,ym in YS.items():
    p=f'kes/{ad}.png'; d=cv2.imread(p,-1); f=d[...,:3].astype(np.int32); a=d[...,3].astype(np.float32)/255; h,w=a.shape
    b,g,r=f[...,0],f[...,1],f[...,2]; lum=(r*3+g*6+b)/10
    bant=70 if 'ana' in ad else 60
    ic=(a>.35).astype(np.uint8); ic=cv2.copyMakeBorder(ic,1,1,1,1,cv2.BORDER_CONSTANT,value=0)
    dist=cv2.distanceTransform(ic,cv2.DIST_L2,3)[1:-1,1:-1]
    gri=np.clip((26-(r-b))/16,0,1)*np.clip((lum-46)/22,0,1)          # soluk ve koyu olmayan
    yak=np.clip((bant-dist)/18,0,1)*np.clip((ym-np.arange(h)[:,None])/30,0,1)
    k=cv2.GaussianBlur((gri*yak).astype(np.float32),(0,0),1.6)
    a2=a*(1-np.clip(k*1.35,0,1))
    if ad=='mert-ana': a2[:1330,1235:]=0
    if ad in('ela-ana','burak-ana','zeynep-ana'): a2[:1230,1240:]=0
    # kopuk kucuk parcalari at
    n,L,S,_=cv2.connectedComponentsWithStats((a2>.12).astype(np.uint8),connectivity=8); kucuk=np.isin(L,[i for i in range(1,n) if S[i,4]<900]); a2[kucuk]=0
    if 'ana' in ad: d=d[:2456]; a2=a2[:2456]
    cv2.imwrite(p,np.dstack([d[...,:3],(a2*255).astype(np.uint8)]),[cv2.IMWRITE_PNG_COMPRESSION,2])
