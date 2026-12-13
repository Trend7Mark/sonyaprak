# Son Yaprak · 2. Bölüm Parça 2 (B2-11 … B2-19) Görsel Kontrol Raporu

İncelenen kaynak klasör: `/tmp/claude-0/s/701792002554/scratchpad/b02p2zip/` (9 görsel, tam çözünürlükte incelendi).  
Referans kurallar ve istemler: `gemini-paket-b02/GEMINI-B02.md` ve `gemini-paket-b02/referans/`.

## Genel Teknik Kontrol (Oran ve Çözünürlük)

- **Oran (9:16):** 9 görselin tamamı `1530×2720` piksel ve tam `9:16` (`0.5625`) oranındadır. 9:16 dışı oran hatası **yoktur**.
- **Tam taşma (`full-bleed`):** 4 dış mekân karesinde (`B2-11`, `B2-13`, `B2-14`, `B2-15`) dört kenarda beyaz suluboya kâğıdı çerçevesi/boşluğu vardır; kural (`FORMAT: vertical 9:16, full-bleed`) ihlal edilmiştir. Diğer 5 kare (`B2-12`, `B2-16`, `B2-17`, `B2-18`, `B2-19`) tam taşmalıdır.
- **Fazladan kişi:** 9 karede de istemde olmayan fazladan kişi veya arka plan figürü **yoktur**.
- **Yazı / harf / rakam / logo:** Yalnızca `B2-14` karesinde otomobil jant göbeğinde **Mercedes-Benz logosu** tespit edilmiştir. Diğer karelerde yazı, harf, rakam veya logo yoktur.

---

## 1. Dosya – B2 Kodu Eşleştirmesi

| Dosya Adı | B2 Kodu | Sahne Özeti | Durum |
|---|---|---|---|
| `cc371c50-e514-492b-899c-4da27127399a.webp` | **B2-11** | Sokak, eski ahşap evin önünde kollarını kavuşturmuş bekleyen Lara (orta-geniş plan) | Sorunlu (orta/düşük) |
| `12f09171-1d60-4f45-bc0c-dbaa0b40ea1e.webp` | **B2-12** | Sokak, eski kapının önünde Lara yakın plan (güneş gözlüğü, soğuk gülümseme) | Sorunlu (yüksek) |
| `09edeb0d-743f-499b-a756-9bf214e1f170.webp` | **B2-13** | Sokak, Ali Rıza, Nesrin ve Emre birlikte (3 kişi) | Sorunlu (yüksek) |
| `d99b36da-82f8-4991-b88b-d123ea4bb5dc.webp` | **B2-14** | Sokak, siyah lüks sedandan inen Kenan (deri dosya, ceket ilikleme) | Sorunlu (yüksek) |
| `67002ba1-dd38-4e2f-bc48-7e96ddf3deb8.webp` | **B2-15** | Sokak, eski evin önünde Kenan (selamlama ifadesi) | Sorunlu (yüksek) |
| `9701fce5-bf43-47c9-a6a7-9848b8932ae5.webp` | **B2-16** | Eski ev içi, tek pencereden tuğla yangın duvarına bakan Ali Rıza | **Temiz** |
| `a2b979ff-6f10-4add-99cf-45e1cd63d93d.webp` | **B2-17** | Eski ev içi, elleri cebinde boş odayı süzen Kenan | Şüpheli not (düşük) |
| `77d24391-a7b8-48ab-8ee2-0c520cc73832.webp` | **B2-18** | Eski ev içi, yan yana durup gizli bakışan Emre ve Lara | Sorunlu (yüksek) |
| `f1b3edcb-76e2-4433-bd6d-816d3850022e.webp` | **B2-19** | Eski ev içi, Kenan'ın iki eliyle deri dosyadan düz beyaz zarfı masaya bırakması | Şüpheli not (düşük) |

---

## 2. Kare Bazlı Hata ve Bulgu Listesi

### B2-11 · `cc371c50-e514-492b-899c-4da27127399a.webp`

