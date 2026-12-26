# Reels dizileri — rehber

> **24 Aralık 2026 (kural 14 ve 15; aşağıdaki eski satırlarla çelişirse burası geçerli):**
> - Bütün Reels'ler 3D üretilir: `tools/sahne3d/OKU.md`. Flat çizim, characters.py ve flatten.py Reels'te kullanılmaz. Karakterler yalnızca Ela, Burak, Zeynep, Mert.
> - Açılış kartı yok. İlk 3 saniye kanca; 1,5. saniyedeki kare kapaktır: büyük ifadeli yüzler, canlı renk, en fazla 7 kelimelik 3D kanca başlık. Seri adı yalnızca küçük etiket. "Bölüm N / No N" yazılmaz.
> - Anlatım konuşma balonları ve 3D başlıklarla; sesi kapalı izleyen de anlar. Kapanış yorum sorusu + küçük logo.
> - Sorumlunun Masası'nda sorumlu hemşire ekranda görünmez: olayları onun gözünden izleriz, sesi anlatıcı Nergis, balonu sarıdır.

## Seri planı (kullanıcı kararı, 24 Kasım)
- **Bölüm 1–4 (28 Kas – 19 Ara 2026): yalnızca "Gece 03:17".** Takip alışkanlığı kurmak için.
- **26 Aralık 2026'dan itibaren dönüşümlü:** her cumartesi sıradaki seri, şu döngüyle (sıra: 1 → 5 → 2 → 3 → 4 → başa dön; yani Gece 03:17'den sonra Sorumlunun Masası gelir):
  1. "Gece 03:17" (gece nöbeti hikâyesi — aşağıdaki rehber)
  2. "Hemşire Sözlüğü" — sadece hemşirelerin bildiği bir cümle/kelime ("Bir bakıverir misin?", "Sakin geçsin", "Devirde bir şey yok"): büyük kinetik tipografi ile sözlük maddesi (kelime · okunuş · "gerçek anlamı") + aynı karakterlerle 2–3 saniyelik mini sahne. Mizahi, etiketlemeye uygun.
  3. "Kimse Görmeden" (22 Aralık 2026; kullanıcı isteğiyle biten "Gündüz 08:00" serisinin yerine) — Ela, Burak, Zeynep ve Mert'in herkesin bildiği hâli ile kimsenin görmediği anı. Rehber: aşağıda "Kimse Görmeden" bölümü.
  4. "POV" — üstte "POV:" ile başlayan tek cümle ("POV: Nöbet devrinde 'bir şey yok' dendi") + kısa, hızlı kurgulu sahne; trend formatın meslek versiyonu (trend ses yok).
  5. "Sorumlunun Masası" (kullanıcı isteği, 29 Kasım) — sorumlu hemşirenin yaşadığı sorunlar, mizahi kısa hikâye. Ana karakter: **Selin**, sorumlu hemşire (omuz hizası kahverengi saç, gri ceket, beyaz gömlek, boynunda okuma gözlüğü ipi; vektör stilde, Defne/Can ile aynı çizim dili). Mekân: küçük sorumlu odası — duvarda ay takvimi/nöbet çizelgesi, masada kalem kutusu, çay, yığılmış istek kâğıtları, telefon. Açılış kartı: "SORUMLUNUN MASASI · NO N" + kısa alt başlık. Ton: sevecen mizah, sorumluya empati; kimseyi küçümseme, kurum/yönetim eleştirisi yok. Kapanış sorusu sorumlulara ve ekibe ("Senin listende en zor gün hangisi?"). Tanıtım yok; Nöbetik yalnızca son karede küçük soluk logo (ürün adı hikâyede geçmez).
- **Özel gün önceliği:** o hafta bir özel gün varsa (26 Ara haftası Yılbaşı, Hemşireler Haftası 12–18 Mayıs, bayramlar) döngü yerine o güne özel bölüm yapılır; seri adı döngüdeki sıradaki seri olur.
- Her seri ayrı numaralanır (ör. "HEMŞİRE SÖZLÜĞÜ · NO 1"); açılış kartı ve kapanış sorusu her seride var; karakterler (Defne, Can) ve çizim stili her seride aynı.
- Performans: dört haftada bir Metricool Reels verilerine (izlenme, izlenme süresi, paylaşım, kaydetme) bak; en zayıf seriyi döngüden çıkarıp yerine yeni bir seri fikri dene ve bu dosyaya not düş.

