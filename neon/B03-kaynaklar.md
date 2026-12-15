# B03 · "AÇIK" — Araştırma Kaynakları, Replik Eşlemesi ve Kare Önerileri

> Hazırlayan: Neon · Taslak v1 (Claude kontrolü ve kullanıcı onayı bekliyor)
> İlgili senaryo dosyası: `B03-ABONE-ETIKETLI.txt`
> Zaman kararı: 2. bölümün aynı gecesi (Salı 22.15, Ataşehir rezidans) → ertesi gün (Çarşamba 08.40 banka, 23.15 rezidans).

---

## 1. Araştırma Kaynakları

### A. Banka Çalışanının Zimmet Suçu (5411 Sayılı Bankacılık Kanunu)

- **[K1] 5411 Sayılı Bankacılık Kanunu — T.C. Mevzuat Bilgi Sistemi**
  - Web sayfası: https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=5411&MevzuatTur=1&MevzuatTertip=5
  - Resmî PDF: https://www.mevzuat.gov.tr/MevzuatMetin/1.5.5411.pdf
  - **Özet (Madde 160 — Zimmet):**
    - Banka yönetim kurulu başkan ve üyeleri ile diğer mensuplarının (şube müdürü, müdür yardımcısı, gişe/portföy çalışanı vb.) görevi nedeniyle zilyetliği kendisine devredilmiş olan veya koruma ve gözetimiyle yükümlü bulunduğu para ya da diğer varlıkları zimmetine geçirmesi **özel norm** olarak TCK m. 247 yerine 5411 sayılı Kanun m. 160 kapsamında cezalandırılır.
    - **Basit zimmet (m. 160/1):** 6 yıldan 12 yıla kadar hapis, 5.000 güne kadar adlî para cezası ve bankanın zararının tazmini.
    - **Nitelikli / hileli zimmet (m. 160/2):** Zimmetin açığa çıkmamasını sağlamaya yönelik hileli davranışlarla (sahte evrak, kayıt manipülasyonu, hesap döndürme) işlenmesi hâlinde **12 yıldan az olmamak üzere hapis** ve bankanın uğradığı zararın üç katından az olmamak üzere adlî para cezası.
    - **Etkin pişmanlık (m. 160 ilgili fıkraları):** Soruşturma başlamadan önce zararın tamamen iadesi/tazmini hâlinde cezanın 2/3'ü, kovuşturma başlamadan önce 1/2'si, hükümden önce 1/3'ü indirilir.
    - **Soruşturma şartı:** İlgili bankanın veya BDDK'nın Cumhuriyet başsavcılığına yazılı başvurusu aranır.

- **[K2] Av. Baran Doğan — Bankacılık Zimmeti Suçu ve Cezası (5411 s.K. m. 160 analizi)**
  - URL: https://barandogan.av.tr/blog/ceza-hukuku/bankacilik-zimmeti-sucu-ve-cezasi.html
  - **Özet:** Basit ve nitelikli zimmet ayrımı (olağan incelemede anlaşılabilme vs. kayıt/evrak hilesiyle gizleme), TCK m. 247 ile özel-genel norm ilişkisi ve etkin pişmanlık indirimi koşulları.

### B. Bankalarda İç Denetim ve Şube Teftişi

- **[K3] 5411 Sayılı Bankacılık Kanunu — Madde 32 (İç Denetim Sistemi)**
  - URL: https://www.mevzuat.gov.tr/MevzuatMetin/1.5.5411.pdf
  - **Özet:** Bankalar tüm birim ve şubelerini kapsayan bağımsız bir iç denetim sistemi kurmak zorundadır. Denetim, **banka müfettişleri** tarafından yürütülür; iç denetim raporları en az üçer aylık dönemlerde **Denetim Komitesi aracılığıyla doğrudan Yönetim Kurulu'na** sunulur.

- **[K4] Bankaların İç Sistemleri ve İçsel Sermaye Yeterliliği Değerlendirme Süreci Hakkında Yönetmelik (BDDK)**
  - Resmî Gazete (11.07.2014, Sayı: 29057): https://www.resmigazete.gov.tr/eskiler/2014/07/20140711-5.htm
  - **Özet (Madde 21 vd.):** Teftiş Kurulu (iç denetim birimi) günlük icrai faaliyetlerden ve iç kontrol biriminden bağımsızdır. Denetimler **risk odaklı** planlanır; şubelerde **yerinde denetim** (saha teftişi) ve merkezden erken uyarı taramaları yapılır. Uzun süre işlem görmeyen (**hareketsiz**) mevduat hesapları suistimal riski açısından öncelikli incelenir; müfettişler bakiye teyidi için şube personelini atlayarak doğrudan hesap sahibiyle (**mudi mutabakatı**) iletişime geçer.