| Dosya Adı | B2 Kodu | Sorun | Resimdeki Yeri | Önem |
|---|---|---|---|---|
| `cc371c50-e514-492b-899c-4da27127399a.webp` | B2-11 | **Sahne/istem uyumsuzluğu:** İstemde kapı eşiğinde yığılı sarı yapraklar isteniyor (`yellow leaves piled at the doorstep`), ancak kapı basamakları ve eşik tamamen boş (yapraklar yalnızca ön plandaki sokakta dağınık; eşiğin yanında sadece küçük bir yeşil ot var). | Orta-alt sağ, ahşap kapının basamakları ve eşiği | orta |
| `cc371c50-e514-492b-899c-4da27127399a.webp` | B2-11 | **Tam taşma (`full-bleed`) ihlali:** Görsel kenarlara tam taşmıyor; dört tarafında beyaz suluboya kâğıdı çerçevesi/boşluğu var. | Resmin dört kenarı | orta |
| `cc371c50-e514-492b-899c-4da27127399a.webp` | B2-11 | **Işık/zaman uyumsuzluğu:** Öğleden sonra altın ışık sahnesi olmasına karşın sağ duvardaki sokak lambası yanıyor (`mekan-eski-ev.png` kalıntısı). | Orta-sağ, evin sağındaki sokak lambası | düşük |
| `cc371c50-e514-492b-899c-4da27127399a.webp` | B2-11 | **El/aksesuar belirsizliği (şüpheli):** Lara'nın kollarını kavuşturduğu pozda sol el parmaklarında kırmızı oje seçiliyor ancak sağ eli kol altında küçük kaldığı için sağ eldeki altın yılan yüzüğü ve 5 parmağın tamamı net seçilemiyor (`şüpheli`, uzak plan ölçeği kaynaklı olabilir). | Orta-alt, Lara'nın göğüs hizasındaki kolları ve elleri | düşük |

---

### B2-12 · `12f09171-1d60-4f45-bc0c-dbaa0b40ea1e.webp`

| Dosya Adı | B2 Kodu | Sorun | Resimdeki Yeri | Önem |
|---|---|---|---|---|
| `12f09171-1d60-4f45-bc0c-dbaa0b40ea1e.webp` | B2-12 | **Aksesuar yanlış elde ve formu bozuk:** Kurala göre altın yılan yüzüğü Lara'nın **SAĞ** elinde olmalı; ancak ceket yakasını tutan **SOL** elinde çizilmiş. Ayrıca yüzük tek bir ince yılan halkası yerine, işaret parmağında bir parça ve orta/yüzük parmaklarının üzerinde kopuk "S" biçimli ikinci bir parça olarak bozuk çizilmiş. | Sağ alt-orta, Lara'nın ceket kenarını tutan sol eli | yüksek |

*(Not: Sol elde 5 ayrı parmak ve parlak kırmızı oje düzgün; yüz, saç, güneş gözlüğü, ruj, kıyafet, altın öğleden sonra ışığı ve tam taşma 9:16 formatı sorunsuz.)*

---

### B2-13 · `09edeb0d-743f-499b-a756-9bf214e1f170.webp`

| Dosya Adı | B2 Kodu | Sorun | Resimdeki Yeri | Önem |
|---|---|---|---|---|
| `09edeb0d-743f-499b-a756-9bf214e1f170.webp` | B2-13 | **Sahne/aksiyon uyumsuzluğu (ters yürüyüş yönü):** İstemde Ali Rıza, Nesrin ve Emre'nin yokuş yukarı **eve doğru yürümesi**, Nesrin'in şaşırıp durması ve Emre'nin suçlulukla bakışlarını kaçırması isteniyor. Resimde ise üçü de evi çoktan geçmiş, sırtları eve dönük hâlde yokuş **aşağı / evden uzağa** (kameraya doğru) yürüyor; Nesrin durmuş değil adım atıyor, Emre de başını kaçırmak yerine diğerlerine doğru bakıyor. | Sağ alt, sokakta yürüyen üç karakter | yüksek |
| `09edeb0d-743f-499b-a756-9bf214e1f170.webp` | B2-13 | **Işık/zaman ve mekân uyumsuzluğu:** İstem "öğleden sonra" (`afternoon`) ve eski ev boş/terk edilmiş olmasına karşın gökyüzü koyu gri-mavi alacakaranlık tonunda, sokak lambası yanıyor ve boş evin üst kat penceresinde sıcak ışık yayan bir abajur/masa lambası yanık görünüyor (`mekan-eski-ev.png` birebir taşınmış). | Üst gökyüzü, orta-sağ sokak lambası ve orta-sol üst kat penceresi | yüksek |
| `09edeb0d-743f-499b-a756-9bf214e1f170.webp` | B2-13 | **Nesrin'in kıyafet hatası ve eksik bilezik:** Kurala göre Nesrin koyu zeytin yeşili palto altında krem bluzun **üzerine** hardal örgü hırka giymeli ve **SAĞ** bileğinde tek bir ince altın bilezik olmalı. Resimde krem bluzun üzerinde hırka yok; onun yerine bluzun **altında** bel/kalça hizasında kısa bir hardal kumaş şeridi (peplum/kuşak gibi) çizilmiş. Ayrıca sağ bileğinde ince altın bilezik görünmüyor. | Sağ alt-orta, Nesrin'in gövdesi ve sağ bileği | yüksek |
| `09edeb0d-743f-499b-a756-9bf214e1f170.webp` | B2-13 | **Tam taşma (`full-bleed`) ihlali:** Dört kenarda beyaz suluboya kâğıdı çerçevesi/boşluğu var. | Resmin dört kenarı | orta |
| `09edeb0d-743f-499b-a756-9bf214e1f170.webp` | B2-13 | **Küçük ölçekte parmak belirsizliği (şüpheli):** Ali Rıza'nın sağ elinde ve Nesrin'in aşağı sarkan sağ elinde küçük ölçek nedeniyle 5 parmak net seçilemiyor, 4 parmak benzeri sadeleştirilmiş konturlar görünüyor (`şüpheli`, uzak plan çözünürlüğü kaynaklı olabilir). | Sağ alt, Ali Rıza ve Nesrin'in sağ elleri | düşük |

