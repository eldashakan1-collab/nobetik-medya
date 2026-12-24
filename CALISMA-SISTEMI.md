# Claude çalışma sistemi (Nöbetik; Eldaş'taki sistemle aynı, 22 Aralık 2026)

Claude'un ne zaman ve hangi kurallarla çalıştığı yönetim panelinin sağ üstündeki dişliden (**Ayarlar** penceresi) yönetilir.

## Paneldeki bölüm (Ayarlar penceresi, dişli)
1. **Sistem çalışma günleri ve saatleri**: her satır bir pencere (gün, başlangıç, bitiş, ×) ve altında "Bu günün kuralları" kutusu; "+ Gün ekle" (aynı güne birden fazla pencere; çakışan saatler kaydedilmez).
2. **Genel kurallar** kutusu: her çalışmanın başında okunur.
3. **Hizmet başlangıç tarihi**: Performans sekmesindeki "öncesi ve sonrası" karşılaştırması için (boşsa paneldeki ilk içeriğin tarihi).
4. **Kampanya bilgileri**: kullanıcının yazdığı kampanya cümleleri ve tarih aralıkları; yalnızca "Kampanya" işaretli serilerde kullanılır (OTOMASYON.md).
5. **Beğenilerin**: puan ortalamaları ve Claude'un çıkardığı notlar.
6. **Kurallar** listesi: sistemin öğrendiği kurallar (OGRENILENLER.md'den) ve kullanıcının "Kural ekle" ile eklediği kurallar (kaynak "kullanici"; panelden silinebilir).
Kaydet düğmesiyle kaydedilir; pencere kapatılırken kaydedilmemiş değişiklik varsa kendiliğinden kaydedilir.

## Veri: `ayarlar/sistem`
`{pencereler:[{gun:"Cuma",bas:"04:00",bit:"05:00",kural:""},…], not:"", baslangic:"YYYY-MM-DD"|"", senkron:"gg Ay ss:dd", kilit:{oturum,bitis}}`
Yedek (okunamazsa): Cuma 04:00–05:00 · Cumartesi 02:00–06:00 · Pazar 02:00–07:00 (Europe/Istanbul).
`ayarlar/kurallar.liste`: [{baslik, metin, tarih, kaynak?}] — Claude listeyi OGRENILENLER.md'den yenilerken kaynak:"kullanici" maddelerini korur.

## Zamanlanmış görev
Eldaş'tan farklı olarak Nöbetik'te tek görev var ve **her saat başı** uyanır (trig_011Qoe5AEFaaSwiTz7fDjm1S, `CRON_TZ=Europe/Istanbul 2 * * * *`). Her saat otomatik onay ve günü geçen içerikleri yeniden planlama yapılır; içerik üretimi yalnızca paneldeki pencerelerin içinde yapılır. Bu yüzden panelde eklenen her yeni gün/saat ayrıca görev saati ayarlamadan kendiliğinden karşılanır. "Çalışma saatlerini güncelle" komutu Nöbetik'te yalnızca pencereleri okuyup `senkron` alanını yazar ve görev listesini raporlar.

Pencere içinde: `not` = genel kurallar, pencerenin `kural` alanı = günün kuralları (çelişirse günün kuralı). Bilinemeyen şeyde güvenli tarafta kal. Kilit: `kilit.bitis` gelecekteyse başka oturum çalışıyordur. Kalan süre gönderi/Story için 15 dk'dan, Reels için 40 dk'dan azsa yeni işe başlama.