### C. Türkiye'de Kredi Kartı POS / SMS Ret Mesajları

- **[K5] iyzico — POS Hata Kodları Rehberi**
  - URL: https://www.iyzico.com/blog/pos-hata-kodlari
  - **Özet:** Türkiye POS altyapısında (BKM / ISO 8583) **Kod 51** doğrudan **"Yetersiz Bakiye / Yetersiz Limit"** ret kodudur (Kod 05 ise bankanın genel onaysızlık/risk reddi). Taksitli alışverişin toplam tutarı ve ekstrelenmemiş **bekleyen provizyonlar**, kartın **kullanılabilir limitini** anlık olarak bloke eder; bu nedenle POS ekranında "İşlem Onaylanmadı / Yetersiz Limit" çıkar ve kart sahibine SMS bildirimi gider.

- **[K6] PayTR — Sanal POS Hata Kodları ve Çözümleri**
  - URL: https://paytr.com/blog/sanal-pos-hata-kodlari-ve-cozumleri
  - **Özet:** Kod 51 (yetersiz limit/bakiye) ve Kod 05 (işlem onaylanmadı) retlerinin banka kaynaklı işleyişi; toplam limit ile kullanılabilir limit farkı ve taksit blokesi.

---

## 2. Araştırma Bilgilerinin Senaryodaki Kullanım Eşlemesi

| Parça | Satır (dosya) | Replik / Kullanılan Ayrıntı | Dayandığı Bilgi | Kaynak |
|---|---|---|---|---|
| Parça 1 | L19 | `[DEFNE]`: Pos ekranında kıpkırmızı yazdı: "İşlem onaylanmadı, yetersiz limit." | POS cihazlarında bakiye/limit yetersizliğinde çıkan standart ret mesajı | [K5], [K6] |
| Parça 1 | L21 | `[DEFNE]`: Bankadan mesaj da gelmiş. "Yetersiz limit nedeniyle onaylanmadı." | Bankaların kart ret işleminde gönderdiği standart SMS bildirimi | [K5] |
| Parça 1 | L22 | `[EMRE]`: Kod elli bir. Provizyonda bekleyen taksitler kullanılabilir limiti kapatmış, Defne. | BKM/ISO 8583 Kod 51 (Yetersiz Limit), taksit/bekleyen provizyonların kullanılabilir limiti bloke etmesi | [K5], [K6] |
| Parça 2 | L50 | `[HAKAN]`: Teftiş Kurulu'ndan yazı düştü. On gün içinde şubeye müfettiş iniyor. | İç denetim biriminin (Teftiş Kurulu) şubeye müfettiş göndermesi | [K3], [K4] |
| Parça 2 | L51–L52 | `[EMRE]` & `[HAKAN]`: Rutin iç kontrol değil; "Risk odaklı yerinde denetim. Doğrudan yönetim kuruluna raporlayacaklar." | İç kontrol ile iç denetim ayrımı; risk odaklı yerinde teftiş; doğrudan Denetim Komitesi / Yönetim Kurulu'na raporlama | [K3], [K4] |
| Parça 2 | L53–L55 | `[HAKAN]`: "İki yıldır işlem görmeyen hareketsiz hesaplar taranacak. Müşterilerle mutabakat yapılacak... Müfettiş bakiye teyidi için doğrudan mudiye ulaşır." | Hareketsiz hesapların zimmet riski taraması ve şube dışı bağımsız mudi mutabakatı (bakiye teyidi) | [K4] |
| Parça 2 | L58–L60 | `[ANLATICI]` & `[EMRE]`: Kayıtları döndürme; "Bankacılık Kanunu yüz altmışıncı madde. Zimmet. Altı yıldan on iki yıla... Kayıtla oynadıysan on iki yıldan az değil." | 5411 s.K. m. 160/1 (basit zimmet: 6–12 yıl hapis) ve m. 160/2 (hileli/nitelikli zimmet: 12 yıldan az olmamak üzere hapis) | [K1], [K2] |

---

## 3. Üretim ve Süreklilik Notları