# "Gece 03:17" — dizi rehberi

Haftalık 30 saniyelik animasyon Reels. Amaç tanıtım değil: hemşirelerin kendini gördüğü, paylaştığı, yorum yazdığı bir dizi. Nöbetik yalnızca son karede küçük logo.

## Sabitler
- Açılış (0–2,5 sn): lacivert zemin, "GECE NÖBETİ · BÖLÜM N", kehribar dev saat "03:17", altında Fraunces italik alt başlık (bölüm adı). Saat tıkırtısı.
- Mekân: hemşire istasyonu — pencere (gece ay, sabah güneş), "HASTA ÇAĞRI" paneli (12 zil), monitör (EKG), masa, çay.
- Hikâye yazıyla anlatılır (sesi kapalı izleyen anlasın): üstte kısa altyazı kutusu, karakter konuşmaları beyaz baloncuk.
- Kapanış (son 1,5 sn): "GECE 03:17" + izleyiciye soru (yorum/etiket) + küçük soluk logo.
- Ton: pozitif mizah, dayanışma, meslek gururu. Hasta mahremiyeti, kötü haber, şiddet, kurum eleştirisi yok.
- Ses: `tools/sfx.py` ile sentez efektler (tik, bip, zil, akor, whoosh). Kullanıcı Instagram'da trend ses ekleyebilir.

