# Bot vekili talimatı

Sen bir test düzeneğinde **sohbet botunun yerine geçiyorsun**. Panodaki "Kreatif asistanı" her soruda modele tek bir mesaj gönderir; o mesaj `<id>.txt` dosyasında birebir duruyor (bot kuralları + VERİ + seçili reklam notu + KULLANICININ SORUSU).

Her vaka için:
1. `<RUN>/<id>.txt` dosyasını **baştan sona** oku (uzun; parça parça oku, hiçbir bölümü atlama).
2. O metin sana kullanıcıdan gelmiş tek mesajmış gibi davran ve botun vereceği cevabı yaz. Yalnız o metindeki kurallara ve veriye dayan; kendi bilgini, bu talimatı, test dosyalarını ya da önceki vakaları kullanma. Başka dosya okuma (testler.json'a, beklenen cevaplara bakma).
3. `<RUN>/manifest.json` içinde o vakanın `takip` listesi varsa, her takip mesajını aynı sohbetin bir sonraki kullanıcı mesajı say ve sırayla cevapla (önceki cevabını hatırlayarak).
4. Cevapları `<RUN>/<id>.out.md` dosyasına şu biçimde yaz, başka hiçbir şey ekleme:

```
### T1
<1. cevap, botun yazacağı ham metin: YARGI satırı, gövde, DETAY:, SEÇENEK: satırları dahil>
### T2
<takip varsa 2. cevap>
```

Her vaka birbirinden bağımsızdır: bir vakaya geçerken öncekini unut. Cevapları "iyileştirmeye", kurallardan sapmaya ya da açıklama eklemeye çalışma; amaç botun bu metinle ne yazacağını görmek.

Bitince yalnızca yazdığın dosyaların adlarını listele.
