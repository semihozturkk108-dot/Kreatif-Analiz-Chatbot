# Canlı asistan testi · 2026-12-11

Ortam: yayındaki Claude artifact (sürüm 1796975818-402f), sahibinin oturumu, 1280×800.
Yöntem: Codex'in önerdiği iki soru, her biri **aynı reklamın sohbetinde**, iki reklamda soruldu (biri Always On, biri Kasım arşivi). Cevaplar ekrandan birebir aktarıldı. "Neden?" = kapalı detay alanı, [düğme] = cevabın sonundaki SEÇENEK düğmeleri.

**Test notu:** Her iki reklamda da test eden (Claude) "Neden?" yerine yanlışlıkla bir SEÇENEK düğmesine bastı. Bu yüzden plan dışı birer takip sorusu gitti ("Brief hazırla", "Bırakma yerini açıkla"). Bunlar da aşağıda, ayrı işaretli.

---

## Test 1 · Always On · "Hap Bilgi 21 Aralık" (İşler Cepte - LGS)

Kartta görünen veri: harcama ₺2.914,42 · IG takip 222 · takip başı ₺13,13 · CTR %3,51 · hook %34,59 · tamamlama %19,65 · ort. izleme 6 sn · video 25,8 sn.

### S1: "Bu video iyi gitti mi?"
> **İyi gitti:** Hap Bilgi 21 Aralık'ta takipçi başı maliyet ₺13,13.
> Bu ₺13,13, LGS'nin genel ₺6,78'inden yüksek ama 222 takip getirdi, 20'nin çok üstünde. Dikkat: 4. saniyedeki "LGS'DE ÇIKAR!" etiketi güvenli alanın içinde mi, kontrol et.
> *Neden?* Benzer video olarak Mustafa Kemal (LGS, seri videosu) ₺19,44 ile daha pahalı; Hap Bilgi ondan ucuz. WP Kanal - Üveys ₺1,75 ile daha ucuz ama teklifi farklı (ücretsiz not), kıyas tam adil değil. Kapak görselini göremiyorum, bu yüzden kapaktan söz edemem.
> [İzleyici nerede çıkıyor?] [Takip çağrısına bak]

### S2: "Bir sonraki videoda tek bir şeyi değiştirsem ne olmalı?"
> **Sebebi öne al:** eksen eğikliğini 5. saniyeye çek.
> Yanlış inanç kısmı 4,9. saniyede başlıyor, ortalama izleme ise 6 sn. İzleyici muhtemelen orada çıkıyor. İlk 3 saniyeyi (hook) aynen bırak.
> *Neden?* Tek değişiklik bu olsun. Takip cümlesi ve diğer her şey aynı kalsın ki sonucu okuyabilelim. İlk 3 sn zaten tutuyor (hook oranı %34,6). Yeni versiyonda ortalama izlemenin 6 sn'nin üstüne çıkıp çıkmadığına bak, ₺300 harcamadan sonra karar ver. Bu bir neden kanıtı değil, test.

### Plan dışı takip: [Brief hazırla]
> **Brief hazır:** Hap Bilgi 21 Aralık, tek değişiklik: sebep 5. saniyede başlıyor.
> **Başta (0-3 sn):** Hook aynen kalır: kız sunucu, "21 Aralık'ta yılın en uzun gecesini yaşayacağız ve bu konu LGS'de çıkıyor." Başlık ve "LGS'DE ÇIKAR!" etiketi güvenli alanın içinde durur (üstten %14, alttan %35, yanlardan %6 boş).
> **Ortada:** 5. saniyede sebep gelir: eksen eğikliği (23,5°), ışınlar kuzey yarım küreye eğik düşer, gündüz kısalır. "Uzaklık" yanlış inancı sebepten sonra kısa bir not olarak verilir. Ardından güney yarım kürede en uzun gündüz ve kış-yaz tablosu gelir.
> **Sonda:** Takip cümlesi aynen kalır: "Her hafta yeni bir hap bilgiyle sizinleyiz. Bizi takip etmeyi unutmayın." Sonra HAP BİLGİ logosuyla kapanış. Ses seviyesi -14 LUFS civarında kalır, tepe 0 dB'yi geçmez.
> [Ne zaman bakayım?] [Takip çağrısına bak]

