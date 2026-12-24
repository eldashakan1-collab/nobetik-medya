"""Marka renkleri (24 Aralık 2026, kullanıcı kararı: içerikler paneldeki Marka renkleri kodlarına uygun üretilir).

Kaynak: panel > Ayarlar > Marka renkleri = veritabanı `ayarlar/marka`; depodaki kopya veri/marka.json (panel değiştiyse önce bu dosyayı eşitle).
Kullanım:
  python3 tools/marka_renk.py kontrol dosya.html [...]      palet dışı renkleri yazar (palet renklerinin açık/koyu tonları serbest; karakter görselleri ve emoji sayılmaz)
  from marka_renk import kontrol, RENK
"""
import re,sys,json,os,colorsys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RENK=json.load(open(R+'/veri/marka.json',encoding='utf-8'))['renkler']
def hsl(h):
    h=h.lstrip('#'); h=''.join(c*2 for c in h) if len(h)==3 else h
    r,g,b=(int(h[i:i+2],16)/255 for i in(0,2,4)); H,L,S=colorsys.rgb_to_hls(r,g,b); return H*360,S,L,max(r,g,b)-min(r,g,b)
def _ton(): return [hsl(x)[0] for g in('ana','ikincil','yardimci') for x in RENK[g] if hsl(x)[3]>.08]
def uygun(h):
    H,S,L,C=hsl(h)
    if h.upper() in {x.upper() for g in RENK.values() for x in g} or C<.06: return True
    return any(min(abs(H-t),360-abs(H-t))<=22 for t in _ton())
def kontrol(metin):
    s=re.sub(r'data:[^"\')]+','',metin)
    return sorted({h.upper() for h in re.findall(r'(?<![&\w])#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b',s) if not uygun(h)})
if __name__=='__main__':
    for f in sys.argv[2:]:
        k=kontrol(open(f,encoding='utf-8').read()); print('UYGUN' if not k else 'PALET DIŞI',f,*k)
