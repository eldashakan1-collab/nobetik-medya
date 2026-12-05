# Nöbetik — Onay takvimi akışı (29 Kasım 2026'dan itibaren)

Kullanıcı kararı: Hazırlanan içerik önce **bizim onay takvimimizde** durur, Metricool'a gitmez. Kullanıcı takvimde görür, onaylar ya da revize ister. **Onaylandığı anda** sayfa içeriği Metricool'a gönderir (zamanlanmış, otomatik yayın). İçerikler önceden, en fazla **30 gün ilerisine** kadar üretilir ve takvimde onay bekler.

## Onay takvimi
- Sayfa: https://claude.ai/artifact/6aVjrvGnLgUtYimYbizT59
- Artifact slug: `2d2af2e0-3775-4080-854d-99f34d955310`
- Veritabanı koleksiyonu: `icerik`, belge kimliği `YYYY-MM-DD-HHMM` (ör. `2026-12-04-1000`).
- Belge alanları:
  - `tarih` "YYYY-MM-DD", `saat` "HH:MM"
  - `tur` "POST" | "STORY" | "REEL" (karusel = POST ve birden çok medya)
  - `baslik` kısa konsept, `aciklama` Instagram açıklaması (STORY'de "")
  - `medya`: [{`id` asset kimliği (onay takvimine yüklenen dosyanın opaque_id'si), `tip` "image"|"video", `raw` GitHub raw URL (Metricool bunu kullanır), `alt` alt metin}]. STORY'de her kare bir medya; sayfa onayda her kareyi 5'er dakika arayla ayrı Story olarak gönderir.
  - `durum` "bekliyor" | "revize" | "onaylandi" | "yayinlandi"
  - `not` kullanıcının revize notu, `gecmis` [{t, olay, not}], `metricool` [{uuid}] (sayfa onayda yazar), `link` yayınlanınca Instagram bağlantısı.
- Sayfa yazar: onayda `durum:"onaylandi"` + `metricool`; revizede `durum:"revize"` + `not` (onaylanmışsa Metricool'daki kaydı draft:true yapıp bekletir).

## Haftalık ritim (Europe/Istanbul)
| Gün | İçerik | Saat |
|---|---|---|
| Salı | Gönderi (tek görsel ya da karusel) | 10:00 |
| Perşembe | Story, 1–3 kare | 19:00 |
| Cuma | Gönderi (Salı'dakinden farklı tür) | 10:00 |
| Cumartesi | Reels, 30 sn çizim animasyon, seslendirmeli | 10:00 |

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
4. **REVİZELER (önce)**: `durum == "revize"` olan her belge, tarih sırasıyla: `not`u uygula; görseli/videoyu/metni düzelt; yeni dosyaları repoya yükle (yeni ad, ör. -r2), takvime asset olarak yükle; belgeyi güncelle: yeni `medya` (yeni id + raw), `aciklama`, `durum:"bekliyor"`, `not:""`, `gecmis`e {t, olay:"revize uygulandı", not:<eski not>}. `metricool` alanına dokunma. **ÖĞRENME**: notu genelleştirip OGRENILENLER.md'ye kalıcı kural olarak ekle (dosyadaki biçimle) ve yayınlanmamış diğer içerikleri bu kurala göre tara. Her biri bitince commit+push, takvime yaz ve adım 6'daki RAPORU gönder.
5. **YENİ İÇERİK (sonra)**: bugünden +30 güne kadar ritim slotlarını tarih sırasıyla dolaş; takvimde belgesi olmayan ilk boş slottan başlayarak birer birer üret. Her biri:
   - Gündem ve trend: web aramasıyla Türkiye hemşirelik gündemi, o haftanın özel günleri, ay sonu/ay başı liste dönemi; güncel Instagram Reels trend listeleri (ör. later.com/blog/instagram-reels-trends). Uygun akımı hemşirelik diline uyarla; telifli müzik yok; siyaset/alay/hasta mahremiyeti/şiddet yok. (Aynı pencerede bir kez arama yeterli.)
   - Gönderi/Story: HTML/SVG + Playwright (/usr/bin/google-chrome) + Fontsource (Inter, Fraunces, Caveat; /home/claude/fonts altında `npm i @fontsource/inter @fontsource/fraunces @fontsource/caveat`). Gönderi 1080×1350 (karusel 5–8), Story 1080×1920 (üst 200 px, alt 260 px güvenli alan, ÇIKARTMA YOK). Logo küçük (açık zeminde ~32 px; koyu zeminde yarı saydam beyaz küçük kartta ~24 px). Örnek: tasarim/onay/2026-12-03-story-*.html. Her PNG'yi Read ile aç; taşma, kesilme, Türkçe karakter, yazım, kontrast kontrolü.
   - Reels: BOLUMLER.md seri planı (döngü, yeni "Sorumlunun Masası" serisi dahil) ve istisnaları; şablon reels/gece-0317-bolum-2.html; tools/reel_build.py ile önizleme ve video; tools/sfx.py ile efekt sesi. Seslendirme sırası: (a) ElevenLabs (eleven_v4; Can = Duygu "Rnbz9MZgX4nkmTzXgezp", Defne = Esin "vevaMEPHZ5tHlFtS3YPm", anlatıcı = Nergis "hALSUJsnqdqp1bY0quM2"; Selin için Türkçe kadın sesi listeden seç ve BOLUMLER.md'ye yaz; aynı çağrıyı tekrar etme; full_res_url'yi curl ile indir) → indirilemez/meşgulse (b) Speko audio_synthesize (tr, cartesia; Can = Aykut "91e91d74-8eb4-43cd-97d3-7466c21db00d", Defne = Azra "0f95596c-09c4-4418-99fe-5c107e0713c0", anlatıcı = Aylin "bb2347fe-69e9-4810-873f-ffd759fe8420"; Selin için voices_search ile Türkçe kadın sesi; WAV araç sonucundaki yerel yoldan) → (c) yalnızca efekt sesi. Bölüm içinde tek sağlayıcı. Miks: loudnorm I=-17, adelay, sidechaincompress, alimiter 0.95. BOLUMLER.md "Yayınlanan bölümler" tablosuna ekle.
   - OpusClip (kullanıcı kararı, 30 Kasım): Reels videosu GitHub'a gönderildikten sonra, OpusClip araçları oturumda varsa altyazı için opusclip_submit_project (videoUrl = GitHub raw mp4, skipCurate:true, enableCaption:true, aspectRatio:"portrait", sourceLang:"tr"). list_clips ile stage COMPLETE olana kadar bekle; describe_clip transkriptini senaryoyla karşılaştır, yanlış kelimeyi opusclip_edit_clip_captions replace_phrase ile düzelt; altyazı rengi marka morları (#FFFFFF metin, #C4B5FD vurgu). OpusClip CDN kabuktan indirilemez: takvim kaydının "not" alanına "OpusClip altyazılı sürüm: <share_url>" yaz, medya olarak altyazısız videoyu koy. OpusClip ile ASLA paylaşım/zamanlama yapma (create_post_task, schedule_publish yok); yayın yalnızca onay takvimi → Metricool. Deneme planı: ~90 dakika kredi; get_usage ile 5 dakikanın altındaysa atla.
   - Yalnızca doğrulanmış ürün özellikleri; "NöbetiX" asla; en fazla 5 hashtag.
   - Dosyaları repoya benzersiz adlarla koy (gorseller/, reels/), commit (sonunda "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"), push; her raw URL için curl 200.
   - Takvime asset olarak yükle (Artifact / upload_asset) ve `icerik/<YYYY-MM-DD-HHMM>` belgesini `durum:"bekliyor"` ile yaz (ArtifactData / db_write, op "set").
   - **Metricool'a hiçbir şey gönderme**; onayda sayfa gönderir.
6. **RAPOR (kullanıcı kararı, 5 Aralık: HER değişiklikten sonra)**: Takvime yazılan her yeni içerikten, her uygulanan revizeden ve her yayın durumu güncellemesinden HEMEN sonra SendUserMessage ile rapor gönder. Biçim:
   - İlk satır: "✅ Şu yapıldı: <tarih · TÜR · başlık> — <yeni içerik eklendi | revize uygulandı: ne değişti | yayınlandı>"
   - Revizeyse: "📚 Öğrenilen kural: <OGRENILENLER.md'ye eklenen kural, tek cümle>"; kurala takılan başka içerik varsa listele.
   - Ardından "📅 Paylaşım takvimi" başlığıyla bugünden itibaren takvimdeki TÜM içerikler, tarih sırasıyla, her satır: "<gg Ay Gün ss:dd> · <TÜR> · <başlık> · <⏳ bekliyor | ✏️ revize | ✅ onaylandı | 📢 yayınlandı>"
   - Son satır: "Onay takvimi: https://claude.ai/artifact/6aVjrvGnLgUtYimYbizT59"
   Pencere sonunda ayrıca özet gönderme (raporlar yeterli). Hiçbir değişiklik olmadıysa mesaj gönderme.
7. Takvime yazılamazsa (araç yok/hata): dosyaları yine repoya koy, kullanıcıya görselleri ve açıklamayı mesajla gönder, sorunu kısaca bildir. Asla onaysız içeriği Metricool'a gönderme.
