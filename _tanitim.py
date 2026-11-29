# -*- coding: utf-8 -*-
"""
Tanitim (karsilama) videolari — ana sayfa + lenfodem, mikrotia, hidradenit.

Dosyalar assets/video/ altinda, sitede barindirilir (YouTube degil):
  <anahtar>-<dil>-1080.mp4   masaustu (H.264, CRF 23, faststart)
  <anahtar>-<dil>-720.mp4    mobil (genislik <= 900 px)
  <anahtar>-<dil>.webp       kapak (poster)

Neden kendi sunucumuzda: YouTube oynaticisi sayfaya ~1 MB betik ve ucuncu taraf
cerez getirir; burada sayfa yuklenirken yalnizca ~15 KB'lik kapak iner, video
gorunur alana girince ve sayfa yuklendikten sonra baslar (assets/tanitim.js).

YENI DIL EKLEMEK (altyazili surumler gelince):
  1) Ham dosyayi kodla:
     ffmpeg -i GIRDI.mp4 -c:v libx264 -preset slow -crf 23 -profile:v high -pix_fmt yuv420p \
            -c:a aac -b:a 128k -movflags +faststart assets/video/<anahtar>-<dil>-1080.mp4
     ffmpeg -i GIRDI.mp4 -vf scale=-2:720 -c:v libx264 -preset slow -crf 23 -profile:v high \
            -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart assets/video/<anahtar>-<dil>-720.mp4
     kapak: 1. saniyeden kare -> 1280 px webp
  2) Asagidaki "diller" sozlugune dili ve basligi ekle.
  3) python3 _build.py && python3 _build_blog.py ; ana sayfa icin index.html'deki
     data-langs listesine dili ekle.
Bir dilde video yoksa o dilin sayfasinda video bolumu hic cikmaz.
"""

YUKLEME = "2026-11-28"

TANITIM = {
 "home": {"sure": 61, "diller": {
   "tr": ("Doç. Dr. Tahsin Oğuz Acartürk — tanışma",
          "Doç. Dr. Tahsin Oğuz Acartürk; mikrocerrahi ve onarım cerrahisi alanındaki çalışmalarını ve hastalarına yaklaşımını anlatıyor."),
 }},
 "lenfodem": {"sure": 72, "diller": {
   "tr": ("Lenfödem tedavi seçenekleri — Doç. Dr. Tahsin Oğuz Acartürk",
          "Lenfödemde bası tedavisi, lenf drenajı ve uygun hastalarda LVA, lenf nodu nakli ve lenf koruyucu liposuction ile cerrahi seçenekler."),
 }},
 "mikrotia": {"sure": 55, "diller": {
   "tr": ("Mikrotia kulak onarımı — Doç. Dr. Tahsin Oğuz Acartürk",
          "Doğuştan küçük veya gelişmemiş kulakta, çocuğun kendi kaburga kıkırdağıyla iki aşamada yapılan kulak onarımı."),
 }},
 "hidradenit": {"sure": 71, "diller": {
   "tr": ("Hidradenitis suppurativa ve onarım cerrahisi — Doç. Dr. Tahsin Oğuz Acartürk",
          "Tekrarlayan, ağrılı ve akıntılı şişliklerle seyreden hidradenitis suppurativada tedavi yaklaşımı ve onarım cerrahisi."),
 }},
}

# Ses acma dugmesi metni
SES = {"tr": "Sesi aç", "en": "Unmute", "de": "Ton an", "ru": "Включить звук", "ar": "تشغيل الصوت"}
BASE = "https://www.droguzacarturk.com"


def var_mi(key, lg):
    return key in TANITIM and lg in TANITIM[key]["diller"]


def html(key, lg, onek="/"):
    """Sayfaya konacak video blogu. Dilde surum yoksa bos dize."""
    if not var_mi(key, lg):
        return ""
    baslik = TANITIM[key]["diller"][lg][0].replace('"', "&quot;")
    v = f"{onek}assets/video/{key}-{lg}"
    return (f'<figure class="tv" data-key="{key}">'
            f'<video class="tv-v" muted playsinline preload="none" poster="{v}.webp" '
            f'data-src-hd="{v}-1080.mp4" data-src-sd="{v}-720.mp4" aria-label="{baslik}" '
            f'width="1920" height="1080"></video>'
            f'<button type="button" class="tv-ses" hidden>{SES.get(lg, SES["tr"])}</button>'
            f'</figure>')


def iso(sec):
    m, s = divmod(int(sec), 60)
    return f"PT{m}M{s}S" if m else f"PT{s}S"


def ld(key, lg):
    """VideoObject (Google video sonuclari icin)."""
    if not var_mi(key, lg):
        return None
    t, d = TANITIM[key]["diller"][lg]
    v = f"{BASE}/assets/video/{key}-{lg}"
    return {"@type": "VideoObject", "name": t, "description": d,
            "thumbnailUrl": [v + ".webp"], "uploadDate": YUKLEME,
            "duration": iso(TANITIM[key]["sure"]), "contentUrl": v + "-1080.mp4",
            "inLanguage": lg, "author": {"@id": BASE + "/#physician"}}