---

### B2-14 · `d99b36da-82f8-4991-b88b-d123ea4bb5dc.webp`

| Dosya Adı | B2 Kodu | Sorun | Resimdeki Yeri | Önem |
|---|---|---|---|---|
| `d99b36da-82f8-4991-b88b-d123ea4bb5dc.webp` | B2-14 | **İki bilekte birden gümüş saat:** Kurala göre ağır gümüş saat yalnızca Kenan'ın **SOL** bileğinde olmalı; ancak resimde hem **SOL** hem de **SAĞ** bileğinde gümüş metal saat takılı. | Orta-alt, Kenan'ın her iki bileği | yüksek |
| `d99b36da-82f8-4991-b88b-d123ea4bb5dc.webp` | B2-14 | **İki elde birden altın yüzük:** Kurala göre kalın altın yüzük yalnızca Kenan'ın **SAĞ** elinde olmalı; ancak resimde hem **SAĞ** hem de **SOL** elinin yüzük parmağında altın yüzük var. | Orta-alt, Kenan'ın her iki eli | yüksek |
| `d99b36da-82f8-4991-b88b-d123ea4bb5dc.webp` | B2-14 | **Deri dosya yanlış elde:** İstemde Kenan'ın koyu kahverengi deri dosyayı **SOL elinde** tutması ve ceketini iliklemesi isteniyor (`holding the dark brown leather folder in his LEFT hand, buttoning his jacket`); ancak resimde dosyayı **SAĞ elinde** tutuyor ve ceketini SOL eliyle ilikliyor. | Orta-alt, Kenan'ın elleri ve deri dosya | yüksek |
| `d99b36da-82f8-4991-b88b-d123ea4bb5dc.webp` | B2-14 | **Resimde logo var:** Siyah sedanın arka jant göbeğinde belirgin bir **Mercedes-Benz üç kollu yıldız logosu** bulunuyor (`NO logos` kuralına aykırı). | Sol alt, otomobilin arka tekerlek jant merkezi | orta |
| `d99b36da-82f8-4991-b88b-d123ea4bb5dc.webp` | B2-14 | **Referanstan taşan kulaklık:** Kenan'ın sağ kulağında `kenan.png` referansından kopyalanmış beyaz kablosuz kulaklık (AirPod) var; B02 karakter tanımında yer almıyor ve B2-17 ile tutarsız. | Orta, Kenan'ın sağ kulağı | orta |
| `d99b36da-82f8-4991-b88b-d123ea4bb5dc.webp` | B2-14 | **Sahne/istem uyumsuzluğu (araç konumu ve ışık):** İstemde siyah lüks sedanın **dar sokağın yukarısında/tepesinde** durması isteniyor (`stopped at the top of the narrow street`); ancak araç sokağın alt/ön kısmında doğrudan eski evin önünde duruyor. Ayrıca sağdaki sokak lambası yanıyor ve gökyüzünün üst kısmı soğuk gri-mavi tonda. | Sol alt (otomobil), orta-sağ (sokak lambası), üst kenar (gökyüzü) | orta |
| `d99b36da-82f8-4991-b88b-d123ea4bb5dc.webp` | B2-14 | **Tam taşma (`full-bleed`) ihlali:** Dört kenarda beyaz suluboya kâğıdı çerçevesi/boşluğu var. | Resmin dört kenarı | orta |

