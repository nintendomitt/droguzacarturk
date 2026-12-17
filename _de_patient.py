# -*- coding: utf-8 -*-
"""
Almanya'dan gelen hastalar icin Almanca bilgilendirme blogu.

Toplanti karari (16 Aralik 2026): saglik turizminin ilk pazari Almanya.
Akis: mesaj -> doktorla kisa video on gorusme -> asistan hastane bilgisi ve
kisiye ozel teklifi iletir -> hasta hazirsa rezervasyon.

Yalniz /de/ sayfalarinda gorunur: Almanca anasayfa (_ana_dil.py) ve
asagidaki SAYFALAR (_build.py bolum olarak ekler).
Mevzuat (RG 12.11.2025/33075 m.7): fiyat, indirim, "kostenlos" vaadi, sonuc
garantisi yok. Gorusme dili: Ingilizce, canli (klinik teyidi 17 Aralik 2026).
"Ucretsiz/kostenlos" ifadesi kullanilmaz (karar, 17 Aralik 2026).
"""

SAYFALAR = {"lenfodem", "bacakta-lenfodem", "kolda-lenfodem", "lipodem", "lipodem-nedir"}

ADIMLAR = [
    ("Nachricht senden",
     "Schreiben Sie uns per WhatsApp oder über das Kontaktformular. Eine kurze Beschreibung, "
     "vorhandene Befunde (z. B. Lymphszintigrafie, Arztbriefe) und Fotos der betroffenen "
     "Körperregion helfen bei der ersten Einschätzung."),
    ("Video-Vorgespräch",
     "In einem etwa 15-minütigen Live-Videogespräch auf Englisch spricht Doz. Dr. Acartürk persönlich mit Ihnen. "
     "Er klärt, ob eine Operation für Sie infrage kommt und welche Untersuchungen noch nötig sind."),
    ("Schriftliche Informationen",
     "Nach dem Gespräch erhalten Sie von unserer Assistenz schriftliche Informationen zu Klinik, "
     "Ablauf, voraussichtlicher Aufenthaltsdauer und ein individuelles Angebot."),
    ("Termin und Nachsorge",
     "Wenn Sie bereit sind, wird der Operationstermin festgelegt. Kontrolltermine nach Ihrer "
     "Rückkehr nach Deutschland sind per Video möglich; Kompressionsversorgung und "
     "Lymphdrainage werden bei Ihrem Therapeuten vor Ort fortgeführt."),
]

FAQ = [
    ("In welcher Sprache findet das Gespräch statt?",
     "Das Video-Vorgespräch mit Doz. Dr. Acartürk wird live auf Englisch geführt."),
    ("Kann ich mich vorab beraten lassen, ohne nach Izmir zu reisen?",
     "Ja. Die erste Einschätzung erfolgt anhand Ihrer Nachricht, Ihrer Befunde und eines kurzen "
     "Live-Videogesprächs auf Englisch. Die endgültige Operationsplanung erfolgt nach der persönlichen Untersuchung in Izmir."),
    ("Welche Unterlagen sollte ich vorbereiten?",
     "Hilfreich sind Arztbriefe, Befunde bildgebender Untersuchungen (Lymphszintigrafie, ICG-Lymphografie, "
     "MRT), Angaben zu bisherigen Behandlungen wie Kompression und Lymphdrainage sowie aktuelle Fotos."),
    ("Wie geht es nach meiner Rückkehr weiter?",
     "Kontrolltermine können per Video stattfinden. Kompressionsversorgung und manuelle Lymphdrainage "
     "werden in der Regel bei Ihrem Lymphtherapeuten in Deutschland fortgesetzt."),
]

WARN = ("Die Ergebnisse jedes chirurgischen Eingriffs können von Person zu Person variieren. "
        "Ob und welche Operation infrage kommt, wird erst nach der ärztlichen Untersuchung entschieden.")

H2 = "Behandlung in Izmir für Patientinnen und Patienten aus Deutschland"
LEAD = ("Viele unserer internationalen Anfragen zu Lymphödem und Lipödem kommen aus Deutschland. "
        "Der Ablauf ist bewusst einfach gehalten: Sie sprechen vor jeder Reiseentscheidung direkt mit dem Operateur.")


def bolum():
    """_build.py icin bolum (sections) kaydi."""
    return {"id": "deutschland", "tag": "Aus Deutschland", "h2": H2, "body": [
        LEAD,
        ("steps", ADIMLAR),
        ("h3", "Häufige Fragen von Patientinnen und Patienten aus Deutschland"),
        ("ul", [f"<strong>{q}</strong> {a}" for q, a in FAQ]),
        ("note", WARN),
    ]}


def ana_sayfa_html():
    """Almanca anasayfa icin, mevcut 'Ablauf' bolumunden sonra eklenen blok."""
    adim = "".join(f'<div class="step"><h3>{h}</h3><p>{p}</p></div>' for h, p in ADIMLAR)
    sss = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    return (
        '<section id="deutschland" style="background:var(--surface)"><div class="wrap">'
        '<div class="shead center"><p class="eyebrow">Patienten aus Deutschland</p>'
        f'<h2>{H2}</h2><p class="lead center">{LEAD}</p></div>'
        f'<div class="steps">{adim}</div>'
        f'<div class="faq" style="margin-top:34px">{sss}</div>'
        f'<p class="lead center" style="font-size:.86rem;margin-top:22px">{WARN}</p>'
        '<p class="center" style="margin-top:18px;text-align:center"><a href="blog/" style="color:var(--primary);text-decoration:underline">Ratgeber: Artikel zu Lymphödem- und Lipödem-Chirurgie →</a></p>'
        '</div></section>\n')