- **Yeni ses önerisi (`HAKAN` — Şube Müdürü, Mekân 04):** Yalnızca Parça 2'de 5 replik konuşur. **Yeni ses gerekir** (`DIZI.md` kuralı: ElevenLabs kütüphanesinde 3 aday → önizleme → replik denemesi → kullanıcı onayı; tiyatro/dublaj/oyuncu sesi, spiker değil; varsayılan etiket `[calm]`).
- **`ALİ RIZA` kullanımı:** Parça 2 sonunda yalnızca 2 kısa replik (telefonda); onaylı mevcut ses (`Seyfullah Kartal`) telefon efektiyle kullanılır.
- **Kıyafet sürekliliği (`DIZI.md` kuralı: aynı gün = aynı kıyafet, yeni gün = yeni kıyafet):**
  - Salı gecesi (Parça 1, B02 ile aynı gün): `EMR-02` (lacivert takım, kravatsız buruşuk beyaz gömlek; sahnede ceketi çıkarır), `DEF-02` (siyah trençkot/krem ipek bluz, dışarıdan yeni dönmüş).
  - Çarşamba sabahı ve gecesi (Parça 2–3, yeni gün): `EMR-03` (antrasit takım, açık gri gömlek, koyu kravat; gece evde ceketsiz ve kravatı gevşetilmiş), `DEF-03` (gece evde açık bej ev takımı / saten sabahlık), `HAK-01` (Şube Müdürü Hakan: koyu kahve/füme takım, açık mavi gömlek, kravatlı).
- **İmza detayları ve görsel imza kontrolü:**
  - Emre'nin **sol bileğindeki akıllı saat:** Parça 1 (L34), Parça 2 (L49, L62), Parça 3 (L78, L83).
  - Defne'nin **sağ elindeki inci kılıflı telefon:** Parça 1 (L20, L39), Parça 3 (L91).
  - **Düşen yaprak:** Parça 2 (L45 — banka cam kapısı önü) ve Parça 3 (L74 — Ataşehir pencere camı).

---

## 4. Kare Önerileri Listesi (27 Kare · Parça Başına 9 Kare)

> Tüm kareler `DIZI.md` §2b stil bloğuyla (9:16, sonbahar suluboya, krem soğuk baskı kâğıt dokusu) üretilir.
> **Kural:** Karelerde HİÇBİR yazı, rakam, mesaj, başlık veya ekran metni çizilmez (`blank screen, NO text, NO words`); mesajlar, saat ekranı ve banka uyarıları kurguda eklenir. Eller basit pozlarda tutulur (yüze/çeneye değen el yok).

### Parça 1 · Ataşehir Rezidans, Gece (Kavga) — B3-01 .. B3-09

- **B3-01 (L17–L18):** Medium two-shot inside the cold white-and-marble Ataşehir residence living room at night, blue LED accent light and city lights through floor-to-ceiling glass; exactly 2 people, no others: Defne (`DEF-02`, long wavy light-brown hair) facing Emre (`EMR-02`, navy suit, wrinkled open-collar white shirt, tired eyes) mid-argument, tense posture, hands down or gesturing openly away from faces.
- **B3-02 (L19–L20):** Close-up insert of Defne's RIGHT hand holding her pearl-cased smartphone tilted forward; blank glowing screen with NO text or icons, cool blue-white reflection on marble table behind.
- **B3-03 (L21–L22):** Tight reaction shot of Emre (`EMR-02`) looking down at the blank phone light, deep dark circles under his eyes, shoulders stiff, cold blue-grey living room light.
- **B3-04 (L23–L24):** Medium shot of Defne (`DEF-02`) standing near the marble kitchen island, pearl-cased phone in her RIGHT hand resting against her hip, sharp hurt expression, warm city bokeh behind dark windows.
- **B3-05 (L25–L26):** Over-the-shoulder shot past Emre's dark navy shoulder toward Defne (`DEF-02`); she looks genuinely hurt and frustrated, speaking earnestly, eyes glistening, NOT cartoonishly angry.
- **B3-06 (L27–L28):** Medium wide shot of Emre (`EMR-02`) tossing his navy suit jacket onto the stark white sofa, now in wrinkled open-collar white shirt, standing exhausted in the empty modern living room; exactly 2 people (Defne partly in foreground edge).
- **B3-07 (L29–L33):** Tight shot of Defne (`DEF-02`) turning sharply in disbelief, then narrowing her eyes in suspicion as she studies Emre's pale face; cool night reflections on glass behind her.
- **B3-08 (L34–L36):** Close-up detail of Emre's LEFT wrist wearing his black smartwatch with a subtle glowing blank screen (NO text, NO numbers), resting beside his trouser pocket; soft motion hint of vibration.
- **B3-09 (L37–L39):** Wide shot of the cold Ataşehir hallway/living room edge; Defne (`DEF-02`) walking away into the dark corridor holding her pearl-cased phone in her RIGHT hand, leaving Emre (`EMR-02`) alone under the pale blue LED light.

### Parça 2 · Banka Şubesi (Mekân 04), Ertesi Sabah — B3-10 .. B3-18

