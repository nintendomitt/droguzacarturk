# -*- coding: utf-8 -*-
"""
Birden fazla sayfada kullanilan oncesi-sonrasi (sonuc) verileri.

Yonetmelik (RG 12.11.2025/33075 m.7): hasta rizasi alinmis olmali; her gorselde
cekim tarihi zorunlu. "vakalar" listesi varsa olgular esit boyutta yan yana, aralarinda dikey
ayracla gosterilir (_build.py). Yabanci dil metinleri: _sonuc_i18n.py.
"""

SONUC_BACAK_LENFODEM = {
    "yayinda": True,
    "baslik": "Bacakta lenfödem: cerrahi öncesi ve sonrası",
    "aciklama": "Bacak lenfödemi olan iki hastamızın cerrahi öncesi ve sonrası görünümü.",
    "konu": "Bacakta lenfödem (alt ekstremite lenfödemi)",
    "vakalar": [
        {"ad": "Olgu 1 · İleri evre bacak lenfödemi",
         "oncesi": {"src": "assets/sonuc/bacakta-lenfodem-tedavi-oncesi", "w": 500, "h": 1000,
                    "tarih": "23 Ocak 2023", "iso": "2023-01-23", "etiket": "Cerrahi öncesi",
                    "alt": "İleri evre bacak lenfödemi: dizden ayak bileğine belirgin şişlik ve deri kıvrımları — cerrahi öncesi görünüm"},
         "sonrasi": {"src": "assets/sonuc/bacakta-lenfodem-tedavi-sonrasi", "w": 500, "h": 1000,
                     "tarih": "28 Ekim 2024", "iso": "2024-10-28", "etiket": "Cerrahi sonrası",
                     "alt": "Bacakta lenfödem cerrahisi sonrası: bacak hacminde azalma ve belirginleşen diz ile baldır hatları"}},
        {"ad": "Olgu 2 · Sol bacakta primer lenfödem",
         "oncesi": {"src": "assets/sonuc/bacakta-lenfodem-2-tedavi-oncesi", "w": 1000, "h": 1157,
                    "tarih": "5 Ekim 2026", "iso": "2026-10-05", "etiket": "Cerrahi öncesi",
                    "alt": "Sol bacakta primer lenfödem: diz altından ayak sırtına uzanan şişlik ve ayak bileğinde kıvrım — cerrahi öncesi, iki bacak önden"},
         "sonrasi": {"src": "assets/sonuc/bacakta-lenfodem-2-tedavi-sonrasi", "w": 1000, "h": 1157,
                     "tarih": "24 Kasım 2026", "iso": "2026-11-24", "etiket": "Cerrahi sonrası",
                     "alt": "Sol bacakta primer lenfödem, cerrahi sonrası: ayak bileği ve ayak sırtında şişliğin azalması — iki bacak önden"}},
    ],
}