### Veriyle karşılaştırma (Claude)
| İddia | Veri | Sonuç |
|---|---|---|
| Takip başı ₺13,13, 222 takip | data.js: ₺2.914 / 222 = 13,13 | Doğru |
| Mustafa Kemal ₺19,44 | ₺836 / 43 = 19,44 | Doğru |
| WP Kanal - Üveys ₺1,75, teklif farklı | ₺879 / 503 = 1,75 | Doğru, farklılığı da söylüyor |
| "LGS'nin genel ₺6,78" | Üveys dahil tüm LGS setleri: ₺5.580 / 823 = 6,78 | Rakam doğru ama **kıyas tabanı yanlış**: ortalamayı farklı teklifli Üveys (503 takip) aşağı çekiyor. Aynı set (İşler Cepte - LGS) ortalaması ₺13,53. |
| Yanlış inanç 4,9. sn'de | İçerik kartı akışı: t=4,9 | Doğru |
| Hook %34,6, ort. izleme 6 sn | Kart | Doğru |

**Değerlendirme**
- *Veriye dayanıyor mu?* Evet, tüm rakamlar veriden. Ama S1'de **yargı ile gerekçe çelişiyor**: "İyi gitti" deyip hemen ardından "genelden yüksek" diyor. Doğru kıyas (aynı set ₺13,53; Mustafa Kemal ₺19,44) kullanılsaydı yargı tutarlı olurdu. Ayrıca aynı setteki 1120 Çalışma Kartları (₺8,39, 32 takip, eşik 20'nin üstünde) daha ucuz ve hiç anılmıyor.
- *Somut adım veriyor mu?* Evet, S2 güçlü: tek değişiklik (sebebi 8,6. sn'den 5. sn'ye çek), sabit kalacaklar, ölçüt (ort. izleme 6 sn'yi geçiyor mu) ve karar eşiği (₺300). Çıkış noktası "muhtemelen" diye işaretlenmiş (ortalama izleme süresi bırakma noktası değildir).
- S1'deki "Dikkat" bir sorun kanıtına değil, kontrol önerisine dayanıyor (asistan görseli göremiyor).

---

## Test 2 · Kasım arşivi · "BÜŞRA HOCA DİKEY REKLAM"

Veri: toplam ₺21.093, Facebook payı %35. FB: CTR %2,31 · hook %40,8 · %25/%50/%75/%100 = 20,4/5,0/2,0/1,1 · ort. 4 sn · takip 0. IG: ₺13.624 · CTR %1,76 · hook %25,9 · %25/%50 = 10,1/2,7 · 119 takip · ₺114,5/takip. Video 29 sn; 7,7-13,5 sn arası kitap türleri listesi.

### S1: "Bu video iyi gitti mi?"
> **Karışık:** Facebook'ta izletti, Instagram'da takip getirmedi (takipçi başı ₺114,49).
> Facebook'ta hook oranı %40,8: 100 kişiden 41'i ilk 3 saniyeyi izledi. Ama Instagram harcamasının %65'i gitti ve orada yalnız 119 takip geldi.
> Dikkat: Kapakta "1 alana 1 bedava" yazısı üstte, güvenli alanın içinde (üstten %14) kalıyor mu, kontrol et.
> [Bırakma yerini açıkla] [Always On için ders çıkar]

### Plan dışı takip: [Bırakma yerini açıkla]
> **7-14. saniyede:** izleyicinin dörtte üçü kitap listesinde bırakıyor.
> Kitap listesi teklifi geciktiriyor: Hoca LGS, YKS, konu anlatımı, soru bankası diye sayarken (7,7. sn) hikâye duruyor. Muhtemel sebep bu, kanıtlayamam.
> *Neden?* Hook (0-3,9 sn) enerjikti, o yüzden izleyen çoktu. Asıl teklif turuncu çerçevede 13,5. saniyede geliyor, yani izleyici çıktıktan sonra. Facebook'ta ortalama izleme 4 sn, bu tahminle uyumlu. Testle doğrulanır.
> [Always On için ders çıkar] [Listesiz yeni akış yaz]

### S2: "Bir sonraki videoda tek bir şeyi değiştirsem ne olmalı?"
> **Listeyi kes:** asıl teklifi 7. saniyeden önce söyle.
> Tek değişiklik bu, gerisi aynı kalsın (aynı Hoca, aynı hook). Yeni versiyonda %50 izlenme oranına bak: bu videoda %5'ti. Karar için ₺300 harcamayı bekle.
> Dikkat: Takip sebebi yok. Always On'a çıkacaksa sona gerçekten süren bir seri vaadi ekle (ör. Ayın Tavsiyesi); bu tek değişikliğe sayılmaz.
> *Neden?* Bu videoda izlenme %25'ten %50'ye 4'te 1'e düşüyor (%20,4 → %5), düşüş kitap listesinde (7-14. sn). Liste kalkarsa asıl teklif (13,5. sn) öne gelir. Sebep tahmin, kanıt değil; yeni versiyon bunu test eder. Eski kampanyayla kıyas sadece fikir verir.
> [Yeni akış brief yaz] [Takip cümlesine bak]

### Veriyle karşılaştırma (Claude)
| İddia | Veri | Sonuç |
|---|---|---|
| FB hook %40,8 | 40,8 | Doğru |
| IG harcama payı %65, 119 takip, ₺114,49 | FB payı %35 → IG %65; ₺13.624 / 119 = 114,5 | Doğru (takip başı IG harcamasıyla hesaplanmış) |
| %25 → %50: 20,4 → 5,0 ("dörtte üçü") | 20,4 → 5,0 | Doğru |
| Düşüş 7-14. sn | 29 sn videoda %25 = 7,25 sn, %50 = 14,5 sn | Doğru eşleme |
| Liste 7,7. sn'de, teklif çerçevesi 13,5. sn'de | İçerik kartı akışı | Doğru |
| FB ort. izleme 4 sn | 4,0 | Doğru |

**Değerlendirme**
- *Veriye dayanıyor mu?* Evet, rakamların hepsi doğru. Facebook ile Instagram'ı ayrı okuyor ve takip başını yalnız IG harcamasıyla hesaplıyor (Kasım kuralı). Bırakma noktasını yüzdeler arasındaki en büyük boşluktan buluyor ve akıştaki ana bağlıyor.
- *Somut adım veriyor mu?* Evet: tek değişiklik (listeyi kes, teklif 7. sn'den önce), sabitler, ölçüt (%50 izlenme, şu an %5) ve eşik (₺300).
- **Eksik:** S1, bu videonun en güçlü trafik metriğini (FB CTR %2,31; kampanyanın hedefi trafikti) anmıyor. "Karışık" yargısı takibe ağırlık veriyor.
- **Şüpheli:** S1'deki "Kapakta '1 alana 1 bedava' üstte" Dikkat'i içerik kartında yok; asistan görseli göremiyor. Kural "Dikkat yalnız gerçek sorun için" diyor.
- **Kural esnetmesi:** S2'de "sona seri vaadi ekle; bu tek değişikliğe sayılmaz" diyor. Takip vaadi ekleme kreatif bir değişiklik; kurallar yalnız kural ve teknik düzeltmeleri saymıyor. Bu, tek değişken ilkesini bozuyor.

---

## Özet (Codex için)
| | Hap Bilgi (Always On) | Büşra dikey (Kasım) |
|---|---|---|
| Rakamlar doğru mu | Evet | Evet |
| Yargı tutarlı mı | **Hayır**: "iyi gitti" ama tabanı yanlış kıyas | Kısmen: CTR'yi atlıyor |
| Tek, somut adım + ölçüt + eşik | Evet | Evet |
| Uydurma/şüpheli Dikkat | Hafif (kontrol önerisi) | Var (kapak yazısı konumu) |
| Kural ihlali | Yok | "Tek değişikliğe sayılmaz" esnetmesi |

Önerilen düzeltmeler (henüz uygulanmadı):
1. "Genel ortalama" yerine aynı set / aynı teklif ortalaması kullanılsın; farklı teklifli reklamlar tabana girmesin.
2. Kasım (trafik hedefli) videolarda yargı önce CTR + izlenmeyle verilsin, takip ikinci planda kalsın.
3. Görseli görmediği konularda (kapak yazısı konumu) Dikkat yazmasın; yalnız içerik kartında olan sorunlar.
4. Takip vaadi gibi kreatif eklemeler tek değişkene sayılsın, ayrı iterasyona bırakılsın.
5. Arayüz: "Neden?" ile SEÇENEK düğmeleri dikeyde çok yakın; düğmeler cevap akışı bitince yerleştiği için yanlış tıklamaya açık (test sırasında iki kez oldu).
