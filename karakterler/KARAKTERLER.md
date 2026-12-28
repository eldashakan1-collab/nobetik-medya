# Nöbetik karakterleri (21 Aralık 2026, kullanıcı kararı)

Servis 8 kişidir (kullanıcı kararı 28 Aralık 2026): Ela, Burak, Zeynep, Mert, Deniz, Alp, Selin ve sorumlu hemşire Merve. Yeni içerikte yalnızca bu sekiz karakter kullanılır. Eski çizim karakterler (Defne, Can ve eski düz çizim Selin; tools/characters.py) kullanılmaz; yeni Selin yalnızca 28 Aralık künyesindeki 3B karakterdir.

**Kadro seçimi (kullanıcı kararı 28 Aralık 2026: "içeriğe uygun karakter ve kişileri koy, sadece 1 kişi ise 1 kişi"):** Her içeriğe yalnızca hikâyenin gerektirdiği karakterler girer. Tek kişilik hikâyede tek karakter olur; kalabalık göstermek için karakter eklenmez, sekizi birden yalnızca hikâye bunu gerektiriyorsa (ör. bütün servis) kullanılır.
Üretim aracı: Kling AI. Karakterler Kling'de "element" olarak kayıtlıdır; istemde `<<<id>>>` ile çağrılır, `elements` argümanına id verilir.
Görünüş referans sayfalarındaki 3B animasyon çizgi film tarzıdır (kunye-4lu.png, pozlar-4lu.png). Yüz, saç, forma rengi her içerikte aynı kalmalı.

| Karakter | Kling element id | Yaş | Birim (künyeden) | Saç / göz | Forma |
|---|---|---|---|---|---|
| Ela | 329890023669902 | 27 | Acil Servis | Kahverengi dağınık topuz / büyük kahverengi | Lacivert |
| Burak | 329893132663384 | 29 | Yoğun Bakım | Dalgalı koyu kahverengi / ela | Koyu lacivert |
| Zeynep | 329885577328989 | 25 | Dahiliye | Uzun koyu kahverengi at kuyruğu / büyük koyu kahverengi | Bordo |
| Mert | 329885308313760 | 24 | Cerrahi Servis | Açık kahverengi, hafif dağınık / kahverengi | Petrol yeşili |
| Deniz | — (henüz yok) | 28 | — | Koyu kahverengi dalgalı, siyah çerçeveli gözlük | Lacivert; elinde tablet |
| Alp | — (henüz yok) | 32 | — | Koyu kahverengi kıvırcık, kısa sakal | Lacivert; kollar kavuşturulmuş |
| Selin | — (henüz yok) | 26 | — | Sarı (bal rengi) yüksek at kuyruğu / kahverengi | Lacivert; elinde kahve bardağı |
| Merve (sorumlu hemşire) | — (henüz yok) | 35 | Sorumlu hemşire | Koyu kahverengi topuz | Lacivert forma üstüne beyaz önlük |

## Kişilik ve hikâyedeki rol
1. **ELA – Duygusal hemşire.** Merhametli, fedakâr, hassas. Hastaların acısını kendi acısı gibi hisseder. Duygusal sahnesi: nöbet sonunda hastane koridorunda sessizce ağlaması. Zayıf yönü: aşırı düşünmek.
2. **BURAK – Güçlü görünen ama kırgın hemşire.** Sakin, koruyucu, ciddi. Herkese destek olur ama kendi sorunlarını saklar. Duygusal sahnesi: kaybettiği bir hastanın ardından boş odada gözlerini kapatması. Zayıf yönü: duygularını gizlemek.
3. **ZEYNEP – Neşeli ama hassas hemşire.** Enerjik, pozitif, duygusal. Hastaneye neşe getirir. Duygusal sahnesi: bir çocuğun kendisine bıraktığı küçük hediyeye bakarken ağlaması. Zayıf yönü: duygusal olmak.
4. **MERT – Eğlenceli ve yardımsever hemşire.** Şakacı, zeki, yardımsever. Ekibin moral kaynağıdır. Duygusal sahnesi: herkesi güldürdükten sonra tek başına hastane merdivenlerinde düşünmesi. Zayıf yönü: kurallara uymamak.

