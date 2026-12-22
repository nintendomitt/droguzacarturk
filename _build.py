#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cok dilli hizmet sayfasi ureticisi.

  Turkce icerik : _pages_micro.py / _pages_estetik.py
  Ceviriler     : _trans/<dil>.py  ->  T = {"<key>": {...cevrilmis alanlar...}}
  Arayuz metni  : _ui.py

Kullanim:  python3 _build.py

Turkce sayfalar kok dizine, cevirilenler /en/, /de/, /ru/, /ar/ altina yazilir.
Cevirisi olmayan sayfa o dilde uretilmez ve hreflang'e eklenmez.
Elle HTML duzenlemeyin; bu betigi calistirin.
"""
import json, os, html, importlib.util
from _pages import PAGES, SITE, EXTRA_REFS
from _ui import UI, LANGS, LANGNAME, RTL, LOCALE, DATE_TR
from _sonuc_i18n import yerel as sonuc_yerel, UI as SONUC_UI
import _tanitim
import _kisa_cevap
import _ana_dil, _de_patient
# Anasayfasi ayri adreste statik uretilen diller (/de/). Digerleri / adresine yonlenir.
ANA_DIL = ("de",)
from _baslik import bb, bb_html
from _videos import PAGE_VIDEOS, VIDEOS, REELS, CHANNEL, INSTAGRAM, card as video_card, video_ld


def _dikey(v):
    return v in REELS or VIDEOS[v][3]

WA = "https://wa.me/905449714801"
BASE = SITE["base"]
FIELDS = ("title", "ogtitle", "desc", "crumb", "h1", "lead", "eyebrow", "watopic",
          "about", "card", "cardsub", "authority", "creds", "keyfacts", "sections",
          "faqs", "ctah", "ctap", "procedure")
# ---- MENU: TEK KAYNAK ----
# Hizmet sayfalari (_build.py) ve blog (_build_blog.py) menuyu buradan uretir.
# Sira ve uyelik anasayfa (index.html) menusuyle AYNI olmali — index.html elle
# bakimda. Burasi farkli kalirsa her gunluk otomatik derleme tum sayfalarin
# menusunu eski haline dondurur (Eylul 2026'da 197 sayfada yasandi).
# Sayfasi henuz uretilmeyen anahtarlar sessizce atlanir; sayfa eklendiginde
# menuye kendiliginden girer.
NAV_LENFODEM = ("lenfodem", "lipodem")
NAV_ONARIM = ("mikrotia", "yanik", "hidradenit", "norofibromatozis", "bas-boyun", "yuz-kiriklari",
              "meme-rek", "yuz-felci", "alt-ekstremite", "el-cerrahisi")
NAV_ESTETIK = ("meme-estetigi", "karin-germe", "liposuction", "kol-uyluk-germe", "jinekomasti",
               "rinoplasti", "yuz-germe", "goz-kapagi", "lip-lift", "yag-enjeksiyonu")

_AVAIL = {}

# Henuz cevrilmemis sayfalar icin yabanci dil menu/kart etiketi (sayfa Turkce acilir).
NAV_FALLBACK = {
 "en": {"yuz-kiriklari": ("Facial fractures and jaw surgery", "Repair of jaw, cheekbone, nose and orbital fractures (page in Turkish)"),
        "alt-ekstremite": ("Lower extremity reconstruction", "Flap and microsurgical repair of leg and foot wounds (page in Turkish)")},
 "de": {"yuz-kiriklari": ("Gesichtsfrakturen und Kieferchirurgie", "Versorgung von Kiefer-, Jochbein-, Nasen- und Orbitafrakturen (Seite auf Türkisch)"),
        "alt-ekstremite": ("Rekonstruktion der unteren Extremität", "Lappen- und mikrochirurgische Versorgung von Bein- und Fußwunden (Seite auf Türkisch)")},
 "ru": {"yuz-kiriklari": ("Переломы лица и челюстно-лицевая хирургия", "Лечение переломов челюсти, скуловой кости, носа и орбиты (страница на турецком)"),
        "alt-ekstremite": ("Реконструкция нижних конечностей", "Лоскутное и микрохирургическое закрытие ран голени и стопы (страница на турецком)")},
 "ar": {"yuz-kiriklari": ("كسور الوجه وجراحة الفك", "علاج كسور الفك وعظم الوجنة والأنف والحجاج (الصفحة بالتركية)"),
        "alt-ekstremite": ("ترميم الأطراف السفلية", "ترميم جروح الساق والقدم بالسدائل والجراحة المجهرية (الصفحة بالتركية)")},
}


def load_trans():
    out = {}
    for lg in LANGS:
        if lg == "tr":
            continue
        merged_t = {}
        import glob
        for path in sorted(glob.glob(os.path.join("_trans", lg + "*.py"))):
            name = os.path.basename(path)[:-3]
            spec = importlib.util.spec_from_file_location("t_" + name, path)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            merged_t.update(getattr(mod, "T", {}))
        out[lg] = merged_t
    return out


def merged(p, trans, lg):
    if lg == "tr":
        return p
    t = trans.get(lg, {}).get(p["key"])
    if not t:
        return None
    m = dict(p)
    for f in FIELDS:
        if f in t:
            m[f] = t[f]
    return m


def url_for(p, lg):
    return f"{BASE}/{p['slug']}" if lg == "tr" else f"{BASE}/{lg}/{p['slug']}"


_AYLAR = {
    "tr": ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"],
    "en": ["January","February","March","April","May","June","July","August","September","October","November","December"],
    "de": ["Januar","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"],
    "ru": ["января","февраля","марта","апреля","мая","июня","июля","августа","сентября","октября","ноября","декабря"],
    "ar": ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"],
}


def page_modified(p, lg):
    """Sayfanin o dildeki son guncelleme tarihi (ISO).
    Sayfa kaydinda "modified": {"tr": "2026-09-27"} varsa o kullanilir; yoksa
    site geneli tarih. Dil bazli: yalnizca icerigi gercekten degisen dilin
    tarihi ilerler (cevrilmemis surumlere sahte tazelik sinyali verilmez)."""
    return (p.get("modified") or {}).get(lg) or SITE["modified"]


def page_modified_text(p, lg):
    iso = page_modified(p, lg)
    if iso == SITE["modified"]:
        return DATE_TR[lg]
    y, m, d = (int(x) for x in iso.split("-"))
    ay = _AYLAR[lg][m - 1]
    return {"tr": f"{d} {ay} {y}", "en": f"{d} {ay} {y}", "de": f"{d}. {ay} {y}",
            "ru": f"{d} {ay} {y}", "ar": f"{d} {ay} {y}"}[lg]


def wa_link(topic, lg):
    from urllib.parse import quote
    return f"{WA}?text={quote(UI[lg]['wamsg'].format(t=topic))}"


# Hekim kimligi: AI sistemleri dizin profilleriyle siteyi ayni kisi olarak eslesin
PHYSICIAN_SAMEAS = [
    "https://www.instagram.com/dr.oguzacarturk",
    "https://www.linkedin.com/in/tahsin-oğuz-acartürk-md-8401a857",
    "https://www.youtube.com/@dr.tahsinoguzacarturk",
    "http://www.plasticsurgery.pitt.edu/person/t-oguz-acarturk",
    "https://www.doktortakvimi.com/profil/tahsin-oguz-acarturk",
    "https://www.doktorsitesi.com/doc-dr-tahsin-oguz-acarturk/plastik-rekonstruktif-ve-estetik-cerrahi/izmir",
]
PHYSICIAN_KNOWS = [
    "Lenfödem cerrahisi", "Lenfatikovenöz anastomoz (LVA)", "Lenf nodu nakli",
    "Lipödem cerrahisi", "Mikrocerrahi", "Serbest flep cerrahisi", "Mikrotia onarımı",
    "Hidradenitis suppurativa cerrahisi", "Yanık onarımı", "Alt ekstremite rekonstrüksiyonu",
    "Nörofibromatozis cerrahisi", "Baş ve boyun rekonstrüksiyonu", "Meme rekonstrüksiyonu",
]


def _vakalar(so):
    """Oncesi-sonrasi verisindeki vakalar: 'vakalar' listesi ya da tek vaka."""
    return so.get("vakalar") or [so]


def jsonld(p, lg, url):
    u = UI[lg]
    graph = [{
        "@type": "MedicalWebPage", "@id": url + "#page", "url": url, "name": bb(p["h1"], lg),
        "inLanguage": lg, "datePublished": SITE["published"], "dateModified": page_modified(p, lg),
        "lastReviewed": page_modified(p, lg),
        "reviewedBy": {"@id": BASE + "/#physician"}, "author": {"@id": BASE + "/#physician"},
        "publisher": {"@id": BASE + "/#physician"}, "specialty": "PlasticSurgery",
        "about": {"@type": p.get("aboutType", "MedicalCondition"), "name": p["about"]},
        "isPartOf": {"@type": "WebSite", "@id": BASE + "/#website"},
    }, {
        "@type": "Physician", "@id": BASE + "/#physician",
        "name": "Doç. Dr. Tahsin Oğuz Acartürk", "url": BASE + "/",
        "medicalSpecialty": "PlasticSurgery", "telephone": "+90-544-971-4801",
        "sameAs": PHYSICIAN_SAMEAS, "knowsAbout": PHYSICIAN_KNOWS,
        "address": {"@type": "PostalAddress",
                    "streetAddress": "Bayraklı Tower, Mansuroğlu Mah. Ankara Cad. No:81 İç Kapı No:23",
                    "addressLocality": "Bayraklı", "addressRegion": "İzmir",
                    "postalCode": "35030", "addressCountry": "TR"},
    }]
    if p.get("procedure"):
        pr = p["procedure"]
        graph.append({"@type": "MedicalProcedure", "name": pr["name"],
                      "procedureType": "https://schema.org/SurgicalProcedure",
                      "howPerformed": pr["how"], "preparation": pr.get("prep", ""),
                      "followup": pr.get("follow", ""), "bodyLocation": pr.get("body", "")})
    _faqs = _kisa_cevap.faq(p["key"], lg) + list(p.get("faqs") or [])
    if _faqs:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _faqs]})
    for _v in PAGE_VIDEOS.get(p["key"], []):
        graph.append(video_ld(_v))
    _tl = _tanitim.ld(p["key"], lg)
    if _tl:
        graph.append(_tl)
    # Öncesi-sonrası görselleri: Google Görseller ve AI motorları için ImageObject
    _so = p.get("sonuc")
    _so = sonuc_yerel(_so, p["key"], lg) if _so else None
    if _so and _so.get("yayinda"):
        for _vi, _v in enumerate(_vakalar(_so)):
          for _k in ("oncesi", "sonrasi"):
            _d = _v[_k]
            graph.append({"@type": "ImageObject", "@id": url + "#gorsel-" + ("" if _vi == 0 else f"{_vi+1}-") + _k,
                "contentUrl": BASE + "/" + _d["src"] + ".jpg", "url": BASE + "/" + _d["src"] + ".jpg",
                "name": _so["baslik"] + " — " + _d["etiket"], "caption": _d.get("alt") or _d["etiket"],
                "description": _so.get("aciklama") or _so["baslik"], "width": _d["w"], "height": _d["h"],
                "encodingFormat": "image/jpeg", "inLanguage": lg, "dateCreated": _d["iso"],
                "creator": {"@id": BASE + "/#physician"}, "creditText": "Doç. Dr. Tahsin Oğuz Acartürk",
                "copyrightNotice": "© Doç. Dr. Tahsin Oğuz Acartürk",
                "about": {"@type": "MedicalCondition", "name": _so.get("konu", "Hidradenitis suppurativa (koltuk altı hidradeniti)")},
                "isPartOf": {"@id": url + "#page"}})
    graph.append({"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": u["home"], "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": p["crumb"], "item": url}]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, separators=(",", ":"))


_LG = ["tr"]   # body_html dil bilgisini buradan alir (render ayarlar)


def body_html(p):
    out = []
    for i, sec in enumerate(p["sections"]):
        alt = ' class="alt"' if i % 2 == 0 else ""
        sid = sec.get("id", f"b{i+1}")
        out.append(f'<section id="{sid}"{alt}><div class="wrap"><div class="narrow prose">')
        out.append(f'<span class="tag">{sec["tag"]}</span><h2>{bb(sec["h2"], _LG[0])}</h2>')
        for blk in sec["body"]:
            if isinstance(blk, str):
                out.append(f"<p>{blk}</p>")
            elif blk[0] == "ul":
                out.append("<ul>" + "".join(f"<li>{x}</li>" for x in blk[1]) + "</ul>")
            elif blk[0] == "h3":
                out.append(f"<h3>{blk[1]}</h3>")
            elif blk[0] == "note":
                out.append(f'<div class="note"><p>{blk[1]}</p></div>')
            elif blk[0] == "table":
                t = ["<table><thead><tr>" + "".join(f"<th>{c}</th>" for c in blk[1]) + "</tr></thead><tbody>"]
                for r in blk[2]:
                    t.append("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>")
                out.append('<div class="tw">' + "".join(t) + "</tbody></table></div>")
            elif blk[0] == "steps":
                out.append('<ul class="tlmap">' + "".join(
                    f"<li><b>{a}</b><span>{b}</span></li>" for a, b in blk[1]) + "</ul>")
        out.append("</div></div></section>")
    return "\n".join(out)


_YAZI_CACHE = None


def _konu_yazilari(key, n=8):
    """Bu hizmet sayfasina bagli, yayinda olan blog yazilari (en fazla n)."""
    global _YAZI_CACHE
    if _YAZI_CACHE is None:
        import datetime
        try:
            from _blog import BLOG
        except Exception:
            BLOG = []
        bugun = datetime.date.today().isoformat()
        _YAZI_CACHE = [y for y in BLOG if y["date"] <= bugun]
    ilk = [y for y in _YAZI_CACHE if y.get("related", [None])[0] == key]
    diger = [y for y in _YAZI_CACHE if key in y.get("related", [])[1:]]
    # Eskiden yeniye: en eski yazilar (Agustos-Eylul) dizine en zor girenler;
    # en guclu sayfalardan baglanti once onlara gitsin. Yeni yazilar zaten
    # kardes yazilarin "Ilgili yazilar" bloklarindan baglanti aliyor.
    ilk.sort(key=lambda y: (y["date"], y["slug"]))
    diger.sort(key=lambda y: (y["date"], y["slug"]))
    return (ilk + diger)[:n]


def render(p, lg, index, avail):
    _LG[0] = lg
    u, url = UI[lg], url_for(p, lg)
    A = "" if lg == "tr" else "../"
    # Anasayfa baglantisi da kendi dilinde kalmali. /en/index.html dili
    # hatirlayip anasayfaya goturur; ../index.html ise ziyaretciyi Turkce'ye dusurur.
    home = "index.html"
    rtl = ' dir="rtl"' if lg in RTL else ""
    arfont = ("&family=Noto+Kufi+Arabic:wght@400;500;600;700"
              "&family=Noto+Sans+Arabic:wght@300;400;500;600") if lg in RTL else ""

    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{url_for(p, l)}">' for l in avail)
    alts += f'<link rel="alternate" hreflang="x-default" href="{url_for(p, "tr")}">'
    # Dil secici GERCEK <a href> olmali. Daha once <button>+JS idi; Google
    # butona tiklamadigi icin 120 ceviri sayfasina tek bir taranabilir
    # baglanti yoktu ve hepsi "kesfedildi, dizine eklenmedi" durumunda kaldi.
    def _langhref(l):
        if l in avail:
            return url_for(p, l)
        return SITE["base"] + "/" + ("" if l == "tr" else l + "/") + "index.html"
    langbtns = "".join(
        '<a href="%s" data-lang="%s"%s>%s</a>' % (
            _langhref(l), l,
            " aria-current='true'" if l == lg else "",
            LANGNAME[l]) for l in LANGS)
    def _links(keys):
        # Sayfa bu dilde varsa AYNI dildeki surumune baglan; yoksa Turkce'ye dus.
        # Onceden kosulsuz A+slug idi: Ingilizce sayfadaki tum menu baglantilari
        # Turkce sayfalara gidiyordu. Hem ziyaretci yanlis dile dusuyordu hem de
        # ceviri bolumlerinin kendi ic link zinciri hic olusmuyordu.
        out = []
        for k in keys:
            if k not in index:
                continue
            rp = index[k]
            href = rp["slug"] if k in _AVAIL.get(lg, set()) else A + rp["slug"]
            out.append(f'<a href="{href}">{rp["card"]}</a>')
        return "".join(out)
    # Acilir menunun ust basligi da ayni dilde kalmali (menu ogeleriyle ayni kural).
    hub_href = ("lenfodem-lipodem-cerrahisi.html"
                if "lenfodem" in _AVAIL.get(lg, set())
                else A + "lenfodem-lipodem-cerrahisi.html")
    drop1 = _links(NAV_LENFODEM)
    drop2 = _links(NAV_ONARIM)
    drop3 = _links(NAV_ESTETIK)

    kf = ""
    if p.get("keyfacts"):
        kf = '<div class="keyfacts">' + "".join(
            f'<div class="kf"><b>{a}</b><span>{b}</span></div>' for a, b in p["keyfacts"]) + "</div>"
    toc = "".join(f'<li><a href="#{s.get("id", f"b{i+1}")}">{bb(s["h2"], lg)}</a></li>'
                  for i, s in enumerate(p["sections"]))
    # Ameliyat öncesi-sonrası (yalnız TR; Yönetmelik m.7 şartları veride kontrol edilir)
    sonuc_html = ""
    _so = p.get("sonuc")
    _so = sonuc_yerel(_so, p["key"], lg) if _so else None
    _su = SONUC_UI.get(lg, {"eyebrow": "Tedavi sonucu", "cekim": "Çekim", "islem": "İşlem tarihi",
        "warn": "Her cerrahi veya girişimsel işlemde sonuçlar kişiden kişiye değişiklik gösterebilir. İşlem öncesinde hekiminizden detaylı görüş almanız önerilir.",
        "legal": "Görseller Doç. Dr. Tahsin Oğuz Acartürk'ün gerçek hastasına aittir ve hastanın Görsel İçerik Kaydetme ve İşleme Onam Formu ile alınan yazılı açık rızasıyla, bilgilendirme amacıyla paylaşılmıştır. Fotoğraflarda rötuş, filtre veya düzenleme yapılmamıştır; yalnızca işlem bölgesi dışındaki alanlar kırpılmıştır."})
    if _so and _so.get("yayinda"):
        _eksik = [k + ".tarih" for _v in _vakalar(_so) for k in ("oncesi", "sonrasi") if not _v[k].get("tarih")]
        if _eksik:
            raise SystemExit(f"[{p['key']}] öncesi-sonrası yayında ama zorunlu tarih eksik: {_eksik}")
        def _fig(d, cls):
            return (f'<figure class="ba-fig {cls}"><div class="ba-img"><picture>'
                    f'<source srcset="{A}{d["src"]}.webp" type="image/webp">'
                    f'<img src="{A}{d["src"]}.jpg" width="{d["w"]}" height="{d["h"]}" loading="lazy" '
                    f'alt="{d.get("alt") or d["etiket"]}" decoding="async"></picture></div>'
                    f'<figcaption><b>{d["etiket"]}</b><span>{_su["cekim"]}: {d["tarih"]}</span></figcaption></figure>')
        def _ad(v):
            return (f'<p class="ba-vaka-ad">{v.get("ad", "")}'
                    + (f'<span class="ba-vaka-islem">{v["islem"]}</span>' if v.get("islem") else "") + '</p>')
        def _coklu(so):
            # Olgular yan yana, ESIT genislikte ve ayni cerceve oraninda (3:4); arada dikey ayrac.
            # Cerceveye gore daha uzun/dar gorsel kirpilmaz, koyu zeminde tamami gosterilir (contain).
            # "genis": True olan olgu (yatay fotograf) kirpilmadan alt satirda, tam genislikte gosterilir.
            dar = [v for v in so["vakalar"] if not v.get("genis")]
            genis = [v for v in so["vakalar"] if v.get("genis")]
            parca = []
            for i, v in enumerate(dar):
                o = v["oncesi"]
                tam = ' ba-tam' if o["w"] / o["h"] < 0.7 else ''
                if i:
                    parca.append('<div class="ba-ayrac" role="separator" aria-hidden="true"></div>')
                parca.append(f'<div class="ba-vaka{tam}">{_ad(v)}<div class="ba-grid">'
                             f'{_fig(v["oncesi"], "pre")}{_fig(v["sonrasi"], "post")}</div></div>')
            out = '<div class="ba-vakalar' + (' tek' if len(dar) == 1 else '') + '">' + "".join(parca) + '</div>' if dar else ''
            for v in genis:
                figs = "".join(
                    f'<div class="ba-genis-hucre" style="flex:{d["w"]/d["h"]:.4f} 1 0;--ba-ar:{d["w"]}/{d["h"]}">{_fig(d, c)}</div>'
                    for d, c in ((v["oncesi"], "pre"), (v["sonrasi"], "post")))
                out += ('<div class="ba-ayrac-yatay" role="separator" aria-hidden="true"></div>'
                        f'<div class="ba-vaka ba-genis">{_ad(v)}<div class="ba-genis-grid">{figs}</div></div>')
            return out
        sonuc_html = (f'<section class="ba-sec{" ba-uzun" if _so.get("oran") == "uzun" else ""}{" ba-coklu" if _so.get("vakalar") else ""}" id="sonuc"><div class="wrap">'
            f'<div class="vd-head"><p class="eyebrow">{_su["eyebrow"]}</p><h2>{_so["baslik"]}</h2>'
            + (f'<p class="lead">{_so["aciklama"]}</p>' if _so.get("aciklama") else '') + '</div>'
            + (_coklu(_so) if _so.get("vakalar") else f'<div class="ba-grid">{_fig(_so["oncesi"], "pre")}{_fig(_so["sonrasi"], "post")}</div>')
            + f'<div class="ba-legal"><p class="ba-warn">{_su["warn"]}</p>'
            f'<p>{(_su["islem"] + ": " + _so["islem_tarihi"] + ". ") if _so.get("islem_tarihi") else ""}{_su["legal"]}</p></div></div></section>'
            # Kaydirinca yumusak belirme: JS yoksa ya da hareket azaltma aciksa gorseller dogrudan gorunur.
            "<script>(function(){var s=document.getElementById('sonuc');if(!s||!('IntersectionObserver' in window)"
            "||matchMedia('(prefers-reduced-motion: reduce)').matches)return;s.classList.add('ba-anim');"
            "var o=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){s.classList.add('ba-in');o.disconnect()}})},"
            "{threshold:.25});o.observe(s.querySelector('.ba-grid'))})()</script>")
    # Videolar — _videos.py tek kaynak. Tasarim anasayfa seridiyle ayni:
    # yeterli video varsa kendiliginden kayan serit, azsa ortalanmis sira.
    # Kapaga tiklaninca assets/yt.js videoyu kartin icinde oynatir.
    videos = ""
    _vids = PAGE_VIDEOS.get(p["key"], [])
    if _vids:
        _w = sum(146 if _dikey(v) else 462 for v in _vids) + 16 * len(_vids)
        if len(_vids) >= 5 and _w >= 900:
            _set = list(_vids)
            while sum(146 if _dikey(v) else 462 for v in _set) + 16 * len(_set) < 1500:
                _set += _vids
            _body = ('<div class="vd-wrap"><div class="vd-track">'
                     + "".join(video_card(v) for v in _set) + '</div></div>'
                     "<script>(function(){var t=document.querySelector('#videolar .vd-track');"
                     "if(t)t.insertAdjacentHTML('beforeend',t.innerHTML.replace(/tabindex=\"0\"/g,"
                     "'tabindex=\"-1\" aria-hidden=\"true\"'))})()</script>")
        else:
            _body = '<div class="vd-row">' + "".join(video_card(v) for v in _vids) + '</div>'
        videos = (f'<section class="vd-sec" id="videolar"><div class="wrap">'
                  f'<div class="vd-head"><p class="eyebrow">{u["vh"]}</p><h2>{u["vh2"]}</h2>'
                  f'<p class="lead">{u["vnote"]}</p></div>{_body}'
                  f'<div class="vd-more"><a class="btn btn-o" href="{CHANNEL}" target="_blank" rel="noopener">{u["vcta"]}</a> '
                  f'<a class="btn btn-o" href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></div>'
                  f'</div></section><script src="{A}assets/yt.js" defer></script>')
    faq = ""
    if p.get("faqs"):
        items = "".join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
                        for i, (q, a) in enumerate(p["faqs"]))
        faq = (f'<section id="sss"><div class="wrap"><div class="narrow"><span class="tag">{u["faqtag"]}</span>'
               f'<h2 style="margin:0 0 26px">{u["faqh"]}</h2>{items}</div></div></section>')

    # Kaynaklar — YMYL icerikte dogrulanabilir atif. Blogdaki ile ayni kural:
    # buraya yalnizca varligi ve basligi dogrulanmis kaynak girilir.
    # 'sources' cevrilmez; URL ve kurum adi tum dillerde ayni kalir.
    src = ""
    if p.get("sources"):
        li = "".join(
            f'<li><a href="{html.escape(su, quote=True)}" target="_blank" '
            f'rel="noopener nofollow">{html.escape(st)}</a></li>' for st, su in p["sources"])
        src = (f'<section class="alt"><div class="wrap"><div class="narrow prose">'
               f'<h2 id="kaynaklar">{u.get("srch", "Kaynaklar")}</h2>'
               f'<p class="disc">{u.get("srcp", "Bu sayfadaki tıbbi bilgiler aşağıdaki kaynaklara dayanmaktadır.")}</p>'
               f'<ul class="srcs">{li}</ul></div></div></section>')
    rel = ""
    if p.get("related"):
        cards = ""
        for k in p["related"]:
            if k not in index:
                continue
            rp = index[k]
            href = rp["slug"] if k in _AVAIL.get(lg, set()) else A + rp["slug"]
            cards += f'<a href="{href}"><b>{rp["card"]}</b><span>{rp["cardsub"]}</span></a>'
        rel = (f'<section class="alt"><div class="wrap"><div class="narrow prose">'
               f'<span class="tag">{u["reltag"]}</span><h2>{u["relh"]}</h2>'
               f'<div class="rel">{cards}</div></div></div></section>')

    # Bu konudaki blog yazilari (yalniz TR). Hizmet sayfalari yazilara hic link
    # vermiyordu; yazilarin dizine girmesi icin en guclu sayfalardan baglanti gerekir.
    yazilar = ""
    if lg == "tr":
        _ys = _konu_yazilari(p["key"])
        if _ys:
            _cards = "".join(f'<a href="blog/{y["slug"]}.html"><b>{bb(y["h1"], "tr")}</b><span>{y["cat"]}</span></a>'
                             for y in _ys)
            yazilar = (f'<section><div class="wrap"><div class="narrow prose">'
                       f'<span class="tag">Yazılar</span><h2>Bu konudaki yazılar</h2>'
                       f'<div class="rel">{_cards}</div>'
                       f'<p style="margin-top:14px"><a href="blog/">Tüm yazılar →</a></p></div></div></section>')

    elif lg == "de":
        # Almanca Ratgeber yazilari (_blog_de.py), yalniz yayinda olanlar
        import datetime as _dt
        from _blog_de import BLOG_DE
        _bugun = _dt.date.today().isoformat()
        _ys = [y for y in BLOG_DE if p["key"] in y.get("related", []) and y["date"] <= _bugun][:4]
        if _ys:
            _cards = "".join(f'<a href="blog/{y["slug"]}.html"><b>{y["h1"]}</b><span>{y["cat"]}</span></a>' for y in _ys)
            yazilar = (f'<section><div class="wrap"><div class="narrow prose">'
                       f'<span class="tag">Ratgeber</span><h2>Artikel zum Thema</h2>'
                       f'<div class="rel">{_cards}</div>'
                       f'<p style="margin-top:14px"><a href="blog/">Alle Ratgeber-Artikel →</a></p></div></div></section>')

    creds = "".join(f"<li>{c}</li>" for c in p.get("creds", []))
    surgeon = f'''<section id="cerrah"><div class="wrap"><div class="narrow">
<span class="tag">{u["surgtag"]}</span>
<h2 style="margin:0 0 8px">Doç. Dr. Tahsin Oğuz Acartürk</h2>
<p style="font-size:.86rem;color:var(--muted);margin-bottom:22px">{u["surgsub"]}</p>
<div class="surg">
<div class="surg-img"><img src="{A}assets/dr-acarturk.webp" width="900" height="1125" loading="lazy" decoding="async" alt="Doç. Dr. Tahsin Oğuz Acartürk"></div>
<div class="surg-txt">
<p><strong>{u["surgexp"]}</strong> {p.get("authority","")}</p>
<ul class="surg-cred">{creds}</ul>
<a class="btn btn-o" href="{home}#hakkinda">{u["surgcv"]}</a>
</div></div></div></div></section>'''

    return f"""<!DOCTYPE html>