## Karakterler (görünüşleri sabit kalır)
Görsel stil (yapay zekâ görsel aracı için): yarı gerçekçi dijital illüstrasyon, sinematik yumuşak ışık, 9:16 dikey, hastane hemşire istasyonu gece mavi tonlar + sıcak masa lambası, temiz ve pozitif; marka/logo/yazı içermesin.
(Aşağıdaki gerçekçi tarifler yalnızca kullanıcı yapay zekâ görseli üretirse kullanılır. Otomatik bölümlerde karakterler `tools/characters.py`'deki DETAYLI çizimle (gölgeli cilt, iris, kaş, burun, forma detayları, steteskop, yaka kartı) aynen kalır; yeni bölüm HTML'ine `python3 tools/characters.py <html>` uygula; kamera taban yakınlığı 1.18 (pivot y=700): Defne lacivert forma #1E3A8A, koyu kahve topuz #3B2A20, ten #F2C6A0; Can açık mavi forma #60A5FA, kısa siyah saç #1F2937, ten #E8B48C, "ST" kartı.)
- **Defne** — 30'lu yaşlarda deneyimli servis hemşiresi. Lacivert hemşire forması, koyu kahverengi saç topuz, sıcak kahve gözler, hafif yorgun ama gülümseyen yüz, boynunda steteskop. Sakin, esprili, ekibin ablası.
- **Can** — 20'li yaşların başında stajyer erkek hemşire. Açık mavi forma, kısa siyah dağınık saç, buğday ten, göğsünde "Stajyer" kartı, heyecanlı ve biraz şaşkın ifade. Hevesli, her bölüm bir şey öğrenir.
- Gerekirse yeni yan karakterler eklenebilir; tasarım `reels/gece-0317-bolum-1.html`'deki düz vektör stilinde.

## Yayınlanan bölümler
KURAL: Bu tabloda tarihi o haftanın cumartesisine denk gelen bir bölüm varsa (Metricool'da olmasa bile) o hafta yeni Reels ÜRETME. Sıradaki bölüm numarası = tablodaki en büyük numara + 1.
| No | Tarih | Seri · Ad | Konu | Kapanış sorusu | Dosya |
| --- | --- | --- | --- | --- | --- |
| 1 | 28 Kas 2026 | Sakin bir gece | Stajyer "Ne sakin bir gece" der, tüm ziller çalar | Senin servisinde yasaklı kelime ne? | reels/gece-0317-bolum-1-v2.mp4 |
| 2 | 5 Ara 2026 (kullanıcıya önceden gönderildi; Metricool'a KONMADI, kullanıcı kendisi paylaşacak; iki sürüm: çizim "Gece yemeği" ve görselli "Aynı gece, iki masa" — reels/gece-0317-bolum-2-iki-masa.mp4) | Gece yemeği | 03:17'de yemek molası; her ilk lokmada bir zil; 06:52'de soğuk sarma, sıcak muhabbet | Senin serviste gece yemeği saat kaçta? | reels/gece-0317-bolum-2-v2.mp4 |
| 3 | 12 Ara 2026 | Gece 03:17 · 16:00 → 08:00 | Zaman damgalı bir gece nöbeti: devirde "bir şey yok", 23:00 "bir bakıverir misin", 04:40 üç zil, 07:55 yeni yatış; 08:00'de Defne de "Serviste bir şey yok" der | Senin nöbetinde en uzun saat hangisi? | reels/gece-0317-bolum-3-r2.mp4 (revize 6 Ara: saat ilerledikçe 4 aşamalı yorgunluk; ses aynı, Speko) |
| 4 | 19 Ara 2026 | Gece 03:17 · Tek seferde | Stajyer Can ilk kez damar yolunu tek seferde açar; çağrı paneli alkış gibi yeşil yanar, hikâye sabaha kadar anlatılır | Senin ilk "tek seferde" anın hangi nöbetteydi? | reels/gece-0317-bolum-4.mp4 (Speko) |
| SM-1 | 26 Ara 2026 | Sorumlunun Masası · Bunu sordum, oda 3 saniyede boşaldı | Sorumlu hemşire 31 Aralık gecesi için gönüllü sorar; Mert, Zeynep, Ela, Burak bahaneyle kaçar; kura çekilecekken dördü birden pasta ve şapkalarla döner: 1 kişi arıyordum, 4 kişi geldi | Sizin serviste yılbaşı gecesini kim tutuyor? | reels/sorumlunun-masasi-1-3d.mp4 (3D; kaynak tools/sahne3d/r1) |
| HS-1 | 2 Oca 2027 | Hemşire Sözlüğü · Bu kelime 40 dakika sürüyor (bakıvermek) | Gizli kelime taşlarıyla kanca; 03:17'de "Bir bakıverir misin?", istekler birikir, Ela adım adım yorulur, 03:57; 3D sözlük maddesi | Sizin serviste en uzun "bakıverme" kaç dakika sürdü? | reels/hemsire-sozlugu-1-3d.mp4 (3D; kaynak tools/sahne3d/r2) |
| HS-2 | 6 Oca 2027 | Hemşire Sözlüğü · Sözlük bu kelimede yanılıyor (mola) | "Beş dakika molaya çıkıyorum": her oturuşta zil (Zeynep serum, Mert telefon, Ela doktor), Burak adım adım yorulur, çay soğur; 3D sözlük maddesi | Senin son molan kaç dakika sürdü? | reels/hemsire-sozlugu-2-3d.mp4 (3D; kaynak tools/sahne3d/r6) |
| SM-3 | 9 Oca 2027 | Sorumlunun Masası · 06:10'da telefon titredi | 06:10'da Zeynep'ten mesaj: ateşi 39, gelemiyor. Sorumlu (Nergis) sırayla arar: Mert gece nöbetinden yeni çıkmış, Ela öğlen çıkacak, Burak şehir dışındadır; saat 06:14 → 06:19 → 06:24, "Gelecek kimse yok. Bugün eksiğiz." (27 Aralık revizesi: mutlu son yok, kural 26) | Senin sabah telefonun kaçta çaldı? | reels/sorumlunun-masasi-3-3d-r2.mp4 (3D; kaynak tools/sahne3d/r13; eski hâli r7) |
| VD-2 | 10 Oca 2027 | Vardiya Devri · Sakin görünen Burak ne yazdı? | Sabah devri: yorgun Burak "Orderda yazmıyor ama… sana bırakıyorum" der; Ela "Devirde bir şey var mı?" diye sorar, Burak "Hepsi orderda" deyip notu uçurur. Not: "Sakin görünüyorum ama… sen gelince rahatladım." Ela duygulanır | Nöbeti devralırken seni en çok ne rahatlatır? | reels/vardiya-devri-2-3d.mp4 (3D; kaynak tools/sahne3d/r8) |
| VD-3 | 24 Oca 2027 | Vardiya Devri · Mert'in devir notunda ne yazıyordu? (damar yolu) | Sabah devri 07:30: yorgun Mert "Orderda yazmıyor ama… sana bırakıyorum" der, notu uçurur; Zeynep "Damar yolu yine yok, değil mi?" diye hazırlanır. Not: "4'ün damar yolu çalışıyor. Bakımı da yapıldı. –Mert" (Mert fısıldar); film müziği, konfeti, Zeynep: "Mert… ben şu an ağlayacağım." Zeynep kendi notunu yazar (başa bağlanır) | Senin devir notun ne yazardı? | reels/vardiya-devri-3-3d.mp4 (3D, 18,6 sn; kaynak tools/sahne3d/r14; kapak kapaklar/2027-01-24-devir-notu.jpg; bilgi kutusundan) |
| HS-3 | 13 Oca 2027 | Hemşire Sözlüğü · “Hemen geliyorum” kaç dakika? (hemen) | 03:17'de zil: Ela "Hemen geliyorum!" der; Zeynep ilaç, Mert telefon, Burak doktor için seslenir, her seferinde "Hemen!"; saat 03:24 → 03:26 → 03:41, Ela adım adım yorulur, "Geldim!": hemen 24 dk; 3D sözlük maddesi: sıradaki üç işten sonra | Senin “hemen”in kaç dakika sürüyor? | reels/hemsire-sozlugu-3-3d.mp4 (3D; kaynak tools/sahne3d/r9s) |
| KG-2 | 17 Oca 2027 | Kimse Görmeden · Herkese çay getirir… peki ya onun? (iki çay) | Herkes bilir: Burak Zeynep'e, Mert'e, Ela'ya çay getirir. Işıklar söner, kimse görmez: onun çayı hep soğur. Masada dumanı tüten yeni bir çay ve "Sıra sende. –Ela" notu; Burak gülümser | Bu gece sen kime çay götürürsün? | reels/kimse-gormeden-2-3d.mp4 (3D; kaynak tools/sahne3d/r10) |
| HS-4 | 20 Oca 2027 | Hemşire Sözlüğü · “Bir şey yok” dedi… sonra bunlar çıktı (bir şey yok) | Sabah 07:30 devrinde Mert "Devirde bir şey yok. Kolay gelsin!" der; Zeynep'in masasına 3 yeni yatış dosyası, sayılmamış ilaç kolisi ve konsültasyon panosu düşer, Zeynep adım adım yorulur: "Bir şey yok muydu?"; 3D sözlük maddesi: serviste henüz bakılmadı | Senin devrindeki “bir şey yok” neler çıkardı? | reels/hemsire-sozlugu-4-3d.mp4 (3D; kaynak tools/sahne3d/r11) |
| SM-4 | 23 Oca 2027 | Sorumlunun Masası · Kimse itiraz etmedi… sonra Mert konuştu | Sorumlu Şubat listesini asar; Zeynep "Tamam", Ela "Benim için uygun", Burak "Olur" der; 09:00 → 09:05 → 09:30, 0 itiraz; "Kimsenin bir isteği yok mu?" Mert: "Var… Mart listesi ne zaman çıkıyor?" | Senin son listene kaç itiraz geldi? | reels/sorumlunun-masasi-4-3d.mp4 (3D; kaynak tools/sahne3d/r12) |
| GD-1 | YAYINLANMADI (seri 13 Aralık'ta kullanıcı isteğiyle bitirildi) | Gündüz 08:00 · No 1 · Vizit yürüyüşü | 08:00 devir biter, Defne "Çayını iç, vizit 08:30'da" der; vizit 4 dakikada 12 hastayı bitirir, Can daha ilk dosyayı açmıştır; 08:35'te çay soğumuştur: "Normal." | Senin serviste vizit kaç dakika sürüyor? | reels/gunduz-0800-no-1.mp4 (Speko; Defne Azra, Can Aykut) |
| G4-3D | 16 Oca 2027 | Gece 03:17 · Mert neden koşuyor? (Tek seferde) | 03:24'te Mert koridorda koşar; 7 dakika önce: 4 numaraya damar yolu lazım, Burak "Sen dene, ben yanındayım"; kapı açılır, "Tek seferde!"; hikâye sabaha kadar 14 kez anlatılır, 07:30 devirde bir kez daha | Senin ilk "tek seferde" anın hangi nöbetteydi? | reels/gece-0317-tek-seferde-3d.mp4 (3D; kaynak tools/sahne3d/r3; 4. satırın yeni hâli) |
| KG-1 | 9 Oca 2027 | Kimse Görmeden · Bu 4 hemşire bir şey saklıyor | Dört karakterin herkesin bildiği hâli ve ışık kapanınca kimsenin görmediği anı: Zeynep'in çekmecesindeki çocuk resmi, Mert'in sessizliği, Burak'ın yalnızlığı, Ela'nın koridorda duruşu | Bugün nöbet arkadaşına bir sor: Sen nasılsın? | reels/kimse-gormeden-1-3d.mp4 (ElevenLabs Nergis; kaynak: reels/kaynak/kimse-gormeden-1/; 24 Aralık'ta kanca açılış ve 3D yazılar) |

## Fikir havuzu (kullanıldıkça listeden düş)
- 12 saat sonra ayakkabıyı çıkarma anı
- Sabaha karşı 05:00 sessizliği ve ilk kuş sesi
- Yeni yatış saat 07:55'te gelir
- Yılbaşı gecesi 00:00 — serviste bir dilim pasta, bir dakikalık kutlama (31 Aralık haftası)
- Hasta yakınından gelen küçük bir teşekkür notu

## "Sorumlunun Masası" fikir havuzu
- Liste yayınlanır, 3 dakika sonra ilk mesaj: "Abla ben o gün düğündeyim"
- Ay sonu: 14 kişiden 14 farklı "sadece bir isteğim var"
- Eş durumu yapbozu: iki listeyi aynı anda tutturmaya çalışan Selin, sonunda kendini hafta sonuna yazar
- Takas zinciri: A, B ile; B, C ile; C, A ile değişmek ister — çizelge düğüm olur
- "Bu ay herkes adil buldu" — Selin buna inanamaz, gözlerini ovuşturur
- Bayram nöbeti kurası: kâğıtlar katlanır, herkes nefesini tutar

## Kullanıcının verdiği gerçekçi karakter görselleri (24 Kasım)
- reels/karakterler/defne-istasyon-gece.png — DEFNE (yeni görünüş): dalgalı kızıl saç, yeşil gözler, çiller, kraliyet mavisi forma, steteskop; gece hemşire istasyonu, laptop, dosyalar. İngilizce yazılar Türkçeye çevrildi (orijinal: _orijinal-...).
- reels/karakterler/selin-ofis-gece.jpg — SELİN, sorumlu hemşire: kahverengi omuz hizası saç, gri ceket, beyaz gömlek; gece ofiste kâğıt yığınının başında.
- Görselli bölümler "hareketli çizgi roman" tekniğiyle yapılır: görsel 2x büyütülür, kamera yavaş kayar/yaklaşır, sahneler arası geçiş, altyazı kutusu, görsel üstüne eklenen nesneler (ör. not kâğıdı), efekt sesleri. Şablon: reels/gece-0317-bolum-2-iki-masa.html.
- Görsellerdeki yabancı dilde yazılar cv2.inpaint ile silinip Türkçe yazılır.
- Aynı görseller art arda bölümlerde tekrar kullanılmaz; yeni görsel yoksa çizim stiline (tools/characters.py) dönülür.

## Seslendirme (24 Aralık 2026: geçerli kadro)
- ElevenLabs eleven_v4: anlatıcı Nergis, Mert Piko, Zeynep Elif, Burak Lodos, Ela Deniz (kimlikler tools/sahne3d/OKU.md). İndirme çalışıyor. Aşağıdaki Can/Defne/Selin satırları eskidir.

### Eski notlar (24 Kas 2026)
- Sıra: 1) ElevenLabs (Can = Duygu, Defne = Esin, anlatıcı = Nergis) → 2) Speko/Cartesia (Can = Aykut, Defne = Azra, anlatıcı = Aylin) → 3) yalnızca efekt sesi.
- Bir bölümde tek sağlayıcı. Bölüm 1 (28 Kas): Speko. Bölüm 2 (5 Ara, kullanıcıda): ElevenLabs. Bölüm 3 (12 Ara): Speko. Selin sesi: Speko/Cartesia Aylin "bb2347fe-69e9-4810-873f-ffd759fe8420" (Cartesia'da Türkçe kadın ses yalnızca Azra ve Aylin; Sorumlunun Masası'nda anlatıcı kullanılmaz). ElevenLabs'te Selin için ses seçilmedi (CDN indirilemiyor). Sıradaki seri sırası: 2 Oca Hemşire Sözlüğü No 1, 9 Oca Kimse Görmeden (yapıldı), 16 Oca Gece 03:17 (yapıldı), 23 Oca Sorumlunun Masası, 30 Oca Hemşire Sözlüğü, 6 Şub Kimse Görmeden, 13 Şub Gece 03:17 (POV kapalı). Yeni bölümlerde yalnızca Ela, Burak, Zeynep, Mert. Not: ElevenLabs CDN bu ortamdan indirilemiyor (curl 000), bu yüzden Bölüm 3'ten itibaren Speko kullanıldı.

## Trend fikirleri (24 Kas 2026)
- ~~Zaman damgaları~~ (Bölüm 3'te kullanıldı).
- "Dear Santa": yılbaşı nöbeti dileği (Yılbaşı haftası özel bölümü).
- "5 evre": "Nöbet listesi açıklanınca 5 evre".
- "Not all angels are in heaven": "…bazıları 3. katta gece nöbetinde".

- Çizim tarzı: FLAT (düz). Gradyan, gölge ve parıltı yok. Reels render öncesi tools/flatten.py zorunlu (bkz. OGRENILENLER.md kural 3).

## "Kimse Görmeden" — dizi rehberi (22 Aralık 2026)
- **Fikir:** Hemşirenin herkesin bildiği hâli aydınlıkta, kimsenin görmediği anı ışık kapanınca. "Herkes …" sarı, "kimse …" açık mavi yazılır.
- **Yapı (30–35 sn):** 0–4 sn dört karakter birbirine kaçamak bakar, ortada 3D kanca başlık (kapak 1,5. saniye; 2,2. saniyeye kadar bütün ışıklar açık), üstte küçük "Kimse Görmeden" etiketi. Sonra ışıklar tek tek söner. Orta: karakter başına bir aydınlık + bir karanlık sahne, arada anahtar sesi. Kapanış: ışıklar geri gelir, izleyiciye bir soru, küçük logo. Son kare ilk kareyle aynı olduğu için video döngüde kesintisiz akar.
- **Ton:** Sıcak, sade, umutla biter. Hasta kimliği, ölüm ayrıntısı, kurum eleştirisi, kendine zarar yok. Ürün tanıtımı yok, yalnızca son karede küçük logo.
- **Ses:** ElevenLabs "Nergis" (hALSUJsnqdqp1bY0quM2, eleven_v4), 270 krediye 32 sn. Fon: tools/piyano.py.
- **Üretim:** Kling kredisi varsa image_to_video; yoksa tools/canlandir/motor.py (karakterlerin kendi görsellerinden, kredisiz).
- **Sıradaki fikirler:**
  1. *Çekmece* (Zeynep): Resmi çizen çocuğun taburcu olduğu gün. Zeynep resmi her zor nöbette bir kez açıp bakar. Kling istemi: `<<<329885577328989>>> sits alone at a dim nurse station at night, opens a desk drawer and looks at a child's crayon drawing, small smile, eyes glisten, slow push-in, warm desk lamp, 3D animated film style, no text`
  2. *Merdiven* (Mert): Herkesi güldürdükten sonra merdivende üç dakika. Yanına Burak iki çayla oturur, konuşmazlar. İstem: `<<<329885308313760>>> sits on hospital stairs, head down, elbows on knees; <<<329893132663384>>> walks in with two glasses of tea and sits next to him in silence, soft window light, slow dolly, no text`
  3. ~~*İki çay* (Burak)~~ (17 Ocak'ta kullanıldı): Her nöbette herkese çay getirir. Bir gece masada kendi bardağını dolu bulur. İstem: `<<<329893132663384>>> enters an empty nurse break room at night, finds one full glass of tea with steam waiting for him, stops, soft smile, slow push-in, no text`
  4. *Koridor* (Ela): Koridorda bir dakika durur; o bir dakikada arkadaşları sessizce onun zilini alır. İstem: `<<<329890023669902>>> seen from behind, stands still in a night hospital corridor by the window, breathes in, shoulders relax, colleagues pass by in the blurred background, no text`

# "Vardiya Devri" — kullanıcı serisi (24 Aralık 2026, `seri/reels-my1bga7k`, haftada 0,5)
Kullanıcının açıklaması (aynen): Her bölümde nöbeti devreden karakter, devralana tek cümlelik bir not bırakır; not hem mizahi hem içten. Devir tesliminin görünmeyen kısmı: 'raporda yazmayan' meslektaş şefkati. İzleyici notu kendi arkadaşına gönderir, kaydeder, kendi 'devir notunu' yorumda yazar. Seri adı ürünü anlatmaz, mesleğin ritmini anlatır.
- Biçim: 3D Reels (OKU.md), 15–20 sn. Servis kapısı/tezgâh, sabah devri. Giden karakter yapışkan notu bırakır; devralan okur, tepki verir. Not yazısı 3D sarı yapışkan not olarak kameraya yaklaşır. Ses: anlatıcı Nergis yok; notu yazan karakter fısıltıyla okur.
- Kanca: ilk karede "Orderda yazmıyor ama…" (kullanıcı kararı: rapor değil order) yarım cümle + not elden ele geçer. Kapanış: "Sen ne yazardın?" + küçük logo.
- Karakterler: Ela, Burak, Zeynep, Mert. Yapay zekâ cümlesi + ai:true.
- Fikirler: 1) Mert → Zeynep: "Dolabın üstüne çikolata sakladım. Moral için." 2) Ela → Burak: "Yatak 3'ün sesine hâlâ bakıyorum, sen de bir bak." 3) Burak → Ela: "Sakin görünüyorum. Sen gelince rahatladım." 4) Zeynep → Mert: "Hasta yakınına gülümse, bugün ona en çok o lazım." 5) Dördü tek not: her biri bir satır ekler, son satır izleyiciye.

## Meslek bilgisinden fikirler (27 Aralık 2026, kullanıcının Bilgi kutusu; esin içindir, aynen kopyalanmaz)
- Vardiya Devri: "Damar yolu var" denir, hasta gelir, kol tertemiz… · (kullanıldı 24 Ocak: damar yolu çalışan hastayı devralınca film müziği)
- Hemşire Sözlüğü: "Damar yolu var" (sıfat, tartışmalı) · "Son bir rapor" · "Rahat birim"
- Sorumlunun Masası: istek kutusundan çıkan absürt istekler · Eşiyle aynı düzende çalışmak isteyenler · Telefonun bir ucunda yönetici, öbür ucunda ekip · Ayın 15'inde gelen rapor · Denetim günü
- Kimse Görmeden: Sorumlu herkes gidince listeye tek başına bakar (arada kalmak) · Yer değişikliği dilekçesi (kimse hedef gösterilmeden)
