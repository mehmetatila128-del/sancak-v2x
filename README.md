# SANCAK-V2X

TEKNOFEST 2026 — 5G & Yapay Zeka ile Akıllı Yol Güvenliği

Takım: SANCAKTAR | Mehmet Atila + Alperen Çiçek
Ardahan Üniversitesi, Bilgisayar Mühendisliği

---

## Proje ne yapıyor?

Klasik MOBESE sistemi kamerayı 7/24 tam çözünürlükte çalıştırır, şebekeyi sürekli doldurur. Biz bunu tersine çevirdik.

Sistem normalde 480p düşük kalitede bekler. Kamera görüş alanına araç girince Turkcell QoD API'si devreye girer, bant genişliği anında yükseltilir, YOLOv8 analizi başlar. Araç geçince her şey normale döner.

Bunu TOGG ile birlikte düşündük çünkü Number Verification API sayesinde araç kimliği şebeke üzerinden doğrulanabiliyor — SMS gerekmeden.

## Sistemin adımları

1. **Bekleme:** Kamera 480p, şebeke tüketimi minimum
2. **Tetikleme:** Araç görüş alanına girer, Number Verification ile kimlik doğrulama
3. **Boost:** QoD API ile 4K/FHD'ye geçiş, düşük gecikme
4. **Analiz:** YOLOv8 ile plaka, hız, sürücü davranışı tespiti
5. **Bırakma:** Araç gidince QoD session kapatılır

## Yapay zeka modülleri

- Araç ve plaka tespiti (YOLOv8 + ALPR)
- Hız hesaplama — radar yok, optik akış + piksel/metre kalibrasyonu
- Sürücü analizi: telefon kullanımı, emniyet kemeri, uyku tespiti

## Kurulum

```bash
pip install -r requirements.txt
```

YOLOv8 modeli ilk çalıştırmada otomatik indirilir.

## Proje yapısı

```
sancak-v2x/
├── src/
│   ├── detector.py      # araç ve sürücü tespiti
│   ├── speed_calc.py    # optik akış ile hız hesaplama
│   └── qod_manager.py  # turkcell qod api
├── docs/
│   └── on_tasarim_raporu.odt
├── requirements.txt
└── README.md
```

## Diğer projelerim

| Proje | Konu |
|-------|------|
| [sancak-scan](https://github.com/mehmetatila128-del/sancak-scan) | web tabanlı port tarayıcı |
| sancak-genom | genomik varyant sınıflandırması (TEKNOFEST) |
| gok-sancak | otonom görsel seyrüsefer (TEKNOFEST Havacılık YZ) |

---

mehmetatila128@gmail.com
