"""Takvim kaydı aynası üretir: veri/icerik/<id>.json (22 Aralık 2026).
Python'dan: from kayit import yaz  ->  yaz(tarih, saat, tur, baslik, aciklama, medya, seri, durum='bekliyor', ai=False, gecmis=[], metricool=[], not_='')
medya: [(asset_id, 'gorseller/x.png', alt)] ; uzantıdan tip belirlenir.
"""
import json, os, datetime
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW='https://raw.githubusercontent.com/eldashakan1-collab/nobetik-medya/main/'
def simdi(): return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def yaz(tarih,saat,tur,baslik,aciklama,medya,seri,durum='bekliyor',ai=False,gecmis=(),metricool=(),not_='',begeni=None,begeniT=None):
    assert aciklama.count('#')<=5, 'en fazla 5 hashtag'
    assert 'NöbetiX' not in aciklama+baslik
    if ai and tur!='STORY': assert 'Görseller yapay zekâ ile hazırlanmış temsilî bir canlandırmadır.' in aciklama
    d={'tarih':tarih,'saat':saat,'tur':tur,'baslik':baslik,'aciklama':aciklama,
       'medya':[{'id':i,'tip':'video' if p.endswith('.mp4') else 'image','raw':RAW+p,'alt':a} for i,p,a in medya],
       'durum':durum,'not':not_,'seri':seri,'gecmis':list(gecmis),'metricool':list(metricool),'guncelleme':simdi()}
    if ai: d['ai']=True
    if begeni is not None or begeniT: d['begeni']=begeni; d['begeniT']=begeniT   # beğeni çubuğu puanı korunur
    kid=f"{tarih}-{saat.replace(':','')}"; yol=f'{R}/veri/icerik/{kid}.json'
    json.dump(d,open(yol,'w',encoding='utf-8'),ensure_ascii=False,indent=1); print(yol, len(aciklama)); return yol
