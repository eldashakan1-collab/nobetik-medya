# Nöbetik — İçerik akışı (Firma Yönetim Paneli)

**ONAY ADIMI YOK (kullanıcı kararı, 24 Aralık 2026: "onayı kaldırdık, sırası gelen paylaşılıyor").** Hazır içerik panele yazılır ve hemen Metricool'a zamanlanır (draft:false); saatinde kendiliğinden yayınlanır. Bu dosyanın ve diğer dosyaların eski yerlerinde geçen "onay bekler", "onayda sayfa gönderir" ifadeleri geçersizdir. İçerikler en fazla **30 gün ilerisine** kadar üretilir.

## Sıraya alma (tek yol)
1. Son kontrol: medya raw adresleri 200, görsel/video gözle bakıldı, yazım, kapak (Reels 1,5. sn), en fazla 5 hashtag, yalnızca doğrulanmış iddialar, tarih ifadeleri doğru, `ai` işareti doğru. Eksiği olan içerik sıraya GİRMEZ.
2. O günün gönderilerini oku (getScheduledPosts). Kayıtlı uuid ya da aynı gün/saat/türde gönderi varsa updateScheduledPost, yoksa createScheduledPost; `draft:false`, `autoPublish:true`, medya = raw adresler, metin = `aciklama` (Story'de "" ve kareler 5'er dk arayla ayrı gönderi), `isAiGenerated` = `ai`; Reels'te type REEL, showReelOnFeed true, videoCoverMilliseconds 1500. Çift gönderi açma.
3. Belgeye `durum:"onaylandi"` (anlamı: SIRADA), `metricool:[{uuid}]`, `gecmis`e {olay:"sıraya alındı"} yaz.