---

### B2-15 · `67002ba1-dd38-4e2f-bc48-7e96ddf3deb8.webp`

| Dosya Adı | B2 Kodu | Sorun | Resimdeki Yeri | Önem |
|---|---|---|---|---|
| `67002ba1-dd38-4e2f-bc48-7e96ddf3deb8.webp` | B2-15 | **İki elde birden altın yüzük:** Kurala göre kalın altın yüzük yalnızca Kenan'ın **SAĞ** elinde olmalı; ancak dosyayı tutan **SOL** elinin yüzük parmağında da ikinci bir altın yüzük çizilmiş. | Orta-sağ alt, Kenan'ın deri dosyayı tutan sol eli | yüksek |
| `67002ba1-dd38-4e2f-bc48-7e96ddf3deb8.webp` | B2-15 | **Sağ elde eksik/bozuk parmak:** Kenan'ın aşağı sarkan **SAĞ** elinde yalnızca 4 belirgin parmak görünüyor (başparmak, işaret, orta ve yüzüklü parmak); serçe parmak ya eksik ya da yüzük parmağının arkasında kaynaşmış/belirsiz biçimde kaybolmuş. | Sol alt, Kenan'ın sağ eli | yüksek |
| `67002ba1-dd38-4e2f-bc48-7e96ddf3deb8.webp` | B2-15 | **Referanstan taşan kulaklık:** Kenan'ın sağ kulağında `kenan.png` referansından kopyalanmış beyaz kablosuz kulaklık (AirPod) var; B02 karakter tanımında yok ve B2-17 ile tutarsız. | Orta-sol, Kenan'ın sağ kulağı | orta |
| `67002ba1-dd38-4e2f-bc48-7e96ddf3deb8.webp` | B2-15 | **Plan ölçeği uyumsuzluğu:** İstem **yakın plan (`Close-up`)** istiyor; ancak kare diz/uyluk üstünden orta plan (`medium shot`) olarak üretilmiş. | Tüm kadraj | orta |
| `67002ba1-dd38-4e2f-bc48-7e96ddf3deb8.webp` | B2-15 | **Tam taşma (`full-bleed`) ihlali:** Dört kenarda beyaz suluboya kâğıdı çerçevesi/boşluğu var. | Resmin dört kenarı | orta |
| `67002ba1-dd38-4e2f-bc48-7e96ddf3deb8.webp` | B2-15 | **Işık/zaman uyumsuzluğu:** Öğleden sonra sahnesi olmasına karşın sağ kenardaki sokak lambası yanık görünüyor (`mekan-eski-ev.png` kalıntısı). | Orta-sağ kenar, sokak lambası | düşük |

---

### B2-17 · `a2b979ff-6f10-4add-99cf-45e1cd63d93d.webp`

| Dosya Adı | B2 Kodu | Sorun | Resimdeki Yeri | Önem |
|---|---|---|---|---|
| `a2b979ff-6f10-4add-99cf-45e1cd63d93d.webp` | B2-17 | **Sağ bilekte metal saat kordonu görünümü (şüpheli):** Kenan'ın sağ pantolon cebine giren **SAĞ** bileğinde, ceket manşetinin hemen altında gümüş saat kordonunu andıran metalik benekli ince bir şerit görünüyor (`şüpheli` — kurala göre gümüş saat yalnızca SOL bilekte olmalı; ancak manşet kenarı yansıması/dokusu da olabilir). Sol bilekte ise saat kol altında kaldığından görünmüyor. | Orta-sol, Kenan'ın sağ pantolon cebi hizasındaki sağ bileği | düşük |

*(Not: Bu şüpheli detay dışında kare genel olarak sorunsuzdur; yüz, kıyafet, kulaklıksız görünüm, cepteki eller, altın öğleden sonra ışığı, oda detayları ve tam taşma 9:16 formatı uygundur.)*

---

### B2-18 · `77d24391-a7b8-48ab-8ee2-0c520cc73832.webp`

