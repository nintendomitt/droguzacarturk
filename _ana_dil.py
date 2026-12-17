# -*- coding: utf-8 -*-
"""
Dil anasayfasi uretici: index.html + assets/i18n.js -> <dil>/index.html

Neden: Anasayfa tek adreste (/) JavaScript ile dil degistiriyordu. Almanca
ziyaretci de "/" adresinde sayildigi icin Search Console ve Analytics'te
Almanca anasayfa ayri izlenemiyordu ve Google Almanca metni ayri sayfa olarak
dizine alamiyordu. Bu betik Almanca anasayfayi sunucu tarafinda hazirlayip
/de/ adresine yazar (toplanti karari, 16 Aralik 2026).

index.html elle bakimdadir; bu betik her derlemede (_build.py) yeniden calisir,
bu yuzden index.html'de yapilan her degisiklik /de/ sayfasina kendiliginden yansir.
"""
import json, os, re, subprocess
from bs4 import BeautifulSoup

BASE = "https://www.droguzacarturk.com"
OG_LOCALE = {"de": "de_DE", "en": "en_GB", "ru": "ru_RU", "ar": "ar_AR"}


def _i18n(lg):
    js = ("const fs=require('fs');eval(fs.readFileSync('assets/i18n.js','utf8')+';globalThis.I18N=I18N');"
          f"process.stdout.write(JSON.stringify(I18N['{lg}']||{{}}))")
    return json.loads(subprocess.check_output(["node", "-e", js]))


def _meta(html, lg):
    m = re.search(lg + r':\{t:"([^"]*)",d:"([^"]*)"\}', html)
    return (m.group(1), m.group(2)) if m else (None, None)


def _lang_pages(lg):
    s = open("assets/lang-pages.js", encoding="utf-8").read()
    return set(json.loads(s.split("=", 1)[1].rstrip().rstrip(";")).get(lg, []))


def render_home(lg, ek_html=""):
    src = open("index.html", encoding="utf-8").read()
    d = _i18n(lg)
    title, desc = _meta(src, lg)
    sayfalar = _lang_pages(lg)
    soup = BeautifulSoup(src, "html.parser")

    soup.html["lang"] = lg
    if lg == "ar":
        soup.html["dir"] = "rtl"
    for el in soup.select("[data-i18n]"):
        k = el["data-i18n"]
        if k in d:
            el.clear()
            el.append(BeautifulSoup(d[k], "html.parser"))
    for el in soup.select("[data-ph]"):
        if el["data-ph"] in d:
            el["placeholder"] = d[el["data-ph"]]

    url = f"{BASE}/{lg}/"
    if title:
        soup.title.string = title
        for sel in ('meta[property="og:title"]',):
            t = soup.select_one(sel)
            if t: t["content"] = title
    if desc:
        for sel in ('meta[name="description"]', 'meta[property="og:description"]'):
            t = soup.select_one(sel)
            if t: t["content"] = desc
    soup.select_one('link[rel="canonical"]')["href"] = url
    soup.select_one('meta[property="og:url"]')["content"] = url
    soup.select_one('meta[property="og:locale"]')["content"] = OG_LOCALE.get(lg, lg)

    # Goreli yollar: varliklar ve Turkce sayfalar bir ust klasorde; bu dilde
    # cevirisi olan hizmet sayfalari ayni klasorde.
    def _fix(v):
        if not v or re.match(r"^(https?:|//|/|#|mailto:|tel:|data:|javascript:)", v):
            return v
        if v.endswith(".html") or ".html#" in v:
            slug = v.split("#")[0]
            if "/" not in slug and slug in sayfalar:
                return v
        return "../" + v
    for tag, attrs in (("a", ("href",)), ("link", ("href",)), ("img", ("src",)), ("source", ("srcset", "src")),
                       ("script", ("src",)), ("video", ("poster",)), ("div", ("data-base",)), ("form", ("action",))):
        for el in soup.find_all(tag):
            for a in attrs:
                if el.has_attr(a):
                    if a == "srcset":
                        el[a] = ", ".join(_fix(p.strip().split(" ")[0]) + (" " + " ".join(p.strip().split(" ")[1:]) if len(p.strip().split(" ")) > 1 else "")
                                          for p in el[a].split(","))
                    else:
                        el[a] = _fix(el[a])
    # Dil secici: bu dil secili
    for b in soup.select(".langs button"):
        if b.get("data-lang") == lg:
            b["aria-current"] = "true"
        elif b.has_attr("aria-current"):
            del b["aria-current"]

    out = str(soup)
    # Ana betik statik dil bilgisini okusun (index.html'deki SL mantigi)
    out = out.replace("<head>", f"<head>\n<script>window.STATIC_LANG='{lg}'</script>", 1)
    if ek_html:
        out = out.replace('<section id="sss">', ek_html + '<section id="sss">', 1)
    os.makedirs(lg, exist_ok=True)
    open(os.path.join(lg, "index.html"), "w", encoding="utf-8").write(out)
    return url


if __name__ == "__main__":
    import _de_patient
    print(render_home("de", _de_patient.ana_sayfa_html()))
