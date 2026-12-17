# -*- coding: utf-8 -*-
"""
Almanca blog uretici: _blog_de.py -> de/blog/<slug>.html + de/blog/index.html

Ust/alt bolum (menu, cerez bandi, footer) birebir Almanca hizmet sayfasindan
(de/lenfodem-lipodem-cerrahisi.html) alinir; boylece menu tek kaynakta kalir.
Bu yuzden _build.py'den SONRA calismalidir. _build_blog.py main() sonunda cagrilir.
Tarihi gelmemis yazilar uretilmez (gunluk GitHub Action yayinlar).
"""
import datetime, html, json, os, re
from urllib.parse import quote
from _build import body_html, _LG
from _baslik import bb_html
from _pages import PAGES, SITE

BASE = SITE["base"]
WA = "905449714801"
TODAY = datetime.date.today().isoformat()
SABLON = "de/lenfodem-lipodem-cerrahisi.html"
MON = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
       "September", "Oktober", "November", "Dezember"]


def de_date(d):
    y, m, g = d.split("-")
    return f"{int(g)}. {MON[int(m)-1]} {y}"


def _sablon():
    s = open(SABLON, encoding="utf-8").read()
    ust, alt = s[:s.find("<main>")], s[s.find("</main>") + len("</main>"):]
    # Bas: sayfaya ozel meta, hreflang ve JSON-LD cikarilir
    ust = re.sub(r"<title>.*?</title>\n?", "", ust, flags=re.S)
    ust = re.sub(r'<meta (name="description"|property="og:[a-z:]+")[^>]*>\n?', "", ust)
    ust = re.sub(r'<link rel="(canonical|alternate)"[^>]*>', "", ust)
    ust = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", ust, flags=re.S)
    # Hizmet sayfasinin kendi breadcrumb'i (main disinda) cikarilir; yazi kendi yolunu yazar
    ust = re.sub(r'<div class="wrap"><nav class="crumb"[^>]*>.*?</nav></div>\n?', "", ust, flags=re.S)
    # Dil secici: yazilarin cevirisi yok -> dillerin anasayfasina
    ust = re.sub(r'<div class="langs"[^>]*>.*?</div>',
                 '<div class="langs" role="group" aria-label="Language">'
                 f'<a href="{BASE}/" data-lang="tr">TR</a><a href="{BASE}/en/index.html" data-lang="en">EN</a>'
                 f'<a href="{BASE}/de/" data-lang="de" aria-current=\'true\'>DE</a>'
                 f'<a href="{BASE}/ru/index.html" data-lang="ru">RU</a><a href="{BASE}/ar/index.html" data-lang="ar">AR</a></div>',
                 ust, count=1, flags=re.S)
    # Goreli yollar bir klasor derine iner
    def fix(m):
        a, v = m.group(1), m.group(2)
        if re.match(r"^(https?:|//|/|#|mailto:|tel:|data:|javascript:)", v):
            return m.group(0)
        return f'{a}="../{v}"'
    ust = re.sub(r'(href|src|srcset)="([^"]*)"', fix, ust)
    alt = re.sub(r'(href|src|srcset)="([^"]*)"', fix, alt)
    return ust, alt


def _head(title, desc, url, ogtitle, ld):
    return (f"<title>{html.escape(title)}</title>\n"
            f'<meta name="description" content="{html.escape(desc, quote=True)}">\n'
            f'<link rel="canonical" href="{url}">\n'
            '<meta property="og:type" content="article">\n<meta property="og:locale" content="de_DE">\n'
            f'<meta property="og:title" content="{html.escape(ogtitle, quote=True)}">\n'
            f'<meta property="og:description" content="{html.escape(desc, quote=True)}">\n'
            f'<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{BASE}/assets/og-image.jpg">\n{ld}\n')


def _sayfa(ust, alt, head, main):
    ust = ust.replace("<head>\n", "<head>\n" + head, 1) if "<head>\n" in ust else ust.replace("<head>", "<head>" + head, 1)
    return ust + "<main>\n" + main + "\n</main>" + alt


