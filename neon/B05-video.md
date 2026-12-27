# Bölüm 5 Video Kontrolü

## Temiz Olan Kontroller
- **İlk 5 sn (P1/P2/P3):** Üç parça da izleyiciyi tutar (P1 kesik fotoğraf+fısıltı, P2 sert yüzleşme, P3 makas+itiraf).
- **Yeni/özel sesler:** P1 1:38 Ali Rıza fısıltısı, P2 0:04 Anlatıcı ve P2 1:24 Ada yeni — üçü de net ve anlaşılır; kesik hece, sızıntı, etiket okunması veya efektin sesi bastırması yok.
- **Altyazı metni ve senkron:** Yanlış/eksik kelime, taşma veya bariz geç/erken kayma yok.
- **Kıyafet (kaban) ve anatomi:** Zeynep'in kabanı yalnız kapıda (P1 `B5-10`/`B5-11`), içeride yok. El/parmak/yüzlerde ekstra parmak veya bozuk anatomi yok (`B5-19` sağ/sol el yönü doğru).
- **Geçmiş–bugün ve marka/roman/yazar:** P2 0:51 ve P3 0:00–0:25 sepya + "Bugün." geçişiyle net ayrılıyor. Görüntü ve seste marka, roman veya yazar adı yok; hiçbir kare bir parçada 3'ten fazla tekrar etmiyor.

## Bulgular (Parça · Saat · Önem · Çözüm)

### Yüksek
1. **P2 · 0:45–0:48 · Yüksek · Konuşmacı çelişkisi:** Ali Rıza (*"Sat diyorlar..."*) konuşurken ekranda Zeynep (`B5-13`) kalıyor (`yayin/B05-plan.json` Parça 2'de replik 11 atlanmış). **Çözüm:** Replik 11'e `B5-16` (Ali Rıza) kesmesi ekleyip P2'yi yeniden render al.
2. **P3 · 0:42–0:50 · Yüksek · Konuşmacı çelişkisi + uzun kare:** `B5-29` (Ada) 8,2 sn sabit kalıyor; arada 0:45–0:46'da Ali Rıza (*"Sor bakalım, kızım."*) konuşurken de ekran Ada'da (`B05-plan.json` replik 10 atlanmış). **Çözüm:** Replik 10 (0:45) için `B5-30` kesmesi ekle.
3. **P3 · 1:12–1:20 · Yüksek · Kıyafet devamlılığı (Ada):** `B5-32`'de arkada duran Ada koyu gri pantolon yerine **pileli etek** giyiyor. **Çözüm:** `B5-32` karesini Ada koyu gri pantolonlu olacak biçimde yeniden çizdir/düzenle.

### Orta
4. **P1–P3 · tüm Ali Rıza kareleri · Orta · Devamlılık (cep saati):** `B5-08/12/14/15/16/30/32` karelerinde cep saati zinciri Ali Rıza'nın kendi solunda (resmin sağında); `B05-KARE-LISTESI.md` `"kendi sağında (resmin solunda)"` diyor. **Çözüm:** Önceki bölümlerle uyum şartsa zinciri resmin soluna al, yoksa yeni yönü standartlaştır.
5. **P3 · 0:29→0:32 · Orta · Ses seviye sıçraması:** Ada *"Harfleri eğri büğrü..."* fısıltısından (-21,4 dB) *"Yeni yazıyı..."* normal sesine (-16,2 dB) +5,2 dB sıçrıyor. **Çözüm:** İlk cümleye +2 dB, ikinciye -2 dB uygula veya tek alçak tonda yeniden kaydet.
6. **P3 · 1:41–1:43 · Orta · Altyazı yüz örtme:** Kapanış sorusu (*"Fotoğraftan kesilen kız sence kim?"*) fotoğraftaki anne, oğul ve babanın yüzlerini örtüyor. **Çözüm:** `altyazi.ass` son satırını `pos(540,240)` ya da `pos(540,1560)` konumuna taşı.
7. **P3 · 1:25–1:26 (ve 0:53–0:55) · Orta · Konuşmacı/tepki karesi:** Ada gergin biçimde *"Hayır abla."* derken ekranda çay içen Zeynep (`B5-31`) kalıyor (kare listesinde planlı ama gerilimi düşürüyor). **Çözüm:** 1:25'te `B5-29`'a kısa Ada kesmesi ekle.
8. **P1 · 1:33 ve 1:38 · Orta · Geçiş (çift görüntü):** Aynı `B5-12` karesinden kırpılmış yakın plana erime (crossfade) ~0,4 sn hayalet yüz oluşturuyor. **Çözüm:** Aynı kare içi kırpmalarda crossfade yerine 0 sn kesme veya tek sürekli zoom kullan.

### Düşük / Şüpheli
9. **P3 · 1:32 · Düşük (şüpheli) · Kısık fısıltı:** Ada'nın *"Babam onu biliyor."* fısıltısı (-21,5 dB) kulaklıkta anlaşılıyor ama telefon hoparlöründe arka plan altında kısık kalabilir. **Çözüm:** Kurguda +2 dB ve hafif tiz netleştirme ver.
10. **P3 · 1:12–1:20 · Düşük · Uzun kare:** `B5-32` aralıksız 9,1 sn kalıyor. **Çözüm:** 1:16 (*"Ada donup kalıyor"*) anında Ada'ya yakın kırpma/kesme ekle.
11. **P1 · 0:02, 0:13 ve P2 · 1:20 · Düşük · Altyazı detay örtme:** `B5-01`'de fotoğrafı tutan eller/kartın alt ucu, `B5-21`'de tozlu hırka kolunun üst kenarı altyazı altında kalıyor. **Çözüm:** Bu satırlarda `MarginV`'yi `150` yap.
12. **P1 · 1:01 (`B5-07`), P2 · 1:33 (`B5-22`), P3 · 0:09 (`B5-24`) · Düşük · Küçük metin–görüntü farkı:** Bilezik düzeltme, kapı kapatma/kutuyu çantadan çıkarma ve yaşlı eller anlatılırken statik karede bu eylemler görünmüyor (kare listesiyle uyumlu). **Çözüm:** İstenirse ara detay karesi ekle; mevcut hâliyle bırakılabilir.
13. **P1 · 0:46 (`B5-09`), P3 · 0:53 (`B5-31`), P3 · 1:32 (`B5-34`) · Düşük · Küçük devamlılık:** Lara'nın kolları serbest değil kavuşmuş ve sağ elde yılan yüzük yok; Zeynep'in sağ bileğindeki siyah lastik `B5-31`'de eksik; `B5-34` fotoğrafında dize sarılı iki el tek el gibi görünüyor. **Çözüm:** Öncelikle `B5-31`'e lastik ve `B5-34`'e iki el rötuşu yap.
