# 4. Bölüm "Boğaz" · Video Denetim Raporu

**Kapsam:** `yayin/B04-P1/B04-parca1-yayin-hafif.mp4` (92.7 sn, -14.8 LUFS), `yayin/B04-P2/B04-parca2-yayin-hafif.mp4` (105.3 sn, -15.0 LUFS), `yayin/B04-P3/B04-parca3-yayin-hafif.mp4` (100.6 sn, -14.8 LUFS).
**Genel durum:** Ses yüksekliği üç parçada tutarlı (-14.8 / -15.0 LUFS, tepe -4.1 ile -4.4 dBFS, patlama yok). İstenmeyen yapay zekâ yazısı, tabela veya logo görülmedi. Ana sorunlar: P2'de bozuk altyazı zamanlaması, birkaç karede el/yüzük/kıyafet/mekân tutarsızlığı, altyazıların ellere binmesi, sert aynı-kare kesmeleri ve üç parçada da ilk 5 saniyenin kancasız açılması.

---

## Bulgular

### Yüksek Önem

| Parça | Zaman | Sorun | Öneri | Önem |
|---|---|---|---|---|
| P2 | 00:49–00:52 | **Altyazı zamanlama çakışması (B4-16):** `altyazi.ass` dosyasında *"Lara'nın elini tutuyor."* satırı `0:00:49.71 -> 0:00:49.70` (bitiş başlangıçtan önce) yazıldığı için sonraki *"Kalın altın yüzük mum ışığında parlıyor."* satırıyla 3 saniye boyunca üst üste ve ters sırada ekranda kalıyor, mum alevinin üstüne biniyor. | *"Kenan masanın üstünden uzanıp"* satırını ~00:48.0'da bitirip *"Lara'nın elini tutuyor."* için `0:00:48.00 -> 0:00:49.70` aralığı verin; çakışmayı kaldırın. | yüksek |
| P2 | 00:46–00:56 | **Yüzük parmağı + kıyafet tutarsızlığı (B4-16):** Kenan'ın kalın altın yüzüğü sağ elinde doğru olsa da burada **işaret parmağında** (B4-12 ve B4-18'de yüzük parmağında). Ayrıca koyu gri balıkçı yaka yerine ceket kolundan **beyaz gömlek manşeti** çıkıyor. | Kredi harcamadan manşet kısmen kırpılabilir/karartılabilir; kalıcı çözümde B4-16'yı balıkçı yaka manşeti ve sağ yüzük parmağıyla yenileyin. | yüksek |
| P3 | 01:37–01:40 | **Kapanış sorusu güvenli alan dışı + düşük kontrast:** *"Lara'nın yerinde olsan babanla konuşur muydun?"* yazısı `y=50` konumunda çok yukarıda (Reels/Shorts üst arayüzü ve çentik altında kalır) ve sarı yaprakların üstüne bindiği için okunabilirliği düşüyor. | `pos(540, 280)`–`340` bandına (koyu gece gökyüzü üzerine) indirin. | yüksek |

### Orta Önem

