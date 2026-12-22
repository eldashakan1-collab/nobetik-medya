"""Gönderi / karusel / Story karelerini üretir (22 Aralık 2026).

Kullanım: python3 tools/kare.py <kaynak.html> <cikti_klasoru> <ad> [--story] [--jpg]
- Kaynak HTML'de her kare bir <section class="kare"> öğesidir; tek dosyada birden çok kare olabilir (karusel).
- Gönderi/karusel kareleri 1080x1254 tasarlanır, alta 96 px marka şeridi eklenir (OGRENILENLER kural 4) -> <ad>-1-s.png ... (tek kareyse <ad>-s.png)
- --story: 1080x1920, şerit yok -> <ad>-1.png ...
- FONTLAR yer tutucusu yerel Fontsource yazı tipleriyle doldurulur; REPO/ adresleri depo köküne çevrilir.
- data-chk taşıyan öğelerde taşma / kare dışına çıkma denetlenir ve yazdırılır.
"""
import sys, os
from PIL import Image
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F='/home/claude/fonts/node_modules/@fontsource'
def fontlar():
    o=[]
    def yuz(fam,pkg,w,st):
        for sub,rng in (('latin-ext','U+0100-02AF,U+1E00-1EFF,U+2020,U+20A0-20CF'),('latin','U+0000-00FF,U+0131,U+0152-0153,U+02BB-02DC,U+2000-206F,U+20AC,U+2122,U+2190-2193,U+2212')):
            p=f'{F}/{pkg}/files/{pkg}-{sub}-{w}-{st}.woff2'
            if os.path.exists(p): o.append(f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{w};src:url('file://{p}') format('woff2');unicode-range:{rng}}}")
    for w in (400,500,600,700,800,900): yuz('Inter','inter',w,'normal')
    for w in (400,500,600):
        for st in ('normal','italic'): yuz('Fraunces','fraunces',w,st)
    for w in (500,700): yuz('Caveat','caveat',w,'normal')
    return '\n'.join(o)
CHK='''()=>{const o=[];document.querySelectorAll('section.kare').forEach((k,i)=>{const K=k.getBoundingClientRect();
 k.querySelectorAll('[data-chk]').forEach(e=>{const r=e.getBoundingClientRect();const t=(e.textContent||'').trim().slice(0,30);
  if(e.scrollWidth>e.clientWidth+2||e.scrollHeight>e.clientHeight+22)o.push((i+1)+' TASMA '+t+' '+e.scrollWidth+'x'+e.scrollHeight+' > '+e.clientWidth+'x'+e.clientHeight);
  if(r.left<K.left-1||r.right>K.right+1||r.top<K.top-1||r.bottom>K.bottom+1)o.push((i+1)+' DISARI '+t)});
 const L=[...k.querySelectorAll('[data-chk]')].map(e=>{const g=document.createRange();g.selectNodeContents(e);return[e,g.getBoundingClientRect()]});
 for(let a=0;a<L.length;a++)for(let b=a+1;b<L.length;b++){const [ea,p]=L[a],[eb,q]=L[b];if(ea.contains(eb)||eb.contains(ea))continue;
  const w=Math.min(p.right,q.right)-Math.max(p.left,q.left),h=Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top);
  if(w>4&&h>4)o.push((i+1)+' CAKISMA "'+ea.textContent.trim().slice(0,22)+'" ~ "'+eb.textContent.trim().slice(0,22)+'" '+Math.round(w)+'x'+Math.round(h))}});return o}'''
def main():
    a=[x for x in sys.argv[1:] if not x.startswith('--')]; story='--story' in sys.argv
    src,out,ad=a[0],a[1],a[2]; H=1920 if story else 1254
    os.makedirs(out,exist_ok=True)
    h=open(src,encoding='utf-8').read().replace('FONTLAR',fontlar()).replace('REPO/','file://'+R+'/')
    h=h.replace('</style>',f'section.kare{{position:relative;width:1080px;height:{H}px;overflow:hidden}}*{{box-sizing:border-box;margin:0;padding:0}}body{{margin:0;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}}</style>',1)
    tmp='/tmp/kare_'+ad+'.html'; open(tmp,'w',encoding='utf-8').write(h)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files','--font-render-hinting=none'])
        pg=b.new_page(viewport={'width':1080,'height':H}); pg.goto('file://'+tmp); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
        for m in pg.evaluate(CHK): print('!!',m)
        ks=pg.query_selector_all('section.kare'); n=len(ks); sonuc=[]
        for i,k in enumerate(ks,1):
            k.screenshot(path='/tmp/_k.png'); im=Image.open('/tmp/_k.png').convert('RGB')
            if story: yol=f'{out}/{ad}-{i}.png'
            else:
                yol=f'{out}/{ad}-{i}-s.png' if n>1 else f'{out}/{ad}-s.png'
                t=Image.new('RGB',(1080,1350)); t.paste(im,(0,0)); t.paste(Image.open(R+'/tasarim/marka-seridi.png').convert('RGB'),(0,1254)); im=t
            im.save(yol); sonuc.append(yol)
        b.close()
    print('\n'.join(sonuc))
if __name__=='__main__': main()
