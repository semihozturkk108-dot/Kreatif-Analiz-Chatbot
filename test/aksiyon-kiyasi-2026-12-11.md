# Always On: aksiyon kıyası ve hipotezler (2026-12-11)

Kaynak: Meta API (salt okuma), `trafik_always_on.py` → `onsite_conversion.post_save`, `post` (paylaşım), `comment`, `post_reaction`, `instagram_profile_follow`, `instagram_profile_visits`, `reach`. Panoda: Aksiyon sütun grubu ve bot için AKSİYON KIYASI satırı (kodla hesaplanıyor).

## Yöntem
- **Payda erişim.** Oranlar 1.000 erişim başına verilir (Instagram'ın kullandığı payda; gösterim frekansı şişirmesin). Erişimi 3.000'in altındaki reklam yorumlanmaz.
- **Taban kitleye göre ayrı.** Kitle (LGS / YKS) başına ortanca alınır. LGS ve YKS'nin aksiyon düzeyi çok farklı: ortak taban kullanılırsa her LGS videosu "yüksek", her YKS videosu "düşük" görünür.
- **Etiket eşikleri.**
  - "Belirgin yüksek" = tabanın 2 katı ve üstü, gerçek sayı en az 5.
  - "Düşük" = tabanın yarısı ve altı, tabana göre beklenen sayı en az 5.

## Tablo (1.000 erişim başına; ziyaretten takibe = takip / IG profil ziyareti)

| Reklam | Kitle | Erişim | Takip | Kaydetme | Paylaşım | Yorum | Ziyaretten takibe |
|---|---|---|---|---|---|---|---|
| Hap Bilgi 21 Aralık | LGS | 23.653 | 9,4 | 2,8 | 3,3 | 0 | %37,5 |
| WP Kanal - Üveys | LGS | 18.045 | **27,9** | 1,9 | 1,3 | **3,3** | %36,8 |
| Mustafa Kemal | LGS | 9.185 | 4,7 | 1,9 | 2,6 | **2,3** | %15,9 |
| 1120 Çalışma Kartları | LGS | 3.770 | 8,5 | 2,9 | 2,1 | 0 | %26,7 |
| kitap okumanın neresinde | LGS* | 11.840 | 0,8↓ | 0,5↓ | 0,5↓ | 0 | %12,2↓ |
| bahaneleri sıralıyoruz | YKS | 31.148 | 0,1↓ | 0,1↓ | 0,2 | 0,1 | **%0,1↓** |
| Tüm konulara çalışmak… (görsel) | YKS | 20.740 | 1,1 | **0,8** | 0,4 | 0 | **%4,8** |
| Röportaj - Zeynep | YKS | 12.871 | 1,1 | 0,5 | **0,8** | 0 | %3,2 |
| Denemede soruyu görüyorsun (görsel) | YKS | 3.372 | 0,3 | 0 | 0 | 0 | %1,6 |

- **LGS tabanı:** takip 8,5 · kaydetme 1,9 · paylaşım 2,1 · ziyaretten takibe %26,7.
- **YKS tabanı:** takip 0,7 · kaydetme 0,3 · paylaşım 0,3 · ziyaretten takibe %2,4.

\* "kitap okumanın neresinde" Meta'da "İşler Cepte - LGS - 04.12" setinde, o yüzden kitlesi LGS çıkıyor. İçerik YKS'ye daha yakın olabilir; doğrulanması gerekiyor.

## Hipotezler (test edilecek; kesin değil)
1. **Vaat ile profil uyumsuzluğu (bahaneleri).** 2.625 profil ziyareti var (kampanyanın en yükseği) ama yalnız 3 takip geldi. Video merak uyandırıyor, profil karşılamıyor. Muhtemel neden: izleyici videodaki kişiye ya da eğlenceye bağlandı, profilde ise ders/marka içeriği buldu. CTR yüksekliği (%6,77) burada yanıltıcı.
2. **Takip etmeden alınamayan değer (WP Kanal).** Takip, LGS tabanının 3 katı. Teklif (ücretsiz not kanalı) profile gitmeden alınamıyor. Yorum da yüksek: muhtemelen "link?" ya da "nasıl katılırım?" soruları (yorum içeriği elimizde yok).
3. **Sosyal para ve pratik değer (Hap Bilgi, Mustafa Kemal).** "LGS'de çıkar" bilgisi ve "asıl adı neydi" sorusu gibi, gönderenin arkadaşına "bak bunu bil" diyebileceği içeriklerde paylaşım tabanın üstünde. Mustafa Kemal'de yorum yüksek: soru formatı izleyiciye söyleyecek bir şey bırakıyor (cevabı yazmak).
4. **Kaydetme = sonra dönülecek bilgi.** YKS'de kaydetmesi en yüksek olan "Tüm konulara çalışmak zorunda değilsin!" görseli: strateji ya da liste tipi bilgi. Hap Bilgi de LGS'de kaydetmede önde.
5. **Kitle etkisi büyük.** YKS'nin aksiyon düzeyi LGS'nin onda biri civarında. Kıyas yalnız kitle içinde anlamlı.

## Sezgi soruları (bot ve ekip için)
Araştırma ve kaynaklar: [[aksiyon-nedenleri-arastirma]] (`bilgi\aksiyon-nedenleri-arastirma.md`). Kısa liste:
- Hangi arkadaşına, hangi cümleyle gönderir?
- Sınavdan önceki gece buna geri döner mi?
- "Bunun devamı var mı?" der mi?
- Profile gelen kişi aynı türden içerik görecek mi?
- İzleyici kime bağlanıyor?
- Teklif takip etmeden alınabiliyor mu?

## Sınırlar
- Veri 9 günlük.
- Yorum içerikleri elimizde yok.
- Reklam teslimini kampanya hedefi belirler; aksiyonlar organik sinyaldir.
- Eğitim nişi için güvenilir bir dış benchmark yok.
