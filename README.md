# Kreatif Analiz Chatbot

İşler Cepte "Trafik Kampanyası - Always On" için, Meta reklam yöneticisi düzeninde bir kreatif performans panosu ve bir kreatif asistanı (sohbet botu).

## Dosyalar

| Dosya | Ne yapar |
|---|---|
| `index.html` | Pano: Kampanyalar / Reklam setleri / Reklamlar / Kasım arşivi sekmeleri, reklam kartları, asistan arayüzü ve cevap biçimi (yargı satırı, kapalı "Neden?" detayı, seçenek düğmeleri). Her reklamın ayrı sohbeti var (`baglam()`). |
| `bot.js` | Asistanın kuralları (sistem metni): cevap biçimi, veriyle çalışma, kreatif üretim, iterasyon, Kasım arşivi okuma kuralları, ekip defteri. |
| `data.js` | Always On reklamlarının Meta metrikleri (ömür boyu), reklam metinleri, gömülü görseller ve video içerik kartları (`window.TRAFIK`). |
| `kasim.js` | Kasım 2026 LGS kampanya videoları: platform kırılımı (Facebook / Instagram), koştuğu kampanyalar, içerik kartları (`window.KASIM`). |
| `v/` | Reklam videoları (mp4) ve kapakları (jpg). |

## Çalıştırma

Statik bir sayfa; herhangi bir statik sunucu yeter:

```
python -m http.server 8765
```

**Not:** Asistan, model çağrısı (`B.sample`) ve ortak "Öğrenme defteri" (`D.db`) için Claude artifact ortamını kullanır. Bu ortamın dışında (yerel sunucu, GitHub Pages) tablo, kartlar ve videolar çalışır; sohbet cevap vermez.

## Veri

Meta Graph API'den salt okunur çekildi. İzlenme oranları gösterim başına hesaplanır (Meta'da 12 sn'den kısa videolarda %25 izlenme sayısı 3 sn izlenmeyi geçebilir). Instagram takipçi başı maliyet yalnız Instagram harcamasıyla hesaplanır.
