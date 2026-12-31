# Bölüm 6 ("Oylama") Video Kontrol Raporu

**İzlenen ve dinlenen yayın dosyaları:**
- Parça 1: `yayin/B06-P1/B06-parca1-yayin.mp4` (1:42 · 1080×1920)
- Parça 2: `yayin/B06-P2/B06-parca2-yayin.mp4` (1:48 · 1080×1920)
- Parça 3: `yayin/B06-P3/B06-parca3-yayin.mp4` (1:50 · 1080×1920)

---

## 1. Yeni Kaydedilen Dört Replik ve Genel Temiz Kontroller

- **P1 · 0:11 (`"Nil'in topladığı masaya"`):** **Temiz.** Önceki kesme işareti kopması giderilmiş; telaffuz akıcı, ek yeri veya uğultu yok.
- **P1 · 0:47 (`"Nil donup kalıyor"`):** **Temiz.** `"donup"` net duyuluyor (önceki `"dolup"` hatası yok); sonrasındaki ~1,35 sn sessizlik üç saatlik zaman atlamasına nefes veriyor. *(Not: 0:49 altyazısı 0,6 sn erken geliyor, aşağıda listelendi.)*
- **P2 · 0:54 (`"Denetime beş gün kaldı"`):** **Temiz.** Önceki yutulan `"D"` harfi tamamen giderilmiş; `"Denetime"` net ve çevre cümlelerle uyumlu.
- **P2 · 1:26 (`"Sus, Zeynep."`):** **Kısmen iyileşmiş (orta bulgu sürüyor).** Önceki 1,0 sn acele okunuşa göre artık ~1,9 sn, daha ağır ve sonrasındaki ~1,0 sn boşluk sahneyi oturtuyor. Ancak okunuş hâlâ oldukça kısık/boğuk-nefesli (iki kelime arasında belirgin nefes var) ve 1:32'deki kendi parlak repliğiyle (`"Saklanan bir şey yok, Defne."`) arasında seviye ve tını kopukluğu sürüyor.
- **Arka plan / uğultu:** Üç parçada da sürekli arka plan uğultusu, dip gürültüsü veya istem dışı fon sesi duyulmadı (sessiz aralıklar -50 dB altında, temiz).
- **Siyah kare / geçiş takılması / tekrar kuralı:** Video içinde istenmeyen siyah kare veya donma yok (yalnızca P1 ve P2 sonunda 1,2 sn kararma bitişi). Aynı kare içi kırpmalardaki geçiş süresi 1 kareye (`1/30 sn`) indirilmiş; B05'teki 0,4 sn hayalet yüz sorunu yok. Hiçbir kare bir parçada 3'ten fazla tekrar etmiyor.
- **Altyazı metni ve konuşan adları:** Üç parçada da yazım hatası, eksik/yanlış kelime, yanlış konuşan adı veya ekrandan taşma yok (`B06-ABONE-ETIKETLI.txt` ile birebir uyumlu).
- **İmza detayları (temiz olanlar):**
  - **Emre'nin akıllı saati (SOL bilek):** `B6-10`, `B6-11`, `B6-17` (detay kare anatomik olarak sol el/bilek), `B6-23`, `B6-32` — **tüm karelerde doğru.**
  - **Nesrin'in tek altın bileziği (SAĞ bilek):** `B6-09` ve `B6-33` (sol el sağ bilekteki tek bileziğe dokunuyor, anatomik yön doğru) — **doğru.** *(Sadece `B6-16`'da manşet ucundaki sağ bilekte bilezik görünmüyor, düşük not.)*
  - **Zeynep'in siyah saç lastiği (SAĞ bilek):** `B6-20`, `B6-21`, `B6-26` — **doğru.**
  - **Ada'nın fotoğraf makinesi ve Nil'in beyaz kulaklığı:** Tüm ilgili karelerde doğru ve tutarlı.
