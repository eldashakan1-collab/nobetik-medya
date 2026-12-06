"""Reels HTML'ini FLAT (düz) çizim tarzına çevirir.

Kullanım: python3 tools/flatten.py girdi.html cikti.html
Flat kuralları (kullanıcı kararı, 6 Aralık 2026):
- Gradyan yok: her url(#gradyan) dolgusu tek düz renge çevrilir (lineer: ilk ve son rengin ortası, radyal: orta durak).
- Işık hüzmesi / parıltı yok: lamp, glow gibi saydam radyal gradyanlı öğeler silinir.
- Gölge, kıvrım ve kontur gölgesi yok: id'si olmayan, opaklığı 0.75'in altındaki yarı saydam öğeler silinir
  (yanak allıkları hariç; onlar düz pembe daire olarak kalır).
- CSS gradyanları düz renge çevrilir. Animasyonlu (id'li) öğelere dokunulmaz.
"""
import re, sys

def hx(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in (0,2,4))
def mix(a,b): return '#%02X%02X%02X'%tuple((x+y)//2 for x,y in zip(hx(a),hx(b)))

src=open(sys.argv[1],encoding='utf-8').read()
solid={}; drop=set()
for m in re.finditer(r'<(linear|radial)Gradient id="([^"]+)"(.*?)</\1Gradient>',src,re.S):
    kind,gid,body=m.groups()
    stops=re.findall(r'stop-color="(#[0-9A-Fa-f]{6})"(?:\s+stop-opacity="([\d.]+)")?',body)
    if any(o and float(o)<0.5 for _,o in stops): drop.add(gid); continue
    cols=[c for c,_ in stops]
    solid[gid]= cols[len(cols)//2] if kind=='radial' and len(cols)>2 else mix(cols[0],cols[-1])
# parıltı öğelerini sil
for gid in drop:
    src=re.sub(r'<(?:circle|ellipse|rect|path)[^>]*url\(#%s\)[^>]*/>'%gid,'',src)
for gid,c in solid.items():
    src=src.replace('url(#%s)'%gid,c)
# yarı saydam gölge/kıvrım öğeleri
def kill(m):
    t=m.group(0)
    if ' id="' in t or ' class="' in t or ' data-' in t or '<image' in t or 'F28B82' in t.upper(): return t
    op=re.search(r'\sopacity="([\d.]+)"',t)
    return '' if op and float(op.group(1))<0.75 else t
src=re.sub(r'<(?:path|rect|ellipse|circle|line|polygon)\b[^>]*/>',kill,src)
# göz parıltıları (küçük beyaz noktalar) yok: flat gözler tek renk
src=re.sub(r'<circle(?![^>]*\sid=")[^>]*\sr="(?:[01](?:\.\d+)?|2(?:\.[0-5])?)"[^>]*fill="#FFFFFF"[^>]*/>','',src)
# gece karartma katmanı daha hafif: flat renkler canlı kalsın
src=re.sub(r'(<rect id="tint"[^>]*opacity=")[\d.]+(")',r'\g<1>0.06\2',src)
# CSS gradyanları
def cssg(m):
    cols=re.findall(r'#[0-9A-Fa-f]{6}',m.group(0))
    return mix(cols[0],cols[-1]) if len(cols)>=2 else m.group(0)
src=re.sub(r'(?:linear|radial)-gradient\([^;"]*\)',cssg,src)
open(sys.argv[2],'w',encoding='utf-8').write(src)
print('düz renge çevrilen gradyan:',len(solid),'silinen parıltı:',len(drop))
