# -*- coding: utf-8 -*-
"""
Blog birlestirmeleri (Kasim 2026 blog denetimi).

NEDEN: Search Console'da 28 blog yazisi "Kesfedildi - su anda dizine eklenmemis"
durumundaydi. Bunlarin bir kismi ayni arama niyetini hedefleyen ikiz yazilardi
(ayni cihaz icin iki yazi, ayni corap konusu icin iki yazi, "fil hastaligi" ile
"fil ayagi" icin ayri "nedir" yazilari). Ikizler Google'in gozunde birbirini
zayiflatir; tek ve daha kapsamli bir sayfa daha iyi sonuc verir.

NASIL: Kaynak yazinin secilen bolumleri ve SSS'leri hedef yaziya tasinir,
kaynak yazi BLOG listesinden cikarilir ve eski adresine hedefe yonlendiren
bir sayfa yazilir (_build_blog.py -> REDIRECTS). Orijinal metinler _blog.py'de
oldugu gibi durur; geri almak icin bu listeden ilgili satiri silmek yeterli.
"""

GUNCELLEME = "2026-11-06"

BIRLESTIR = [
    {"kaynak": "lenfodem-cihazi-kompresyon-pompasi",
     "hedef": "lenf-drenaj-cihazi-ise-yarar-mi",
     "bolumler": ["basinc", "beklenti"],          # hedefte "kanit" bolumunden sonra
     "sonra": "kanit",
     "sss": ["Ameliyat olduktan sonra cihaz kullanabilir miyim?"],
     "alanlar": {
         "title": "Lenf Drenaj Cihazı (Lenfödem Pompası) İşe Yarar mı? | Doç. Dr. T. Oğuz Acartürk",
         "ogtitle": "Lenf drenaj cihazı (lenfödem pompası) işe yarar mı?",
         "desc": "Lenf drenaj cihazı ve lenfödem pompası işe yarar mı? Nasıl çalışır, hangi basınçta kullanılır, kimlere uygundur, ne beklenmeli ve nasıl seçilir.",
     }},
    {"kaynak": "kompresyon-corabi-nasil-secilir",
     "hedef": "lenfodem-corabi-basi-giysisi",
     "bolumler": ["sinif", "olcu"],                # hedefte "duz-orgu" bolumunden sonra
     "sonra": "duz-orgu",
     "sss": ["Eczaneden hazır çorap alabilir miyim?", "Lipödemde de kullanılır mı?"],
     "alanlar": {
         "title": "Lenfödem Çorabı ve Bası Giysisi Nasıl Seçilir? | Doç. Dr. T. Oğuz Acartürk",
         "ogtitle": "Lenfödem çorabı ve bası giysisi nasıl seçilir?",
         "desc": "Lenfödem çorabı ve bası giysisi nasıl seçilir? Basınç sınıfı, düz örgü farkı, ölçü alma, kol kılıfı ve eldiven, bakım ve yenileme zamanı.",
         "h1": "Lenfödem çorabı ve bası giysisi nasıl seçilir?",
     }},
    {"kaynak": "fil-ayagi-nedir",
     "hedef": "fil-hastaligi-nedir",
     "bolumler": ["bakim"],                        # hedefte "enfeksiyon" bolumunden once
     "once": "enfeksiyon",
     "sss": ["Yürümek zararlı mı?", "Ayakkabı sorunu için ne yapılabilir?"],
     "basliklar": {"bakim": "Fil ayağında ayak bakımı neden bu kadar önemli?"},
     "alanlar": {
         "desc": "Fil hastalığı (fil ayağı, elefantiyazis) nedir, Türkiye'de görülen tablo hangisidir? İleri evre lenfödemle ilişkisi, bulgular, ayak bakımı ve tedavi.",
         "lead": "Fil hastalığı, tıptaki adıyla <strong>elefantiyazis</strong>, kol veya bacağın aşırı derecede şişip deri yapısının kalınlaşmasıyla giden ileri bir tablodur; bacakta görüldüğünde halk arasında <strong>fil ayağı</strong> da denir. Türkiye'de görülen vakaların neredeyse tamamı <strong>ileri evre lenfödemdir</strong> — yani tropik bölgelerdeki parazit hastalığı değil, lenf dolaşımının bozulmasına bağlı bir durumdur. Uygun yöntemlerle tedavi edilebilir ve ilerlemesi yavaşlatılabilir.",
     }},
]

REDIRECTS = {b["kaynak"]: b["hedef"] for b in BIRLESTIR}

# Metni sonradan duzeltilen yazilar (dil denetimi: "Durust cevap" vb. ifadeler
# kaldirildi). dateModified ve sitemap lastmod bu tarihi gosterir.
GUNCELLENEN = {
    "fil-hastaligi-hangi-bolum-bakar": GUNCELLEME,
    "fil-hastaligina-iyi-gelen-bitkiler": GUNCELLEME,
    "lva-ameliyati": GUNCELLEME,
    "hidradenitis-suppurativa-nedir": GUNCELLEME,
    "hidradenitis-suppurativa-ameliyati": GUNCELLEME,
    "hidradenitis-suppurativa-tekrarlar-mi": GUNCELLEME,
    "mikrotia-neden-olur": GUNCELLEME,
}


def uygula(blog):
    """BLOG listesini birlestirmelere gore yeniden kurar (yerinde degil, yeni liste)."""
    by = {}
    for p in blog:
        by.setdefault(p["slug"], p)          # BLOG'da ayni yazi birden fazla gecebilir
    for b in BIRLESTIR:
        src, dst = by.get(b["kaynak"]), by.get(b["hedef"])
        if not src or not dst:
            continue
        dst = dict(dst)
        secs = [dict(s) for s in src["sections"] if s["id"] in b["bolumler"]]
        for s in secs:
            if s["id"] in b.get("basliklar", {}):
                s["h2"] = b["basliklar"][s["id"]]
            s["id"] = "b-" + s["id"]          # hedefteki kimliklerle cakismasin
        hedef_secs = list(dst["sections"])
        if b.get("sonra"):
            i = next((k for k, s in enumerate(hedef_secs) if s["id"] == b["sonra"]), len(hedef_secs) - 1) + 1
        elif b.get("once"):
            i = next((k for k, s in enumerate(hedef_secs) if s["id"] == b["once"]), len(hedef_secs))
        else:
            i = len(hedef_secs)
        dst["sections"] = hedef_secs[:i] + secs + hedef_secs[i:]
        mevcut = {q for q, _ in dst["faqs"]}
        dst["faqs"] = list(dst["faqs"]) + [(q, a) for q, a in src["faqs"] if q in b["sss"] and q not in mevcut]
        kaynaklar = list(dst.get("sources") or [])
        for s in src.get("sources") or []:
            if s not in kaynaklar:
                kaynaklar.append(s)
        dst["sources"] = kaynaklar
        dst.update(b.get("alanlar", {}))
        dst["updated"] = GUNCELLEME
        by[b["hedef"]] = dst
    sonuc, gorulen = [], set()
    for p in blog:
        s = p["slug"]
        if s in REDIRECTS or s in gorulen:
            continue
        gorulen.add(s)
        p2 = by[s]
        if s in GUNCELLENEN and p2.get("updated", "") < GUNCELLENEN[s]:
            p2 = dict(p2, updated=GUNCELLENEN[s])
        sonuc.append(p2)
    return sonuc