5. **DENİZ – Analitik hemşire.** Dikkatli, mükemmeliyetçi. Her şeyi kontrol eder, ayrıntıyı kaçırmaz; listedeki hatayı ilk o görür. (Künyeden: analitik, dikkatli, mükemmeliyetçi.)
6. **ALP – Kıdemli hemşire.** Karizmatik, sorumluluk sahibi, disiplinli. Zor anda ekibi toparlar. (Künyeden: karizmatik, sorumluluk sahibi, disiplinli.)
7. **SELİN – Düzenli ve pozitif hemşire.** Neşeli, düzenli; kahvesi hep elinde. (Künyeden: neşeli, düzenli, pozitif.)
8. **MERVE – Sorumlu hemşire.** Profesyonel, kararlı, adaletli. Listeyi o yapar; istekler, raporlar, değişimler ona gelir; yönetimle ekip arasında kalır. Ekip ona "Merve abla" der. Sorumlunun Masası serisinin yüzüdür.
Ayırt etme: Burak, Alp ve Deniz benzer saçta ve lacivert formadadır. Sahnede ayrılmaları için Deniz'in gözlüğü, Alp'in sakalı ve kavuşturulmuş kolları, Burak'ın sakalsız yüzü görünür kalır; ikisi aynı karedeyse adla seslenilir ya da küçük ad etiketi kullanılır.

## Dosyalar (22 Aralık 2026'da yenilendi)
- `kunye-8li.png` (28 Aralık 2026): kullanıcının gönderdiği 8 kişilik servis künyesi (1254×1254). `deniz-kunye.png`, `alp-kunye.png`, `selin-kunye.png`, `merve-kunye.png`: bu sayfadan kesilen kartlar.
- EKSİK (yeni dört karakter): sayfa küçük olduğu için `kesim/<ad>-ana` saydam kesimleri, ifadeler, `arkaplan/`, `maske/`, `derinlik/`, kukla.py ağız ayarı ve ElevenLabs sesi henüz yok. Kullanıcıdan her karakterin büyük poz sayfası (eskisi gibi pozlar + künye) istendi; gelince kesimler çıkarılır. O zamana kadar yeni karakter gerektiren içerik bu eksikleri tamamlamadan sıraya alınmaz.
- `<ad>-yakin.jpg` (kapak), `<ad>-boy.jpg`, `<ad>-profil.jpg`, `<ad>-arka.jpg`, `<ad>-oturan.jpg`: poz sayfasından gerçek sınırlarına göre kesildi ve 4 kat büyütüldü. Kling elementleri (v2) bunlardan kuruldu.
- 21 Aralık'taki ilk kesimler eşit beşe bölündüğü için yüzler ortadan kesilmişti; dosyalar silindi. O kesimlerle kurulan eski elementler KULLANILMAZ: 329774260666534, 329777267313808, 329772168657721, 329772168658721.
- `kesim/`: arka planı silinmiş WebP kesimler (saydam). `<ad>-ana` (1376x2456, belden yukarı) ve künyedeki üç küçük ifade: `<ad>-ifade1..3`.
  - Ela: 1 yana bakan, 2 gözler kapalı gülümseyen, 3 gözler kapalı dalgın · Burak: 1 ciddi, 2 hafif gülümseyen, 3 eli çenesinde dalgın · Zeynep: 1 kahkaha, 2 şaşkın, 3 eli çenesinde düşünceli · Mert: 1 gözler kapalı gülümseyen, 2 şaşkın, 3 başı önde sessiz.
  - Ela dışındaki `-ana` kesimlerinin sol kenarı künye sayfasında kesik olduğu için karakter karenin SOL kenarına (left:0) yaslanır; ortaya ya da sağa konursa kesik kol görünür. Ela sağa da konabilir.
  - Renk eşleri (açık / koyu): Ela #C7D9FF / #1E3A8A · Burak #B8C4DE / #0F1F4D · Zeynep #F9C6D0 / #7F1D3A · Mert #B5E3DC / #0F4F4A.
- `kunye-4lu.png`, `pozlar-4lu.png`: kullanıcının gönderdiği asıl sayfalar. `<ad>-kunye.png`: künye sayfasından kişi kartı.
- `arkaplan/<ad>.jpg`: bulanık hastane arka planları. `maske/<ad>.png`: poz görsellerinin kişi maskeleri. İkisi de tools/canlandir/motor.py tarafından kullanılır.
- `kling-urls.txt`: Kling'e yüklenen v2 referans görsellerin adresleri.

## Sınırlar
- Karakterler kurgusaldır; gerçek kişi, gerçek hasta ya da gerçek hastane gibi sunulmaz. Hasta yüzü/kimliği gösterilmez.
- Künyedeki yaş/boy bilgileri kurgu karakter bilgisidir; içerikte meslekle ilgili iddia, rakam, istatistik uydurulmaz (doğrulanmış iddialar dışında hiçbir şey).
- Görüntüde yazı, logo, rakam yapay zekâya yazdırılmaz; metinler bizim katmanımızda eklenir.