- **Başlıklar ve P3 son soru yazısı:**
  - **P1 0:00–0:04** (`SON YAPRAK / 6. Bölüm · Oylama (1/3)`): Okunaklı; alt satır kafe tentesi üstünde kalsa da kalın siyah kontur sayesinde rahat seçiliyor.
  - **P2 0:00–0:04** (`SON YAPRAK / 6. Bölüm · Oylama (2/3)`): Çok okunaklı.
  - **P3 0:00–0:04** (`SON YAPRAK / 6. Bölüm · Oylama (3/3)`): Okunaklı (ilk 1,7 sn beyaz masa örtüsü üstünde kontrast hafif düşse de kontur yeterli, 0:02'de koyu pencere önünde netleşiyor).
  - **P3 1:47–1:50 soru yazısı (`"Nesrin hangi tarafı / seçecek?"`):** Çok okunaklı. Üstteki koyu gece penceresine yerleştirildiği için Nesrin'in yüzünü kesinlikle örtmüyor. *(Yalnızca `?` ucu sarı yaprağın sol kenarına hafifçe değiyor — düşük estetik detay.)*

---

## 2. Bulgular (Önem Sırasına Göre)

### Yüksek Önem

| # | Parça | Zaman | Kategori | Sorun | Öneri |
|---|---|---|---|---|---|
| 1 | **P3** | 1:39–1:41 | Altyazı + Görüntü | `B6-34` karesi `[0.3, 0.02, 0.55]` ile aşırı yukarı kırpıldığı için Nesrin'in ağzı ve çenesi alt kenardan kesiliyor; aynı anda `"Camın dışından sarı bir yaprak düşüyor."` altyazısı **doğrudan Nesrin'in gözlerinin ve gözyaşlarının tam üzerine** biniyor. Hemen ardından 1:41,5'te tam kadraja (`B6-34`) ani geri sıçrama (jump-cut) oluyor. | `B06-plan.json` P3 replik 25'teki `[0.3, 0.02, 0.55]` kırpımını kaldır; tam/dengeli kadrajla yapraktan yüze yumuşak kaydırma (`down` veya tek `in`) kullan ya da `B6-34`'ü `LOWSUB` (`MarginV=150`) listesine ekle. |
| 2 | **P3** | 1:07–1:10 | Kare / Devamlılık | Ada *"\"Görmedim\" deyince bir şey yok olmuyor, baba. Satılmasın."* derken plan (`B06-plan.json` replik 18) tam `"Görmedim"` kelimesinde, özellikle bu replik için çizilmiş gözleri yaşlı ve babasına dönük `B6-30` karesinden **kuru yanaklı ve yana (ablasına) bakan `B6-29` karesine** kesiyor. Hem babasına hitap ederken bakış yönü şaşıyor hem de cümle ortasında gözyaşları bir anda yok oluyor. | Replik 18'deki `"Görmedim"` kesmesini kaldırıp cümle sonuna kadar `B6-30`'da kal (veya `"Görmedim"` anında `B6-30`'un yüzüne yakınlaş). |

### Orta Önem

| # | Parça | Zaman | Kategori | Sorun | Öneri |
|---|---|---|---|---|---|
| 3 | **P2** | 1:22–1:25 | Kare zamanlaması | Anlatıcı *"Tek bir ağır bakış. Zeynep yutkunup susuyor."* derken kare tam `"Tek bir"` anında Ali Rıza'dan (`B6-22`) ayrılıp Zeynep'e (`B6-21`) geçiyor; oysa "tek bir ağır bakış" Ali Rıza'nın bakışı. Üstelik `B6-21`'de Zeynep öfkeyle bağırır gibi ağzı açık duruyor ("yutkunup susuyor" anlatımıyla çelişiyor). | `"Tek bir ağır bakış."` bitene kadar `B6-22` (Ali Rıza) karesinde kal; kesmeyi `"Zeynep"` kelimesine kaydır ve mümkünse ağzı kapalı/sessiz bir Zeynep karesi (`B6-26` veya `B6-19` kırpması) kullan. |
| 4 | **P3** | 1:19–1:23 | Kare uyumu | Zeynep sakin ve yatıştırıcı tonda (*"Sözün başımız üstüne, Defne. Ama bu oy babamın evlatlarıyla annemin."*) konuşurken ekranda öfkeyle ayağa fırlamış, ağzı açık `B6-21` kullanılıyor (öncesinde oturuyordu, sahne tonuyla çelişiyor). | `B06-plan.json` P3 replik 21'de `B6-21` yerine sakin ve kararlı oturan `B6-26` karesini kullan. |
| 5 | **P1–P3** | P2 0:32, 0:46 vs P1 0:55, 1:11, P2 0:12, 0:38, P3 0:04, 1:10 | Devamlılık (cep saati) | Ali Rıza'nın cep saati zinciri `B6-10`, `B6-13` ve `B6-31`'de **kendi SOL tarafında** (resmin sağında), oysa P2 `B6-23`'te (0:32 ve 0:46) **kendi SAĞ tarafında** (`DIZI.md` kuralı: kendi sağında). Özellikle P2 0:32 → 0:38 → 0:46 arasında zincir art arda yön değiştiriyor. | Bölüm içi tutarlılık için `B6-23` zincirini diğer B06 kareleriyle eşitle ya da `DIZI.md` yönü esas alınacaksa ön cephe karelerini standartlaştır. |
| 6 | **P3** | 0:15, 0:21, 0:26 | Devamlılık (yüzük) | `B6-25` karesinde kollarını kavuşturmuş Lara'nın imza detayı olan **yılan yüzük SOL elinde** çizilmiş (sağ kolun üstüne gelen sol elin yüzük parmağında). `DIZI.md`, `B06-KARE-LISTESI.md` ve P2 `B6-12` karesinde yüzük **SAĞ elde**. | `B6-25`'te sol eldeki yüzüğü silip (sağ el kolun altında görünmüyorsa) sadeleştir ya da sağ el öne gelecek biçimde rötuşla. |
| 7 | **P2** | 0:32–0:38, 0:46–0:51 | Devamlılık (sofra) | Sekiz kişilik akşam yemeğinin ortasında `B6-23` geniş planında diğer 6 aile üyesi, sandalyeleri ve 6 kâse masadan tamamen yok olmuş; ayrıca masa pencereye göre 90° dönmüş görünüyor. | İki kişilik soyut vurgu kasıtlı değilse, en azından P2 0:46'daki yakın kırpmada sorun gizlendiği gibi 0:32'de de daha dar çerçeve kullan veya yeniden üretimde kenarlara diğer figürleri ekle. |
| 8 | **P3** | 1:14–1:19, 1:24–1:28 | Devamlılık (eylem) | P3 0:07'de *"Kimse çorbasına dokunmamış."* dendiği hâlde `B6-32` karesinde Emre sağ elindeki kaşıkla çorbasını karıştırıyor/içiyor görünüyor; oylama gerilimiyle ve anlatımla çelişiyor. | `B6-32`'de Emre'nin sağ elindeki kaşığı kaldırıp eli masada/boşta olacak şekilde rötuşla. |
| 9 | **P1** | 0:04 | Ses (ton) | Nil'in *"Sesini alçalt! Ne işin var senin burada?"* repliği bağırır gibi gür ve parlak tonda; replik anlamıyla ("sesini alçalt") ve kafe ortamıyla çelişiyor. | Kısık, bastırılmış öfke tonuyla yeniden kaydet veya kurguda -2 dB + üst frekans yumuşatma uygula. |
| 10 | **P1** | 0:28 (ve 0:34–0:42) | Ses (enerji/ton) | Ada'nın 0:24–0:27'deki çok kısık fısıltısından sonra Nil'in *"Tamam, gitmiyorum! Bu dönem dondurdum, oldu mu?"* repliği belirgin biçimde sert ve parlak patlıyor (0:34–0:42'deki Nil replikleri de 0:43'teki Ada'ya göre fazla parlak/gür). | 0:28'de daha titrek/kırılgan tonla yeniden kayıt veya Nil repliklerine -1,5 / -2 dB ve hafif tiz yumuşatma. |
| 11 | **P1** | 1:11 → 1:25 | Ses (tını/seviye) | Ali Rıza'nın 1:11 repliği (`[quietly]`) boğuk, nefesli ve kısık (-17,1 dB aktif RMS); 1:25 repliği (`[firm]`) aniden parlak, kuru ve daha yüksek (-15,7 dB) — belirgin tını kopukluğu. | Kurguda 1:11'e hafif üst-orta parlaklık (2–4 kHz +2 dB) ve +1 dB, 1:25'e -1 dB uygula. |
| 12 | **P2** | 0:38 → 0:46 ve 1:26 → 1:32 | Ses (tını/seviye) | Ali Rıza'da aynı tını kopukluğu P2'de de sürüyor: 0:38 parlak/gür (-16,0 dB) → 0:46 aşırı boğuk/nefesli; ayrıca yeni kaydedilen 1:26 *"Sus, Zeynep."* (-18,8 dB, boğuk/nefesli) ile 1:32 *"Saklanan bir şey yok, Defne."* (-16,7 dB, parlak/kuru) arasında +2,1 dB ve belirgin tını farkı var. | 0:46 ve 1:26'ya +1,5 / +2 dB ile hafif EQ netleştirme uygula; 1:26'daki "Sus"–"Zeynep" arasındaki nefesi kısalt (veya daha tok/net tonda yeniden kaydet). |
| 13 | **P3** | 0:29 → 0:33 | Ses (tını) | Zeynep'in ardışık iki repliğinde 0:29 parlak/gür tondan 0:33'te aşırı fısıltılı/boğuk tona ani tını kırılması oluyor. | 0:33'e hafif tiz netleştirme +1,5 dB ve iki replik arasına ~0,2 sn ek es ver. |
| 14 | **P3** | 0:47 → 0:52 | Ses (tını/enerji) | Nil'in ardışık iki repliğinde 0:47 kırılgan/kısık tondan 0:52'de aniden parlak ve sert tona geçiş belirgin hissediliyor. | 0:52'ye hafif üst frekans yumuşatma uygula ve iki replik geçişini yumuşat. |
| 15 | **P3** | 0:56 | Ses (ton/seviye) | Ada'nın *"Abla..."* repliği kırık/şaşkın duraksama yerine hızlı, yüksek ve soru tonlu (`"Abla?"`, -16,1 dB) bitiyor; ardından gelen Emre (-19,4 dB) -3,3 dB düşerek kısık kalıyor. | `"Abla..."` repliğini daha alçak ve kırık tonda yeniden kaydet; Emre 0:57'ye +1,5–2 dB ekle. |
| 16 | **P3** | 1:00 → 1:04 | Ses (tını) | Ada'nın ardışık iki repliğinde 1:00 aşırı fısıltılı tondan 1:04'te aniden parlak/keskin tona belirgin sıçrama var. | 1:00'a hafif netleştirme, 1:04'e hafif tiz yumuşatma uygula. |
| 17 | **P3** | 1:14 | Ses (ton/enerji) | Defne'nin *"Dörde üç! ... Satılsın!"* repliği sakin anlatıcının hemen ardından aşırı tiz ve bağırarak sert bir enerji sıçramasıyla giriyor. | Kurguda -1,5 / -2 dB ve 3–6 kHz bölgesinde hafif yumuşatma (de-ess / dinamik EQ) uygula. |

### Düşük Önem

| # | Parça | Zaman | Kategori | Sorun | Öneri |
|---|---|---|---|---|---|
| 18 | **P1** | 0:49–0:50 | Altyazı zamanlaması | `"Üç saat sonra, hava kararmış."` altyazısı 0:49,46'da (ses 0:50,07'de girmeden ~0,6 sn önce, `B6-02`→`B6-08` geçişi sırasında) açılıyor. | Altyazı başlangıcını 0:50,0'a çek. |
| 19 | **P1** | 0:07–0:10 | Ses (ton) | Anlatıcı *"Pazartesi, okul çıkışı."* cümlesine çok fısıltılı başlayıp 0:09'da *"Kadıköy'de küçük bir kafe."* ile aniden normal tona çıkıyor. | İlk iki kelimeye kurguda +1,5 dB uygula. |
| 20 | **P1** | 1:24 | Ses (nefes) | Emre'nin *"Çorbayı bekleyecek vaktimiz yok, baba."* bitiminde uzun/belirgin nefes verme sesi kalmış. | Sondaki nefes kuyruğunu 0,2–0,3 sn kırp. |
| 21 | **P1** | 1:19–1:22 | Görüntü (kadraj) | `B6-10` sağ kırpmasında (`[0.48, 0.36, 0.5]`) Lara ve Defne görünürken sol kenardan Emre'nin yarım yüzü ve üstten Ali Rıza'nın başının alt kısmı kesilerek kadraja giriyor. | Kırpmayı biraz daha sağ-alta kaydır ya da `B6-25` / `B6-15` kısa kesmesi düşün. |
| 22 | **P1** | 0:47 ve 1:07 | Devamlılık | `B6-02` 0:47'de tekrar kullanılınca Nil oturup konuştuktan sonra elinde tekrar gümüş tepsiyle beliriyor; 1:07'de `B6-09` tekrarında Nesrin daha önce koyduğu tencereyi yeniden masaya koyuyor görünüyor. | Kare tekrarına bağlı küçük aksaklıklar; eldeki karelerle şimdilik bırakılabilir, 0:47 için `B6-06` yakın yüz kırpması da düşünülebilir. |
| 23 | **P1–P3** | Sofra tekli kareleri | Devamlılık (mekân/aksesuar) | Masanın farklı kenarlarındaki Emre (`B6-11`), Nil (`B6-27`), Lara (`B6-25`), Nesrin (`B6-16`), Defne (`B6-15`) ve üçlü tepki (`B6-19`) karelerinin hepsinde arka planda birebir aynı pencere, aynı sarı yaprak, aynı sol çerçeveler ve sağ kitaplık tekrarlanıyor. Ek olarak `B6-16`'da Nesrin'in manşet ucundaki sağ bileğinde bilezik çizilmemiş *(emin değilim: manşetin hemen altında da kalmış olabilir)*; `B6-19` ve `B6-25`'te kâse içinde kaşık varken masada ikinci bir kaşık duruyor; `B6-14`'te `"yemek soğuyor"` denirken yoğun buhar tütüyor. | Seri üretim stili içinde tolere edilebilir; sonraki bölümlerde karşı açıların arka planını (kapı/duvar) ayırmak inandırıcılığı artırır. |
| 24 | **P2** | 0:58 | Ses (ritim) | Emre'nin *"Hep dürüst oldun, ne kazandın?"* doruk repliği biraz hızlı/kısa (2,0 sn) kapanıyor; son soru yeterince ağır düşmüyor. | Kurguda virgül arası ~0,15 sn uzatılabilir ya da mevcut hâliyle bırakılabilir. |
| 25 | **P2** | 1:11 (`1:10,66–1:11,40`) | Altyazı (hız) | `EMRE: Ne var abla?` satırı yalnızca **0,74 sn** ekranda kalıyor (hızlı okunuşa uyumlu ama okuma için sınırda kısa). | Bitiş zamanını ~0,2 sn uzatarak en az ~0,95 sn görünmesini sağla. |
| 26 | **P3** | 0:22–0:24 | Altyazı (konum) | `"Ben de kendi hayatımı kurmak istiyorum."` satırı Lara'nın kavuşturduğu ellerinin üzerine hafifçe biniyor (yüz tamamen açık). | İstenirse `B6-25`'i `LOWSUB` (`MarginV=150`) listesine ekle. |
| 27 | **P3** | 0:33 (`B6-26`→`B6-26`) | Görüntü (geçiş) | Zeynep konuşurken aynı karenin yakın kırpmasından geniş kırpmasına 1 karede ani geri açılma küçük bir sıçrama (jump-cut) hissi veriyor. | Tek sürekli yavaş hareketle birleştir veya araya kısa dinleyici tepkisi (Lara/Ali Rıza) koy. |
| 28 | **P3** | 0:56 (`B6-29`) | Ritim (kısa kare) | Ada'nın `"Abla..."` karesi yalnızca **1,35 sn** ekranda kalıp hızla Emre'ye geçiyor; duygusal şok çabuk harcanıyor. | Emre'nin girişini ~0,3–0,4 sn geciktirerek tepkiye nefes ver. |
| 29 | **P3** | 1:28 | Ses (seviye) | Emre'nin *"Üçe üç. Anne... son söz sende."* repliği fısıltılı/kısık (-18,9 dB); hemen ardından Anlatıcı (-16,5 dB) +2,4 dB daha yüksek giriyor. | Emre 1:28'e +1,5 dB ver. |
| 30 | **P3** | 1:41–1:50 (`B6-34`) | Ritim (uzun kare) | Son kare `B6-34` 8,50 sn (öncesindeki 2,71 sn'lik `B6-34` kırpımıyla toplam 11,21 sn aynı görsel) kalıyor; ayrıca 1:47–1:50 soru yazısındaki `?` işareti sarı yaprağın sol ucuna hafifçe değiyor. | Bulgu #1 çözülürken 1:39–1:50 arası tek akıcı kamera hareketine dönüştürülürse uzunluk doğal akar; soru yazısı `pos(540,180)` veya hafif sola/dar fontla yapraktan ayrılabilir. |

---

## 3. Parça Bazında "Yayına Hazır mı?" Kararı

- **Parça 1:** **Küçük düzeltmelerle yayına hazır.** Yüksek önemde hata yok; yeni kaydedilen iki anlatıcı repliği temiz ve uğultusuz. İdeal olarak Nil'in kafe sahnesindeki tonu/parlaklığı (0:04, 0:28), Ali Rıza'nın 1:11→1:25 tını farkı ve 0:49'daki 0,6 sn erken altyazı düzeltilmeli; ancak acil yayın gerekirse mevcut hâliyle de geçebilir.
- **Parça 2:** **Küçük düzeltmelerle yayına hazır (revizyon önerilir).** Yüksek önemde hata yok; `"Denetime beş gün kaldı."` kusursuz, `"Sus, Zeynep."` anlaşılır. Yine de 1:22'deki `"Tek bir ağır bakış"` erken kesmesi + ağzı açık Zeynep karesi, Ali Rıza'nın tını kopukluğu (0:46 ve 1:26) ve `B6-23`'teki cep saati zinciri yön değişimi/boş sofra devamlılığı orta önemde; en azından 1:22 kesmesi ve Ali Rıza EQ/seviye dengelemesi yapılıp yeniden alınması önerilir.
- **Parça 3:** **Yayına hazır DEĞİL (revizyon gerekli).** İki **yüksek** önemde hata doğrudan izleyici deneyimini bozuyor: **1:39–1:41'de** aşırı kırpım yüzünden altyazının Nesrin'in gözlerini kapatması ve çenesinin kesilmesi, **1:07–1:10'da** Ada `"Görmedim"` derken gözyaşlı/babasına dönük `B6-30` yerine kuru gözlü/yana bakan `B6-29`'a geçilmesi. Bu iki hata düzeltilirken 1:19'da `B6-21`→`B6-26` değişikliği, `B6-25` sol el yüzük / `B6-32` Emre'nin kaşığı rötuşları ve ardışık repliklerdeki tını sıçramaları (0:33, 0:52, 0:56, 1:04, 1:14) da birlikte toparlanmalıdır.
