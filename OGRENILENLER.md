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
