# Nöbetik — Onay takvimi akışı (29 Kasım 2026'dan itibaren)

Kullanıcı kararı: Hazırlanan içerik önce **bizim onay takvimimizde** durur, Metricool'a gitmez. Kullanıcı takvimde görür, onaylar ya da revize ister. **Onaylandığı anda** sayfa içeriği Metricool'a gönderir (zamanlanmış, otomatik yayın). Her içerik yayından **7 gün önce** takvime gelir.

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

## Her gün 05:00'te
1. Repo: add_repo (eldashakan1-collab/nobetik-medya, push) ya da zaten klonluysa `git pull`. STRATEJI.md, reels/BOLUMLER.md ve bu dosyayı oku.
2. Takvimi oku: `icerik` koleksiyonunun tamamı (Artifact veri aracı: ArtifactData ya da db_query/db_list, slug yukarıda).
3. **REVİZELER**: `durum == "revize"` olan her belge için `not`u uygula: görseli/videoyu/metni düzelt, yeni dosyaları repoya yükle (yeni dosya adı, ör. -r2), takvime asset olarak yükle, belgeyi güncelle: yeni `medya` (yeni id + raw), `aciklama`, `durum:"bekliyor"`, `not:""`, `gecmis`e {t, olay:"revize uygulandı", not:<eski not>} ekle. `metricool` alanına dokunma.
4. **YENİ İÇERİK**: HEDEF = bugün + 7 gün. Hedef gün ritim tablosunda yoksa üretme. Takvimde hedef gün ve saatte belge varsa üretme. Yoksa:
   - Gündem ve trend: web aramasıyla Türkiye hemşirelik gündemi, hedef haftanın özel günleri, ay sonu/ay başı liste dönemi; güncel Instagram Reels trend listeleri (ör. later.com/blog/instagram-reels-trends). Uygun akımı hemşirelik diline uyarla; telifli müzik yok; siyaset/alay/hasta mahremiyeti/şiddet yok.
   - Gönderi/Story: HTML/SVG + Playwright (/usr/bin/google-chrome) + Fontsource (Inter, Fraunces, Caveat; /home/claude/fonts altında `npm i @fontsource/inter @fontsource/fraunces @fontsource/caveat`). Gönderi 1080×1350 (karusel 5–8), Story 1080×1920 (üst 200 px, alt 260 px güvenli alan, ÇIKARTMA YOK). Logo küçük (açık zeminde ~32 px; koyu zeminde yarı saydam beyaz küçük kartta ~24 px). Örnek: tasarim/onay/2026-12-03-story-*.html. Her PNG'yi Read ile aç; taşma, kesilme, Türkçe karakter, yazım, kontrast kontrolü.
   - Reels: BOLUMLER.md seri planı ve istisnaları; şablon reels/gece-0317-bolum-2.html; tools/reel_build.py ile önizleme ve video; tools/sfx.py ile efekt sesi. Seslendirme sırası: (a) ElevenLabs (eleven_v4; Can = Duygu "Rnbz9MZgX4nkmTzXgezp", Defne = Esin "vevaMEPHZ5tHlFtS3YPm", anlatıcı = Nergis "hALSUJsnqdqp1bY0quM2"; aynı çağrıyı tekrar etme; full_res_url'yi curl ile indir) → indirilemez/meşgulse (b) Speko audio_synthesize (tr, cartesia; Can = Aykut "91e91d74-8eb4-43cd-97d3-7466c21db00d", Defne = Azra "0f95596c-09c4-4418-99fe-5c107e0713c0", anlatıcı = Aylin "bb2347fe-69e9-4810-873f-ffd759fe8420"; WAV araç sonucundaki yerel yoldan) → (c) yalnızca efekt sesi. Bölüm içinde tek sağlayıcı. Miks: loudnorm I=-17, adelay, sidechaincompress, alimiter 0.95.
   - Yalnızca doğrulanmış ürün özellikleri; "NöbetiX" asla; en fazla 5 hashtag.
   - Dosyaları repoya benzersiz adlarla koy (gorseller/, reels/), commit (sonunda "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"), push; her raw URL için curl 200.
   - Dosyaları takvime asset olarak yükle (Artifact aracı / upload_asset, slug yukarıda) ve `icerik/<YYYY-MM-DD-HHMM>` belgesini `durum:"bekliyor"` ile yaz (db_write / ArtifactData, op "set").
   - **Metricool'a hiçbir şey gönderme**; onayda sayfa gönderir.
5. **YAYIN DURUMU**: `durum == "onaylandi"` ve tarihi geçmiş belgeler için Metricool getScheduledPosts (brandId "8333739", timezone Europe/Istanbul) ile uuid'leri kontrol et; PUBLISHED ise `durum:"yayinlandi"` ve `link` yaz.
6. **MESAJ**: Yeni ya da revize edilmiş içerik varsa kullanıcıya SendUserFile ile görsel(ler)/video, ardından SendUserMessage: "📅 Onay: <gün tarih saat> · <TÜR>", kısa konsept ve "Onay takviminden onayla ya da revize iste: https://claude.ai/artifact/6aVjrvGnLgUtYimYbizT59". Hâlâ bekleyenleri tarihleriyle listele. Yeni/revize yoksa mesaj gönderme.
7. Takvime yazılamazsa (araç yok/hata): dosyaları yine repoya koy, kullanıcıya görselleri ve açıklamayı mesajla gönder, sorunu kısaca bildir. Asla onaysız içeriği Metricool'a gönderme.
