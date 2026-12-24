# 3D Reels atölyesi (24 Aralık 2026, kural 14 ve 15)

Bütün Reels'ler bu yolla üretilir. Kling kredisi gerekmez; tek ücretli kalem ElevenLabs seslendirmesidir (Reels başına ~300 kredi).
Nasıl çalışır: Blender (Cycles, işlemci) mekânı, eşyaları ve yazıları tek kare 3D çizer; karakterler kendi saydam görsellerinden konuşur, göz kırpar, başını çevirir, yorulur; katmanlar kamera hareketiyle birleşir.

## Kurulum (yeni oturumda, ~2 dk)
```
python3 -m venv /home/claude/bl && /home/claude/bl/bin/pip install bpy==5.3.1 numpy     # Python 3.13
pip install --break-system-packages opencv-python-headless numpy scipy                  # yoksa
```
Blender dosyaları `/home/claude/bl/bin/python` ile, film ve ses dosyaları normal `python3` ile çalışır. Uzun çizimi arka planda başlat (nohup), o sırada film dosyasını yaz. Çalışma sırasında bu klasörü `/home/claude/b3d` altına kopyala; bitince yeni dosyaları (görseller .webp) geri koy, ara videoları (sessiz.mp4, film.mp4, ses.wav) depoya ekleme.

## Dosyalar
- `ortak.py` Blender yardımcıları (malzeme, kutu, silindir, torna, yazı, ışık, kamera, `cek`). Renk: Khronos PBR Neutral.
- `yazi3d.py liste.json klasör [ad,ad]` 3D başlık (`satir`: [metin, boy, "#ön", "#yan"]) ve konuşma balonu (`balon`: satırlar, `kuyruk`: sol/sag/orta/yok). Yazı başına 4–12 sn.
- `esya.py`, `esya2.py` eşyalar: şapka, pasta, kura kavanozu, duman, konfeti, dijital saat, duvar saati, harf taşı, klasör, koli, pano, çay (sıcak/buzlu), sözlük sayfası, kupa.
- Mekânlar (hazır plakalar): `p1` yılbaşı deskosu + Aralık takvimi (desko.py), `p2` gece ve sabah deskosu (deskogece.py), `p3` gece koridoru koşu döngüsü, 4 numaralı kapı kapalı/açık (koridor.py). Yeni mekân ~2–5 dk çizilir.
- `kukla.py` karakter: `Kukla(ad, ölçek, isle=yorgun(kişi, 0–3), agiz=yorgun_agiz(...), uzat=px)`, `.katman(t, x, y, ölçek, yaw, pit, egim, goz, agz, es)`. `es=(-1,1)` aynalar. `agiz_izi(wav, t0)` sesten ağız hareketi çıkarır.
- `filmort.py` kamera (`Kam`), plaka, gölge, duman, konfeti, hız çizgisi, `pop` (yazı girişi), logo, koşucu (`--kare 1.5,3 out.png`, `--video out.mp4`; iki süreçte ~2–4 dk).
- `sesmot.py` telifsiz müzik ve efektler (pizzicato, marimba, tik, vuş, puf, boing, korna…), seslendirme işleme, −15 LUFS karışım.
- Hazır görseller: `p1` `p2` `p3` mekânlar, `e1` `e2` eşyalar (saydam). Hepsi .webp; `oku('x.png')` .png yoksa .webp dosyasını açar, yani film dosyalarında adlar .png kalır.
- `r1` Yılbaşı gönüllüsü, `r2` Bakıvermek, `r3` Tek seferde: tam örnekler (plan.py zamanlar, film.py, ses.py, yazi.json, yazi/). Yeni film en yakın örnek `r4`, `r5`… olarak kopyalanıp yazılır; klasörler yan yana kalmalı (`../p2/`, `../e2/`, `../ses/h/`).
- `r9.py` 9 Ocak Kimse Görmeden videosunun 3D yazıları (`json` listeyi yazar, `yerles` tam kareye oturtur); o videonun filmi `reels/kaynak/kimse-gormeden-1/`.
- `st/story.py` Reels kapağından Story duyuru karesi üretir (kapak karesi + "Cumartesi 10:00, Reels’te" etiketi + küçük logo).
- `ses/h/` bitmiş replikler (wav), `ses/kes.py` ElevenLabs kaydını cümlelere böler.

## Sıra
1. Senaryo: kanca (ilk 3 sn), 4–6 kısa sahne, kapanış yorum sorusu; 27–33 sn. Kapak cümlesi en fazla 7 kelime.
2. Ses: ElevenLabs eleven_v4. Anlatıcı Nergis hALSUJsnqdqp1bY0quM2 · Mert Piko TA7RCSTD5b2z14h1TDTX · Zeynep Elif i50A6Mcx7A7vVwCVZVeZ · Burak Lodos H9O566SFDhWxaXN6HGWC · Ela Deniz KAGDtM2gzDrjWlUp2KNe. Karakter başına tek çağrı, cümle aralarına [long pause]; `words` zamanlarıyla kesilir (ses/kes.py). Anlatıcı 1,06 hızlandırılır. Yazıya döküp kontrol etme aracı pahalı (~600 kredi): `words` listesi yeterli.
3. Yazı ve eşya listesi çizilirken film.py yazılır. 4. `--kare` ile kapağı (1,5. sn) ve her sahneyi gözle kontrol et. 5. `--video`, ses.py, ffmpeg ile birleştir.

## Öğrenilenler
- Kesik gövde: Mert ve Burak "ana" görselinin sol kenarı kesiktir; o kenar karenin dışında ya da başka karakterin arkasında kalmalı (sağda duracaksa aynala). Mecbursa `yan=(sol px, sağ px), dik=eğim` eksik omzu temiz kumaşla tamamlar; yalnızca gerçekten kesik olan tarafa ver (örnek: r3 kapaktaki Mert, `yan=(150,0), dik=.24`). Kapakta omuzları tam boyda kontrol et. Büstlerde `uzat` gövdeyi aşağı uzatır; karakter tek başınayken "ana" görselini kullan.
- Yazı kalabalık zeminde okunmaz: arka planı bulanıklaştır ya da koyulaştır. Balonun kuyruğu konuşanı göstermeli.
- Balon, başlık ve yüzler y 240–1600 arasında, sağda 60 px boşluk. Zaman geçen sahnede yorgunluk kademesi artar (kural 2).
