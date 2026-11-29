# -*- coding: utf-8 -*-
"""
Basliklarda kelimelerin bas harfini buyutur (hoca istegi, Kasim 2026).

- Yalnizca TR ve EN'de uygulanir. Almancada isimler zaten buyuk, digerleri
  bicimsel olarak buna uymaz; RU/AR'de dokunulmaz.
- Baglaclar ve soru eki kucuk kalir (TDK yazim kurali): ve, ile, veya, ya, da,
  de, ki, mi/mı/mu/mü ...; EN'de and, or, of, the, to, in, for, with ...
- Turkce i/ı -> İ/I donusumu dogru yapilir.
- HTML etiketlerinin (<strong> vb.) icine dokunmaz; yalnizca metni degistirir.
- Kaynak dosyalardaki metin degismez; donusum sayfa uretilirken yapilir.
"""
import re

_KUCUK = {
    "tr": {"ve", "ile", "veya", "ya", "da", "de", "ta", "te", "ki", "mi", "mı", "mu", "mü",
           "midir", "mıdır", "mudur", "müdür", "misiniz", "mısınız", "miyim", "mıyım",
           "muyum", "müyüm", "mısın", "misin", "musun", "müsün"},
    "en": {"a", "an", "and", "or", "of", "the", "to", "in", "on", "for", "with", "at", "by",
           "vs", "after", "from", "as"},
}

_TR_UP = {"i": "İ", "ı": "I"}


def _ilk_buyuk(w, lg):
    if not w:
        return w
    c = w[0]
    if lg == "tr" and c in _TR_UP:
        return _TR_UP[c] + w[1:]
    return c.upper() + w[1:]


def _kelime(m, lg, ilk):
    on, govde = m.group(1), m.group(2)
    if not govde:
        return m.group(0)
    kok = re.sub(r"[^\w]", "", govde.split("'")[0].split("’")[0]).lower()
    if not ilk[0] and kok in _KUCUK.get(lg, ()):
        ilk[0] = False
        return on + govde
    ilk[0] = False
    if not govde[0].isalpha() or govde[0].isupper():
        return on + govde
    return on + _ilk_buyuk(govde, lg)


def bb(metin, lg="tr"):
    """Baslik metnindeki kelimelerin bas harfini buyutur (TR, EN)."""
    if lg not in _KUCUK or not metin:
        return metin
    ilk = [True]
    parcalar = re.split(r"(<[^>]+>|&[a-zA-Z#0-9]+;)", metin)
    out = []
    for p in parcalar:
        if not p or p.startswith("<") or (p.startswith("&") and p.endswith(";")):
            out.append(p)
            continue
        # kelime: onunde bosluk/tire/tirnak/parantez olabilir
        p = re.sub(r"([\s\-–—/(“\"'‘«]*)([^\s\-–—/(“\"‘«]*)",
                   lambda m: _kelime(m, lg, ilk), p)
        out.append(p)
    return "".join(out)


def bb_html(sayfa, lg="tr"):
    """Sayfadaki tum <h1> ve <h2> basliklarina bb() uygular."""
    if lg not in _KUCUK:
        return sayfa
    return re.sub(r"(<h([12])\b[^>]*>)(.*?)(</h\2>)",
                  lambda m: m.group(1) + bb(m.group(3), lg) + m.group(4), sayfa, flags=re.S)


if __name__ == "__main__":
    for t in ["İzmir'de lenfödem tedavisi ve cerrahisi", "Lenfödem hangi tahlilde çıkar, nasıl anlaşılır?",
              "Köpek memesi hastalığının kesin çözümü var mı?", "Neden “kesin çözüm” demek zor?",
              "Yıllardır lenfödemim var, ameliyat için geç mi kaldım?", "LVA ile lenf nodu nakli",
              "Lenfödem ve varis farkı", "Mikrotia: ideal ameliyat yaşı", "Yanık izinde yağ ve kök hücre destekli tedavi",
              "ileri evre lenfödemde yaşam kalitesi", "Ön değerlendirme (çevrim içi) nasıl yapılır?"]:
        print(bb(t))
    print(bb("Lymphedema surgery and the role of LVA after cancer", "en"))