| Parça | Zaman | Sorun | Öneri | Önem |
|---|---|---|---|---|
| P1 | 00:44–00:46, 00:55–00:59, 01:07–01:09 | **Altyazı ellerin üstüne biniyor (B4-07):** Varsayılan `MarginV=330` nedeniyle Ali Rıza'nın koltuk kolçaklarındaki iki elinin ve bileklerinin tam üstünü kapatıyor. | B4-07 satırlarında `MarginV=140–170` (bacak/diz hizası) veya `MarginV=480` (göğüs altı) kullanın. | orta |
| P1 | 00:43 -> 00:47 | **Kıyafet devamlılığı (B4-05 -> B4-08):** 00:43'te koridorda siyah paltosu sol kolunda olan Lara, 4 saniye sonra diyalog ortasında paltosunu giymiş olarak salona dönmüş görünüyor. | Kurguda B4-05 sonrası kısa nefes/geçiş verilebilir; görsel yenileme yapılırsa B4-08/B4-09 ile palto durumu eşlenmeli. | orta |
| P1 | 01:11–01:27 | **Mobilya tutarsızlığı + anlatılanla çelişki (B4-09):** Ali Rıza'nın koltuğu B4-04/B4-07'de turuncu-kiremit ve ahşap kolluyken B4-09'da bej kumaş berjere dönüşüyor. Ayrıca 01:24–01:27'de anlatıcı *"Babasının omuzlarına bakıyor"* derken Lara sırtı dönük, kapı yönüne (sağa) bakıyor. | 01:21–01:23'teki aynı-kare yakınlaşma/çift pozlama geçişini kaldırın; 01:24–01:27'de B4-08 veya B4-09'un sola (Ali Rıza'ya) dönük kırpımına kısa kesme yapın. | orta |
| P1 | 01:21–01:23 | **Aynı karede hayaletli erime (B4-09 -> B4-09):** Ali Rıza'nın vedasında yakın kırpımdan geniş B4-09'a uzun erime (crossfade) yapıldığı için 01:23'te Ali Rıza ve Nesrin ekranda çiftleniyor. | Aynı karede ölçek değiştirirken erime yerine sürekli tek yumuşak zoom-out kullanın. | orta |
| P2 | 00:08–00:18 | **Altyazı el üstünde + ani ölçek zıplaması (B4-12):** 00:08–00:14 arası altyazı Lara'nın sağ elini ve yılan yüzüğünü kapatıyor. 00:14 -> 00:15'te (*"Üşümüşsün."*) aynı kare aniden yakınlaşıp sert sıçrama yapıyor. | B4-12'de `MarginV=120–150` yapın; 00:08–00:18 arasını tek kesintisiz zoom ile bağlayın. | orta |
| P2 | 00:19–00:23, 00:26–00:29, 00:35–00:38 | **Altyazı el/mum üstünde + yüzük çizim hatası (B4-13):** `MarginV=200` iki satırlık repliklerde Lara'nın ellerinin ve mumun üstüne biniyor. Ayrıca sağ elinde yılan yüzüğü iki ayrı parmağa dağılmış/çift halka gibi görünüyor *(şüpheli: çizim çizgisi birleşimi olabilir)*. | B4-13'te altyazıyı `MarginV=100–120` (masa örtüsü alt boşluğu) konumuna indirin. | orta |
| P2 | 01:29–01:31 | **Altyazı konum zıplaması ve ele binme (B4-17 -> B4-18):** Kare 01:30.05'te B4-18'e geçerken *"İntikal, rıza, imza..."* (`MarginV=330`) 0.5 sn boyunca Kenan'ın altın yüzüklü sağ elinin üstüne biniyor, hemen ardından 01:31'de `MarginV=480`'e zıplıyor. | B4-18 kesmesini 01:30.53'e (sonraki satır başına) kaydırın veya bu satıra da `MarginV=480` verin. | orta |
| P3 | 00:15–00:19 | **Konuşanla kare uyuşmazlığı (B4-21):** Kenan'ın tüm 5 saniyelik repliği (*"Baban bu işi bitirsin..."*) baştan sona Lara yakın planında geçiyor; `KENAN:` etiketi Lara'nın üstünde kalıyor. | İlk cümlede B4-22'de (Kenan) kalıp yalnızca *"Sonra karşısına çıkıp elini tutayım."* kısmında Lara'ya (B4-21) tepki kesmesi yapın. | orta |
| P3 | 00:49–00:54 | **Anlatılanla çelişen görüntü (B4-26):** *"Kırmızı ojeli parmakları örtüye değiyor."* denirken Lara'nın dört parmağı da havada kadeh sapını kavrıyor, örtüye değmiyor. | Kurguyla metni değiştiremiyorsanız kareyi kısa tutup 00:52'de B4-25'e erken dönün; görsel yenilenirse parmaklar örtüde çizilmeli. | orta |
| P3 | 01:11–01:12, 01:19–01:20 | **Aynı karede çift sert sıçrama (B4-28):** Geniş rıhtım karesi 01:12'de aniden yakın kırpıma atlıyor, 01:20'de (*"Deneyeceğim."*) tekrar geriye sıçrıyor. | B4-28'i tek akıcı zoom-in/out hareketiyle tutun veya araya kısa bir detay kesmesi koyun. | orta |
| P3 | 01:22–01:26 | **Mekân devamlılığı (B4-28 -> B4-29 -> B4-30):** B4-28 ve B4-30'da rıhtım boyunca uzanan siyah demir korkuluk B4-29'da tamamen kayboluyor; yaya rıhtımında araba su kenarına park etmiş görünüyor. | Şimdilik geçiş hızlandırılabilir; sonraki yenilemede B4-29'a korkuluk eklenmeli. | orta |
| P3 | 01:30–01:34 | **Anlatılanla zamanlama uyuşmazlığı (B4-17 -> B4-30):** *"Bir yanda babasının yüz yıllık evi, bir yanda yeni bir hayat."* cümlesinde *"yeni bir hayat"* (01:32–01:33) hâlâ yıkık eski ev (B4-17) üzerinde geçiyor. | B4-30'a dönüşü `01:33.55` yerine tam *"bir yanda yeni bir hayat"* başında (`01:32.15`) yapın. | orta |
| P1–P3 | 00:00–00:04 | **Başlıkta parça numarası yok:** Üç parçanın açılış başlığı da birebir *"4. Bölüm · Boğaz"* yazıyor; izleyici hangi parçada olduğunu ayırt edemiyor. | *"4. Bölüm · Boğaz (1/3)"*, *"(2/3)"*, *"(3/3)"* ekleyin. | orta |

