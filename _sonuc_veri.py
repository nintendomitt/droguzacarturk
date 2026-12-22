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
    "aciklama": "Hastalarımızın cerrahi öncesi ve sonrası görünümleri.",
    "konu": "Bacakta lenfödem (alt ekstremite lenfödemi)",
    "vakalar": [
        {"ad": "Olgu 1 · Sol Bacakta Jinekolojik Kanser Ameliyatına ve Radyoterapiye Bağlı İleri Evre Lenfödem",
         "oncesi": {"src": "assets/sonuc/bacakta-lenfodem-tedavi-oncesi", "w": 500, "h": 1000,
                    "tarih": "23 Ocak 2023", "iso": "2023-01-23", "etiket": "Cerrahi öncesi",
                    "alt": "Jinekolojik kanser ameliyatı ve radyoterapi sonrası sol bacakta ileri evre lenfödem: dizden ayak bileğine belirgin şişlik ve deri kıvrımları — cerrahi öncesi görünüm"},
         "sonrasi": {"src": "assets/sonuc/bacakta-lenfodem-tedavi-sonrasi", "w": 500, "h": 1000,
                     "tarih": "28 Ekim 2024", "iso": "2024-10-28", "etiket": "Cerrahi sonrası",
                     "alt": "Bacakta lenfödem cerrahisi sonrası: bacak hacminde azalma ve belirginleşen diz ile baldır hatları"}},
        {"ad": "Olgu 2 · Sol Bacakta Primer Lenfödem",
         "oncesi": {"src": "assets/sonuc/bacakta-lenfodem-2-tedavi-oncesi", "w": 1000, "h": 1157,
                    "tarih": "5 Ekim 2026", "iso": "2026-10-05", "etiket": "Cerrahi öncesi",
                    "alt": "Sol bacakta primer lenfödem: diz altından ayak sırtına uzanan şişlik ve ayak bileğinde kıvrım — cerrahi öncesi, iki bacak önden"},
         "sonrasi": {"src": "assets/sonuc/bacakta-lenfodem-2-tedavi-sonrasi", "w": 1000, "h": 1157,
                     "tarih": "24 Kasım 2026", "iso": "2026-11-24", "etiket": "Cerrahi sonrası",
                     "alt": "Sol bacakta primer lenfödem, cerrahi sonrası: ayak bileği ve ayak sırtında şişliğin azalması — iki bacak önden"}},
    ],
}


SONUC_HIDRADENIT = {
    "yayinda": True,
    "baslik": "Hidradenit: cerrahi öncesi ve sonrası",
    "aciklama": "Hastalarımızın cerrahi öncesi ve sonrası görünümleri.",
    "konu": "Hidradenitis suppurativa",
    "vakalar": [
        {"ad": "Olgu 1 · Koltuk Altında İleri Evre Hidradenit",
         "islem": "Geniş Eksizyon ve Onarım",
         "oncesi": {"src": "assets/sonuc/koltuk-alti-hidradenit-tedavi-oncesi", "w": 600, "h": 800,
                    "tarih": "15 Ekim 2015", "iso": "2015-10-15", "etiket": "Cerrahi öncesi",
                    "alt": "Koltuk altında ileri evre hidradenit (koltuk altı çıbanı): şişlik, apse ve akıntılı kanallar — cerrahi öncesi görünüm"},
         "sonrasi": {"src": "assets/sonuc/koltuk-alti-hidradenit-tedavi-sonrasi", "w": 600, "h": 800,
                     "tarih": "29 Ekim 2016", "iso": "2016-10-29", "etiket": "Cerrahi sonrası",
                     "alt": "Koltuk altı hidradenit cerrahisi sonrası: hastalıklı bölgenin çıkarılıp onarıldığı, iyileşmiş koltuk altı"}},
        {"ad": "Olgu 2 · Sakral Bölgede Hidradenit Zemininde Gelişmiş Cilt Kanseri",
         "islem": "Eksizyon ve Bölgesel Doku ile Onarım",
         "oncesi": {"src": "assets/sonuc/sakral-hidradenit-kanser-b-oncesi", "w": 600, "h": 800,
                    "tarih": "7 Ocak 2008", "iso": "2008-01-07", "etiket": "Cerrahi öncesi",
                    "alt": "Sakral bölgede uzun süreli hidradenit zemininde gelişmiş cilt kanseri; ameliyat sınırları işaretlenmiş — cerrahi öncesi görünüm"},
         "sonrasi": {"src": "assets/sonuc/sakral-hidradenit-kanser-b-sonrasi", "w": 600, "h": 800,
                     "tarih": "7 Temmuz 2008", "iso": "2008-07-07", "etiket": "Cerrahi sonrası",
                     "alt": "Sakral bölgede eksizyon ve bölgesel doku ile onarım sonrası iyileşmiş bölge — cerrahi sonrası görünüm"}},
    ],
}