def _ld(post, url):
    dr = {"@type": "Physician", "@id": BASE + "/#physician", "name": "Doç. Dr. Tahsin Oğuz Acartürk",
          "url": BASE + "/", "medicalSpecialty": "PlasticSurgery"}
    g = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": url + "#page", "url": url,
          "name": post["ogtitle"], "description": post["desc"], "inLanguage": "de-DE",
          "datePublished": post["date"], "dateModified": post.get("updated", post["date"]),
          "author": dr, "reviewedBy": dr, "publisher": dr,
          "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Startseite", "item": BASE + "/de/"},
              {"@type": "ListItem", "position": 2, "name": "Ratgeber", "item": BASE + "/de/blog/"},
              {"@type": "ListItem", "position": 3, "name": post["ogtitle"]}]}}]
    if post.get("faqs"):
        g.append({"@context": "https://schema.org", "@type": "FAQPage", "@id": url + "#faq",
                  "mainEntity": [{"@type": "Question", "name": q,
                                  "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
                                 for q, a in post["faqs"]]})
    return "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in g)


def _post_main(p, idx, live):
    out = [f'''<section class="hero"><div class="wrap"><div class="narrow">
<nav class="crumbs"><a href="../">Startseite</a> › <a href="./">Ratgeber</a> › {p["cat"]}</nav>
<span class="tag">{p["cat"]}</span>
<h1>{p["h1"]}</h1>
<p class="lead">{p["lead"]}</p>
<p style="font-size:.83rem;color:var(--muted);margin-top:16px">Verfasst und medizinisch geprüft von <strong style="color:var(--ink)">Doz. Dr. Tahsin Oğuz Acartürk</strong> · {de_date(p.get("updated", p["date"]))}</p>
</div></div></section>''']
    _LG[0] = "de"
    out.append(body_html(p))
    if p.get("faqs"):
        items = "".join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
                        for i, (q, a) in enumerate(p["faqs"]))
        out.append(f'<section id="sss" class="alt"><div class="wrap"><div class="narrow"><span class="tag">FAQ</span>'
                   f'<h2 style="margin:0 0 26px">Häufige Fragen</h2>{items}</div></div></section>')
    li = "".join(f'<li><a href="{html.escape(u, quote=True)}" target="_blank" rel="noopener nofollow">{html.escape(t)}</a></li>'
                 for t, u in p.get("sources", []))
    out.append(f'<section class="alt"><div class="wrap"><div class="narrow prose"><h2 id="kaynaklar">Quellen</h2>'
               f'<p class="disc">Die medizinischen Angaben auf dieser Seite stützen sich auf folgende Quellen.</p>'
               f'<ul class="srcs">{li}</ul></div></div></section>')
    cards = "".join(f'<a href="../{idx[k]["slug"]}"><b>{idx[k]["card"]}</b><span>{idx[k]["cardsub"]}</span></a>'
                    for k in p.get("related", []) if k in idx)
    andere = [q for q in live if q["slug"] != p["slug"]][:4]
    cards2 = "".join(f'<a href="{q["slug"]}.html"><b>{q["h1"]}</b><span>{q["cat"]}</span></a>' for q in andere)
    if cards:
        out.append(f'<section><div class="wrap"><div class="narrow prose"><span class="tag">Verwandt</span>'
                   f'<h2>Ausführliche Informationen</h2><div class="rel">{cards}</div></div></div></section>')
    if cards2:
        out.append(f'<section class="alt"><div class="wrap"><div class="narrow prose"><span class="tag">Ratgeber</span>'
                   f'<h2>Weitere Artikel</h2><div class="rel">{cards2}</div></div></div></section>')
    link = "https://wa.me/%s?text=%s" % (WA, quote("Hallo, ich hätte gerne Informationen zu %s." % p["watopic"]))
    out.append(f'''<section class="spot" id="randevu"><div class="wrap"><div class="narrow">
<span class="tag">Vorabklärung</span>
<h2>Lassen Sie Ihre Situation einschätzen</h2>
<p>Schreiben Sie uns, seit wann die Beschwerden bestehen, welche Behandlungen Sie bisher erhalten haben, und senden Sie vorhandene Befunde und Fotos. Danach folgt ein Live-Videogespräch auf Englisch mit Doz. Dr. Acartürk.</p>
<div class="hero-cta"><a class="btn btn-w btn-lg" href="{link}" target="_blank" rel="noopener">Per WhatsApp schreiben</a>
<a class="btn btn-o btn-lg" href="../#iletisim">Kontaktformular</a></div>
<p class="disc" style="margin-top:18px">Die Informationen dienen der allgemeinen Aufklärung und ersetzen keine ärztliche Untersuchung.</p>
</div></div></section>''')
    return "\n".join(out)


