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

### 7. Onaylı içerik değişirse yeniden onay
- Tarih: 14 Aralık 2026 · Kullanıcı kararı
- Kural: Onaylanmış bir içeriğin medyası ya da metni değişirse Metricool'daki gönderi taslağa (draft:true) alınır, takvimde durum "bekliyor" yapılır ve kullanıcı yeniden onaylar. Panelde Onayla iki dokunuşludur.

### 8. Ücretli kredi
- Tarih: 14 Aralık 2026 · Kullanıcı kararı
- Kural: Ücretli kredi (ElevenLabs ücretli kullanım, Higgsfield, OpusClip, vidIQ vb.) harcamadan önce maliyeti kullanıcıya bildir ve onay al. Ücretsiz hak içinde kalan kullanım (ElevenLabs ücretsiz planı, Speko başlangıç kredisi) için onay gerekmez, raporda belirtilir.

### 9. Yayına 1 gün kala onaylanmamış içerik otomatik onaylanır
- Tarih: 20 Aralık 2026 · Kullanıcı kararı: "Eğer içerik onaylanmamış ise ve paylaşıma 1 gün varsa otomatik onaylansın"
- Kural: Her saatlik kontrolde (pencere dışında da) durumu "bekliyor" olan ve yayın anına 24 saatten az kalan içerik otomatik onaylanır: panelin Onayla akışıyla aynı şekilde Metricool'a gönderilir (kayıtlı uuid varsa updateScheduledPost draft:false; yoksa aynı gün/saat/türde gönderi var mı bak, yoksa createScheduledPost; Story kareleri 5'er dk arayla, metin boş), takvimde durum "onaylandi", gecmis'e {olay:"otomatik onay"} yazılır ve raporlanır. "revize" durumundakiler otomatik onaylanmaz.

### 10. Günü geçmiş ve yayınlanmamış içerik yeniden planlanır
- Tarih: 20 Aralık 2026 · Kullanıcı kararı: "Paylaşılmayan günü geçen içerikleri tekrardan günlerini revize et"
- Kural: Yayın anı geçmiş ama yayınlanmamış (durum yayinlandi değil ve Metricool'da PUBLISHED yok) içerik, aynı türün yarından itibaren ilk boş ritim slotuna taşınır (OTOMASYON.md gün/saat yerleşimi). Belge yeni tarih-saat id'siyle yeniden yazılır, eskisi silinir; Metricool'da eski gönderi varsa tarihi güncellenip draft:true yapılır; durum "bekliyor" olur (yeni tarih 24 saatten yakınsa kural 9 uygulanır). İçerikte geçen tarihe bağlı ifadeler (ör. "Ocak listesi", "yılbaşı") yeni tarihe uymuyorsa içerik "revize" yapılır ve not düşülür. Raporlanır.

### 11. Karakterler: Ela, Burak, Zeynep, Mert; üretim Kling AI ile
- Tarih: 21 Aralık 2026 · Kullanıcı kararı: "İçerikleri hazırlarken Kling AI kullan … içeriklerde bu karakterleri kullan"
- Kural: Yeni her içerikte karakter olarak yalnızca karakterler/KARAKTERLER.md'deki dört karakter kullanılır (Kling element id'leriyle, `<<<id>>>`). Eski Defne/Can/Selin çizimleri yeni içerikte kullanılmaz. Görsel ve video Kling AI ile üretilir (görsel: image_to_image + elements; video: image_to_video kling-video-v3_0 / v3_0_omni + elements). Tarz, referans sayfalarındaki 3B animasyon çizgi film tarzıdır; bu içeriklerde kural 3'teki flat zorunluluğu uygulanmaz (marka şeridi, yazı katmanı ve diğer kurallar geçerli). Bu karakterler yapay zekâ ile üretildiği için kural 6 uygulanır: açıklamaya yapay zekâ cümlesi + ai:true. Her karakter kişiliğine ve hikâyedeki rolüne uygun sahnede kullanılır.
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
- 0–3 puan verilen ve onaylanmamış içerik otomatik onaylanmaz (kural 9'un istisnası); kullanıcıya bildirilir. Onaylanmış içerik puana bakılarak kendiliğinden değiştirilmez.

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

