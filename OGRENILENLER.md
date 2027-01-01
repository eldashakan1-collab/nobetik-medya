# Öğrenilenler (revizelerden çıkan kalıcı kurallar)

Kullanıcı kararı (5 Aralık 2026): her revize notu yalnızca o içerik için değil, bundan sonraki BÜTÜN içerikler için bir ders olarak kaydedilir.

Nasıl çalışır:
- Her pencerenin başında bu dosyayı oku. Yeni içerik üretirken ve revize uygularken buradaki her kurala uy. Kurallar STRATEJI.md ve BOLUMLER.md ile çelişirse BU DOSYA geçerlidir (en yeni kullanıcı kararı).
- Her revizeyi uygularken notu genelleştir: "Bu not başka içeriklerde hangi kuralı gerektirir?" Kuralı aşağıya ekle (tarih, içerik, kullanıcının notu, çıkan kural). Gerekirse STRATEJI.md / BOLUMLER.md'deki çelişen satırı da düzelt.
- Kural eklenince takvimde henüz yayınlanmamış diğer içerikleri bu kurala göre tara; çelişen varsa kullanıcıya rapor et (onaylanmış içeriği kendiliğinden değiştirme).

## Kurallar

### 1. "Gündüz/gece dengesi" diye bir özellik YOK
- Tarih: 5 Aralık 2026 · İçerikler: 15 Aralık gönderisi (kum saati), 18 Aralık karuseli (karne)
- Kullanıcının notları: "Gece gündüz eşit değil sistemde böyle bir şey yok başka bir içerik yap" · "Geceler diye bir şey yok böyle bir ayrım yapmıyor sistem bunun yerine başka bir şey ekle"
- Uygulama: 6 Aralık, 15 Aralık gönderisi yeni konseptle değiştirildi ("Listenin tek bir son hâli olsun": yayınla + çalışan paneli, Excel/WhatsApp).
- Uygulama: 6 Aralık, 18 Aralık karne karuseli: "Geceler kime düştü?" yerine "Mesai kime fazla yazıldı?"; son karede "gündüz/gece dengesi" ifadesi silindi (-r2 dosyaları).
- Kural: Nöbetik nöbetleri gece/gündüz diye ayırmaz. "Gündüz/gece dengesi", "geceler kime düştü", "gece nöbetlerini eşit dağıtır" gibi hiçbir iddia ya da çıkarım kullanma. Adalet anlatılacaksa yalnızca "mesai adaleti" ve doğrulanmış diğer özellikler kullanılır. "Gece nöbeti" kelimesi yalnızca hikâye/mizah bağlamında (Gece 03:17 serisi, hashtag) geçebilir, ürün özelliği olarak değil.

### 2. Reels'te zaman ilerledikçe karakterler yorulur
- Tarih: 5 Aralık 2026 · İçerik: 12 Aralık Reels (Gece 03:17 · Bölüm 3: 16:00 → 08:00)
- Kullanıcının notu: "Saatler ilerledikçe karakterler daha yorgun olur ve saçı, görünüşü, makyajı vs biraz daha dağılır"
- Uygulama: 6 Aralık, reels/gece-0317-bolum-3-r2.mp4 (16:00 → 23:00 → 03:17 → 05:30 dört aşama: tutamlar, göz altı, ağırlaşan göz kapağı, solgunluk, solan allık/ruj, kırışan forma ve kalkan yaka, öne düşen baş).
- Kural: Zamanın aktığı her Reels'te karakterlerin görünümü saatle birlikte değişir: saç dağılır/tutamlar çıkar, göz altları belirginleşir, duruş çöker, yaka/forma kırışır, makyaj solar. Değişim kademeli ve aşama aşama olmalı (ör. 4 aşama); ilk sahneyle son sahne yan yana konunca fark açıkça görülmeli. Kontrol için ilk ve son kareyi Read ile karşılaştır.

### 3. Bütün içerikler FLAT (düz) çizim tarzında
- Tarih: 6 Aralık 2026 · Kullanıcı kararı: "İçerikler flat tarzında olsun; şu anki Reels'leri flat tarza göre güncelle"
- Kural (Reels, gönderi, Story, karusel hepsi):
  - Düz, tek renk dolgular. Gradyan yok (CSS ya da SVG fark etmez).
  - Işık hüzmesi, parıltı, iç gölge, yer gölgesi, kumaş kıvrımı ve yarı saydam gölgelendirme yok.
  - Gözlerde parlama noktası yok. Sade geometrik şekiller, net siluetler, sınırlı canlı palet.
  - Yanak allığı düz pembe daire olarak kalabilir.
- Reels'te: bölüm HTML'i hazır olunca render ETMEDEN ÖNCE `python3 tools/flatten.py reels/<bolum>.html reels/<bolum>-flat.html` çalıştır ve videoyu -flat.html'den üret. Animasyonlu öğeler (id, class, data- taşıyanlar) korunur; yorgunluk aşamaları gibi saydamlıkla açılan öğeler bozulmaz. Render sonrası ilk ve son kareyi Read ile kontrol et.
- Görsellerde (gönderi, Story, karusel): arka planlar düz renk, illüstrasyonlar düz vektör. `radial-gradient` / `linear-gradient` kullanma.

