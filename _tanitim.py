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
   "en": ('Assoc. Prof. Dr. Tahsin Oğuz Acartürk — introduction', 'Assoc. Prof. Dr. Tahsin Oğuz Acartürk describes his work in microsurgery and reconstructive surgery and his approach to patients.'),
   "de": ('Doz. Dr. Tahsin Oğuz Acartürk — Vorstellung', 'Doz. Dr. Tahsin Oğuz Acartürk stellt seine Arbeit in Mikrochirurgie und rekonstruktiver Chirurgie und seinen Umgang mit Patienten vor.'),
   "ru": ('Доц. д-р Тахсин Огуз Аджартюрк — знакомство', 'Доц. д-р Тахсин Огуз Аджартюрк рассказывает о своей работе в микрохирургии и реконструктивной хирургии и о подходе к пациентам.'),
   "ar": ('أ.م.د. طحسين أوغوز أجارتورك — تعريف', 'يتحدث أ.م.د. طحسين أوغوز أجارتورك عن عمله في الجراحة المجهرية والجراحة الترميمية وعن نهجه مع المرضى.'),
 }},
 "lenfodem": {"sure": 72, "diller": {
   "tr": ("Lenfödem tedavi seçenekleri — Doç. Dr. Tahsin Oğuz Acartürk",
          "Lenfödemde bası tedavisi, lenf drenajı ve uygun hastalarda LVA, lenf nodu nakli ve lenf koruyucu liposuction ile cerrahi seçenekler."),
   "en": ('Lymphedema treatment options — Assoc. Prof. Dr. Tahsin Oğuz Acartürk', 'Compression therapy and lymphatic drainage in lymphedema, and surgical options in suitable patients: LVA, lymph node transfer and lymph-sparing liposuction.'),
   "de": ('Behandlungsmöglichkeiten beim Lymphödem — Doz. Dr. Tahsin Oğuz Acartürk', 'Kompressionstherapie und Lymphdrainage beim Lymphödem sowie chirurgische Optionen bei geeigneten Patienten: LVA, Lymphknotentransfer und lymphschonende Liposuktion.'),
   "ru": ('Варианты лечения лимфедемы — доц. д-р Тахсин Огуз Аджартюрк', 'Компрессионная терапия и лимфодренаж при лимфедеме, а также хирургические варианты у подходящих пациентов: ЛВА, пересадка лимфоузлов и лимфосберегающая липосакция.'),
   "ar": ('خيارات علاج الوذمة اللمفية — أ.م.د. طحسين أوغوز أجارتورك', 'العلاج بالضغط والتصريف اللمفي في الوذمة اللمفية، والخيارات الجراحية للمرضى المناسبين: المفاغرة اللمفاوية الوريدية ونقل العقد اللمفية وشفط الدهون الحافظ للأوعية اللمفية.'),
 }},
 "mikrotia": {"sure": 55, "diller": {
   "tr": ("Mikrotia kulak onarımı — Doç. Dr. Tahsin Oğuz Acartürk",
          "Doğuştan küçük veya gelişmemiş kulakta, çocuğun kendi kaburga kıkırdağıyla iki aşamada yapılan kulak onarımı."),
   "en": ('Microtia ear reconstruction — Assoc. Prof. Dr. Tahsin Oğuz Acartürk', "Two-stage reconstruction of a small or underdeveloped ear using the child's own rib cartilage."),
   "de": ('Ohrrekonstruktion bei Mikrotie — Doz. Dr. Tahsin Oğuz Acartürk', 'Zweizeitige Rekonstruktion eines kleinen oder unterentwickelten Ohrs mit dem eigenen Rippenknorpel des Kindes.'),
   "ru": ('Реконструкция уха при микротии — доц. д-р Тахсин Огуз Аджартюрк', 'Двухэтапная реконструкция маленького или недоразвитого уха с использованием собственного рёберного хряща ребёнка.'),
   "ar": ('ترميم الأذن في صغر الأذن — أ.م.د. طحسين أوغوز أجارتورك', 'ترميم الأذن الصغيرة أو غير المكتملة النمو على مرحلتين باستخدام غضروف الضلع الخاص بالطفل.'),
 }},
 "hidradenit": {"sure": 71, "diller": {
   "tr": ("Hidradenitis suppurativa ve onarım cerrahisi — Doç. Dr. Tahsin Oğuz Acartürk",
          "Tekrarlayan, ağrılı ve akıntılı şişliklerle seyreden hidradenitis suppurativada tedavi yaklaşımı ve onarım cerrahisi."),
   "en": ('Hidradenitis suppurativa and reconstructive surgery — Assoc. Prof. Dr. Tahsin Oğuz Acartürk', 'Treatment approach and reconstructive surgery in hidradenitis suppurativa with recurrent, painful and draining lesions.'),
   "de": ('Hidradenitis suppurativa und rekonstruktive Chirurgie — Doz. Dr. Tahsin Oğuz Acartürk', 'Behandlungsansatz und rekonstruktive Chirurgie bei Hidradenitis suppurativa mit wiederkehrenden, schmerzhaften und nässenden Herden.'),
   "ru": ('Гнойный гидраденит и реконструктивная хирургия — доц. д-р Тахсин Огуз Аджартюрк', 'Подход к лечению и реконструктивная хирургия при гнойном гидрадените с рецидивирующими, болезненными и мокнущими очагами.'),
   "ar": ('التهاب الغدد العرقية القيحي والجراحة الترميمية — أ.م.د. طحسين أوغوز أجارتورك', 'نهج العلاج والجراحة الترميمية في التهاب الغدد العرقية القيحي ذي التورمات المتكررة المؤلمة والمفرزة.'),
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