### Düşük Önem

| Parça | Zaman | Sorun | Öneri | Önem |
|---|---|---|---|---|
| P1 | 00:02–00:05 | **Ayakkabı tutarsızlığı (B4-01):** Masa altında Lara ince topuklu stiletto giyiyor; aynı akşamın tüm diğer karelerinde (B4-05, B4-09, B4-28, B4-29, B4-30) siyah bilekte bot var. | B4-01'de hafif yukarı kırpım (zoom-in) yaparak masa altını kadraj dışı bırakın. | düşük |
| P1 | 00:24–00:27 | **Anlatılanla küçük çelişki (B4-05):** *"Ayakkabısını giyiyor"* denirken Lara iki botu da giymiş hâlde dik duruyor. Ayrıca paspasta iç mekân yaprakları var. | Kurguya engel değil; anlatım süresi 0.5 sn kısaltılabilir. | düşük |
| P1 | 00:44–00:51 | **Ses seviyesi dengesi + konuşan karesi:** Ali Rıza'nın sesi Nesrin ve Lara'ya göre belirgin biçimde daha kısık/boğuk kalıyor. 00:49–00:51'de Ali Rıza konuşurken B4-08'de (omuz üstü Lara) kalınıyor. | Ali Rıza repliklerine +2/+3 dB ve hafif üst-orta EQ netliği verin; 00:49'da B4-07'ye kısa kesme yapın. | düşük |
| P1, P2, P3 | P1 00:02, 00:12, 01:28; P2 01:31; P3 00:20, 00:45, 01:22 | **Altyazı tamlama bölünmeleri:** *"kasım / akşamının"*, *"ikimizin / geleceğini"*, *"paltosunun / cebine"*, *"oturmazsa yarın / belediye"*, *"elimi / tutmana"*, *"çınar / yaprağını"* tamlama/öbek ortasından iki karta bölünüyor. | Kart kırılımlarını anlam bütünlüğüne göre kaydırın (örn. *"kasım akşamının"* aynı kartta kalsın). | düşük |
| P1, P2, P3 | P1 00:06, 00:23; P2 00:24–00:30, 00:44; P3 00:55 | **Diyalogda uzun erimeler (crossfade):** Karşılıklı konuşma ve yakın detay geçişlerinde ~0.5 sn erime yüzleri/kadehi birbirinin üstüne bindiriyor (örn. P3 00:55'te kadeh Kenan'ın yüzüne biniyor). | Aynı sahnedeki diyalog kesmelerinde sert kesme (0 sn) veya 0.1–0.15 sn geçiş kullanın; uzun erimeyi yalnızca mekân/zaman değişiminde bırakın. | düşük |
| P2 | 00:03–00:07 vs 01:35–01:39 | **Dış cephe tutarsızlığı + yaprak/altyazı çakışması:** B4-11'deki iki katlı taş restoran B4-20'de tek katlı küçük bir iskele kulübesine benziyor. 01:36–01:38'de düşen yaprak efekti altyazının tam altından geçiyor. | B4-20'de altyazıyı `MarginV=180` veya üst banda alıp düşen yaprağı görünür bırakın. | düşük |
| P2 | 01:40–01:44 | **Final repliğinde sadece Lara (B4-19):** Kenan'ın *"Ben kötü adam değilim, Lara..."* kapanış tehdidi tamamen Lara'nın yüzünde geçiyor *(kasıtlı tepki karesi, ancak izleyici ilk anda konuşanı karıştırabilir)*. | İlk cümlede Kenan'ı (B4-18) gösterip *"Ama beş gün sonra..."* cümlesinde Lara'ya (B4-19) geçin. | düşük |
| P3 | 00:01, 00:20–00:21 | **Altyazı el/mum üstünde (B4-23):** 00:01 ve 00:20–00:21'de altyazı masadaki ellerin ve mumun üstüne geliyor. | B4-23'te `MarginV=140–170` kullanın. | düşük |
| P3 | 00:31–00:37 (ve P1 01:14) | **Erken kesme + bluz yakası + pencere farkı (B4-24):** P3'te Lara henüz *"Emre'nin derdi ne bilmiyorum."* derken 2 sn erken Nesrin'e kesiliyor. Nesrin'in gömlek yakası B4-05/06/09'da bebe yaka iken B4-24'te V yaka. P1 01:14'te alacakaranlık salon sahnesinin arasına zifiri gece + deniz/cami manzaralı B4-24 giriyor *(şüpheli: Kadıköy'den tarihî yarımada görünümü niyetli olabilir ama saat/ışık P1'le uyumsuz)*. | P3'te B4-24'e tam `00:33.04` (*"Ama annem yorgun."*) başında geçin. | düşük |
| P3 | 00:54, 01:20 | **Kısa replik ses düşüşü:** Lara'nın *"Beş gün."* ve *"Deneyeceğim."* replikleri çevre repliklere göre fısıltılı/düşük kalıyor *(duygu gereği bilinçli olabilir)*. | Mobil hoparlörde kaybolmaması için +1.5 dB destek verin. | düşük |