### 4. Gönderi ve karuselde marka şeridi
- Tarih: 14 Aralık 2026 · Kullanıcı kararı (Eldaş otomasyonundaki kurallar Nöbetik'e de uygulansın)
- Kural: Tek görsel gönderi ve karuselin HER karesinde altta 96 px beyaz marka şeridi olur: solda küçük Nöbetik logosu, sağda nobetik.com. Reels ve Story'de şerit YOK. Şerit varken görselin içine ayrıca logo koyma. Uygulama: render sonrası `python3 tools/marka_seridi.py girdi.png cikti-s.png --logo-sil`, takvime ve Metricool'a `-s.png` gider.

### 5. "Bölüm N" / "No N" yazılmaz, her içerikte seri adı yazılır
- Tarih: 14 Aralık 2026 · Kullanıcı kararı
- Kural: Reels açılış kartında, Story duyurusunda, başlıkta ve açıklamada "Bölüm 3", "No 1" gibi devamlılık/numara ifadesi kullanma. Yerine seri adı: "GECE 03:17 · GECE NÖBETİ HİKÂYELERİ", "SORUMLUNUN MASASI", "HEMŞİRE SÖZLÜĞÜ". Dosya adlarındaki numaralar yalnızca iç kullanım içindir.

### 6. Yapay zekâ görseli kullanan içerik
- Tarih: 14 Aralık 2026 · Kullanıcı kararı
- Kural: Videoya ya da görsele uyarı YAZILMAZ. Açıklamanın sonuna (hashtaglerden önce) tek cümle eklenir: "Görseller yapay zekâ ile hazırlanmış temsilî bir canlandırmadır." Takvim kaydına `ai: true` yazılır (panel Instagram'ın "Yapay zekâ ile üretildi" etiketini açar). Yapay zekâ görselindeki bozuk detaylar (el, yüz, yazı) yayından önce yakından kontrol edilir. Yapay zekâ ile logolu ürün üretilmez; yapay zekâ oyuncusu gerçek kullanıcı/müşteri gibi sunulmaz. Eski çizim karakterler (Defne, Can, Selin) için bu kural uygulanmazdı; Kling ile üretilen Ela, Burak, Zeynep, Mert için uygulanır (kural 11).

### 7. İçerik değişirse düzeltilip yeniden sıraya girer
- Tarih: 24 Aralık 2026 · Kullanıcı kararı: "onayı kaldırdık, sırası gelen paylaşılıyor"
- Kural: Sıradaki bir içerik için revize istenirse Metricool'daki gönderi taslağa alınır, düzeltilir ve onay beklemeden yeniden sıraya konur. Claude, istenmeyen bir değişikliği kendiliğinden yapmaz.

### 8. Ücretli kredi
- Tarih: 14 Aralık 2026 · Kullanıcı kararı
- Kural: Ücretli kredi (ElevenLabs ücretli kullanım, Higgsfield, OpusClip, vidIQ vb.) harcamadan önce maliyeti kullanıcıya bildir ve onay al. Ücretsiz hak içinde kalan kullanım (ElevenLabs ücretsiz planı, Speko başlangıç kredisi) için onay gerekmez, raporda belirtilir.

### 9. Onay adımı yok: sırası gelen paylaşılır
- Tarih: 24 Aralık 2026 · Kullanıcı kararı: "onayı kaldırdık, sırası gelen paylaşılıyor" (20 Aralık'taki "1 gün kala otomatik onay" kuralının yerine geçer)
- Kural: Hazırlanan içerik onay beklemeden doğrudan yayın sırasına girer ve saatinde paylaşılır. Bu yüzden sıraya koymadan önce son kontrolü Claude yapar: yazım, görsel ve video, kapak, doğrulanmış iddialar, bağlantılar, tarih. Eksiği olan içerik sıraya girmez. Revize istenen içerik düzeltilene kadar sıranın dışında kalır.

### 10. Günü geçmiş ve yayınlanmamış içerik yeniden planlanır
- Tarih: 24 Aralık 2026 · Kullanıcı kararı: "Paylaşılmayan günü geçen içerikleri tekrardan günlerini revize et"
- Kural: Yayın anı geçmiş ama yayınlanmamış içerik, aynı türün yarından itibaren ilk boş gününe taşınır ve doğrudan sıraya girer. Tarihe bağlı ifadeler yeni tarihe uymuyorsa önce düzeltilir. Raporlanır.

### 11. Karakterler: Ela, Burak, Zeynep, Mert; üretim Kling AI ile
- Tarih: 21 Aralık 2026 · Kullanıcı kararı: "İçerikleri hazırlarken Kling AI kullan … içeriklerde bu karakterleri kullan"
- Kural: Yeni her içerikte karakter olarak yalnızca karakterler/KARAKTERLER.md'deki karakterler kullanılır (28 Aralık'tan beri 8 kişi, kural 31) (Kling element id'leriyle, `<<<id>>>`). Eski Defne/Can/Selin çizimleri yeni içerikte kullanılmaz. Görsel ve video Kling AI ile üretilir (görsel: image_to_image + elements; video: image_to_video kling-video-v3_0 / v3_0_omni + elements). Tarz, referans sayfalarındaki 3B animasyon çizgi film tarzıdır; bu içeriklerde kural 3'teki flat zorunluluğu uygulanmaz (marka şeridi, yazı katmanı ve diğer kurallar geçerli). Bu karakterler yapay zekâ ile üretildiği için kural 6 uygulanır: açıklamaya yapay zekâ cümlesi + ai:true. Her karakter kişiliğine ve hikâyedeki rolüne uygun sahnede kullanılır.
- Ses: Kling videoları SESSİZ üretilir (native audio kapalı); seslendirme ElevenLabs ile eklenir (ücretsiz hak, Reels başına ~150 karakter). Kling ücretsiz kredi hesabı: sessiz 720p ≈ 6 kredi/sn.
- Kredi: Önce query_membership_and_credits. Kling kredisi 0 ise üretim yapılmaz; slot için senaryo ve Kling istemi hazırlanıp takvime "revize" durumunda, notu "Kling kredisi yok, istem hazır" olarak eklenir (otomatik onaylanmaz) ve raporda belirtilir. Kredi varsa her üretimin tahmini maliyeti kural 8'e göre önce kullanıcıya bildirilip onay alınır.
- Güncelleme (24 Aralık 2026): Reels'ler Kling kredisi beklemez, `tools/sahne3d` ile 3D üretilir (kural 15). Gönderi, karusel ve Story'de karakterlerin hazır saydam görselleri (`karakterler/kesim`) kullanılır; Kling yalnızca kredi varsa ve kullanıcı maliyeti onaylarsa (kural 8).

### 12. Biten serinin yerine yeni seri gelir
- Tarih: 13 Aralık 2026 (uygulama 22 Aralık) · İçerik: 9 Ocak Reels (Gündüz 08:00)
- Kullanıcının notu: "Bu seriyi bitir yeni seri yap bunun yerine"
- Uygulama: `seri/gunduz-0800` kapatıldı (aktif: false), videosu yayınlanmadı. Yerine aynı sıklıkta (ayda 1) "Kimse Görmeden" açıldı; ilk videosu 9 Ocak'ta.
- Kural: Kullanıcı bir serinin bitmesini isterse o seri kapatılır ve yeni bölümü yapılmaz. Yerine aynı sıklıkta yeni bir seri açılır; boşalan gün yeni serinin ilk içeriğiyle doldurulur ve raporda söylenir.

### 13. Beğeni çubuğu: kullanıcının zevki puanlardan öğrenilir
- Tarih: 22 Aralık 2026 · Kullanıcı kararı: "Her gönderinin altına ne kadar beğendiğini gösteren bir çubuk olsun, ben ona göre Claude öğretsin beğendiklerimi"
- Kural: Panelde her içeriğin altında 0–10 beğeni çubuğu var (`icerik.begeni`, `begeniT`). Yeni içerik üretmeden önce `ayarlar/begeni.notlar` okunur: her yeni içerikte en az iki "seviyor" özelliği kullanılır, "sevmiyor" özelliklerinden kaçınılır, yaklaşık her dört içerikten birinde yeni bir şey denenir. Bu dosyadaki kurallar, doğrulanmış iddialar, seri ve sıklık ayarları beğeni notlarından önce gelir.
- Sıradaki içeriğe 0–3 puan verilirse kullanıcıya bir satırla bildirilir ("istemiyorsan Revize iste"). İçerik puana bakılarak kendiliğinden değiştirilmez ya da sıradan çıkarılmaz.

### 14. Bütün Reels'lerde ilk 3 saniye ve kapak merak uyandırır
- Tarih: 24 Aralık 2026 · Kullanıcının notu: "Reels üretirken ilk 3 saniye merak uyandırsın, kapak fotoğrafı çok önemli, merak uyandıran dikkat çekici ve kanca başlıklar kullan, bu kurallar tüm Reels'ler için geçerli"
- Kural:
  - İlk 3 saniye bir kancadır: yarım bırakılmış bilgi, beklenmedik soru ya da şaşırtıcı an. Seri adı kartıyla AÇILMAZ; seri adı yalnızca küçük etikettir.
  - Kapak = videonun 1,5. saniyesindeki kare. Büyük ve ifadeli yüz, dikkat çeken renk, en fazla 7 kelimelik iri kanca başlık (en az 110 px). Profil ızgarası 3:4 kırptığı için yüz ve başlık y 240–1680 arasında kalır; 200 px genişlikte küçültülünce de okunur.
  - Başlık cevabı söylemez ama yanıltmaz: merakın cevabı videonun içinde verilir. Doğrulanmamış iddia, korku ve tık tuzağı yok.
  - Kapanış yine bir yorum sorusudur.

### 15. Reels'ler 3D üretilir
- Tarih: 24 Aralık 2026 · Kullanıcının notu: "Reels'leri 3D olarak üret, şu ankileri 3D'ye çevir tarz olarak"
- Kural: Bütün Reels'ler 3D animasyon tarzında: 3D karakterler (kural 11), 3D mekân, eşya ve yazı. Reels'te düz çizim kullanılmaz; kural 3 Reels için geçersizdir.
- Uygulama: Takvimdeki 26 Aralık, 2 Ocak ve 16 Ocak Reels'leri 3D'ye çevrildi; 9 Ocak'ın açılışı ve yazıları yenilendi. Üretim yolu: tools/sahne3d/OKU.md (Blender mekân, eşya ve yazı + konuşan karakterler; Kling kredisi gerekmez). Kural 11'deki "kredi 0 ise üretme" maddesi Reels için geçersizdir.

### 16. Marka renkleri, logo ve maskot
- Tarih: 24 Aralık 2026 · Kullanıcı kararı: "renk kodlarını sen seç bize uygun olanları … içerikler de bu kodlara uygun olarak üretilsin"; "maskot oluştur … kullanmak istersen bunlardan faydalan"
- Kural: Yeni gönderi, karusel ve Story'ler paneldeki Marka renkleri kodlarıyla hazırlanır; bu renklerin açık ve koyu tonları da kullanılabilir, başka renk ailesi (mor, pembe, kırmızı gibi) kullanılmaz. Karakterlerin kendi görselleri ve emojiler bunun dışındadır. Reels'te yazı, etiket ve arka plan vurguları da aynı renklerden seçilir. Logo, paneldeki ilk logodur. Maskot Nöbi (kepli mavi yuvarlak karakter) uygun gönderi ve Story'lerde yardımcı olarak kullanılabilir; dört karakterin yerine geçmez ve her içeriğe konmaz.
- Uygulama: Kaynak panelin `ayarlar/marka` belgesidir. Üretimden önce belgeyi oku, `veri/marka.json` ile farklıysa dosyayı eşitle. HTML hazır olunca `python3 tools/marka_renk.py kontrol dosya.html` çalıştır; "PALET DIŞI" çıkan renk değiştirilmeden içerik sıraya alınmaz. 24 Aralık'ta sıradaki 9 içeriğin görselleri palete çevrildi (`-m` ekli dosyalar).

### 17. Mesajlar kısa olur, sonunda panel linki bulunur
- Tarih: 24 Aralık 2026 · Kullanıcı kararı: "Her mesajın sonunda panel linki gönder ve açıklamaların uzun olmasın mesajlarda"
- Kural: Kullanıcıya giden her mesaj kısa tutulur (ne değişti, gerekiyorsa kullanıcıdan ne bekleniyor). Mesajın en altında bağlantı ya da adres yerine panelin YAPIT KARTI gösterilir (kullanıcı kararı 24 Aralık 16:11: "bunun yerine yapıt kartı olarak gönder"): open_artifact, slug 2d2af2e0-3775-4080-854d-99f34d955310; kart HEP EN ALTTA durur (kullanıcı kararı 24 Aralık 16:16: "hep mesajın en altında olsun, üstte olmasın"): önce mesaj SendUserMessage ile gönderilir, SONRA kart açılır ve kartın altına başka metin yazılmaz; metne bağlantı yazılmaz. Panel o turda zaten güncellendiyse kart kendiliğinden çıkar. Araç yoksa yedek: [**▶ Firma Yönetim Paneli**](https://claude.ai/artifact/6aVjrvGnLgUtYimYbizT59)
- Uygulama: İçerik değişikliği raporundaki "📅 Paylaşım takvimi" listesi kalır; açıklama satırları kısadır. Değişiklik yoksa mesaj gönderilmez.

### 18. İçerik kalitesi: izlenen, gönderilen, kaydedilen içerik
- Tarih: 24 Aralık 2026 · Kullanıcı kararı: "İçeriklerin kalitesini arttır, izlenmeler az, dikkatli yap, içerikleri keşfete düşmesini sağla, daha çok incele"
- Ölçüm (24 Aralık, Metricool): 4 Reels'in izlenmesi 1.247–1.379; gönderi ve karuseller yalnızca 3–12. Reels'te izleyenlerin %62–75'i ilk 3 saniyede geçti, ortalama izleme 7–11 saniye (videolar 30–32 sn), paylaşım 0–3. En iyi yayın saati 10:00 (değişmedi). Keşfet garanti edilemez; hedef bu ölçüleri düzeltmektir.
- Kural (yeni Reels):
  - Uzunluk 15–20 saniye (en fazla 22). Tek fikir, tek hikâye. Kanca başlığın TAMAMI ilk 0,5 saniyede okunur; ilk karede hareket ya da beklenmedik durum vardır.
  - Her 2–3 saniyede yeni bir olay (yeni söz, kişi, dönüş). Cevap son 3 saniyede verilir; son kare ilk kareye bağlanır (döngü).
  - "Bunu … arkadaşına gönder" denecek kadar tanıdık bir servis anı seçilir. Açıklamada somut bir gönderme çağrısı (kime ve neden) + tek yorum sorusu bulunur. İlk satır kancadır.
  - Aynı kanca kalıbı art arda iki Reels'te kullanılmaz.
- Kural (gönderi, karusel): ilk kare bir soru ya da servis cümlesidir, ürün tanıtımı değildir; son karede "kaydet" ya da "gönder" çağrısı olur. Karakterli ve mizahi olan tercih edilir.
- Uygulama: Her çalışma penceresinde üretimden ÖNCE son yayınlanan içeriklerin ölçüleri okunur (OTOMASYON.md "Performanstan öğrenme"); iyi giden kanca, konu ve uzunluk tekrarlanır, kötü giden bırakılır.

### 19. Her Reels'in ayrı kapağı olur
- Tarih: 24 Aralık 2026 · Kullanıcı kararı: "Her reels için bir kapak düzenle … dikkat çekici, keşfette tıklamaya sevk eden, merak uyandıran kapak olsun, kanca başlıklar da kullan her kapak için"
- Kural: Kapak videodan ayrı bir 1080×1920 JPG'dir (`tools/sahne3d/kapak.py`; yazılar `yazi3d.py kp/yazi.json`). Tek büyük ve ifadeli yüz, marka renginde ışın demetli ya da ikiye bölünmüş zemin, beyaz + sarı iri 3D kanca (en fazla 7 kelime), küçük seri etiketi. Yüz ve başlık y 240–1680 arasında kalır; 200 px'te okunur. Başlık cevabı söylemez, yanıltmaz. Videonun açılış yazısının aynısı olmak zorunda değildir ama aynı hikâyeyi anlatır.
- Uygulama: Dosya `kapaklar/<tarih>-<kisa-ad>.jpg`; içerik belgesinde `kapak:{id, raw, alt}` (asset + raw). Metricool'da `videoThumbnailUrl` = kapak raw (`videoCoverMilliseconds` verilmez). Panelde Reels sola kaydırılınca görünür. Kural 14'teki "kapak = 1,5. saniye" maddesi yerine bu geçer; ilk 3 saniye kuralı sürer.

### 20. Akış değişince takvim yeniden dizilir
- Tarih: 24 Aralık 2026 · Kullanıcı kararı: "gönderi paylaşma sıklığını değiştirdiğimde ya da yeni seri eklediğimde paylaşım takvimini tekrardan güncelle, paylaşılmayanlar güncellensin, yeni eklenen ya da güncellenenleri sıralamaya al"
- Kural: Seri ekleme, silme, aktif/pasif ve sıklık değişikliğinden sonra paylaşılmamış içerikler yeni sıklığa göre taşınır, yeni seriler sıraya girer. Tarihe bağlı içerik (`sabit:true`: yılbaşı, ay başı, karne günü, duyurusu yapılmış gün) taşınmaz. Pasif ya da silinmiş serinin hazır içeriği yerinde kalır ve paylaşılır; yenisi üretilmez.
- Uygulama: Tek plan kaynağı `tools/plan.js` (panel de aynı işlevi kullanır). Yeni içerik üretirken tarihe bağlıysa belgeye `sabit:true` yazılır.

### 21. Önce eksik kalan iş tamamlanır
- Tarih: 24 Aralık 2026 · Kullanıcı kararı: "her iş bir önceki otomatik çalıştırmadan ya da benim işimden eksik kalan varsa önce onu tamamlasın, tüm kurallara bunu ekle"
- Kural: Her çalışma penceresinde üretimden önce eksik iş listesine bakılır; eksik varsa yeni içerikten, seri işlemeden ve "zaten üretilmiş, bitir" kontrolünden ÖNCE tamamlanır. Pencere dışında üretim gerektiren eksik yapılmaz, sıradaki pencereyi bekler. "Tekrar deneme" kuralı aynı pencere içindir; yarım iş bir sonraki pencerede sürdürülür.
- Uygulama: Liste panel veritabanında `ayarlar/yarim` = {isler:[{is, kaynak:"otomatik"|"kullanici", nerede (depo yolu ya da içerik kimliği), kaldigi, t}], guncelleme}. Uzun bir işe BAŞLARKEN satır eklenir, her adımda `kaldigi` güncellenir ve dosyalar push edilir, iş bitince satır silinir; böylece limit aniden bitse de sonraki çalışma nereden süreceğini bilir. Sohbette verilen bir iş tamamlanamadan kalırsa sohbetteki Claude da aynı listeye yazar. Listede yoksa da depoda yarım Reels klasörü ve "bekliyor"/"revize" kayıtları kontrol edilir. Eksik iş tamamlanınca raporda bir satırla söylenir.

### 22. Panelden "İçerik üret" isteği çalışma saatini beklemez
- Tarih: 24 Aralık 2026 · Kullanıcı kararı: "1 haftalık 2 haftalık 3 haftalık 1 aylık tıkladığımda ona göre içeriğini üretsin … ve günlerini düzenlesin"
- Kural: Kullanıcı Akış'ta 1 hafta / 2 hafta / 3 hafta / 1 ay düğmesine basarsa o süredeki boş yerler, çalışma saati dışında da olsa ilk saat başı kontrolünden itibaren üretilir. Düğmeye basılmadıkça saat dışında üretim yine yapılmaz (17:01 kararı sürer).
- Uygulama: `ayarlar/istek`; ayrıntı OTOMASYON.md "Panelden içerik üretme isteği".

### 23. Devirde "rapor" değil "order" denir
- Tarih: 24 Aralık 2026 · Revize notu (Vardiya Devri, 27 Aralık): "Raporda değil orderda desin"
- Kural: Nöbet devri ve hasta işleri anlatılırken "raporda yazıyor/yazmıyor", "hepsi raporda" yazılmaz; "orderda" denir. Vardiya Devri serisinin açılış cümlesi: "Orderda yazmıyor ama… sana bırakıyorum." İzin türü olan "rapor" (izin, rapor, boş gün istekleri) bu kuralın dışındadır.

### 24. Hemşireler birbirine "hocam" demez, ismiyle seslenir
- Tarih: 24 Aralık 2026 · Revize notu (Sorumlunun Masası, 2 Ocak): "Hocam demez hemşireler birbirine isimleri ile seslenir"
- Kural: Konuşma balonu, seslendirme, açıklama ve mesajlaşma ekranlarında hemşireler birbirine Ela, Burak, Zeynep, Mert diye seslenir; "hocam" kullanılmaz. Sorumlu hemşire Merve'dir, ona "Merve abla" denir (kural 31); başka yeni ad uydurulmaz.
- Güncelleme (27 Aralık 2026) · İçerik: 15 Ocak karuseli (İstekler geldi) · Kullanıcının notu: "Hocam değil sorumluya genelde abla yada abi diyoruz" · Uygulama: "hocam" yerine "abla" (-r2 dosyaları).

### 25. Bilgi kutusu: mesleği tanı, içerik nokta atışı olsun
- Tarih: 27 Aralık 2026 · Kullanıcı kararı: "bilgi olsun, butonun amacı içerik hazırlarken daha iyi anla diye, içerikler ve senaryolar daha nokta atışı olsun ve mesleği tanı diye yazıyorum … bu bilgilere bağlı kalıp yaratıcılığını kaybetme, tamamen görmezden de gelme"
- Kural: Yeni içerik üretmeden önce `ayarlar/bilgi` okunur. Senaryo, diyalog, kanca ve örnekler bu gerçek durumlarla beslenir ki hemşire "bu tam bizim servis" desin. Bilgi malzemedir, kalıp değildir: cümleler aynen kopyalanmaz, içerik dert listesine dönmez, aynı bilgi aynı hafta iki içerikte kullanılmaz; yeni bir açı, espri ya da duygu eklenir. Yaklaşık her üç içerikten ikisi bilgiden beslenir, biri serbest fikirdir.
- Yeni bilgi yazılınca önümüzdeki 7 günün sıradaki içerikleri gözden geçirilir; yalnızca gerekiyorsa güncellenir. İyi olan ve 8+ puan almış içerik kalır.
- Sınır: Mobbing, sendika, yönetici ve kurum konuları arka plandır; kimse hedef gösterilmez, siyaset ve kurum eleştirisi yapılmaz, dayanışma diliyle dokunulur. Bilgilerden rakam uydurulmaz.

### 26. Her hikâye mutlu sonla bitmez
- Tarih: 27 Aralık 2026 · İçerik: 9 Ocak Reels (Sorumlunun Masası: 06:10'da telefon titredi)
- Kullanıcının notu: "Mutlu sonla bitmesin hep gelecek birisini bulamaya bilir"
- Uygulama: 27 Aralık, Burak da gelemiyor; 06:24'te "Gelecek kimse yok. Bugün eksiğiz." (reels/sorumlunun-masasi-3-3d-r2.mp4, kaynak tools/sahne3d/r13).
- Kural: Serviste yaşanan sorunlar (eleman yetersizliği, son dakika raporu, boş kalan nöbet) her içerikte sihirli biçimde çözülmez. Gerçekte çoğu zaman kimse bulunamaz; senaryolar bu gerçeği saklamaz. Sonlar dönüşümlü olur: bazen sıcak/mizahi, bazen gerçekçi ve buruk ("bugün eksiğiz"). Buruk sonda suçlama ya da kurum eleştirisi yapılmaz; dayanışma ve tanıdıklık duygusu verilir. Aynı hafta iki "her şey yoluna girdi" sonu kullanılmaz.
- Güncelleme (28 Aralık 2026) · Bilgi kutusu: "çözdüğümüz sorunları da sorun olduğunu göstersin … liste yapmanın zorlukları ince ince işlenmeli … hep mutlu sonla bitmemeli çünkü bizim uygulamayı kullanmıyor olarak işliyoruz" · Kural: Hikâyelerdeki karakterler Nöbetik'i kullanmaz; Nöbetik'in çözdüğü dertler (liste yapmak, ay ortasında değişen liste, rapor, istekler, değişimler) hikâyede gerçek bir dert olarak, ayrıntısıyla gösterilir ve hikâyenin içinde uygulamayla çözülmez. Ürün yalnızca gönderi/karusel açıklamasındaki yumuşak yönlendirmede geçer.

### 27. Konuşurken ağız, söylenen harfe göre hareket eder
- Tarih: 27 Aralık 2026 · İçerik: bütün 3D Reels'ler · Kullanıcının notu: "Konuşmalardaki ağız hareketleri çok gerçekçi durmuyor"
- Kural: Konuşan karakterin ağzı ses yüksekliğine göre açılıp kapanmaz; söylenen her harfe göre şekil alır. M, B, P'de dudaklar kapanır; O, Ö, U, Ü'de yuvarlanır; A, E'de çene iner; I, İ'de yayılır; F, V'de alt dudak dişe değer; S, Ş, Z'de dişler yaklaşır. Harfler birbirine akar, vurguda ağız daha çok açılır, susunca yüzün kendi ifadesine döner. Yorgun yüzlerde de aynıdır.
- Uygulama: `tools/sahne3d/agiz.py`, `ses/metin.json`, `ses/harf.py` (ücretsiz, kredi harcamaz); adımlar OKU.md "Sıra" 2 ve 6. 30 Aralık–24 Ocak arasındaki 10 konuşmalı Reels yeniden üretildi (`-a.mp4` dosyaları). 26 ve 27 Aralık videoları yayımlandığı için eski hâliyle kaldı.
- Kontrol: Yeni replik metin.json'a yazılıp harf.py çalıştırılmadan film üretilmez; her konuşan karakterin en az bir repliği ardışık karelerle gözle kontrol edilir.

### 28. Mevzuat paylaşımı 3 kaynaktan doğrulanır ve taze hazırlanır
- Tarih: 27 Aralık 2026 · İçerik: Mevzuat Molası serisi · Kullanıcının kararı: "gerçek, güvenilir ve güncel olan farklı 3 kaynaktan teyit et, bir havuz oluştur… haftalık hazırlansın çünkü güncel olması önemli"
- Kural: Her mevzuat içeriği yayından en fazla 2 gün önce hazırlanır ve o gün birbirinden bağımsız 3 kaynaktan yeniden doğrulanır; en az biri resmî kaynak ya da tam metin olur. Kaynaklar çelişirse paylaşılmaz. Karede kanun, madde, kimleri kapsadığı, son kontrol tarihi ve "hukuki danışmanlık değildir" notu bulunur.
- Uygulama: OTOMASYON.md "Mevzuat Molası", havuz veri/mevzuat-havuzu.json.

### 29. Mesleki bilgi içeriği kılavuza dayanır, tedavi önermez
- Tarih: 27 Aralık 2026 · İçerik: Cep Notu serisi · Kullanıcının kararı: "Bu mantıkta bir tane de hemşirelikle ilgili bilgi içeren içerik içeren sistem kur"
- Kural: Her bilgi 3 bağımsız kaynaktan doğrulanır; en az ikisi kılavuz, resmî sağlık kurumu, uzmanlık derneği ya da hakemli yayındır. Doz ve tedavi önerisi verilmez; kaynaklar farklı rakam veriyorsa rakam yazılmaz. "Kurumunun protokolü ve hekim istemi esastır" notu bulunur.
- Uygulama: OTOMASYON.md "Cep Notu", havuz veri/bilgi-havuzu.json.

### 30. Gündem içeriği öne geçer, aynı konudaki planlı içerik haftaya kayar
- Tarih: 28 Aralık 2026 · İçerik: 47.094 TL karuseli ve Mevzuat Molası (6 saat) · Kullanıcının notları: "Bunu bugün paylaş" / "Haftaya bir güne planla"
- Kural: Gündem içeriği hazırlandığı gün, o günün ana saatinde (10:00; geçtiyse en yakın iyi saatte) paylaşılır. Aynı gün aynı konuda iki içerik çıkmaz; planlı olan ertesi haftanın kendi serisine ait boş yerine taşınır.
- Taşınan içerikte "bir ay önce", "dün" gibi eskiyen ifade kalmaz. Taşınan mevzuat ya da bilgi içeriği yayından önceki son çalışma penceresinde 3 kaynaktan yeniden doğrulanır, "son kontrol" tarihi güncellenir. Şu an bekleyen: `2026-12-28-1000` (8 Ocak 10:00).

### 31. Servis 8 kişi; her içeriğe yalnızca uygun karakterler girer
- Tarih: 28 Aralık 2026 · Kullanıcı kararı: "Yeni karakterler getirdim, toplam servis 8 kişilik artık" · "Kesinlikle koyma, içeriğe uygun karakter ve kişileri koy, sadece 1 kişi ise 1 kişi"
- Kural: Karakterler Ela, Burak, Zeynep, Mert, Deniz, Alp, Selin ve sorumlu hemşire Merve'dir (karakterler/KARAKTERLER.md). Her içeriğe yalnızca hikâyenin gerektirdiği karakterler konur; tek kişilik hikâye tek karakterle anlatılır, kalabalık ya da tanıtım için karakter eklenmez. Sorumlu hemşire artık adsız değil: ekip ona "Merve abla" der (kural 24'ü günceller).
- Uygulama: Yeni dört karakterin saydam kesimleri, ağız ayarı ve sesi hazırlanana kadar onları gerektiren içerik sıraya alınmaz. Sıradaki hazır içerikler değiştirilmez.

### 32. Serviste "mola" değil "dinlenme" denir
- Tarih: 28 Aralık 2026 · İçerik: 6 Ocak Reels (Hemşire Sözlüğü) · Kullanıcının notu: "Mola değil dinlenme olsun … son hep birlikte mavi kod 3 numara arrest oldu diye diyerek birisi gelsin ve koşarak herkes odaya gitsin"
- Uygulama: 28 Aralık, kelime "dinlenme"; Burak "Beş dakika dinleneyim" der, serum ve telefonla bölünür, sonda Ela "Mavi kod! 3 numara arrest!" der, herkes koşar (reels/hemsire-sozlugu-2-3d-r2.mp4, kaynak tools/sahne3d/r15).
- Kural: Hemşirelerin ara vermesi "mola" diye değil "dinlenme" diye anlatılır. Servis hikâyeleri gerçek acil durumla (mavi kod gibi) kesilebilir; o an mizah durur, ekip birlikte koşar. Acil an alay konusu yapılmaz.

### 33. Yardım, hemşirelik işleri üzerinden gösterilir
- Tarih: 28 Aralık 2026 · İçerik: 17 Ocak Reels (Kimse Görmeden) · Kullanıcının notu: "Burak herkese çay getirir değil herkese yardım eder olsun (hemşirelik işleri anlamında) en son bir kişi yardım eder"
- Uygulama: 28 Aralık, Burak hastayı çevirmeye, damar yolu açmaya ve doz kontrolüne yardım eder; kendi dosyaları yarım kalır; sonda Ela dosyalarını alır: "Dosyaların bende. Otur biraz." (reels/kimse-gormeden-2-3d-r2.mp4, kaynak r16, yeni kapak).
- Kural: Karakterlerin iyiliği ve dayanışması çay getirmek gibi servis dışı işlerle değil, mesleğin kendi işleriyle anlatılır (hasta çevirmek, damar yolu, doz kontrolü, dosya, pansuman). Yardım edenin kendi işinin yarım kalması gerçek bir derttir; karşılığında ona da biri yardım eder.

### 34. Devirde kalan işler gerçek iş listesiyle gösterilir
- Tarih: 28 Aralık 2026 · İçerik: 20 Ocak Reels (Hemşire Sözlüğü: bir şey yok) · Kullanıcının notu: "Çoktan damaryolu, eksik pansuman, tedavi arabası boş, yatış yapılmayan hasta dosyası bunlar üst üste gelsin ve karakter yığının altında kalsın en son teslim verene sinirlensin"
- Uygulama: 28 Aralık, açılacak damar yolları, eksik pansumanlar, bomboş tedavi arabası ve yatışı yapılmamış dosya Zeynep'in üstüne yığılır, Zeynep altında kalır, sonda "Mert! Hani bir şey yoktu?!" der (reels/hemsire-sozlugu-4-3d-r2.mp4, kaynak r17).
- Kural: Devirden kalan iş anlatılırken genel "yatış, ilaç, konsültasyon" yerine servisin gerçek eksikleri kullanılır: açılmamış damar yolu, yapılmamış pansuman, eksik tedavi arabası, yatışı yapılmamış dosya. Teslim alan, teslim verene kızabilir; kızgınlık kişisel hakarete dönmez, tanıdık bir servis anı olarak kalır.

### 35. İlham profillerinden yalnızca ilham alınır, kopya kesinlikle yok
- Tarih: 30 Aralık 2026 · Panel: Ayarlar → İlham · Kullanıcının kararı: "Burdan kesinlikle kopyalamasın sadece ilham alsın"
- Kural: `ayarlar/ilham`daki profillerden yalnızca genel ilkeler öğrenilir (konu alanı, kanca türü, tempo, düzen mantığı, ton). Cümle, başlık, açıklama, görsel, video, ses, karakter, çekim sırası ya da özgün bir fikir/format alınmaz; çeviri ve "biraz değiştirilmiş" hâli de kopyadır. Profilin medyası indirilip kullanılmaz, profil adı içerikte geçmez.
- Kopya testi: içerik ile kaynak gönderi yan yana konduğunda "bundan alınmış" denebiliyorsa içerik baştan yazılır. Bir içerik tek bir gönderiye dayanmaz; en az iki farklı ilke ile kendi bilgimiz (kural 25) birleştirilir.
- Güncelleme (31 Aralık 2026) · İçerik: 6 Ocak Reels · Kullanıcının notu: "Burak … 'servis rahat, beş dakika dinleneyim' desin. Arrestten önce hasta düştü desin bir kişi de. Telefon seni istiyor yerine telefondan seni istiyorlar desin" · Kural (32'ye ek): Dinlenme sahnesi "Servis rahat" sözüyle açılır, işler büyüyerek gelir (serum, telefon, hasta düştü, mavi kod). "Telefon seni istiyor" denmez, "Telefondan seni istiyorlar" denir. Acil haberi veren karakter gülümsemez.

### 36. Liste asılır asılmaz gelen değişim, sorumlunun derdidir
- Tarih: 31 Aralık 2026 · İçerik: 2 Ocak Reels (Listeyi astım) · Kullanıcının notu: "Sorumlu burada listenin hemen değişmesinden dert yansın"
- Uygulama: 31 Aralık, "liste aynı kaldı" ve konfeti kaldırıldı; anlatıcı sorumlu "Üç gece uğraştım o listeye. Daha bandı kurumadan değişti! Şimdi hepsi baştan." der, listenin üstü çizilir, herkes gider, sorumlu listeyle kalır (reels/sorumlunun-masasi-2-3d-r3.mp4, kaynak r18).
- Kural: Sorumlunun Masası'nda değişim istekleri tatlıya bağlanmaz; emeğin boşa gitmesi ve işin baştan başlaması sorumlunun ağzından söylenir. İsteyen arkadaşlar suçlanmaz, mizah tanıdıklıktan gelir. Çözüm olarak uygulama gösterilmez (kural 26).

### 37. Çekingen istekler, iş hayatından sırlar, "boşluk" sözü
- Tarih: 31 Aralık 2026 · İçerikler: 2, 3, 9, 13 Ocak Reels ve 26 Ocak gönderisi · Kullanıcının notları: "daha 1 gün bile olmadı desin, isteklerde bu kadar şevkle olmasın biraz çekinerek söyleyebilirler" · "Bunu kişisel hayat yerine iş hayatı hemşirelikle ilgili olabilir" · "En son şu soruyu sorsun peki bu durum kimin suçu" · "İlk olarak bir arkadaşı telefondan çaya çağırsın, hemen geliyorum desin, sonra arka arkaya işler gelsin, onlara hemen demesin tamam desin, en son arkadaşı arasın hemen demiştin desin sitemli bir şekilde" · "Herkesin izni var yerine boşluğu var olsun"
- Kural: İstekler çekinerek söylenir (“Şey…”, “Ayıp olmazsa…”); hevesli ya da neşeli istenmez. Kimse Görmeden’de sırlar özel hayattan değil iş hayatından seçilir (soğuyan çay, nöbet sonu notu, odalara son bakış). “Hemen” sözü yalnız arkadaşa bir kez verilir, işlere “Tamam” denir. “İzin” yerine “boşluk/boş” yazılır. Zor biten hikâye “Peki bu durum kimin suçu?” diye sorabilir; videoda kimse suçlanmaz.
- Düzeltme (kural 36'ya): "Daha bandı kurumadan değişti" yerine "Daha bir gün bile olmadı!" denir.

### 38. Konuşmasız bilgi Reels'i biraz daha hızlı akar
- Tarih: 1 Ocak 2027 · İçerik: 7 Ocak Reels (Bu ışık parmağında ne arıyor?) · Kullanıcının notu: "Biraz daha hızlandır çok az"
- Uygulama: video ve ses %8 hızlandırıldı, 17,2 sn → 16,0 sn (reels/bu-isik-ne-ariyor-3d-v2.mp4); kapak aynı kaldı.
- Kural: Konuşmasız, ses efektli "içeride ne oluyor" Reels'lerinde sahneler kısa tutulur, toplam süre 15–16 saniyeye yakın olur; her yazı yalnızca okunacak kadar ekranda kalır.

### 39. Dopamin kurgusu: her Reels risk, büyük soru, ters köşe ve yeniden kancayla kurulur
- Tarih: 1 Ocak 2027 · İçerik: 2 Ocak Reels (Sorumlunun Masası) · Kullanıcının kararı: "Beğendim yenisi olsun … son attığım dopamini kurallara koy, öğrenme olarak kullan"
- İlke: İnsan ödülden çok, sonucu belirsiz olana bakar. Sonuç baştan söylenmez.
- Adım 1, tarama (üretimden önce senaryoda, sonra bitmiş videoda): sıkılma anları zaman koduyla 🔴 işaretlenir ve düzeltilmeden sıraya alınmaz. Bakılacaklar: ilk 3 saniye merak açıyor mu; boş ya da değişmeyen kadraj, tekdüze anlatım, gereksiz giriş, ölü sessizlik var mı; yeni merak açılmadan 8 saniye geçiyor mu; her 5–8 saniyede ritim değişiyor mu.
- Adım 2, yapı: (1) Başa risk: kim, ne kaybedecek, ne kadar süre. (2) Hemen arkasından kapanmayan büyük soru ("Kaç dakika dayanacak?"; süre gerçekçi olur, kural 40). (3) Ortadan sonra ters köşe: izleyici A'yı beklerken B olur ("BİTTİ!" derken "ben vazgeçtim"). (4) Her 7–10 saniyede yeniden kanca: yeni küçük soru, sayı ya da görsel sürpriz.
- Adım 3, zaman kodlu plan: her Reels'in kurgu planında vurgu yakınlaşması (1,00→1,15 civarı), kritik cümlede müzik kesimi (0,5–1 sn tam sessizlik; konuşmalı ters köşede cümle bitene kadar sürebilir) ve ekrana giren yazı/nesne anı saniyesiyle yazılır. Son soru başa bağlanır.
- Sınırlar: Risk ve ters köşe gerçek servis hayatından gelir; uydurma rakam/iddia, hasta ya da acil durum üzerinden ucuz gerilim yok. Kural 26, 31, 36, 37, 38 geçerlidir. Konuşmasız kısa bilgi Reels'inde aynı sıra daha sade uygulanır. HyperFrames kodu yalnız istenirse üretilir.
- Örnek: tools/sahne3d/r25 (plan.py, film.py), reels/sorumlunun-masasi-2-3d-r6.mp4.

### 40. Hikâyedeki süreler servis gerçeğine uyar
- Tarih: 1 Ocak 2027 · İçerik: 2 Ocak Reels (Sorumlunun Masası) · Kullanıcının notu: "3 saniye gerçekçi değil 15 dakika daha gerçekçi olur"
- Uygulama: gerçek zamanlı 3 saniyelik sayaç yerine hızlı akan "0 dk → 15 dk" sayacı; "Kaç dakika dayanacak?", "15 DAKİKA!", "Senin listen kaç dakika dayandı?" (reels/sorumlunun-masasi-2-3d-r6.mp4, kaynak r25). Kapak ve geri kalanı aynı.
- Kural: Mizah için bile süre, sayı ve sayaçlar serviste gerçekten yaşanabilecek değerde olur (liste asıldıktan sonra ilk istek saniyeler değil, dakikalar sonra gelir). Uzun süre videoda hızlı akan sayaçla gösterilir; sayaç, ekrandaki yazı, ses, açıklama ve yorum sorusu aynı birimi kullanır. Kural 39'daki süre sorusu da buna uyar.