| Dosya Adı | B2 Kodu | Sorun | Resimdeki Yeri | Önem |
|---|---|---|---|---|
| `77d24391-a7b8-48ab-8ee2-0c520cc73832.webp` | B2-18 | **Lara'nın yüzüğü yanlış elde ve sol el anatomisi bozuk:** Kurala göre altın yılan yüzüğü Lara'nın **SAĞ** elinde olmalı; ancak burada masa köşesinin yanında görünen **SOL** elinde altın yüzük çizilmiş. Ayrıca sol elin parmakları masa köşesiyle tuhaf şekilde ezilmiş/kaynaşmış ve masa köşesinin altından kırmızı ojeli tek bir parmak ucu garip bir açıyla uzanıyor. | Sağ orta, ahşap masanın sağ köşesindeki Lara'nın sol eli | yüksek |
| `77d24391-a7b8-48ab-8ee2-0c520cc73832.webp` | B2-18 | **Sahne/süreklilik uyumsuzluğu (erken görünen zarf):** İstemde masada zarf yer almıyor (`Two-shot: Emre and Lara stand side by side and exchange a quick secret glance`); beyaz zarfı Kenan ancak bir sonraki karede (`B2-19`) dosyadan çıkarıp masaya koyuyor. Burada masanın ortasında şimdiden büyük bir beyaz zarf duruyor. | Orta-alt, ahşap masanın üzeri | orta |
| `77d24391-a7b8-48ab-8ee2-0c520cc73832.webp` | B2-18 | **Karakter referans sapması (Emre'nin yüzü):** `emre.png` referansına göre 34 yaşında, daha genç ve sinekkaydı tıraşlı olması gereken Emre, bu karede belirgin şekilde daha yaşlı (45+ görünümünde), derin alın/yanak kırışıklıkları, daha kalın kaşlar ve kirli sakal gölgesiyle çizilmiş. | Sol üst-orta, Emre'nin yüzü | orta |
| `77d24391-a7b8-48ab-8ee2-0c520cc73832.webp` | B2-18 | **Küçük aksesuar sapması:** Lara'nın sol kulağında `lara.png` referansında ve karakter tanımında bulunmayan küçük altın küpe var. | Sağ üst-orta, Lara'nın sol kulağı | düşük |

*(Not: Emre'nin SOL bileğindeki siyah akıllı saat ve düz koyu ekranı doğru.)*

---

### B2-19 · `f1b3edcb-76e2-4433-bd6d-816d3850022e.webp`

| Dosya Adı | B2 Kodu | Sorun | Resimdeki Yeri | Önem |
|---|---|---|---|---|
| `f1b3edcb-76e2-4433-bd6d-816d3850022e.webp` | B2-19 | **Sol bilekteki saatin kadranı görünmüyor (şüpheli):** Kenan'ın **SOL** bileğinde ağır gümüş metal saat kordonu doğru bilekte çizilmiş, ancak bileğin üst (sırt) yüzeyinde saat kasası/kadranı yerine yalnızca metal kordon baklaları görünüyor (`şüpheli` — saat kadranı içe dönük takılmış gibi duruyor ya da kadran çizilmemiş). | Orta-üst sağ, Kenan'ın sol bileği | düşük |

*(Not: Sağ elde kalın altın yüzük ve tam 5 ayrı parmak anatomik olarak doğru; sol elde dosya kapağını tutan başparmak, işaret ve orta parmak doğal olup diğer parmaklar dosya kapağı arkasında kaldığı için görünmüyor. Zarf düz beyaz ve yazısız; altın öğleden sonra ışığı, toz zerrecikleri, örümcek ağı ve tam taşma 9:16 formatı sorunsuz.)*

---

## 3. Temiz (Sorunsuz) Kareler

- **`B2-16` · `9701fce5-bf43-47c9-a6a7-9848b8932ae5.webp` — temiz.**  
  - 9:16 tam taşma formatı doğru.  
  - Ali Rıza'nın yüzü, kır saçları, bıyığı, yuvarlak ince altın çerçeveli gözlüğü ve kahverengi tüvit ceketi referansla tam uyumlu.  
  - Görünen sağ elinde tam 5 ayrı parmak ve doğal bilek var.  
  - Boş/tozlu eski ev içi, tek pencereden görünen yarı yıkık tuğla yangın duvarı, eğik altın öğleden sonra ışığı ve havada uçuşan tozlar istemle tam uyumlu; yazı/logo/fazladan kişi yok.

*(Ek not: `B2-17` (`a2b979ff-6f10-4add-99cf-45e1cd63d93d.webp`) ve `B2-19` (`f1b3edcb-76e2-4433-bd6d-816d3850022e.webp`) karelerinde kesinleşmiş yüksek veya orta önemde hata yoktur; yalnızca yukarıda belirtilen birer düşük önemde `şüpheli` detay vardır.)*