<html lang="{lg}"{rtl}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{p['title']}</title>
<meta name="description" content="{html.escape(p['desc'], quote=True)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
{alts}
<meta property="og:type" content="article">
<meta property="og:locale" content="{LOCALE[lg]}">
<meta property="og:title" content="{html.escape(p['ogtitle'], quote=True)}">
<meta property="og:description" content="{html.escape(p['desc'], quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og-image.jpg">
<meta name="theme-color" content="#0B1A38">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@300;400;500;600{arfont}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{A}assets/page.css?v=20261223">
<script type="application/ld+json">{jsonld(p, lg, url)}</script>
<style>#ckb{{position:fixed;left:0;right:0;bottom:0;z-index:9999;background:#0B1A38;color:#E6ECF6;padding:14px 18px;display:none;gap:14px;align-items:center;justify-content:center;flex-wrap:wrap;font-size:.86rem;line-height:1.5;box-shadow:0 -2px 18px rgba(0,0,0,.22)}}#ckb p{{margin:0;max-width:62ch}}#ckb .ckbtns{{display:flex;gap:9px;flex:none}}#ckb button{{font:inherit;font-weight:600;border-radius:999px;padding:8px 18px;cursor:pointer;border:1px solid transparent}}#ckOk{{background:#B8934A;color:#0B1A38}}#ckNo{{background:transparent;color:#E6ECF6;border-color:rgba(230,236,246,.4)}}@media(max-width:640px){{#ckb{{flex-direction:column;align-items:stretch;text-align:center;padding:15px}}#ckb .ckbtns{{justify-content:center}}}}</style>
<div id="ckb" role="region" aria-label="cookie"><p id="ckt"></p><div class="ckbtns"><button id="ckOk"></button><button id="ckNo"></button></div></div>
<script>
(function(){{
var T={{"tr": ["Bu sitede ziyaret istatistiklerini ölçmek için çerez kullanılıyor. Analitik çerezler yalnızca onayınızla çalışır.", "Kabul et", "Reddet"], "en": ["This site uses cookies to measure visit statistics. Analytics cookies run only with your consent.", "Accept", "Decline"], "de": ["Diese Website verwendet Cookies zur Messung von Besuchsstatistiken. Analyse-Cookies laufen nur mit Ihrer Einwilligung.", "Annehmen", "Ablehnen"], "ru": ["Этот сайт использует файлы cookie для оценки статистики посещений. Аналитические cookie работают только с вашего согласия.", "Принять", "Отклонить"], "ar": ["يستخدم هذا الموقع ملفات تعريف الارتباط لقياس إحصاءات الزيارة. لا تعمل ملفات التحليلات إلا بموافقتك.", "أوافق", "رفض"]}},L=document.documentElement.lang||'tr',t=T[L]||T.tr,K='ck-consent';
function loadGA(){{
 if(window.__ga)return;window.__ga=1;
 var s=document.createElement('script');s.async=1;
 s.src='https://www.googletagmanager.com/gtag/js?id=G-DNFV21E4BS';document.head.appendChild(s);
 window.dataLayer=window.dataLayer||[];window.gtag=function(){{dataLayer.push(arguments)}};
 gtag('js',new Date());gtag('config','G-DNFV21E4BS');
}}
function ev(m){{if(window.gtag)gtag('event','whatsapp_click',{{method:m,page_location:location.pathname,language:document.documentElement.lang}})}}
document.addEventListener('click',function(e){{
 var a=e.target&&e.target.closest?e.target.closest('a[href*="wa.me"]'):null;if(!a)return;
 ev(a.classList.contains('tb-wa')?'topbar':a.classList.contains('wa-float')?'float':'cta');
}});
window.__waEvent=ev;
var c=null;try{{c=localStorage.getItem(K)}}catch(_){{}}
if(c==='1'){{loadGA()}}
else if(c!=='0'){{
 document.addEventListener('DOMContentLoaded',function(){{
  var b=document.getElementById('ckb');if(!b)return;
  document.getElementById('ckt').textContent=t[0];
  document.getElementById('ckOk').textContent=t[1];
  document.getElementById('ckNo').textContent=t[2];
  b.style.display='flex';
  document.getElementById('ckOk').onclick=function(){{try{{localStorage.setItem(K,'1')}}catch(_){{}}b.style.display='none';loadGA()}};
  document.getElementById('ckNo').onclick=function(){{try{{localStorage.setItem(K,'0')}}catch(_){{}}b.style.display='none'}};
 }});
}}
}})();
</script>
</head>
<body>
<div class="topbar"><div class="wrap">
<div class="tb-left"><span>{u['loc']}</span>
<a class="tb-wa" href="{WA}" target="_blank" rel="noopener">{u['wa']}</a></div>
<div class="langs" role="group" aria-label="Language">{langbtns}</div>
</div></div>
<header><div class="wrap">
<a class="brand" href="{home}"><b>Doç. Dr. Tahsin Oğuz Acartürk</b><small>{u['sub']}</small></a>
<nav class="main" id="nav">
<div class="navdrop"><a href="{hub_href}">{u['g1']}</a>
<div class="dropm">{drop1}</div></div>
<div class="navdrop"><a href="{home}#onarim">{u['g2']}</a>
<div class="dropm">{drop2}</div></div>
<div class="navdrop"><a href="{home}#estetik">{u['g3']}</a>
<div class="dropm">{drop3}</div></div>
<a href="{home}#hakkinda">{u['nav2']}</a>
<a href="#sss">{u['nav3']}</a>
<a class="btn btn-p" href="#randevu">{u['cta']}</a>
</nav>
<button class="menu-tgl" id="tgl" aria-label="Menu" aria-expanded="false"><span></span></button>
</div></header>
<div class="wrap"><nav class="crumb" aria-label="breadcrumb"><a href="{home}">{u['home']}</a> &rsaquo; <span>{p['crumb']}</span></nav></div>
<main>
<div class="hero2"><div class="wrap">
{('<p class="eyebrow">' + p['eyebrow'] + '</p>' + chr(10)) if p['eyebrow'] else ''}<h1>{bb(p['h1'], lg)}</h1>
{_tanitim.html(p['key'], lg, '/')}<p class="lead">{p['lead']}</p>
<div class="hcta">
<a class="btn btn-w btn-lg" href="{wa_link(p['watopic'], lg)}" target="_blank" rel="noopener">{u['wabtn']}</a>
<a class="btn btn-o btn-lg" href="{home}#iletisim">{u['formbtn']}</a>
</div>
<p style="font-size:.83rem;color:var(--muted);margin-top:22px;padding-top:16px;border-top:1px solid var(--line)">{u['byline']} <strong style="color:var(--ink)">Doç. Dr. Tahsin Oğuz Acartürk</strong> — {u['bylinesub']} <span style="white-space:nowrap">{u['updated']} <time datetime="{page_modified(p, lg)}">{page_modified_text(p, lg)}</time></span></p>
{_kisa_cevap.html(p['key'], lg)}{kf}
<div class="toc"><b>{u['toc']}</b><ol>{toc}</ol></div>
</div></div>
{body_html(p)}
{sonuc_html}
{videos}
{faq}
{yazilar}
{src}
{surgeon}
{rel}
<section class="cta" id="randevu"><div class="wrap">
<h2>{p['ctah']}</h2>
<p>{p['ctap']}</p>
<div class="hcta">
<a class="btn btn-w btn-lg" href="{wa_link(p['watopic'], lg)}" target="_blank" rel="noopener">{u['wabtn2']}</a>
<a class="btn btn-o btn-lg" href="{home}#iletisim">{u['formbtn2']}</a>
</div>
</div></section>
</main>
<footer><div class="wrap">
<div class="f-row">
<div><strong style="color:#fff">Doç. Dr. Tahsin Oğuz Acartürk</strong><p class="f-id"><span>{u['sub']}</span><span>{u['spec2']}</span><span class="f-loc">{u['loc3']}</span></p></div>
<div><a href="mailto:info@droguzacarturk.com">info@droguzacarturk.com</a><br><a href="{home}">{u['home']}</a><br><a href="{home}#uzmanlik">{u['expertise']}</a></div>
</div>
<p class="disclaimer">{u['disc']} {u['review']} {DATE_TR[lg]}.</p>
<p style="margin-top:16px;font-size:.76rem;color:#7A88A6">© <span id="yr">2026</span> Doç. Dr. Tahsin Oğuz Acartürk</p>
</div></footer>
<div class="sticky">
<a class="btn btn-w" href="{wa_link(p['watopic'], lg)}" target="_blank" rel="noopener">WhatsApp</a>
<a class="btn btn-p" href="{home}#iletisim">{u['formbtn2']}</a>
</div>
<script>
document.getElementById('yr').textContent=new Date().getFullYear();
var t=document.getElementById('tgl'),n=document.getElementById('nav');
if(t&&n){{
t.addEventListener('click',function(){{var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)}});
n.addEventListener('click',function(e){{if(e.target.tagName==='A'){{n.classList.remove('open');t.setAttribute('aria-expanded','false')}}}});
}}
/* Dil secici artik gercek baglanti. JS yalnizca tercihi hatirliyor;
   gezinmeyi tarayici kendi yapiyor. */