## Panel (Firma Yönetim Paneli; eski adı Nöbetik Onay Takvimi)
- Sayfa: https://claude.ai/artifact/6aVjrvGnLgUtYimYbizT59
- Artifact slug: `2d2af2e0-3775-4080-854d-99f34d955310`
- Veritabanı koleksiyonu: `icerik`, belge kimliği `YYYY-MM-DD-HHMM` (ör. `2026-12-04-1000`).
- Belge alanları:
  - `tarih` "YYYY-MM-DD", `saat` "HH:MM"
  - `tur` "POST" | "STORY" | "REEL" (karusel = POST ve birden çok medya)
  - `baslik` kısa konsept, `aciklama` Instagram açıklaması (STORY'de "")
  - `medya`: [{`id` asset kimliği (onay takvimine yüklenen dosyanın opaque_id'si), `tip` "image"|"video", `raw` GitHub raw URL (Metricool bunu kullanır), `alt` alt metin}]. STORY'de her kare bir medya; sayfa onayda her kareyi 5'er dakika arayla ayrı Story olarak gönderir.
  - `durum` "bekliyor" (henüz sıraya alınmadı; saatlik görev alır) | "revize" | "onaylandi" (sırada) | "yayinlandi"
  - `not` kullanıcının revize notu, `gecmis` [{t, olay, not}], `metricool` [{uuid}] (sayfa onayda yazar), `link` yayınlanınca Instagram bağlantısı.
- Sayfa yazar: revizede `durum:"revize"` + `not` ve Metricool'daki kaydı draft:true yapar. Onayla düğmesi yoktur.

## Haftalık ritim (kullanıcı kararı, 6 Aralık: 24 Aralık 2026'dan beri paneldeki Akış sekmesinden seçilir)
Her pencerenin başında onay takviminden `ayarlar/ritim` belgesini oku (`seriler` alanı). Listede OLMAYAN anahtar = kullanıcı o seriyi sildi; planlanmaz, yeniden oluşturulmaz. Değerler haftalık sıklıktır: "0" kapalı, "0.25" ayda 1 (4 haftada bir), "0.5" 2 haftada 1, "1"–"7" haftada o kadar.
- Anahtarlar: Reels serileri `gece-0317`, `sorumlunun-masasi`, `hemsire-sozlugu`, `kimse-gormeden`, `pov` (`gunduz-0800` kullanıcı isteğiyle bitirildi, kapalı); gönderiler `gonderi` (tek görsel), `karusel`, `story`.
- Planlama: her hafta (Pazartesi–Pazar) için her anahtardan kaç içerik düştüğünü hesapla (kesirliler hafta sırasıyla dönüşümlü: ayda 1 = ayın 1 haftası, 2 haftada 1 = tek/çift hafta; aynı sıklıktaki seriler farklı haftalara yayılsın). Takvimde zaten olan içerikler sayılır, silinmez, onaylılara dokunulmaz.
- Gün ve saat yerleşimi (Europe/Istanbul):
  - Reels 10:00, gün tercihi Cumartesi → Çarşamba → Pazar → Pazartesi → Salı → Perşembe → Cuma.
  - Tek görsel ve karusel 10:00, gün tercihi Salı → Cuma → Pazartesi → Perşembe → Çarşamba → Pazar → Cumartesi.
  - Story 19:00, gün tercihi Perşembe → Pazartesi → Çarşamba → Pazar → Salı → Cuma → Cumartesi.
  - Aynı gün aynı saatte iki içerik olursa ikincisini 13:00'e, üçüncüsünü 16:00'ya kaydır. Aynı gün iki Reels koyma (haftada 7'den azsa).
- Ayar belgesi okunamazsa varsayılan: Reels haftada 1 (serilerde döngü 1 → 5 → 2 → 3 → 4), Salı gönderi, Perşembe Story, Cuma karusel.
- Reels serilerinin sırası: aynı hafta birden çok seri varsa BOLUMLER.md döngü sırası (1 → 5 → 2 → 3 → 4) önceliklidir; özel gün kuralı geçerli.


## Çalışma saatleri ve kurallar paneli (kullanıcı kararı, 14 Aralık)
- Çalışma saatleri artık takvimdeki "⚙ Seriler ve sıklık" panelinden okunur: `ayarlar/sistem` belgesinin `pencereler` alanı ({"cuma":{"bas":"04:00","bit":"05:00"}, ...}; anahtarlar pazartesi…pazar). Belge okunamazsa varsayılan: Cuma 04–05, Cumartesi 02–06, Pazar 02–07.
- Zamanlanmış görev her saat başı tetiklenir; pencere dışındaysa mesaj göndermeden biter. İki oturum çakışmasın diye kilit: `ayarlar/sistem.kilit` = {"oturum": "<tarih saat>", "bitis": "<ISO>"}; bitis gelecekteyse başka oturum çalışıyordur → hemen bit. Başlarken kilidi pencere bitişine kadar yaz, bitirirken sil (bitis'i şimdiye çek).
- Her pencerenin sonunda OGRENILENLER.md'deki kurallar `ayarlar/kurallar.liste` = [{"baslik","metin","tarih"}] olarak takvime yazılır (panelde "Öğrenilen kurallar" listesi). Kural eklenince de hemen güncellenir.
- Teknik akış (Eldaş ile aynı): her içerik için önce `veri/icerik/<id>.json` aynası depoya yazılır, sonra veritabanı (ifVersion ile). Dosyalar push edilir, raw adreslerin 200 döndüğü doğrulanır, medya takvime upload_asset ile yüklenir.
- Gönderi/karusel görselleri `tools/marka_seridi.py` ile marka şeridi alır (OGRENILENLER kural 4).

## Çalışma pencereleri (kullanıcı kararı, 29 Kasım)
Claude içerik işini YALNIZCA şu saatlerde yapar (Europe/Istanbul):
- Cuma 04:00–05:00
- Cumartesi 02:00–06:00
- Pazar 02:00–07:00

Bir pencerede şu sırayla çalışılır ve şu durumlardan biri olunca DURULUR:
- Pencere bitti (saat Cuma 05:00 / Cumartesi 06:00 / Pazar 07:00'ı geçti) ya da gün bu üç günden biri değil.
- 1 aylık içerik hazır: bugünden itibaren 30 gün içindeki her ritim slotu (Salı, Perşembe, Cuma, Cumartesi) takvimde dolu ve bekleyen revize yok.
- Kullanım kotası doldu (o zaman oturum kendiliğinden kesilir; yarım iş kalmaması için her içerik bitince hemen kaydedilir).
Her yeni içeriğe başlamadan önce saati `TZ=Europe/Istanbul date` ile kontrol et. Kalan süre gönderi/Story için 20 dakikadan, Reels için 45 dakikadan azsa yeni işe başlama, dur.

## Pencere içindeki adımlar
1. Repo: add_repo (eldashakan1-collab/nobetik-medya, push) ya da zaten klonluysa `git pull`. OGRENILENLER.md (önce, en öncelikli), STRATEJI.md, reels/BOLUMLER.md ve bu dosyayı oku. Saati ve pencere bitişini not et.
2. Takvimi oku: `icerik` koleksiyonunun tamamı (ArtifactData ya da db_query/db_list, slug yukarıda).
3. **YAYIN DURUMU**: `durum == "onaylandi"` ve tarihi geçmiş belgeler için Metricool getScheduledPosts (brandId "8333739", timezone Europe/Istanbul) ile uuid'leri kontrol et; PUBLISHED ise `durum:"yayinlandi"` ve `link` yaz.
4. **REVİZELER (önce)**: `durum == "revize"` olan her belge, tarih sırasıyla: `not`u uygula; görseli/videoyu/metni düzelt; yeni dosyaları repoya yükle (yeni ad, ör. -r2), takvime asset olarak yükle; belgeyi güncelle: yeni `medya` (yeni id + raw), `aciklama`, `not:""`, `gecmis`e {t, olay:"revize uygulandı", not:<eski not>} ve "Sıraya alma" adımlarıyla yeniden sıraya koy. **ÖĞRENME**: notu genelleştirip OGRENILENLER.md'ye kalıcı kural olarak ekle (dosyadaki biçimle) ve yayınlanmamış diğer içerikleri bu kurala göre tara. Her biri bitince commit+push, takvime yaz ve adım 6'daki RAPORU gönder.
5. **YENİ İÇERİK (sonra)**: bugünden +30 güne kadar `ayarlar/ritim`e göre hesaplanan slotları tarih sırasıyla dolaş; takvimde belgesi olmayan ilk boş slottan başlayarak birer birer üret. Her biri:
   - Gündem ve trend: web aramasıyla Türkiye hemşirelik gündemi, o haftanın özel günleri, ay sonu/ay başı liste dönemi; güncel Instagram Reels trend listeleri (ör. later.com/blog/instagram-reels-trends). Uygun akımı hemşirelik diline uyarla; telifli müzik yok; siyaset/alay/hasta mahremiyeti/şiddet yok. (Aynı pencerede bir kez arama yeterli.)
   - Gönderi/Story: HTML/SVG + Playwright (/usr/bin/google-chrome) + Fontsource (Inter, Fraunces, Caveat; /home/claude/fonts altında `npm i @fontsource/inter @fontsource/fraunces @fontsource/caveat`). Gönderi 1080×1350 (karusel 5–8), Story 1080×1920 (üst 200 px, alt 260 px güvenli alan, ÇIKARTMA YOK). Logo küçük (açık zeminde ~32 px; koyu zeminde yarı saydam beyaz küçük kartta ~24 px). Örnek: tasarim/onay/2026-12-03-story-*.html. Her PNG'yi Read ile aç; taşma, kesilme, Türkçe karakter, yazım, kontrast kontrolü.
   - **Reels (24 Aralık 2026'dan itibaren, kural 14 ve 15): 3D üretim. `tools/sahne3d/OKU.md` rehberini izle; kapak ve ilk 3 saniye kanca. Kling kredisi gerekmez. Bir 3D Reels ~2 saat sürer: pencerenin bitişine 120 dakikadan az kaldıysa başlama. Ücretli tek kalem ElevenLabs sesi (~300 kredi, kullanıcı izinli); raporda kredi yazılır. Bu maddenin geri kalanı ve Higgsfield/OpusClip maddeleri Reels için eskidir.**
   - (Eski) Reels: BOLUMLER.md seri planı (döngü, yeni "Sorumlunun Masası" serisi dahil) ve istisnaları; şablon reels/gece-0317-bolum-2.html; tools/reel_build.py ile önizleme ve video; tools/sfx.py ile efekt sesi. Seslendirme sırası: (a) ElevenLabs (eleven_v4; Can = Duygu "Rnbz9MZgX4nkmTzXgezp", Defne = Esin "vevaMEPHZ5tHlFtS3YPm", anlatıcı = Nergis "hALSUJsnqdqp1bY0quM2"; Selin için Türkçe kadın sesi listeden seç ve BOLUMLER.md'ye yaz; aynı çağrıyı tekrar etme; full_res_url'yi curl ile indir) → indirilemez/meşgulse (b) Speko audio_synthesize (tr, cartesia; Can = Aykut "91e91d74-8eb4-43cd-97d3-7466c21db00d", Defne = Azra "0f95596c-09c4-4418-99fe-5c107e0713c0", anlatıcı = Aylin "bb2347fe-69e9-4810-873f-ffd759fe8420"; Selin için voices_search ile Türkçe kadın sesi; WAV araç sonucundaki yerel yoldan) → (c) yalnızca efekt sesi. Bölüm içinde tek sağlayıcı. Miks: loudnorm I=-17, adelay, sidechaincompress, alimiter 0.95. BOLUMLER.md "Yayınlanan bölümler" tablosuna ekle.
   - Higgsfield (kullanıcı kararı, 6 Aralık): [Durum 7 Aralık: hesap ÜCRETSİZ planda, 9,88 kredi var ama ücretsiz planda üretim kapalı ("Requires basic plan or higher"). Önce `balance` çağır; plan free ise Higgsfield'ı atla, raporda tek satırla belirt, plan satın alma/abonelik önerme. Plan açılırsa: görsel ~0,75 kredi (gpt_image_2_6), video ~35 kredi; yalnızca görsel kullan, video üretme.] oturumda Higgsfield araçları varsa ve hesapta kredi/hak varsa (önce bakiye/kullanım aracıyla kontrol et), HER içerikte destek olarak kullan: Reels için ara plan, arka plan, sahne geçişi ya da kısa hareketli çekim; gönderi/karusel/Story için illüstrasyon ya da arka plan. Kurallar: (1) OGRENILENLER.md kural 3 FLAT tarz zorunlu: istemde "flat vector illustration, solid colors, no gradients, no shadows, no glow, simple geometric shapes" ve marka renkleri; (2) karakterler (Defne, Can, Selin) tools/characters.py çizimiyle kalır, Higgsfield'a gerçek kişi ya da marka görseli ürettirme; (3) metin, logo ve rakamlar her zaman bizim HTML katmanımızda yazılır (yapay zekâya yazı yazdırma); (4) Higgsfield çıktısı kullanılan içerikte Metricool'a giderken instagramData.isAiGenerated=true olmalı (takvim kaydına `ai:true` yaz, sayfa bunu gönderir); (5) hak yoksa, araç yoksa ya da çıktı flat kurala uymuyorsa Higgsfield'sız devam et ve raporda kısaca belirt. Kullanılan kredi raporda yazılsın.
- OpusClip (kullanıcı kararı, 30 Kasım): Reels videosu GitHub'a gönderildikten sonra, OpusClip araçları oturumda varsa altyazı için opusclip_submit_project (videoUrl = GitHub raw mp4, skipCurate:true, enableCaption:true, aspectRatio:"portrait", sourceLang:"tr"). list_clips ile stage COMPLETE olana kadar bekle; describe_clip transkriptini senaryoyla karşılaştır, yanlış kelimeyi opusclip_edit_clip_captions replace_phrase ile düzelt; altyazı rengi marka morları (#FFFFFF metin, #C4B5FD vurgu). OpusClip CDN kabuktan indirilemez: takvim kaydının "not" alanına "OpusClip altyazılı sürüm: <share_url>" yaz, medya olarak altyazısız videoyu koy. OpusClip ile ASLA paylaşım/zamanlama yapma (create_post_task, schedule_publish yok); yayın yalnızca onay takvimi → Metricool. Deneme planı: ~90 dakika kredi; get_usage ile 5 dakikanın altındaysa atla.
   - Yalnızca doğrulanmış ürün özellikleri; "NöbetiX" asla; en fazla 5 hashtag.
   - Dosyaları repoya benzersiz adlarla koy (gorseller/, reels/), commit (sonunda "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"), push; her raw URL için curl 200.
   - Takvime asset olarak yükle (Artifact / upload_asset) ve `icerik/<YYYY-MM-DD-HHMM>` belgesini `durum:"bekliyor"` ile yaz (ArtifactData / db_write, op "set").
   - Ardından "Sıraya alma" adımlarını uygula; onay beklenmez.
6. **RAPOR (kullanıcı kararı, 5 Aralık: HER değişiklikten sonra)**: Takvime yazılan her yeni içerikten, her uygulanan revizeden ve her yayın durumu güncellemesinden HEMEN sonra SendUserMessage ile rapor gönder. Biçim:
   - İlk satır: "✅ Şu yapıldı: <tarih · TÜR · başlık> — <yeni içerik eklendi | revize uygulandı: ne değişti | yayınlandı>"
   - Revizeyse: "📚 Öğrenilen kural: <OGRENILENLER.md'ye eklenen kural, tek cümle>"; kurala takılan başka içerik varsa listele.
   - Ardından "📅 Paylaşım takvimi" başlığıyla bugünden itibaren takvimdeki TÜM içerikler, tarih sırasıyla, her satır: "<gg Ay Gün ss:dd> · <TÜR> · <başlık> · <✅ sırada | ✏️ düzeltilecek | 📢 yayınlandı>"
   - Son satır: bağlantı yok; panelin yapıt kartı gösterilir (OGRENILENLER kural 17)
   Pencere sonunda ayrıca özet gönderme (raporlar yeterli). Hiçbir değişiklik olmadıysa mesaj gönderme.
7. Takvime yazılamazsa (araç yok/hata): dosyaları yine repoya koy, kullanıcıya görselleri ve açıklamayı mesajla gönder, sorunu kısaca bildir. Panele yazılamayan içeriği Metricool'a da gönderme.

## Kling AI ve karakterler (21 Aralık 2026)
- Karakterler: karakterler/KARAKTERLER.md (Ela 329890023669902, Burak 329893132663384, Zeynep 329885577328989, Mert 329885308313760). OGRENILENLER kural 11.
- Akış: who_am_i → query_membership_and_credits. Kredi 0 ise üretme; senaryo + istem hazırla, içerik "revize" / not "Kling kredisi yok, istem hazır". Kredi varsa maliyeti bildir, onay al, sonra üret: gönderi/karusel/Story görseli için image_to_image (elements), Reels için image_to_video (kling-video-v3_0 ya da v3_0_omni, elements, 9:16). Sonuçları query_tasks ile al, indir, repoya koy, raw 200 doğrula, upload_asset.
- İstemde karakter id'si `<<<id>>>` ile geçer; görüntüye yazı/logo yazdırma. Gönderi/karuselde marka şeridi eklenir; ai:true ve yapay zekâ cümlesi zorunlu.
- Higgsfield ve eski characters.py çizimleri yeni içerikte kullanılmaz.
- Reels için 24 Aralık'tan itibaren Kling beklenmez: 3D yol `tools/sahne3d` (kural 15). Kling yalnızca gönderi, karusel ve Story görseli için ve kredi varsa.
- Kredisiz yol (22 Aralık 2026; yeni Reels'ler artık sahne3d ile): `tools/canlandir/motor.py` karakterlerin kendi görsellerinden nefes, saç, göz kırpma, ışık ve kamera hareketli Reels üretir; örnek `reels/kaynak/kimse-gormeden-1/film.py`. Kullanıcı 9 Ocak videosunu onaylarsa Kling kredisi yokken Reels bu yolla yapılır. Onaylamazsa kural 11'deki "revize + istem hazır" akışı geçerlidir.
- Gönderi, karusel ve Story'de karakter kullanımı: `karakterler/kesim/*.webp` saydam kesimleri `tools/kare.py` HTML'ine konur (örnek: tasarim/onay/2027-01-15-istekler.html, 2027-01-21-story.html). Kredi gerekmez; ai:true ve yapay zekâ cümlesi yine zorunlu.
- Kling'e görsel verirken GitHub raw adresi kabul edilmez; file_upload ile yükle (adresler: karakterler/kling-urls.txt).

## Üretim yalnızca çalışma saatlerinde (24 Aralık 2026 17:01, kullanıcı kararı; eski pencere ve kilit maddelerinin yerine geçer)
- Kullanıcı: "o saatler dışında içerik üretmek için token harcamasın, diğer paylaşım saat gün revizesi için düzenlemeleri yapar." Pencere dışında yalnızca sıraya alma, yayın durumu, gün/saat taşıma ve puan okuma yapılır. Saatler paneldeki `ayarlar/sistem.pencereler`den okunur; belge okunamazsa üretim yapılmaz.
- Kaç günlük içerik üretileceğini günün kuralı belirler (ufuk); yazmıyorsa 30 gün.
- Kilit: `ayarlar/sistem.kilit` = {oturum, baslangic, bitis (şimdi + 90 dk, çalışırken yenilenir), durum:"calisiyor"|"bitti"}. "calisiyor" kalmış ve süresi geçmişse çalışma yarıda kesilmiştir: günün kuralı tekrar denemeyi yasaklıyorsa sonraki pencere beklenir, izin veriyorsa (Pazar 11:00–22:30) kaldığı yerden sürer.

## Takvim planı, kapak ve performanstan öğrenme (24 Aralık 2026, kullanıcı kararı; eski ritim/yerleşim maddeleriyle çelişirse BU geçerli)
- **Plan**: `node tools/plan.js seri.json icerik.json <bugün> 30` → `tasima` (taşınacak içerikler) ve `bos` (üretilecek yerler, tarih sırasıyla). Repo yoksa betik: https://raw.githubusercontent.com/eldashakan1-collab/nobetik-medya/main/tools/plan.js . Girdi dosyaları `[{"_id":…, …alanlar}]` dizileridir. Üretilecek slotlar yalnızca `bos` listesinden alınır, ilk tarihten başlanır.
- **Taşıma**: `tasima`daki her içerik için önce Metricool'daki gönderi yeni tarih/saate alınır (updateScheduledPost, bütün alanlar korunur), sonra belgenin YALNIZCA `tarih` ve `saat` alanları değişir (belge kimliği aynı kalır), gecmis'e {olay:"takvim yeniden dizildi", not:"eski tarih"}. Yeni içerik kimliği çakışırsa sonuna "-b" eklenir. İçerik yayınına 2 saatten az kaldıysa taşınmaz. Metinde/görselde eski güne bağlı ifade varsa taşımak yerine `sabit:true` yazılır.
- **Yeni seri ya da sıklık değişikliği sıra beklemez** (24 Aralık 2026, 17:44, kullanıcı kararı): takvimde 1 aylık hazır içerik olsa bile yeni seri kendi haftalık yerlerini hemen alır. "Bu gün/ay zaten üretilmiş" kontrolü seri seri yapılır: `bos` listesinde o günün üretim süresi (10/20/30 gün) içine düşen tek bir yer bile varsa üretim TAMAM SAYILMAZ, o yerler tarih sırasıyla üretilir. Üretim yine yalnızca çalışma saatlerinde.
- **Kendiliğinden yenileme**: panel, seri eklenince, silinince, açılıp kapanınca, sıklık değişince ya da üretim istenince `tasima`yı hemen Metricool'a ve `icerik` belgesine yazar (gecmis: "takvim yeniden dizildi"). Saatlik görev bunu yedek olarak yapar; yazmadan hemen önce belgeyi yeniden oku, panel taşımışsa ikinci kez taşıma.
- **Panel**: İçerikler'de iki düğme: Sıradakiler (hazır içerikler + kesikli çerçeveyle "Hazırlanacak" yerler) ve Paylaşılanlar (her içeriğin izlenme, erişim, beğeni, yorum, paylaşım, kaydetme; Reels'te ortalama süre ve ilk 3 saniyede geçen yüzdesi).
- **Kapak**: OGRENILENLER kural 19. `kapak:{id,raw,alt}`; `medya` içinde yalnızca video kalır.
- **Performanstan öğrenme**: her pencerede üretimden önce getAnalyticsDataByMetrics ile Reels IGRE02,03,06,07,10,11,12,21,23,24,28,30 ve gönderi IGPO02,03,06,08,13,14,15,27,28 okunur; yayınından 48 saat geçen her içerik için `veri/performans.json`a satır eklenir/güncellenir (id, izlenme, ort. süre, ilk 3 sn geçen, paylaşım, kaydetme, kanca, uzunluk). Kural 18'deki hedefler (geçen %60'ın altı, ortalama süre/uzunluk %50+, paylaşım) ile karşılaştırılır; çıkan en fazla 3 somut ders yeni Reels'e uygulanır ve raporda tek satır yazılır. Az veriyle kesin hüküm verilmez.

## Panelden içerik üretme isteği (24 Aralık 2026 18:24, kullanıcı kararı)
- Belge: `ayarlar/istek` = {gun: 7|14|21|30, ad: "1 haftalık"…, son: "YYYY-MM-DD" (son gün, dahil), toplam, durum: "bekliyor"|"calisiyor"|"bitti"|"iptal", t, guncelleme, bitis?}. Kullanıcı panelde süre düğmesine basınca (ek onay yok; "Durdur" iptal eder) yazılır.
- durum "bekliyor" ya da "calisiyor" ise üretim çalışma penceresi DIŞINDA da yapılır. Kapsam: yalnızca `son` tarihine kadarki eksik işler, revizeler ve `bos` yerler. Günün "tekrar deneme" kuralı istek için geçerli değildir: limit biterse sonraki saatlik çalışma kaldığı yerden sürer.
- Başlarken durum "calisiyor". Her yeni içerikten önce belgeyi yeniden oku: "iptal" ise yeni işe başlama, elindekini depoya kaydet, bitir; `t` değiştiyse yeni süreyi uygula. `son`a kadar boş yer kalmayınca durum "bitti", bitis = şimdi (ISO).
- `kilit` aynen kullanılır (bitis = şimdi + 90 dk, pencere sonuyla sınırlanmaz).

## Seri sekmeleri ve performans (22 Aralık 2026, kullanıcı kararı; Eldaş şablonundan)
- **Son düzen (24 Aralık 2026, 14:49, kullanıcı kararı; aşağıdaki satırla çelişirse bu geçerli):** düğmeler 3 boyutlu ve yeşil, seçili olan turuncu, silme onayı kırmızı; sayaç rakamları tek renk (beyaz), sarı kullanılmaz. Sekmeler: İçerikler · Akış ▾ · Performans · Beğeniler. Ayarlar: üstte Kaydet ve ×; Firma adı, Telefon, Hizmet başlangıç tarihi (`ayarlar/sistem.firma`, `.telefon`, `.instagram`, `.web`, `.baslangic`; yalnızca panel bilgisi) ve maskot; altında Marka renkleri (altında maskot pozları; logo yalnızca başlıktaki logoya dokunarak yönetilir) · Çalışma saatleri · Kurallar. Kampanya bölümü YOK. Telefon içerikte kullanılmaz.
- **Reels seri kartı rakamları (28 Aralık 2026, kullanıcı kararı):** Paylaşılan · Sırada · Beğeni satırının hemen altında Gerçek izlenme, Ort. izlenme (sn), Geçme, Paylaşım, Beğenme ve Kaydetme oranı durur. Metricool'dan okunur, video başınadır, oranlar izlenmeye göredir. Nokta: tüm Reels serilerinin ortalamasından iyiyse yeşil, kötüyse kırmızı (geçme oranında düşük olan iyidir), eşitse ya da veri yoksa gri.
- Panel düzeni (24 Aralık 2026, kullanıcı kararı; firma panelinin ekran görüntülerinden): üstte logo (`ayarlar/marka.logolar`'ın ilki; dokununca Kaldır / Değiştir), sağ üstte dişli (Ayarlar penceresi), sayaçlar (sırada · yayınlandı; revize varsa düzeltilecek); sekmeler İçerikler · Akış ▾ (Reels akış · Gönderi akış · Story akış) · Performans. İçerikler tek listedir (süzgeç düğmeleri kullanıcı isteğiyle kaldırıldı): önce tarih sırasıyla yayınlanacaklar, altta "Paylaşılanlar" (yeniden eskiye). Yayın aracı Metricool olarak kalır (Buffer'a geçilmedi).
- **Seri kartı standardı** (24 Aralık 2026, kullanıcı kararı; Reels, Gönderi ve Story akışında aynı): başlıkta Aktif/Pasif, kalem, çöp kutusu; sayaçlar Paylaşılan · Sırada · Beğeni; Kullanım satırı; altta Düzenle · Pasif yap/Aktif yap · sıklık.
- **Marka** (`ayarlar/marka`): `renkler` {ana, ikincil, yardimci, arkaplan, notr: ["#RRGGBB"]}, `logolar` ve `maskotlar` [{id (asset), raw?, ad, kaynak?}]. Listeleri kullanıcı yönetir; Claude silmez. `raw` alanı olmayan (kullanıcının panelden eklediği) görseli asset'ten indir (read_asset), `marka/` klasörüne koy, push et ve `raw`ı yaz. Boş listede: logo için marka/nobetik-logo.png; maskot kullanılmaz. Maskot pozları (saydam PNG, 1200 px): marka/nobi-{selam,takvim,tamam,kahve,uyku,kutlama,dusun,kalp,saat,isaret,duyuru}.png. Hareketliler (saydam WebP, 480 px, 24 kare, 12 kare/sn, sorunsuz döngü; video ve Story videosu için, sabit görselde kullanılmaz): marka/nobi-{selam,kutlama,uyku,kalp}-hareketli.webp. Yeni poz tools/sahne3d/maskot.py ile kredisiz çizilir (hareket: `maskot.py <poz> <klasör> <yüzde> hareket 24`).
- **Çöp kutusu (Sil)**: iki dokunuşla siler. Kullanıcı bir seriyi silerse `seri/<id>` belgesi ve `ayarlar/ritim.seriler` anahtarı kalkar; takvimdeki içerikleri kalır. Belgesi olmayan seri SİLİNMİŞTİR (OTOMASYON.md, STRATEJI.md ya da BOLUMLER.md'de adı geçse bile): yeni içerik planlanmaz, belge yeniden oluşturulmaz.
- Kampanya özelliği kullanıcı isteğiyle kaldırıldı (24 Aralık 2026). `kampanya` koleksiyonu ve seri belgesindeki `kampanya` alanı kullanılmaz.
- `seri` koleksiyonu (belge kimliği seri anahtarı, ör. `gece-0317`, kullanıcı eklediklerinde `<akis>-<zaman>`): `baslik`, `aciklama`, `akis` "reels"|"gonderi"|"story", `tur` (gönderide "gonderi"|"karusel"|"hepsi"), `haftalik` "0.25"|"0.5"|"1"…"7" (metin), `aktif` bool, `durum` "yeni"|"guncellendi"|"islendi", `kaynak` "kullanici"|"claude", `claude_notu`, `olusturma`, `guncelleme`.
- Sıklık ve aç/kapa YALNIZCA kullanıcıdadır; Claude değiştirmez. Panel her değişiklikte `ayarlar/ritim.seriler`'i de eşitler (pasif = "0"); plan için `seri` koleksiyonu esastır.
- Pencerede SERİ İSTEKLERİ adımı: `durum` "yeni" ya da "guncellendi" ve `aktif` false olmayan her seri için: Reels serisini reels/BOLUMLER.md'ye, gönderi/Story serisini STRATEJI.md'ye yaz (ad, kullanıcının açıklaması aynen, biçim, sıklık, karakterler (kural 11), 4–6 içerik fikri). Sonra seriyi `durum:"islendi"`, `claude_notu:"<biçim · N fikir · ilk içerik <tarih>>"` ile güncelle (db_write update, ifVersion). Kullanıcı serileri Claude'un serilerinden önce gelir. Yeni içeriklere `seri` alanı (seri kimliği) yazılır; panel "Son içerik" bilgisini buradan gösterir.
- Bul düğmesi kullanıcının kendi Claude hesabıyla öneri üretir (sample yeteneği); Claude'a ek iş düşmez.
- Performans sekmesi Metricool `getAnalyticsDataByMetrics` ile okur (yalnızca okuma): 30 gün / 90 gün / 1 yıl / Tümü, önceki eşit dönemle karşılaştırma, grafik, en çok görüntülenenler ve üç PDF raporu (başlangıçtan bugüne, son tamamlanan ay, bu yıl). Alanlar: Reels görüntülenmesi **IGRE23**, Reels paylaşımı IGRE21, gönderi görüntülenmesi IGPO28, hesap IGEV01/05/06. IGRE13 ve IGEV07 "kullanma" alanlarıdır ve boş gelir (eski panel bu yüzden Reels'te 0 gösteriyordu). Story rakamı gelmiyor. IGPO07 = FEED_CAROUSEL_ALBUM ise karusel.
- Çalışma sistemi ve Ayarlar penceresi (dişli): CALISMA-SISTEMI.md.

## Beğeni çubuğu ve öğrenme (22 Aralık 2026, kullanıcı kararı)
- Panelde her kartın altında "Ne kadar beğendin?" çubuğu (0–10). Sayfa `icerik/<id>`'ye yalnızca `begeni` (sayı; silinince null) ve `begeniT` (ISO) yazar; durum, gecmis ve guncelleme değişmez.
- `ayarlar/begeni`: {`sonIslenen` ISO, `notlar` [{`tip` "seviyor"|"sevmiyor"|"izlenim", `metin`, `kanit`, `t`}], `silinen` [metin], `guncelleme`}. Panelin Beğeniler sekmesinde ortalamalar ve notlar görünür; kullanıcı yanlış notu silerse metni `silinen`'e girer ve bir daha yazılmaz.
- Saatlik görev (adım A.4) yeni puanları okur, içeriğe bakıp notları günceller. Üretimde notlar kural 13'e göre kullanılır.
- Belge "set" ile yeniden yazılırken `begeni` ve `begeniT` korunur (tarih taşıma). İçerik revize edilirse eski puan `gecmis`'e {olay:"puan", not:"x/10 (eski hâli)"} olarak geçer, iki alan null yapılır. tools/kayit.py `begeni`, `begeniT` parametrelerini alır.

## Bilgi kutusu: mesleği tanıma (27 Aralık 2026, kullanıcı kararı)
- Panel: Ayarlar → **Bilgi** (Kurallar'ın yanında). Kullanıcı mesleği, serviste yaşananları ve sorunları yazar; "Bunlardan öğrendiklerim" ve "Yazdığın bilgiler" altında görünür, ikisi de silinebilir. Notlar paneldeki Bul (seri önerisi) istemine de girer.
- `ayarlar/bilgi`: {`liste` [{`id`, `metin`, `t`, `durum` "yeni"|"ogrenildi"}], `notlar` [{`metin`, `kanit` [bilgi id'leri], `t`}], `silinen` [metin], `haftaKontrol` "bekliyor"|"tamam", `guncelleme`}.
- Öğrenme (saatlik görev, A.6; pencere dışında da): yeni bilgiler en fazla 20 kısa nota çevrilir, `haftaKontrol` "bekliyor" olur. `silinen`deki not bir daha yazılmaz.
- Hafta kontrolü (B bölümü, çalışma saatinde): önümüzdeki 7 günün sıradaki içerikleri yeni bilgilerle karşılaştırılır, yalnızca gerekliyse güncellenir (`gecmis`e "bilgiyle güncellendi").
- Üretimde kullanımı: OGRENILENLER kural 25.

## Mevzuat Molası (27 Aralık 2026, kullanıcı kararı; seri kimliği `mevzuat-molasi`)
Kullanıcı: "merak uyandıran, birbirine göndermeye teşvik eden, etkileşim alacak mevzuatları araştır… güvenilir ve güncel olan farklı 3 kaynaktan teyit et, bir havuz oluştur… bu döngü 1 aylık içerik hazırlansa bile haftalık hazırlansın çünkü güncel olması önemli."
- **Haftada 1 karusel, Pazartesi 10:00.** Seri belgesindeki `taze: 2`: plan.js bu serinin yerini ancak yayından 2 gün önce `bos` listesine koyar (Cumartesi ve Pazar pencereleri). Erken üretme; 1 aylık istek de bunu değiştirmez.
- **Havuz**: `veri/mevzuat-havuzu.json`. `durum`: "hazir" (3 kaynak uyuşuyor) | "beklet" (çelişki ya da eksik kaynak; paylaşılmaz) | "paylasildi" (`icerik` = içerik kimliği) | "eski" (değişmiş).
- **Her üretimde sırayla:**
  1. Araştır: son 30 günün Resmî Gazete, Anayasa Mahkemesi, Danıştay, Sağlık Bakanlığı ve 657 sayılı Kanun değişikliklerinden hemşireyi ilgilendirenler. Uygun olanı havuza ekle; havuzda en az 6 "hazir" konu kalsın.
  2. Seç: "hazir" konulardan en güncel ve puanı en yüksek olan. Puan (100): gönderilme isteği 25, güncellik 20, hemşireye yakınlık 20, merak ve kanca 15, kanıt 10, boşluk 10. Son 60 gündeki değişiklik öne geçer. Arka arkaya aynı alt konu (ücret, izin, gece nöbeti…) seçilmez.
  3. Yeniden doğrula: seçilen konuyu O GÜN birbirinden bağımsız 3 kaynaktan yeniden aç. En az biri resmî kaynak ya da kararın/maddenin tam metni olmalı; aynı haberi kopyalayan siteler tek kaynak sayılır. "İptal", "değişik" ve "yürürlük" ayrıca aranır. Uyuşmazlık varsa "beklet" yap, sıradakine geç; hiçbiri doğrulanamazsa o hafta PAYLAŞMA ve raporda söyle.
  4. Üret: 5–6 kare. 1: cevabı söylemeyen soru ya da somut an. Sonra eski/yeni ya da madde, kimleri kapsar, sık karıştırılan. Son kare: "… arkadaşına gönder", yorum sorusu, kaynak satırı (kanun, madde, Resmî Gazete tarihi), "Son kontrol: <tarih>" ve "Genel bilgilendirmedir, hukuki danışmanlık değildir." Aynı uyarı açıklamada da geçer. Her hafta kapak düzeni ve zemin değişir.
  5. Havuzu güncelle (durum, icerik, son_kontrol), raporda 3 kaynağın adını yaz.
- **Dil**: kesin vaat yok ("ücret alırsın" değil "ücrete girebilir"). Kimleri kapsadığı yazılır (memur, sözleşmeli, özel hastane). Dava yönlendirmesi, kurum ya da yönetici hedef gösterme, sendika tarafı ve siyaset yok.
- mevzuat.gov.tr ve resmigazete.gov.tr sayfaları çoğu zaman açılmıyor; Anayasa Mahkemesi kararları için normkararlarbilgibankasi.anayasa.gov.tr PDF'leri, kanun maddeleri için arama sonucundaki mevzuat.gov.tr PDF'i, üniversite ve hastane sayfaları (edu.tr, gov.tr) kullanılır.
- Örnek: tasarim/onay/2026-12-28-mevzuat-6saat.html

## Cep Notu (27 Aralık 2026, kullanıcı kararı; seri kimliği `cep-notu`)
Kullanıcı: "Bu mantıkta bir tane de hemşirelikle ilgili bilgi içeren içerik içeren sistem kur". Mevzuat Molası'nın düzeni aynen geçerlidir (haftalık, havuz, 3 kaynak, puanla seçim, gönderme çağrısı); farkları:
- **Haftada 1 karusel, Perşembe 10:00.** `taze: 4` (Pazar ve Pazartesi pencerelerinde üretilir). 1 aylık istek erken ürettirmez.
- **Havuz**: `veri/bilgi-havuzu.json`; en az 6 "hazir" konu kalsın. Her hafta güncel kılavuz, araştırma ve özel sağlık günlerinden yeni konu eklenir.
- **Kaynak**: birbirinden bağımsız 3 kaynak; en az ikisi kılavuz, resmî sağlık kurumu (Sağlık Bakanlığı, DSÖ, CDC…), uzmanlık derneği ya da hakemli yayın. Blog, forum ve ürün satan site kaynak sayılmaz. Uluslararası öneri Türkiye uygulamasıyla karşılaştırılır; fark varsa karede yazılır. Kaynaklar farklı rakam veriyorsa rakam verilmez.
- **Yasak**: ilaç dozu, tedavi ya da teşhis önerisi, "bunu mutlaka yap" dili, hasta görüntüsü, meslektaşı hatalı gösterme. Son karede ve açıklamada: "Genel bilgidir; kurumunun protokolü ve hekim istemi esastır."
- **Biçim**: 1. kare tahmin sorusu (A/B/C ya da doğru mu yanlış mı), 2. cevap, sonra kaydedilecek kısa kontrol listesi, son kare gönder + "harfini yaz" + kaynak + son kontrol tarihi. Biçim haftadan haftaya değişir.
- Örnek: tasarim/onay/2026-12-31-cepnotu-tansiyon.html

## Metricool limiti dolunca elle paylaşım (30 Aralık 2026)
- "You have reached your Metricool account limit" hatasında kullanıcıya video ya da görsel, kapak ve açıklama verilir; kullanıcı kendisi paylaşır. İçerik kullanıcıya sorulmadan ileri tarihe ikinci kez planlanmaz.
- Kullanıcı "paylaştım" deyince kayıt `yayinlandi`, tarih o gün olur; Metricool kimliği kayıttan çıkarılır. Instagram bağlantısı rakamlar gelince (IGRE06/IGPO06, metin eşleşmesi) `link` alanına yazılır.
- Metricool'da kalan taslak (30 Ara Reels'i, uuid -6477689827786341063, 27 Ocak) ASLA yayına alınmaz; zaten paylaşıldı.

## İlham profilleri (30 Aralık 2026, kullanıcı kararı)
- Panel: Ayarlar → **İlham**. `ayarlar/ilham` = {`liste` [{`id`, `hesap` "@ad", `neden`, `t`, `durum` "yeni"|"incelendi"|"acilamadi"}], `notlar` [{`metin`, `kanit` [hesap], `t`}], `silinen` [metin], `guncelleme`}. Belge yoksa adımı geç.
- Yalnızca çalışma penceresinde, üretimden önce: "yeni" profilleri incele. Önce `neden` alanı ve ücretsiz yollar (WebSearch/WebFetch). vidIQ `vidiq_ig_profile_reels` profil başına 5 kredidir: kullanıcı onayı (kural 8) yoksa ÇAĞIRMA. Hiçbir bilgiye ulaşılamazsa durum "acilamadi"; görmediğin profil hakkında not uydurma.
- Notlar: en fazla 12 kısa, genel ilke ("İlk karede tek soru sorar" gibi). Gönderinin cümlesi ya da özgün fikri nota yazılmaz. `silinen`deki not bir daha yazılmaz; dayanağı listeden silinen not çıkarılır. update + ifVersion; `silinen` ve öteki alanlar korunur.
- Üretimde: OGRENILENLER kural 35 (kopya testi). Marka, karakter, doğrulanmış iddia ve beğeni notları ilhamdan önce gelir.

## Revizeleri yap düğmesi (31 Aralık 2026, kullanıcı kararı)
- Panel, İçerikler: Sıradakiler/Paylaşılanlar düğmelerinin altında **Revizeleri yap (N)**. Basınca `ayarlar/revizeis` = {durum "bekliyor", t, toplam, biten, ozet, guncelleme} yazılır ve "Nöbetik revizeleri yap (panel düğmesi)" görevi (trig_01XRdybitHiTGjrdhYEy8Thi, saati yok) o anda başlatılır. Çalışma saati sınırı bu düğmeye uygulanmaz.
- Görev `durum`u "calisiyor" → "bitti"/"hata"/"mesgul" yapar, `biten`i artırır, `ozet`e tek cümle yazar. Çalışırken `guncelleme` her adımda yenilenir (3 saat yenilenmezse panel düğmeyi yeniden açar).
- Saatlik görev revizeleri eskisi gibi çalışma saatlerinde de yapar; `sistem.kilit` iki işin çakışmasını önler.

## Dopamin kurgusu (1 Ocak 2027, kullanıcı kararı)
Yeni ya da revize edilen her Reels'te kural 39 uygulanır (OGRENILENLER.md): önce senaryo 🔴 taraması, sonra risk → büyük soru → ters köşe → yeniden kanca yapısı ve zaman kodlu plan; bitmiş video saniyede bir kareyle yeniden taranır. Sıradaki hazır videolar kullanıcı istemeden yeniden yapılmaz. Örnek: tools/sahne3d/r24.
