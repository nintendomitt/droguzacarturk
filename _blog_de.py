# -*- coding: utf-8 -*-
"""
Almanca blog (/de/blog/) — Almanya pazari icin (toplanti karari, 16 Aralik 2026).
Uretici: _build_blog_de.py (_build_blog.py sonunda cagrilir; gunluk Action ile yayinlanir).

KONU SECIMI: Google otomatik tamamlama (hl=de, gl=de; 18 Aralik 2026):
"lymphödem op türkei", "lipödem op türkei erfahrungen", "lymphödem op vorher nachher",
"lipödem op was wird gemacht", "lipödem op arme", "lva lymphödem",
"vaskularisierter lymphknotentransfer", "lymphödem op wie lange krank".

KAYNAKLAR (acilip okundu, 11–18 Aralik 2026): gesund.bund.de (Bundesministerium fuer
Gesundheit), NHS, National Cancer Institute (PDQ). Krankenkasse / Kostenuebernahme
konulari bilerek yazilmadi (resmi kaynak bu oturumda acilamadi).

DIL VE MEVZUAT: Sie-Form, sachlich. Preis, "kostenlos", Garantie, Erfolgsquote yok.
Video-Vorgespraech: canli, Ingilizce (klinik teyidi 17 Aralik 2026).
"""

S_GBD_LY = ("Lymphödem — gesund.bund.de (Bundesministerium für Gesundheit)", "https://gesund.bund.de/lymphoedem")
S_NCI_HP = ("Lymphedema (PDQ®) – Health Professional Version — National Cancer Institute (NCI)",
            "https://www.cancer.gov/about-cancer/treatment/side-effects/lymphedema/lymphedema-hp-pdq")
S_NHS_LY = ("Lymphoedema — NHS (Großbritannien)", "https://www.nhs.uk/conditions/lymphoedema/")
S_NHS_PR = ("Lymphoedema: Prevention — NHS (Großbritannien)", "https://www.nhs.uk/conditions/lymphoedema/prevention/")
S_NHS_LIP = ("Lipoedema — NHS (Großbritannien)", "https://www.nhs.uk/conditions/lipoedema/")
S_NHS_LIPO = ("Liposuction — NHS (Großbritannien)",
              "https://www.nhs.uk/tests-and-treatments/cosmetic-procedures/cosmetic-surgery/liposuction/")

WARN = ("note", "Die Ergebnisse jedes chirurgischen Eingriffs können von Person zu Person variieren. "
                "Ob und welche Operation infrage kommt, wird erst nach der ärztlichen Untersuchung entschieden.")
VIDEO = ("Vor jeder Reiseentscheidung findet ein etwa 15-minütiges Live-Videogespräch auf Englisch "
         "mit Doz. Dr. Acartürk statt. Danach erhalten Sie schriftliche Informationen zu Klinik, Ablauf "
         "und Aufenthaltsdauer sowie ein individuelles Angebot.")