def main():
    from _blog_de import BLOG_DE
    if not os.path.exists(SABLON):
        print("  de/blog: sablon yok, atlandi")
        return
    ust, alt = _sablon()
    idx = {p["key"]: p for p in PAGES}
    # Almanca kart basliklari
    try:
        from _build import load_trans, merged
        tr = load_trans()
        idx = {k: (merged(p, tr, "de") or p) for k, p in idx.items()}
    except Exception:
        pass
    live = sorted([p for p in BLOG_DE if p["date"] <= TODAY], key=lambda p: p["date"], reverse=True)
    future = [p for p in BLOG_DE if p["date"] > TODAY]
    os.makedirs("de/blog", exist_ok=True)
    for p in live:
        url = f"{BASE}/de/blog/{p['slug']}.html"
        h = _head(p["title"], p["desc"], url, p["ogtitle"], _ld(p, url))
        open(f"de/blog/{p['slug']}.html", "w", encoding="utf-8").write(
            bb_html(_sayfa(ust, alt, h, _post_main(p, idx, live)), "de"))
    # Hub
    url = f"{BASE}/de/blog/"
    cards = "".join(f'<a href="{p["slug"]}.html"><b>{p["h1"]}</b><span>{p["cat"]} · {de_date(p["date"])}</span></a>' for p in live)
    ld = json.dumps({"@context": "https://schema.org", "@type": "CollectionPage", "url": url,
                     "name": "Ratgeber Lymphödem und Lipödem — Doz. Dr. Tahsin Oğuz Acartürk", "inLanguage": "de-DE"},
                    ensure_ascii=False)
    h = _head("Ratgeber Lymphödem & Lipödem | Doz. Dr. T. Oğuz Acartürk, Izmir",
              "Artikel zu Lymphödem- und Lipödem-Chirurgie in Izmir: Ablauf, Verfahren, Nachsorge in Deutschland – verfasst und medizinisch geprüft von Doz. Dr. Acartürk.",
              url, "Ratgeber Lymphödem & Lipödem", f'<script type="application/ld+json">{ld}</script>')
    main_ = (f'''<section class="hero"><div class="wrap"><div class="narrow">
<nav class="crumbs"><a href="../">Startseite</a> › Ratgeber</nav>
<span class="tag">Ratgeber</span><h1>Ratgeber Lymphödem &amp; Lipödem</h1>
<p class="lead">Artikel für Patientinnen und Patienten aus Deutschland – zu Verfahren, Ablauf einer Behandlung in Izmir und Nachsorge zu Hause. Verfasst und medizinisch geprüft von Doz. Dr. Tahsin Oğuz Acartürk.</p>
</div></div></section>
<section class="alt"><div class="wrap"><div class="narrow prose"><div class="rel">{cards}</div></div></div></section>''')
    open("de/blog/index.html", "w", encoding="utf-8").write(_sayfa(ust, alt, h, main_))
    # sitemap
    sm = open("sitemap.xml", encoding="utf-8").read()
    add = [f"  <url>\n    <loc>{BASE}/de/blog/</loc>\n    <lastmod>{max((p['date'] for p in live), default=TODAY)}</lastmod>\n    <priority>0.6</priority>\n  </url>"]
    add += [f"  <url>\n    <loc>{BASE}/de/blog/{p['slug']}.html</loc>\n    <lastmod>{p.get('updated', p['date'])}</lastmod>\n    <priority>0.7</priority>\n  </url>" for p in live]
    sm = sm.replace("</urlset>", "\n".join(add) + "\n</urlset>")
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    print(f"  de/blog: {len(live)} yazi yayinda, {len(future)} beklemede")


if __name__ == "__main__":
    main()
