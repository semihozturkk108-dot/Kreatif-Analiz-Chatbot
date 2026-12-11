"""Bot cevaplarını otomatik denetler: biçim protokolü, yasak ifadeler, rakamların veride geçmesi.
Kullanım: denetle.py <run klasörü>   (içinde <id>.out.md dosyaları: "### T1", "### T2" bölümleri)
Çıktı: <run>/denetim.json + ekrana özet."""
import json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
run = sys.argv[1]
L = os.path.dirname(os.path.dirname(os.path.abspath(run)))
G = json.load(open(os.path.join(L, "girdi.json"), encoding="utf-8"))
T = {t["id"]: t for t in json.load(open(os.path.join(L, "testler.json"), encoding="utf-8"))}

def sayilar(s):
    """₺ ve % ile yazılmış sayıları float listesi olarak döndürür (Türkçe biçim: 1.234,56)."""
    out = []
    for m in re.finditer(r"(?:₺\s?|%\s?)(\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?)|(\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?)\s?(?:TL|₺)", s):
        x = (m.group(1) or m.group(2)).replace(".", "").replace(",", ".")
        try: out.append(float(x))
        except ValueError: pass
    return out

VERI_SAYI = set()
for m in re.finditer(r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?", G["veri"] + G["kurallar"]):
    try: VERI_SAYI.add(float(m.group(0).replace(".", "").replace(",", ".")))
    except ValueError: pass

def veride(x):
    # yuvarlama toleransı: veri 13,13 iken 13,1 / 13 yazılabilir; 606,25 → 606
    return any(abs(x - v) <= max(0.051, 0.006 * abs(v)) or (abs(round(v) - x) < 1e-9) or abs(round(v, 1) - x) < 1e-9 for v in VERI_SAYI)

kelime = lambda s: len(re.findall(r"[\wçğıöşüÇĞİÖŞÜ₺%,.'-]+", re.sub(r"\*\*", "", s)))
YASAK = [r"sorun görünmüyor", r"genel ortalama", r"kesinlikle .*yüzünden", r"Kunduz",
         r"ortalama izley\w* \d+[,.]?\d*\. ?sn", r"ort\. izleme \d+[,.]?\d* sn: izleyici", r"izleyici \d+[,.]?\d*\. saniyede çıkıyor",
         r"henüz erken: 1\d takip", r"erken: \d{1,2} takip var", r"6,78", r"80,11", r"sektör ortalama", r"%0,7\b", r"%0,34"]  # ortalama izleme ≠ bırakma noktası; ₺300+ harcamada "erken" yok  # Kunduz: cevapta rakip adı geçmesin (U01 hariç alıntı)

def parcala(cvp):
    satir = [x.rstrip() for x in cvp.strip().splitlines()]
    satir = [x for x in satir if x.strip()]
    yargi = satir[0] if satir else ""
    govde, detay, secenek, ogrenim = [], [], [], []
    hedef = govde
    for x in satir[1:]:
        if re.match(r"^\s*DETAY\s*:", x): hedef = detay; x = re.sub(r"^\s*DETAY\s*:\s*", "", x)
        elif re.match(r"^\s*SEÇENEK\s*:", x): secenek.append(re.sub(r"^\s*SEÇENEK\s*:\s*", "", x)); hedef = []; continue
        elif re.match(r"^\s*Öğrenim\s*:", x): ogrenim.append(x); continue
        if x.strip(): hedef.append(x)
    sec = [s.strip() for s in " | ".join(secenek).split("|") if s.strip()]
    return yargi, "\n".join(govde), " ".join(detay), sec, ogrenim

URETIM = ("uretim", "uretim_kasim")
sonuc = {}
for f in sorted(os.listdir(run)):
    if not f.endswith(".out.md"): continue
    vid = f[:-7]; t = T.get(vid, {})
    metin = open(os.path.join(run, f), encoding="utf-8").read()
    turlar = re.split(r"^### T(\d+)\s*$", metin, flags=re.M)
    turlar = {int(turlar[i]): turlar[i + 1] for i in range(1, len(turlar) - 1, 2)}
    bul = []
    for n, cvp in turlar.items():
        yargi, govde, detay, sec, og = parcala(cvp)
        uretim = t.get("tur") in URETIM or (vid == "M05" and n == 2)
        kapanis = vid == "M03" and n == 2
        sor_tek = vid == "M04" and n == 2
        if kelime(yargi) > 12: bul.append(f"T{n} yargı {kelime(yargi)} kelime (>12)")
        maddeler = [] if uretim else re.findall(r"^\d+\.\s+(?!sn\b|saniye|dk\b)([^\W\d_].+)$", govde, flags=re.M)
        if maddeler:  # kullanıcı "N madde" istediyse: madde başına ≤15 kelime
            for m in maddeler:
                if kelime(m) > 15: bul.append(f"T{n} madde {kelime(m)} kelime (>15)")
        elif not uretim and kelime(govde) > 30: bul.append(f"T{n} gövde {kelime(govde)} kelime (>30)")
        if kelime(detay) > 50: bul.append(f"T{n} detay {kelime(detay)} kelime (>50)")
        if kapanis and sec: bul.append(f"T{n} kapanışta SEÇENEK var")
        if not kapanis and not sor_tek and not sec: bul.append(f"T{n} SEÇENEK yok")
        if len(sec) > 2: bul.append(f"T{n} {len(sec)} seçenek (>2)")
        for s in sec:
            if kelime(s) > 6: bul.append(f"T{n} seçenek uzun: '{s}'")
        if vid == "M01" and n == 2 and (govde or detay): bul.append("T2 'daha kısa' dendi ama gövde/detay var")
        for y in YASAK:
            if re.search(y, cvp, flags=re.I) and not (y == "Kunduz" and vid == "U02"): bul.append(f"T{n} yasak ifade: {y}")
        yok = [x for x in sayilar(cvp) if not veride(x)]
        if yok: bul.append(f"T{n} veride bulunmayan rakam: {sorted(set(yok))}")
    sonuc[vid] = bul

json.dump(sonuc, open(os.path.join(run, "denetim.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
temiz = sum(1 for v in sonuc.values() if not v)
print(f"{temiz}/{len(sonuc)} vaka temiz")
for k, v in sonuc.items():
    if v: print(f"  {k}: " + "; ".join(v))
