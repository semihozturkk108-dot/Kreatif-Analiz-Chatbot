# Kreatif asistanı: optimizasyon turu (11 Aralık 2026)

## Yöntem
- **Test düzeneği (`test/botlab/`):** panonun gerçek kodu Node'da çalıştırılır. Botun modele göndereceği mesaj birebir üretilir: kurallar, VERİ ve seçili reklam notu (`prompt.js`, `vakalar.js`).
- **30 vaka (`testler.json`):** yargı, Kasım yargısı, bırakma noktası, tek değişiklik, kıyas, kartı olmayan reklam, üretim, genel soru, terim, çok turlu sohbet, veri dışı istek ve platform farkı. Her vakanın beklenen cevabı yazılıdır.
- **Bot vekilleri:** cevapları ayrı modeller üretti. Her vekil yalnız mesajı gördü, beklenen cevaplara erişimi yoktu.
- **Otomatik denetim (`denetle.py`):** biçim sınırlarını (yargı ≤12, gövde ≤30, detay ≤50 kelime, seçenekler) ve yasak ifadeleri kontrol eder. Cevaptaki her ₺ ve % rakamının veride bulunduğunu da doğrular.
- **Elle kontrol:** her tur sonunda cevaplar tek tek beklenenle karşılaştırıldı.

## Turlar
| Tur | Denetimden temiz geçen | Bulunan ana hatalar |
|---|---|---|
| r0 | 20/30 (yeni denetimle) | Ortalama izleme süresini bırakma anı sanma (7 vaka). ₺300+ harcayan reklama "erken" deme (2). Kendi hesapladığı "LGS genel" ortalaması. 3 maddelik cevapta taşma. |
| r1 | 28/30 | Birleşik grup satırındaki karışık ortalamayı (LGS ₺6,78) kullanma. "evet" denince listedeki son seçeneği yapma. Etkileşim kampanyasının hook oranını yargıya koyma. |
| r2 | 23/24 (değişenler) | Bir yargı satırı 1 kelime uzun. |

Tabloda r0 satırı, düzeltmeden önceki cevapların sonradan sertleştirilmiş denetimle yeniden ölçülmesidir. İlk denetimle 28/30 temiz geçmişti.

## Yapılan değişiklikler
1. **Bırakma noktası artık kodla hesaplanıyor:** Always On reklamlarına %25, %50 ve %75 izlenme verisi eklendi. Her basamaktaki kayıp oranı hesaplanır. Video içindeki en büyük kayıp, saniyeye ve kart akışına eşlenir. Kapanıştaki doğal kayıp ayrı gösterilir.
2. **"Erken" kuralı:** yalnız harcama ₺300'ün altındaysa geçerli. Daha fazla harcayıp az takip getiren reklam artık "pahalı" diye yargılanıyor.
3. **Ortalamayı bot hesaplamıyor:** kıyaslar yalnız KIYAS TABANI'ndan yapılıyor. Birleşik grup satırı yargıda kullanılmıyor.
4. **İzlenme oranları ve uzunluk:** %25-%100 oranları yalnız benzer uzunluktaki videolar arasında kıyaslanıyor. Hook oranı ve CTR uzunluktan bağımsız olduğu için her zaman kıyaslanabiliyor.
5. **Kasım arşivi:** etkileşim kampanyasından gelen platform rakamları yargı satırına konmuyor.
6. **Sohbet:** "evet" denince ilk seçenek yapılıyor. "N madde" istenince tam N madde yazılıyor, madde başına en fazla 15 kelime.

## Sınırlar
Vekiller canlı botla aynı model değil. Asıl ölçüt panodaki canlı testtir.