document.querySelectorAll('.langs a').forEach(function(b){{
b.addEventListener('click',function(){{
try{{localStorage.setItem('lang',b.dataset.lang)}}catch(e){{}}
}});
}});
</script>{'<script src="/assets/tanitim.js" defer></script>' if _tanitim.var_mi(p['key'], lg) else ''}
</body>
</html>
"""


def main():
    trans = load_trans()
    index = {p["key"]: p for p in PAGES}
    for r in EXTRA_REFS:
        index.setdefault(r["key"], r)

    for lg in LANGS:
        _AVAIL[lg] = {p["key"] for p in PAGES if merged(p, trans, lg)}
        # Ek referanslar (or. kulak estetigi = lip-lift sayfasinin bir bolumu):
        # ayni slug'li sayfa bu dilde varsa referans da o dildeki sayfaya gitsin.
        for r in EXTRA_REFS:
            if any(p["slug"] == r["slug"] and p["key"] in _AVAIL[lg] for p in PAGES):
                _AVAIL[lg].add(r["key"])

    # Menu ve "ilgili sayfalar" kartlari her dilde KENDI dilindeki baslikla
    # yazilmali. Onceden tek (Turkce) index kullaniliyordu: ingilizce/almanca/
    # rusca/arapca sayfalarin menusu Turkce basliklarla ("Mikrotia onarımı")
    # gorunuyordu. Ceviri yoksa NAV_FALLBACK'teki etiket kullanilir.
    idx = {}
    for lg in LANGS:
        d_ = {}
        for p in PAGES:
            m = merged(p, trans, lg)
            if m is None:
                m = dict(p)
                fb = NAV_FALLBACK.get(lg, {}).get(p["key"])
                if fb:
                    m["card"], m["cardsub"] = fb
            d_[p["key"]] = m
        for r in EXTRA_REFS:
            rr = dict(r)
            if lg in r.get("i18n", {}):
                rr["card"], rr["cardsub"] = r["i18n"][lg]
            d_.setdefault(r["key"], rr)
        idx[lg] = d_

    # Anasayfa (index.html) dil degistirince hizmet sayfasi baglantilarini o
    # dildeki surume cevirebilsin diye, hangi sayfanin hangi dilde var oldugunu yaz.
    _lp = {lg: sorted(p["slug"] for p in PAGES if p["key"] in _AVAIL[lg]) for lg in LANGS if lg != "tr"}
    open(os.path.join("assets", "lang-pages.js"), "w", encoding="utf-8").write(
        "/* _build.py uretir — elle duzenlemeyin */\nvar LANG_PAGES=" + json.dumps(_lp, ensure_ascii=False) + ";\n")

    total = 0
    for p in PAGES:
        avail = [l for l in LANGS if p["key"] in _AVAIL[l]]
        for lg in avail:
            m = merged(p, trans, lg)
            if lg == "de" and p["key"] in _de_patient.SAYFALAR:
                m = dict(m); m["sections"] = list(m["sections"]) + [_de_patient.bolum()]
            d = "" if lg == "tr" else lg
            if d:
                os.makedirs(d, exist_ok=True)
            path = os.path.join(d, p["slug"]) if d else p["slug"]
            _h = render(m, lg, idx[lg], avail)
            # /index.html, "/" ile ayni sayfa; GSC bunu "alternatif sayfa" sayiyordu.
            # Ic linkler kok adrese gitsin (sinyal tek URL'de toplansin).
            _h = _h.replace('href="index.html', 'href="./') if lg == "tr" else _h.replace('href="../index.html', 'href="../')
            open(path, "w", encoding="utf-8").write(bb_html(_h, lg))
            total += 1
        if len(avail) > 1:
            print(f"  {p['slug']:42} {' '.join(avail)}")

    x = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">',
         "  <url>", f"    <loc>{BASE}/</loc>", f"    <lastmod>{SITE['modified']}</lastmod>",
         "    <changefreq>monthly</changefreq>", "    <priority>1.0</priority>"]
    for lg in LANGS:
        href = BASE + "/" if lg == "tr" else f"{BASE}/{lg}/"
        x.append(f'    <xhtml:link rel="alternate" hreflang="{lg}" href="{href}"/>')
    # lenfodem-lipodem-cerrahisi.html burada elle de eklenmisti; ama ayni sayfa
    # PAGES dongusunde de uretiliyor ve sitemap'e iki kez giriyordu. Elle eklenen
    # kayit kaldirildi — PAGES'teki surum zaten priority 1.0 ile cikiyor.
    x += [f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/"/>', "  </url>"]
    n = 1
    for p in PAGES:
        avail = [l for l in LANGS if p["key"] in _AVAIL[l]]
        for lg in avail:
            x.append("  <url>")
            x.append(f"    <loc>{url_for(p, lg)}</loc>")
            x.append(f"    <lastmod>{page_modified(p, lg)}</lastmod>")
            x.append("    <changefreq>monthly</changefreq>")
            x.append(f"    <priority>{p.get('prio','0.8')}</priority>")
            for l2 in avail:
                x.append(f'    <xhtml:link rel="alternate" hreflang="{l2}" href="{url_for(p, l2)}"/>')
            _so = p.get("sonuc")
            _so = sonuc_yerel(_so, p["key"], lg) if _so else None
            if _so and _so.get("yayinda"):
                for _v in _vakalar(_so):
                    for _k in ("oncesi", "sonrasi"):
                        x.append(f'    <image:image><image:loc>{BASE}/{_v[_k]["src"]}.jpg</image:loc></image:image>')
            x.append("  </url>")
            n += 1
    for lg in ANA_DIL:
        x.append(f"  <url>\n    <loc>{BASE}/{lg}/</loc>\n    <changefreq>weekly</changefreq>\n    <priority>0.9</priority>\n"
                 f'    <xhtml:link rel="alternate" hreflang="tr" href="{BASE}/"/>\n'
                 f'    <xhtml:link rel="alternate" hreflang="{lg}" href="{BASE}/{lg}/"/>\n  </url>')
        n += 1
    x.append("</urlset>")
    open("sitemap.xml", "w", encoding="utf-8").write("\n".join(x) + "\n")
    print(f"\n  toplam {total} sayfa · sitemap {n} URL")

    # Dil klasorlerine index.html — /en, /de, /ru, /ar bos kalmasin.
    # Eski Wix sitesinde Ingilizce icerik /en yolundaydi; o adres canli kalmali.
    LANGNAMES = {"en": "English", "de": "Deutsch", "ru": "Русский", "ar": "العربية"}
    for lg in [l for l in LANGS if l != "tr"]:
        os.makedirs(lg, exist_ok=True)
        rtl = ' dir="rtl"' if lg in RTL else ""
        html_doc = (
            '<!doctype html>\n<html lang="%s"%s>\n<head>\n<meta charset="utf-8">\n'
            '<title>%s — Assoc. Prof. Dr. T. Oguz Acarturk</title>\n'
            '<link rel="canonical" href="%s/">\n'
            # DIKKAT: burada noindex OLMAMALI. Eski Wix sitesinde /en adresi
            # vardi ve birikmis otoritesi var (GSC: 473 gosterim, 8.8. sira).
            # noindex "bu sayfayi sil" der, canonical "sinyalleri hedefe tasi"
            # der — ikisi celisir ve Google noindex'i uygular, yani birikmis
            # otorite hedefe aktarilmadan cope gider. Anlik meta refresh +
            # canonical, 301 veremedigimiz yerde dogru kalip.
            '<meta http-equiv="refresh" content="0; url=/">\n'
            '<style>body{font-family:system-ui,-apple-system,\'Segoe UI\',Roboto,sans-serif;'
            'background:#0B1A38;color:#fff;display:flex;align-items:center;justify-content:center;'
            'min-height:100vh;margin:0;text-align:center;padding:24px}a{color:#B8934A}</style>\n'
            '</head>\n<body>\n'
            '<p>Redirecting… <a href="/">Continue</a></p>\n'
            '<script>try{localStorage.setItem("lang","%s")}catch(e){}location.replace("/");</script>\n'
            '</body>\n</html>\n'
        ) % (lg, rtl, LANGNAMES.get(lg, lg), SITE["base"], lg)
        if lg in ANA_DIL:
            continue   # gercek dil anasayfasi asagida uretilir
        open(os.path.join(lg, "index.html"), "w", encoding="utf-8").write(html_doc)
    for lg in ANA_DIL:
        _ana_dil.render_home(lg, _de_patient.ana_sayfa_html() if lg == "de" else "")
    print(f"  dil klasoru index.html: {len(LANGS)-1} adet (gercek anasayfa: {', '.join(ANA_DIL)})")


if __name__ == "__main__":
    main()