---

## İlk 5 Saniye Değerlendirmesi (İzleyici Kaydırıp Geçer mi?)

- **Parça 1 (00:00–00:05) — Kaydırıp geçme riski: YÜKSEK.**
  Açılış kalıbı "sondan bir an" seçilmiş ama ilk **6.2 saniye** tamamen yavaş, betimleyici anlatıcı metniyle geçiyor (*"Boğaz kıyısında mum ışığı. Karanlık suyun üstünde kasım akşamının soğuk parıltısı."*). Çatışma ve ilk replik (*"Baban beni dinlemiyor, Lara."*) ancak 6.45'te başlıyor. Reels/Shorts izleyicisi ilk 3 saniyede dramatik bir soru ya da çatışma görmediği için kaydırır.
- **Parça 2 (00:00–00:05) — Kaydırıp geçme riski: ÇOK YÜKSEK.**
  İlk **15 saniye** boyunca hiç diyalog yok; yalnızca restoran, poyraz, yaprak ve palto alma betimlemesi var. Asıl gerilim (*"Salı günü neredeyse her şeyi mahvediyordun, Kenan."*) ancak **00:20**'de geliyor. Görselde neredeyse hareketsiz iki kare ve sakin dış sesle ilk 5 saniye izleyiciyi tutmaz.
- **Parça 3 (00:00–00:05) — Kaydırıp geçme riski: ORTA–YÜKSEK.**
  İlk **5.2 saniye** yine yavaş anlatıcı (*"Masa sessiz. Mum alevi..."*) ile geçiyor; Lara'nın güçlü hesaplaşma sorusu (*"Dürüst ol, Kenan. Bu akşam beni görmek için mi geldin, babamın imzası için mi?"*) tam 5. saniyeden sonra (00:05.21) başlıyor. P1 ve P2'ye göre diyalog daha erken gelse de ilk 3 saniye hâlâ kancasız.

---

## Kredi Harcamadan (Yalnız Kurguyla) Yapılabilecek En İyi İyileştirme

1. **En büyük tek hamle — İlk 3 saniyeye diyalog kancası (Cold Open / Ses Öne Alma):**
   Üç parçada da betimleyici açılış anlatısını kesip ya da kısaltıp en sert diyaloğu **00:00–00:03** aralığına taşıyın:
   - **P1:** *"Boğaz kıyısında mum ışığı..."* girişini 00:00'da direkt Kenan'ın *"Baban beni dinlemiyor, Lara. Ama seni dinler."* repliğiyle açın (veya anlatıcıyı atlayıp 2.5 sn'lik keskin açılışla 00:00'da diyalog başlatın).
   - **P2:** 00:00'a 2.5 saniyelik soğuk açılış olarak Lara'nın *"Salı günü neredeyse her şeyi mahvediyordun, Kenan."* sesini/karesini (ya da *"Babanın gururu çürüyen duvarı tutmuyor."*) koyup ardından restorana dönün; ya da en azından 00:00–00:15 anlatısını belirgin biçimde sıkılaştırın.
   - **P3:** *"Masa sessiz..."* girişini kaldırıp (veya 1.5 sn'ye indirip) videoyu doğrudan Lara'nın *"Dürüst ol, Kenan. Bu akşam beni görmek için mi geldin, babamın imzası için mi?"* sorusuyla başlatın.
2. **Hemen ardından sıfır maliyetli 4 temizlik (tek render'da biter):**
   - P2 `00:49.71 -> 00:49.70` altyazı hatasını düzeltin ve P3 kapanış sorusunu `y=50`'den `y=300`'e indirin.
   - P1/P2/P3 açılışlarına `(1/3)`, `(2/3)`, `(3/3)` ekleyin; ellerin üstüne binen `MarginV` değerlerini (B4-07, B4-12, B4-13, B4-18/01:30, B4-23) düzeltin.
   - Diyalog içindeki uzun erimeleri sert kesmeye çevirin; aynı karedeki sıçramaları (P1 B4-09 01:21, P2 B4-12 00:15, P3 B4-28 01:12 & 01:20) tek akıcı zoom yapın.
   - P3'te B4-24 kesmesini `00:33.04`'e, B4-30 dönüşünü `01:32.15`'e alın.
