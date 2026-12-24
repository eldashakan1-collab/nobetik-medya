# ESKI (duz yazi). 24 Aralik 2026'dan itibaren yazi/ klasorundeki PNG'ler 3D'dir ve tools/sahne3d/r9.py ile uretilir; bunu calistirma.
# Yazi katmanlari: saydam PNG
import json
from playwright.sync_api import sync_playwright
import sys; import os; BU=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,BU+'../../../tools')
from kare import fontlar
S={ # ad: (html satirlari)
 'z1':('Zeynep’in kahkahasını','herkes duyar.','y'),'z2':('Çekmecesindeki<br>o küçük resmi…','kimse görmez.','m'),
 'm1':('Mert’in şakalarını','herkes anlatır.','y'),'m2':('Herkes gidince<br>sustuğunu…','kimse görmez.','m'),
 'b1':('Burak’a','<span style="font-size:114px">herkes yaslanır.</span>','y'),'b2':('Onun kime<br>yaslandığını…','kimse sormaz.','m'),
 'e1':('Ela’nın gülümsemesini','herkes bilir.','y'),'e2':('Koridorda neden<br>durup kaldığını…','kimse sormaz.','m'),
}
css='''*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}
.a{position:absolute;left:72px;font-family:Fraunces;font-style:italic;font-weight:500;font-size:82px;line-height:1.08;letter-spacing:-1.4px;color:#fff;white-space:nowrap}
.b{position:absolute;left:72px;font-family:Inter;font-weight:900;font-size:122px;line-height:1;letter-spacing:-5.6px;white-space:nowrap}
.y{color:#FBBF24}.m{color:#93C5FD}'''
H={}
for k,(a,b,c) in S.items():
    H[k+'a']=f'<div class="a" style="bottom:470px">{a}</div>'
    H[k+'b']=f'<div class="b {c}" style="top:1466px">{b}</div>'
H['baslik']='''<div style="position:absolute;left:0;right:0;top:812px;height:300px;background:#0B1430"></div>
<div style="position:absolute;left:0;right:0;top:838px;text-align:center;white-space:nowrap;font-size:128px;line-height:1.1;color:#fff"><span style="font-family:Fraunces;font-style:italic;font-weight:500;color:#FBBF24;letter-spacing:-3px">Kimse</span><span style="font-family:Inter;font-weight:900;letter-spacing:-6.4px;margin-left:24px">görmeden</span></div>
<div style="position:absolute;left:0;right:0;top:1002px;text-align:center;font-family:Inter;font-weight:600;font-size:35px;line-height:1.3;letter-spacing:-.4px;color:#CBD5E1">Her hemşirenin, kimsenin görmediği<br>bir hâli vardır.</div>'''
H['sor']='''<div style="position:absolute;left:0;right:0;top:812px;height:300px;background:#0B1430"></div>
<div style="position:absolute;left:0;right:0;top:846px;text-align:center;font-family:Fraunces;font-style:italic;font-weight:500;font-size:76px;line-height:1.1;letter-spacing:-1.4px;color:#fff;white-space:nowrap">Bugün, nöbet arkadaşına</div>'''
H['sor2']='''<div style="position:absolute;left:0;right:0;top:936px;text-align:center;font-family:Inter;font-weight:900;font-size:132px;line-height:1.05;letter-spacing:-6px;color:#FBBF24;white-space:nowrap">bir sor:</div>'''
H['son']='''<div style="position:absolute;left:0;right:0;top:812px;height:300px;background:#0B1430"></div>
<div style="position:absolute;left:0;right:0;top:834px;text-align:center;font-family:Fraunces;font-style:italic;font-weight:500;font-size:152px;line-height:1.05;letter-spacing:-4px;color:#FBBF24;white-space:nowrap">Sen nasılsın?</div>'''
H['son2']='''<div style="position:absolute;left:0;right:0;top:1014px;text-align:center;font-family:Inter;font-weight:700;font-size:43px;line-height:1.3;letter-spacing:-.8px;color:#fff">Bunu soracağın arkadaşını etiketle.</div>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files','--font-render-hinting=none']); pg=b.new_page(viewport={'width':1080,'height':1920})
    for k,h in H.items():
        open('/tmp/_y.html','w',encoding='utf-8').write(f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{fontlar()}{css}</style></head><body><div style="position:relative;width:1080px;height:1920px">{h}</div></body></html>')
        pg.goto('file:///tmp/_y.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(120)
        w=pg.evaluate("Math.max(...[...document.querySelectorAll('.a,.b')].map(e=>e.getBoundingClientRect().right),0)")
        pg.screenshot(path=BU+f'yazi/{k}.png',omit_background=True); print(k,round(w),end=' | ')
    b.close()
