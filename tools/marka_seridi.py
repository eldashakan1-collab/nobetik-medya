"""Gönderi/karusel görsellerine marka şeridi ekler (kullanıcı kararı, 14 Aralık 2026).

Kullanım: python3 tools/marka_seridi.py girdi.png cikti.png [--logo-sil]
- Alta 96 px beyaz şerit: solda küçük Nöbetik logosu, sağda nobetik.com.
- Görsel 1080x1254'e orantılı küçültülür (1003x1254), yanlar görselin kenar rengiyle doldurulur (flat zeminlerde dikişsiz).
- --logo-sil: görselin içindeki eski küçük logoyu bulup zemin rengiyle örter (şeritte zaten logo var).
Reels ve Story'de şerit YOK.
"""
import sys, cv2, numpy as np
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO=os.path.join(R,'tasarim','nobetik-logo.png')
STRIP=os.path.join(R,'tasarim','marka-seridi.png')
W,H,SH=1080,1350,96

def make_strip():
    if os.path.exists(STRIP): return
    F='/home/claude/fonts/node_modules/@fontsource/inter/files'
    html=f'''<html><head><style>@font-face{{font-family:I;src:url(file://{F}/inter-latin-700-normal.woff2)}}@font-face{{font-family:I;font-weight:600;src:url(file://{F}/inter-latin-600-normal.woff2)}}
body{{margin:0}}.s{{width:{W}px;height:{SH}px;background:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 64px;box-sizing:border-box;border-top:1px solid #E3E8F2}}
img{{height:30px}}b{{font:700 26px I;color:#1D4ED8;letter-spacing:.2px}}</style></head><body><div class=s><img src="file://{LOGO}"><b>nobetik.com</b></div></body></html>'''
    open('/tmp/strip.html','w').write(html)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=b.new_page(viewport={'width':W,'height':SH});pg.goto('file:///tmp/strip.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
        pg.screenshot(path=STRIP);b.close()

def erase_logo(img):
    a=cv2.cvtColor(np.array(img),cv2.COLOR_RGB2GRAY)
    lg=Image.open(LOGO).convert('RGBA'); best=(0,None)
    for h in range(18,46,2):
        w=int(lg.width*h/lg.height); t=lg.resize((w,h))
        bg=Image.new('RGBA',t.size,(255,255,255,255)); bg.alpha_composite(t)
        tg=cv2.cvtColor(np.array(bg.convert('RGB')),cv2.COLOR_RGB2GRAY)
        for src in (tg,255-tg):
            r=cv2.matchTemplate(a,src,cv2.TM_CCOEFF_NORMED); _,v,_,loc=cv2.minMaxLoc(r)
            if v>best[0]: best=(v,(loc[0],loc[1],w,h))
    if best[0]<0.55: return img,False
    x,y,w,h=best[1]
    arr=np.array(img).astype(np.int16)
    # zemin rengi: logonun 30 px solundaki şerit
    ref=arr[y:y+h,max(0,x-40):max(1,x-30)].reshape(-1,3)
    col=np.median(ref,axis=0)
    x0,y0,x1,y1=x-4,y-4,x+w+4,y+h+4
    for _ in range(30):  # logo kartı/çerçevesi bitene kadar kutuyu büyüt
        grew=False
        for side in ('l','r','t','b'):
            if side=='l': edge=arr[y0:y1,max(0,x0)]
            elif side=='r': edge=arr[y0:y1,min(W-1,x1)]
            elif side=='t': edge=arr[max(0,y0),x0:x1]
            else: edge=arr[min(H-1,y1),x0:x1]
            if np.abs(edge-col).sum(axis=-1).max()>45:
                if side=='l': x0-=1
                elif side=='r': x1+=1
                elif side=='t': y0-=1
                else: y1+=1
                grew=True
        if not grew: break
    x0,y0,x1,y1=max(0,x0-2),max(0,y0-2),min(W,x1+3),min(H,y1+3)
    arr[y0:y1,x0:x1]=col
    arr=arr.astype(np.uint8)
    return Image.fromarray(arr),True

def main(src,dst,logo_sil):
    make_strip()
    im=Image.open(src).convert('RGB').resize((W,H))
    if logo_sil: im,_=erase_logo(im)
    ch=H-SH; cw=round(W*ch/H)
    small=im.resize((cw,ch),Image.LANCZOS)
    a=np.array(im); left=np.median(a[:,0:4].reshape(-1,3),axis=0); right=np.median(a[:,-4:].reshape(-1,3),axis=0)
    out=Image.new('RGB',(W,H),tuple(int(v) for v in left))
    ImageDraw.Draw(out).rectangle([W//2,0,W,ch],fill=tuple(int(v) for v in right))
    out.paste(small,((W-cw)//2,0)); out.paste(Image.open(STRIP).convert('RGB'),(0,ch))
    out.save(dst)
if __name__=='__main__':
    main(sys.argv[1],sys.argv[2],'--logo-sil' in sys.argv)