BLOG_DE = [

{"slug": "lymphoedem-op-tuerkei", "sources": [S_GBD_LY, S_NCI_HP, S_NHS_LY],
 "date": "2026-12-17", "cat": "Behandlung in Izmir",
 "title": "Lymphödem-OP in der Türkei: Ablauf von der Anfrage bis zur Nachsorge",
 "ogtitle": "Lymphödem-OP in der Türkei: Ablauf",
 "desc": "Lymphödem-Operation in Izmir: Vorabklärung per Nachricht und Video, Untersuchung, LVA oder Lymphknotentransfer, Rückkehr und Nachsorge in Deutschland.",
 "h1": "Lymphödem-OP in der Türkei: Ablauf von der Anfrage bis zur Nachsorge",
 "lead": "Eine Lymphödem-Operation in Izmir beginnt nicht mit der Reise, sondern mit einer <strong>Vorabklärung von zu Hause</strong>: Ihre Befunde, Fotos und ein Live-Videogespräch mit dem Operateur zeigen, ob eine Operation infrage kommt. Erst danach planen Sie Termin und Reise. Kompression und Lymphdrainage werden nach der Rückkehr bei Ihrem Therapeuten in Deutschland fortgeführt.",
 "watopic": "eine Lymphödem-OP in Izmir",
 "related": ["lenfodem", "bacakta-lenfodem", "kolda-lenfodem"],
 "sections": [
  {"id": "voraussetzung", "tag": "Voraussetzungen", "h2": "Wann kommt eine Operation infrage?", "body": [
   "Die Basis der Lymphödem-Behandlung ist die Komplexe Physikalische Entstauungstherapie (KPE) mit Lymphdrainage, Kompression, Bewegung und Hautpflege. Eine Operation kommt in der Regel erst infrage, wenn diese konservative Therapie nach etwa sechs Monaten keine ausreichende Besserung gebracht hat.",
   ("ul", ["Lymphovenöse Anastomose (LVA): eher in früheren Stadien mit noch funktionierenden Lymphgefäßen",
           "Vaskularisierter Lymphknotentransfer: eher bei fortgeschrittenem Lymphödem",
           "Lymphschonende Liposuktion: wenn die Schwellung überwiegend aus Fettgewebe besteht"])]},
  {"id": "ablauf", "tag": "Ablauf", "h2": "Ablauf Schritt für Schritt", "body": [
   ("steps", [("Anfrage", "Nachricht per WhatsApp oder Formular mit Arztbriefen, Bildgebung (z. B. Lymphszintigrafie, ICG-Lymphografie) und Fotos."),
              ("Video-Vorgespräch", VIDEO),
              ("Untersuchung in Izmir", "Persönliche Untersuchung, Messungen und gegebenenfalls ergänzende Bildgebung; danach endgültige Operationsplanung."),
              ("Operation und erste Tage", "Operation in einem Krankenhaus in Izmir; Kontrollen vor der Abreise."),
              ("Nachsorge in Deutschland", "Kompression und Lymphdrainage bei Ihrem Therapeuten; Kontrolltermine per Video.")])]},
  {"id": "vorbereitung", "tag": "Vorbereitung", "h2": "Was sollten Sie vorbereiten?", "body": [
   ("ul", ["Arztbriefe und OP-Berichte (z. B. nach Brustkrebs- oder gynäkologischer Operation)",
           "Befunde der Bildgebung",
           "Angaben zu bisheriger KPE, Kompressionsklasse und Erysipel-Episoden",
           "Aktuelle Fotos beider Arme oder Beine"]),
   "Weitere Informationen finden Sie auf unserer Seite <a href=\"../lenfodem-lipodem-cerrahisi.html\">Lymphödem-Chirurgie in Izmir</a>.",
   WARN]}],
 "faqs": [
  ("Kann ich mich vorab beraten lassen, ohne nach Izmir zu reisen?", "Ja. Die erste Einschätzung erfolgt anhand Ihrer Unterlagen und eines Live-Videogesprächs auf Englisch."),
  ("Muss ich vorher eine konservative Therapie gemacht haben?", "In der Regel ja. Eine Operation wird meist erst erwogen, wenn die KPE über etwa sechs Monate keine ausreichende Besserung gebracht hat."),
  ("Wer übernimmt die Nachsorge in Deutschland?", "Kompression und Lymphdrainage werden in der Regel bei Ihrem Lymphtherapeuten fortgeführt; ärztliche Kontrollen sind per Video möglich.")]},

{"slug": "lipoedem-op-tuerkei", "sources": [S_NHS_LIP, S_NHS_LIPO],
 "date": "2026-12-17", "cat": "Behandlung in Izmir",
 "title": "Lipödem-OP in der Türkei: Worauf Sie achten sollten",
 "ogtitle": "Lipödem-OP in der Türkei: worauf achten?",
 "desc": "Lipödem-OP im Ausland: Diagnose, lymphschonende Liposuktion, Anzahl der Sitzungen, Kompression und Nachsorge – die wichtigsten Fragen vor der Entscheidung.",
 "h1": "Lipödem-OP in der Türkei: Worauf Sie achten sollten",
 "lead": "Bei der Lipödem-Operation wird krankhaft vermehrtes Fettgewebe an Beinen und manchmal Armen mit einer <strong>lymphschonenden Liposuktion</strong> entfernt. Bevor Sie sich für eine Operation im Ausland entscheiden, sollten Diagnose, Operationsplan, Anzahl der Sitzungen und die Nachsorge zu Hause klar sein.",
 "watopic": "eine Lipödem-OP in Izmir",
 "related": ["lipodem", "lipodem-nedir"],
 "sections": [
  {"id": "fragen", "tag": "Checkliste", "h2": "Fragen vor der Entscheidung", "body": [
   ("ul", ["Ist die Diagnose Lipödem gesichert und von Lymphödem oder Adipositas abgegrenzt?",
           "Wer operiert – und spreche ich vorher persönlich mit dem Operateur?",
           "Welche Technik wird eingesetzt, und wie werden die Lymphgefäße geschont?",
           "Wie viele Sitzungen sind voraussichtlich nötig?",
           "Wie lange sollte ich in Izmir bleiben, und wie läuft die Nachsorge in Deutschland?"])]},
  {"id": "op", "tag": "Operation", "h2": "Was passiert bei der Operation?", "body": [
   "Die Liposuktion erfolgt meist in Vollnarkose. Zunächst wird eine Lösung ins Gewebe gegeben, dann wird das Fettgewebe über kleine Schnitte mit feinen Kanülen abgesaugt. Bei großen Flächen wird die Behandlung auf mehrere Sitzungen verteilt. Danach wird eine Kompressionsversorgung angelegt, die mehrere Wochen getragen wird.",
   ("note", "Liposuktion ist keine Behandlung von Übergewicht. Sie kommt bei Lipödem infrage, wenn Beschwerden trotz Kompression, Bewegung und gesunder Lebensweise bestehen bleiben.")]},
  {"id": "ablauf", "tag": "Ablauf", "h2": "So läuft die Planung bei uns", "body": [
   VIDEO,
   "Mehr zur Operation finden Sie auf unserer Seite <a href=\"../lipodem-cerrahisi.html\">Lipödem-Chirurgie in Izmir</a>.",
   WARN]}],
 "faqs": [
  ("Wie viele Operationen sind bei Lipödem nötig?", "Das hängt von der Ausdehnung ab. Bei großen Flächen werden meist mehrere Sitzungen geplant."),
  ("Wie lange muss ich Kompression tragen?", "Direkt nach der Operation und über mehrere Wochen; Dauer und Art legt der Operateur bei den Kontrollen fest."),
  ("Kommt das Lipödem nach der OP zurück?", "Abgesaugtes Fettgewebe bildet sich in der Regel nicht neu; bei Gewichtszunahme oder hormonellen Veränderungen kann verbliebenes Gewebe zunehmen.")]},

{"slug": "lva-lymphoedem", "sources": [S_NCI_HP, S_GBD_LY],
 "date": "2026-12-21", "cat": "Lymphödem",
 "title": "LVA beim Lymphödem: Was ist eine lymphovenöse Anastomose?",
 "ogtitle": "LVA: lymphovenöse Anastomose beim Lymphödem",
 "desc": "Bei der LVA werden gestaute Lymphgefäße unter dem Mikroskop mit kleinen Venen verbunden. Für wen sie infrage kommt, wie sie geplant wird und was danach wichtig ist.",
 "h1": "LVA beim Lymphödem: Was ist eine lymphovenöse Anastomose?",
 "lead": "Bei der lymphovenösen Anastomose (LVA) werden gestaute Lymphgefäße unter dem Operationsmikroskop mit <strong>sehr feinen Venen</strong> verbunden. So kann die Lymphflüssigkeit über einen neuen Weg in den Blutkreislauf abfließen. Die LVA ist ein minimal-invasiver Eingriff über kleine Schnitte und kommt vor allem in <strong>früheren Stadien</strong> infrage, wenn noch funktionierende Lymphgefäße vorhanden sind.",
 "watopic": "eine LVA-Operation",
 "related": ["lenfodem", "kolda-lenfodem"],
 "sections": [
  {"id": "wer", "tag": "Eignung", "h2": "Für wen kommt die LVA infrage?", "body": [
   ("ul", ["Lymphödem, das trotz konsequenter KPE nicht ausreichend zurückgeht",
           "Nachweis noch funktionierender Lymphgefäße, z. B. in der ICG-Lymphografie",
           "Eher frühere Stadien; bei fortgeschrittenem Befund werden andere Verfahren erwogen"])]},
  {"id": "planung", "tag": "Planung", "h2": "Wie wird die LVA geplant?", "body": [
   "Vor der Operation werden die Lymphgefäße mit bildgebenden Verfahren dargestellt, etwa mit Lymphszintigrafie und Indocyaningrün-(ICG-)Lymphografie. Daraus ergibt sich, an welchen Stellen Verbindungen angelegt werden können.",
   "Bei vollständiger Blockade und fortgeschrittenem Lymphödem kann ein <a href=\"lymphoedem-op-tuerkei.html\">anderer Operationsplan</a> sinnvoller sein, etwa ein Lymphknotentransfer."]},
  {"id": "danach", "tag": "Danach", "h2": "Was ist nach der LVA wichtig?", "body": [
   "Kompression und Lymphdrainage werden nach der Operation fortgeführt und je nach Messwerten schrittweise angepasst. Ob und wie weit die Kompression reduziert werden kann, wird bei den Kontrollen entschieden.",
   "Mehr Informationen: <a href=\"../lenfodem-lipodem-cerrahisi.html\">Lymphödem-Chirurgie in Izmir</a>.",
   WARN]}],
 "faqs": [
  ("Wie groß sind die Gefäße bei der LVA?", "Die verbundenen Lymphgefäße und Venen sind meist kleiner als einen Millimeter; deshalb wird unter dem Mikroskop operiert."),
  ("Brauche ich nach der LVA noch Kompression?", "Ja, zunächst weiterhin. Eine Reduktion wird nur anhand der Kontrollmessungen geplant."),
  ("Ist die LVA auch am Bein möglich?", "Ja, die LVA wird sowohl bei Arm- als auch bei Beinlymphödem eingesetzt.")]},

{"slug": "lymphknotentransfer", "sources": [S_NCI_HP],
 "date": "2026-12-24", "cat": "Lymphödem",
 "title": "Vaskularisierter Lymphknotentransfer: Für wen kommt er infrage?",
 "ogtitle": "Vaskularisierter Lymphknotentransfer beim Lymphödem",
 "desc": "Beim vaskularisierten Lymphknotentransfer werden gesunde Lymphknoten mit ihren Blutgefäßen in die betroffene Region verpflanzt. Eignung, Ablauf und Nachsorge.",
 "h1": "Vaskularisierter Lymphknotentransfer: Für wen kommt er infrage?",
 "lead": "Beim vaskularisierten Lymphknotentransfer werden <strong>gesunde Lymphknoten zusammen mit ihren Blutgefäßen</strong> aus einer anderen Körperregion entnommen und in den betroffenen Arm oder das Bein verpflanzt. Die Gefäße werden mikrochirurgisch angeschlossen. Ziel ist es, neue Abflusswege für die Lymphe zu schaffen. Das Verfahren wird eher bei <strong>fortgeschrittenem</strong> Lymphödem erwogen.",
 "watopic": "einen Lymphknotentransfer",
 "related": ["lenfodem", "bacakta-lenfodem"],
 "sections": [
  {"id": "eignung", "tag": "Eignung", "h2": "Wann wird ein Lymphknotentransfer erwogen?", "body": [
   ("ul", ["Fortgeschrittenes Lymphödem trotz konsequenter KPE",
           "Wenn in der Bildgebung kaum noch funktionierende Lymphgefäße für eine LVA vorhanden sind",
           "Häufig nach Brustkrebsbehandlung mit Entfernung der Achsellymphknoten"]),
   "Für frühere Stadien mit erhaltenen Lymphgefäßen ist häufig die <a href=\"lva-lymphoedem.html\">LVA</a> die naheliegendere Option."]},
  {"id": "ablauf", "tag": "Ablauf", "h2": "Wie läuft die Operation ab?", "body": [
   "Die Lymphknoten werden mit ihrer Arterie und Vene entnommen und in der betroffenen Region an Blutgefäße angeschlossen. Die neuen Abflusswege entwickeln sich über Monate. In dieser Zeit wird die Kompression fortgeführt.",
   ("note", "Die Studienlage zum Lymphknotentransfer ist noch begrenzt, zeigt aber in ausgewählten Fällen Verbesserungen von Umfang und Lebensqualität. Die Auswahl der Patientinnen und Patienten anhand der Bildgebung ist entscheidend.")]},
  {"id": "mehr", "tag": "Mehr", "h2": "Weitere Informationen", "body": [
   "Den Ablauf einer Behandlung in Izmir beschreibt unser Artikel <a href=\"lymphoedem-op-tuerkei.html\">Lymphödem-OP in der Türkei</a>. Allgemeine Informationen: <a href=\"../lenfodem-lipodem-cerrahisi.html\">Lymphödem-Chirurgie in Izmir</a>.",
   WARN]}],
 "faqs": [
  ("Woher werden die Lymphknoten entnommen?", "Aus einer Region mit ausreichend gesunden Lymphknoten; die Entnahmestelle wird so gewählt, dass der dortige Lymphabfluss geschont wird."),
  ("Wann zeigt sich die Wirkung?", "Die neuen Abflusswege entwickeln sich über Monate; die Kompression wird in dieser Zeit fortgeführt."),
  ("Kann man LVA und Lymphknotentransfer kombinieren?", "Ja, je nach Befund können Verfahren kombiniert werden.")]},

{"slug": "lipoedem-op-was-wird-gemacht", "sources": [S_NHS_LIPO, S_NHS_LIP],
 "date": "2026-12-28", "cat": "Lipödem",
 "title": "Lipödem-OP: Was wird gemacht? Ablauf am Operationstag",
 "ogtitle": "Lipödem-OP: was wird gemacht?",
 "desc": "Narkose, Tumeszenzlösung, Absaugung mit feinen Kanülen, Kompression: was bei der Lipödem-Operation passiert und was in den ersten Wochen danach normal ist.",
 "h1": "Lipödem-OP: Was wird gemacht?",
 "lead": "Bei der Lipödem-Operation wird krankhaft vermehrtes Fettgewebe über kleine Schnitte mit <strong>feinen Kanülen</strong> abgesaugt. Dabei wird entlang der Beinachse und möglichst schonend gearbeitet, um die Lymphgefäße nicht zu verletzen. Direkt nach dem Eingriff wird eine Kompressionsversorgung angelegt.",
 "watopic": "eine Lipödem-OP",
 "related": ["lipodem"],
 "sections": [
  {"id": "ablauf", "tag": "OP-Tag", "h2": "Ablauf am Operationstag", "body": [
   ("steps", [("Anzeichnen", "Die zu behandelnden Bereiche werden im Stehen markiert."),
              ("Narkose", "Meist Vollnarkose; für die untere Körperhälfte kommt auch eine Regionalanästhesie infrage."),
              ("Tumeszenzlösung", "Eine Lösung mit Betäubungsmittel und blutstillenden Zusätzen wird ins Gewebe gegeben."),
              ("Absaugung", "Das Fettgewebe wird über kleine Schnitte mit feinen Kanülen abgesaugt, wasser- (WAL) oder vibrationsassistiert (PAL)."),
              ("Kompression", "Anlegen der Kompressionsversorgung; die meisten bleiben eine Nacht im Krankenhaus.")])]},
  {"id": "danach", "tag": "Danach", "h2": "Was ist in den ersten Wochen normal?", "body": [
   ("ul", ["Blutergüsse und Schwellung, die über Wochen bis Monate abklingen",
           "Vorübergehendes Taubheitsgefühl",
           "Flüssigkeit aus den Einstichstellen in den ersten Tagen",
           "Leichte Bewegung früh, anstrengender Sport erst nach Rücksprache"]),
   ("note", "Bei einseitiger, schmerzhafter Beinschwellung, Atemnot oder Fieber wenden Sie sich umgehend an einen Arzt.")]},
  {"id": "mehr", "tag": "Mehr", "h2": "Planung und Ablauf in Izmir", "body": [
   "Worauf Sie bei einer Operation im Ausland achten sollten, lesen Sie in <a href=\"lipoedem-op-tuerkei.html\">Lipödem-OP in der Türkei</a>. Mehr zur Methode: <a href=\"../lipodem-cerrahisi.html\">Lipödem-Chirurgie in Izmir</a>.",
   WARN]}],
 "faqs": [
  ("Wie lange dauert eine Lipödem-OP?", "Je nach Fläche meist einige Stunden. Große Flächen werden auf mehrere Sitzungen verteilt."),
  ("Wann kann ich wieder laufen?", "In der Regel am selben oder am nächsten Tag; frühe Bewegung unterstützt die Heilung."),
  ("Was sind mögliche Risiken?", "Blutergüsse, Schwellung, vorübergehende Taubheit und Unebenheiten; selten Blutung, Infektion oder Thrombose. Die Risiken werden im Vorgespräch individuell besprochen.")]},

{"slug": "lymphoedem-op-wann-sinnvoll", "sources": [S_GBD_LY, S_NCI_HP],
 "date": "2026-12-31", "cat": "Lymphödem",
 "title": "Wann ist eine Lymphödem-OP sinnvoll?",
 "ogtitle": "Wann ist eine Lymphödem-Operation sinnvoll?",
 "desc": "Eine Lymphödem-Operation wird meist erst erwogen, wenn die konservative Therapie nach etwa sechs Monaten nicht ausreicht. Welche Befunde für welches Verfahren sprechen.",
 "h1": "Wann ist eine Lymphödem-OP sinnvoll?",
 "lead": "Die Behandlung des Lymphödems beginnt mit der <strong>Komplexen Physikalischen Entstauungstherapie (KPE)</strong>. Eine Operation kommt in der Regel erst infrage, wenn diese nach etwa <strong>sechs Monaten</strong> keine ausreichende Besserung gebracht hat. Welches Verfahren sinnvoll ist, hängt vom Stadium, von der Bildgebung und davon ab, ob die Schwellung eher aus Flüssigkeit oder aus Fettgewebe besteht.",
 "watopic": "eine Lymphödem-OP",
 "related": ["lenfodem", "lenfodem-evreleri"],
 "sections": [
  {"id": "zeichen", "tag": "Hinweise", "h2": "Was spricht für eine operative Abklärung?", "body": [
   ("ul", ["Schwellung nimmt trotz konsequenter KPE zu",
           "Wiederkehrende Wundrosen (Erysipel)",
           "Zunehmende Verhärtung des Gewebes",
           "Deutliche Einschränkung im Alltag trotz Kompression"])]},
  {"id": "verfahren", "tag": "Verfahren", "h2": "Welches Verfahren passt zu welchem Befund?", "body": [
   ("table", ["Befund", "Mögliches Verfahren"],
    [["Frühes Stadium, funktionierende Lymphgefäße", "Lymphovenöse Anastomose (LVA)"],
     ["Fortgeschritten, kaum funktionierende Lymphgefäße", "Vaskularisierter Lymphknotentransfer"],
     ["Nicht eindrückbare Schwellung, überwiegend Fettgewebe", "Lymphschonende Liposuktion"],
     ["Gemischter Befund", "Kombination mehrerer Verfahren"]]),
   "Mehr zu den einzelnen Verfahren: <a href=\"lva-lymphoedem.html\">LVA</a> und <a href=\"lymphknotentransfer.html\">Lymphknotentransfer</a>."]},
  {"id": "ablauf", "tag": "Abklärung", "h2": "Wie läuft die Abklärung ab?", "body": [
   VIDEO,
   "Den gesamten Ablauf beschreibt <a href=\"lymphoedem-op-tuerkei.html\">Lymphödem-OP in der Türkei</a>.",
   WARN]}],
 "faqs": [
  ("Ist eine Operation besser als Lymphdrainage?", "Die Verfahren ergänzen sich. Die KPE bleibt die Basis; eine Operation kann sie in geeigneten Fällen ergänzen."),
  ("Ist es für eine Operation zu spät?", "Auch bei fortgeschrittenem Lymphödem gibt es operative Möglichkeiten, etwa den Lymphknotentransfer oder die lymphschonende Liposuktion."),
  ("Welche Untersuchungen sind vorher nötig?", "Meist Lymphszintigrafie und/oder ICG-Lymphografie sowie Umfangs- oder Volumenmessungen.")]},

{"slug": "lymphoedem-op-vorher-nachher", "sources": [S_NCI_HP, S_GBD_LY],
 "date": "2027-01-04", "cat": "Lymphödem",
 "title": "Lymphödem-OP vorher-nachher: Was ist realistisch?",
 "ogtitle": "Lymphödem-OP vorher-nachher: realistische Erwartungen",
 "desc": "Was Vorher-Nachher-Bilder nach einer Lymphödem-Operation zeigen und was nicht: Zeitverlauf, Kompression, Messungen und realistische Erwartungen.",
 "h1": "Lymphödem-OP vorher-nachher: Was ist realistisch?",
 "lead": "Vorher-Nachher-Bilder zeigen, wie sich Umfang und Form eines Arms oder Beins nach einer Lymphödem-Operation verändern können. Sie zeigen aber immer <strong>einen einzelnen Verlauf</strong>. Wie stark und wie schnell sich ein Lymphödem bessert, hängt vom Stadium, vom gewählten Verfahren und von der konsequenten Nachbehandlung ab.",
 "watopic": "eine Lymphödem-OP",
 "related": ["bacakta-lenfodem", "lenfodem"],
 "sections": [
  {"id": "verlauf", "tag": "Zeitverlauf", "h2": "Wie verläuft die Veränderung?", "body": [
   ("ul", ["Nach der LVA kann sich die Schwellung über Wochen bis Monate verändern",
           "Nach dem Lymphknotentransfer entwickeln sich neue Abflusswege über Monate",
           "Nach der Liposuktion ist die Volumenreduktion früher sichtbar; die Kompression bleibt dauerhaft wichtig"]),
   "Verlässlicher als Fotos sind wiederholte Umfangs- oder Volumenmessungen beider Arme oder Beine."]},
  {"id": "bilder", "tag": "Beispiele", "h2": "Beispiele aus unserer Praxis", "body": [
   "Auf unserer Seite <a href=\"../bacakta-lenfodem.html#sonuc\">Lymphödem des Beins</a> zeigen wir zwei Fälle vor und nach der Operation – jeweils mit Aufnahmedatum und mit schriftlicher Einwilligung der Betroffenen.",
   ("note", "Die Ergebnisse jedes chirurgischen Eingriffs können von Person zu Person variieren. Abbildungen einzelner Verläufe sind kein Versprechen für andere Patientinnen und Patienten.")]},
  {"id": "erwartung", "tag": "Erwartungen", "h2": "Realistische Ziele", "body": [
   ("ul", ["Weniger Schwellung und Schweregefühl", "Weniger Erysipel-Episoden", "Bessere Passform von Kleidung und Schuhen", "In manchen Fällen geringerer Kompressionsbedarf"]),
   "Mehr zur Planung: <a href=\"lymphoedem-op-wann-sinnvoll.html\">Wann ist eine Lymphödem-OP sinnvoll?</a>"]}],
 "faqs": [
  ("Verschwindet das Lymphödem nach der OP vollständig?", "Ein Lymphödem ist eine chronische Erkrankung. Ziel der Operation ist eine deutliche Linderung; das Ausmaß ist individuell."),
  ("Kann ich nach der OP auf Kompression verzichten?", "Bei manchen Patientinnen und Patienten kann sie reduziert werden; das wird anhand der Messwerte entschieden."),
  ("Warum sind Fotos allein nicht aussagekräftig?", "Licht, Haltung und Tageszeit beeinflussen Fotos. Messungen sind verlässlicher.")]},

{"slug": "lipoedem-arme-op", "sources": [S_NHS_LIP, S_NHS_LIPO],
 "date": "2027-01-07", "cat": "Lipödem",
 "title": "Lipödem an den Armen: Ist eine Operation möglich?",
 "ogtitle": "Lipödem an den Armen: OP möglich?",
 "desc": "Lipödem kann neben den Beinen auch die Arme betreffen, die Hände bleiben meist frei. Typische Zeichen, Abgrenzung zum Lymphödem und lymphschonende Liposuktion.",
 "h1": "Lipödem an den Armen: Ist eine Operation möglich?",
 "lead": "Lipödem betrifft vor allem Hüften, Oberschenkel und Unterschenkel, kann aber auch die <strong>Arme</strong> betreffen. Typisch ist eine Fettvermehrung an Ober- und Unterarmen, während die <strong>Hände meist frei bleiben</strong>. Wenn Schmerzen und Schweregefühl trotz Kompression bestehen bleiben, kann eine lymphschonende Liposuktion auch an den Armen infrage kommen.",
 "watopic": "eine Lipödem-OP an den Armen",
 "related": ["lipodem", "lipodem-nedir"],
 "sections": [
  {"id": "zeichen", "tag": "Zeichen", "h2": "Typische Zeichen am Arm", "body": [
   ("ul", ["Beidseitige, symmetrische Fettvermehrung", "Hände nicht betroffen", "Druckschmerz und leichte Blutergüsse", "Weiche, kühle Haut, teils mit Dellen"]),
   ("note", "Eine einseitige Armschwellung, besonders nach einer Brustkrebsbehandlung, spricht eher für ein Lymphödem und sollte ärztlich abgeklärt werden.")]},
  {"id": "op", "tag": "Operation", "h2": "Wie wird an den Armen operiert?", "body": [
   "Das Fettgewebe wird über kleine Schnitte mit feinen Kanülen abgesaugt, dabei wird lymphschonend entlang der Armachse gearbeitet. Arme und Beine werden in der Regel in getrennten Sitzungen behandelt. Danach wird eine Kompressionsversorgung für die Arme angelegt.",
   "Den Ablauf am OP-Tag beschreibt <a href=\"lipoedem-op-was-wird-gemacht.html\">Lipödem-OP: Was wird gemacht?</a>"]},
  {"id": "mehr", "tag": "Mehr", "h2": "Planung", "body": [
   VIDEO,
   "Mehr zur Methode: <a href=\"../lipodem-cerrahisi.html\">Lipödem-Chirurgie in Izmir</a>.",
   WARN]}],
 "faqs": [
  ("Kann man Arme und Beine gleichzeitig operieren?", "In der Regel werden sie in getrennten Sitzungen behandelt, um die abgesaugte Menge pro Eingriff zu begrenzen."),
  ("Bleibt Hautüberschuss an den Armen?", "Das hängt von der Hautelastizität ab; bei deutlichem Überschuss kann später eine Straffung erwogen werden."),
  ("Hilft Kompression auch am Arm?", "Ja, Kompressionsärmel können Schmerzen und Schweregefühl lindern.")]},

{"slug": "nachsorge-in-deutschland", "sources": [S_GBD_LY, S_NHS_PR],
 "date": "2027-01-11", "cat": "Behandlung in Izmir",
 "title": "Nachsorge nach einer OP im Ausland: Kompression und Lymphdrainage in Deutschland",
 "ogtitle": "Nachsorge in Deutschland nach OP im Ausland",
 "desc": "Nach einer Lymphödem- oder Lipödem-OP in Izmir geht die Behandlung zu Hause weiter: Kompression, Lymphdrainage, Hautpflege, Warnzeichen und Video-Kontrollen.",
 "h1": "Nachsorge nach einer OP im Ausland: Kompression und Lymphdrainage in Deutschland",
 "lead": "Nach einer Lymphödem- oder Lipödem-Operation in Izmir geht die Behandlung zu Hause weiter. <strong>Kompression, Lymphdrainage, Bewegung und Hautpflege</strong> werden bei Ihrem Therapeuten in Deutschland fortgeführt; ärztliche Kontrollen sind per Video möglich. Eine gute Abstimmung vor der Abreise erleichtert die Übergabe.",
 "watopic": "die Nachsorge in Deutschland",
 "related": ["lenfodem", "lipodem"],
 "sections": [
  {"id": "vorher", "tag": "Vor der Abreise", "h2": "Was Sie vor der Abreise mitnehmen sollten", "body": [
   ("ul", ["Arztbrief/OP-Bericht (auf Englisch) für Ihre Ärztin oder Ihren Arzt in Deutschland",
           "Empfehlung zu Art und Dauer der Kompression",
           "Hinweise zur Wundversorgung und zum Fadenzug",
           "Termine für Video-Kontrollen"])]},
  {"id": "zuhause", "tag": "Zu Hause", "h2": "Nachsorge zu Hause", "body": [
   ("steps", [("Kompression", "Wie verordnet tragen; bei Druckstellen oder Schmerzen die Passform prüfen lassen."),
              ("Lymphdrainage", "Fortführung bei Ihrem Lymphtherapeuten nach Absprache."),
              ("Hautpflege", "Haut sauber und gepflegt halten, kleine Verletzungen sofort desinfizieren."),
              ("Bewegung", "Schrittweise steigern; Sport nach Rücksprache.")])]},
  {"id": "warnzeichen", "tag": "Warnzeichen", "h2": "Wann sollten Sie sofort einen Arzt aufsuchen?", "body": [
   ("note", "Bei Rötung, Überwärmung, zunehmenden Schmerzen, Fieber oder Schüttelfrost (mögliche Wundrose), bei einseitiger schmerzhafter Beinschwellung oder Atemnot wenden Sie sich umgehend an einen Arzt vor Ort oder an den Notdienst (112)."),
   "Den gesamten Ablauf beschreibt <a href=\"lymphoedem-op-tuerkei.html\">Lymphödem-OP in der Türkei</a>.",
   WARN]}],
 "faqs": [
  ("Wer verordnet in Deutschland Lymphdrainage und Kompression?", "In der Regel Ihre Hausärztin bzw. Ihr Hausarzt oder eine Fachärztin bzw. ein Facharzt; bringen Sie dafür den Arztbrief mit."),
  ("Wie finden die Kontrollen statt?", "Per Video; bei Bedarf senden Sie vorab Fotos und Messwerte."),
  ("Wann kann ich nach der OP fliegen?", "Der Zeitpunkt wird vor der Entlassung individuell festgelegt; auf dem Flug wird die Kompression getragen.")]},

{"slug": "liposuktion-beim-lymphoedem", "sources": [S_NCI_HP, S_GBD_LY],
 "date": "2027-01-14", "cat": "Lymphödem",
 "title": "Liposuktion beim Lymphödem: Wann ist sie sinnvoll?",
 "ogtitle": "Liposuktion beim Lymphödem",
 "desc": "Bei lange bestehendem Lymphödem besteht die Schwellung oft aus Fettgewebe. Dann kann eine Liposuktion das Volumen reduzieren – Kompression bleibt danach wichtig.",
 "h1": "Liposuktion beim Lymphödem: Wann ist sie sinnvoll?",
 "lead": "Bei lange bestehendem Lymphödem besteht die Schwellung oft nicht mehr nur aus Flüssigkeit, sondern zunehmend aus <strong>Fettgewebe</strong>. Lässt sich die Schwellung nicht mehr eindrücken, kann eine Liposuktion das überschüssige Gewebe entfernen. Die <strong>Kompression</strong> bleibt danach ein fester Bestandteil der Behandlung.",
 "watopic": "eine Liposuktion beim Lymphödem",
 "related": ["lenfodem", "kolda-lenfodem"],
 "sections": [
  {"id": "wann", "tag": "Eignung", "h2": "Wann kommt sie infrage?", "body": [
   ("table", ["Befund", "Bedeutung"],
    [["Delle bleibt nach Fingerdruck", "Überwiegend Flüssigkeit; eher LVA oder Lymphknotentransfer"],
     ["Keine Delle, festes Gewebe", "Überwiegend Fettgewebe; Liposuktion kann infrage kommen"]]),
   "In Studien wurden nach Liposuktion bei ausgewählten Patientinnen mit Armlymphödem eine deutliche Volumenreduktion und weniger Erysipel-Episoden beschrieben."]},
  {"id": "danach", "tag": "Danach", "h2": "Was ist nach der Liposuktion wichtig?", "body": [
   ("ul", ["Kompression direkt nach der OP und langfristig", "Regelmäßige Umfangsmessungen", "Bei Hautüberschuss ggf. spätere Straffung"]),
   "Die Liposuktion stellt den Lymphabfluss nicht wieder her; deshalb ist die dauerhafte Kompression so wichtig."]},
  {"id": "mehr", "tag": "Mehr", "h2": "Weitere Verfahren", "body": [
   "Einen Überblick gibt <a href=\"lymphoedem-op-wann-sinnvoll.html\">Wann ist eine Lymphödem-OP sinnvoll?</a> sowie unsere Seite <a href=\"../lenfodem-lipodem-cerrahisi.html\">Lymphödem-Chirurgie in Izmir</a>.",
   WARN]}],
 "faqs": [
  ("Ist das die gleiche Liposuktion wie bei Lipödem?", "Die Technik ist ähnlich, Ziel und Nachsorge unterscheiden sich: Beim Lymphödem ist die dauerhafte Kompression entscheidend."),
  ("Wird das Lymphödem dadurch geheilt?", "Nein, das Volumen wird reduziert; der gestörte Lymphabfluss bleibt bestehen."),
  ("Kann man Liposuktion mit LVA kombinieren?", "Ja, je nach Befund können Verfahren kombiniert werden.")]},
]