- **B3-10 (L45) [DÜŞEN YAPRAK]:** Exterior establishing shot of a modern glass-front bank branch entrance on a misty autumn morning, cold pale light; a single golden-yellow autumn leaf drifting and skimming across the wet pavement right in front of the glass doors; NO signs, NO logos, NO words.
- **B3-11 (L46):** Medium shot inside the bank branch (`Mekân 04`), cold fluorescent overhead lighting, glass office partitions; Emre (`EMR-03`, charcoal suit, pale grey shirt, dark tie) seated alone at his desk before work hours, looking at a blank computer monitor (NO text on screen), hands resting on the desk.
- **B3-12 (L47–L49):** Medium two-shot at the glass office doorway; Branch Manager Hakan (`HAK-01`, Turkish man ~45, dark-grey suit, light blue shirt, neat tie) stepping inside holding a thin blank manila folder (NO words on folder), facing Emre (`EMR-03`) seated behind the desk; exactly 2 people, no others.
- **B3-13 (L50–L52):** Tight shot of Hakan (`HAK-01`) standing upright across the desk, calm and formal expression, setting the blank folder flat on the desk; cold fluorescent glare on glass partition behind him.
- **B3-14 (L53–L55):** Close-up reaction of Emre (`EMR-03`) frozen in his office chair, pale face, drained eyes staring across the desk, tie feeling tight, cold greenish-white fluorescent shadows.
- **B3-15 (L56–L58):** Over-the-shoulder shot from behind Emre (`EMR-03`) looking at his glowing blank computer monitor (NO text, NO numbers) and his right hand frozen motionless on the desk beside the mouse; empty glass office door closed in the background.
- **B3-16 (L59–L61):** Extreme close-up of Emre's face (`EMR-03`) lit from below by the pale monitor glow, lips parted in a terrified whisper, beads of tension, dark glass reflection behind him.
- **B3-17 (L62):** Close-up insert of Emre's LEFT wrist resting on the desk, showing his smartwatch with a blank dark screen (NO text, NO numbers) beside a blank printed ledger sheet (NO words).
- **B3-18 (L63–L67):** Medium side-profile shot of Emre (`EMR-03`) seated in his glass office holding his phone in his RIGHT hand up to his RIGHT ear (back of hand visible, screen facing cheek), pleading quietly, shoulders slumped, pale autumn light through distant blinds.

### Parça 3 · Ataşehir Rezidans, Ertesi Gece (Yüzleşme + Gece Yarısı) — B3-19 .. B3-27

- **B3-19 (L73):** Wide establishing shot of the Ataşehir residence living room at night (`Mekân 03`), dark minimalist room lit only by soft blue LED strips and warm distant Istanbul skyline lights outside the tall glass walls; empty and silent.
- **B3-20 (L74) [DÜŞEN YAPRAK]:** Medium shot from inside looking toward the tall dark living room window; Emre (`EMR-03`, jacket off, pale grey shirt, dark tie loosened) standing still looking out while a single yellow autumn leaf brushes past the outside of the wet dark glass in the wind.
- **B3-21 (L75–L77):** Medium two-shot near the glass window; Defne (`DEF-03`, beige satin robe/homewear, hair loose) standing a few steps behind Emre (`EMR-03`, jacket off, loosened tie), speaking quietly without anger; exactly 2 people, no others.
- **B3-22 (L78–L80):** Tight shot of Defne (`DEF-03`) looking straight at Emre, tired and candid, eyes clear and honest, lit half by cool blue interior light and half by warm city glow.
- **B3-23 (L81–L82):** Close-up of Emre (`EMR-03`, loosened tie) turning slightly toward her, fear and guilt visible in his exhausted eyes, unable to say the whole truth.
- **B3-24 (L83–L86):** Close-up detail of Emre's LEFT wrist hanging at his side, the smartwatch glowing faintly with a blank screen (NO text, NO numbers) in the blue dark room.
- **B3-25 (L87–L88):** Wide symmetrical shot of the cold marble living room; Emre (`EMR-03`) by the dark window on the left and Defne (`DEF-03`) near the bedroom corridor on the right, wide empty space between them like two separate shores; exactly 2 people, no others.
- **B3-26 (L89–L90):** Medium wide shot at midnight; Emre (`EMR-03`, still in his pale grey shirt) asleep collapsed on the white sofa in the dim living room; in the background, the bedroom door is slightly ajar with a faint cool phone glow spilling out.
- **B3-27 (L91–L95):** Tight dramatic shot in the dark midnight bedroom; Defne (`DEF-03`) awake sitting on the edge of the bed, her RIGHT hand holding the pearl-cased smartphone illuminating her face with cold blue light (blank screen, NO text), eyes wide open and quietly resolute in the dark.
