# -*- coding: utf-8 -*-
"""Kisa cevap bloklari (yapay zeka gorunurlugu icin).

Perplexity / ChatGPT / Google AI ozeti gibi sistemler, soruya dogrudan cevap
veren kisa paragraflari alintilamayi tercih eder. Her blok, hastanin yazdigi
yerel bir soruyu (ornegin "izmir lenfodem cerrahi kime gidilir") ve 2-3
cumlelik net bir cevabi icerir. Sayfada lead'in altinda gorunur, ayrica
FAQPage JSON-LD'ye ilk soru olarak eklenir.

TR sayfalarda KISA, Almanca sayfalarda KISA_DE gosterilir. Mevzuat: "en iyi, tek, kesin, garanti" yok;
baska hekim/brans kucumsenmez; oran ve fiyat yok.
"""

KISA = {
    "lenfodem": (
        "İzmir'de lenfödem ameliyatını hangi doktor yapar?",
        "Lenfödemin cerrahi tedavisi; lenfatikovenöz anastomoz (LVA), lenf nodu nakli ve lenf "
        "damarlarını koruyan liposuction gibi yöntemlerle, mikrocerrahi deneyimi olan plastik, "
        "rekonstrüktif ve estetik cerrahi uzmanlarınca yapılır. İzmir'de Doç. Dr. Tahsin Oğuz "
        "Acartürk, Bayraklı'daki muayenehanesinde kol ve bacak lenfödemi için cerrahi "
        "değerlendirme yapmaktadır. Bası tedavisi ve lenf drenajı tedavinin temelidir; cerrahi, "
        "bu tedavilerle birlikte planlanır.",
    ),
    "lenfodem-hangi-doktor": (
        "Lenfödem için hangi doktora gidilir?",
        "Lenfödemin tanısında ve ameliyatsız tedavisinde fiziksel tıp ve rehabilitasyon uzmanları, "
        "cerrahi tedavisinde ise mikrocerrahi yapan plastik, rekonstrüktif ve estetik cerrahi "
        "uzmanları görev alır. Bası tedavisine rağmen şişliği artan ya da tekrarlayan enfeksiyon "
        "geçiren hastalarda cerrahi değerlendirme de planlanabilir. İzmir Bayraklı'da Doç. Dr. "
        "Tahsin Oğuz Acartürk, LVA ve lenf nodu nakli için değerlendirme yapmaktadır.",
    ),
    "kolda-lenfodem": (
        "Meme kanseri sonrası kol şişmesi için İzmir'de kime başvurulur?",
        "Meme kanseri tedavisinden sonra kolda başlayan şişlik lenfödem olabilir ve önce bası "
        "tedavisi ile lenf drenajı uygulanır. Şişlik bu tedavilere rağmen sürüyorsa, lenfödem "
        "cerrahisi yapan plastik, rekonstrüktif ve estetik cerrahi uzmanına başvurulabilir. "
        "İzmir Bayraklı'da Doç. Dr. Tahsin Oğuz Acartürk, kol lenfödeminde LVA ve lenf nodu "
        "nakli için cerrahi değerlendirme yapmaktadır.",
    ),
    "bacakta-lenfodem": (
        "İzmir'de bacak lenfödemi için cerrahi değerlendirme nerede yapılır?",
        "Bacak lenfödeminde cerrahi seçenekler; tıkalı lenf damarlarının toplardamarlara "
        "bağlandığı LVA, lenf nodu nakli ve ileri evrede biriken dokunun lenf damarları "
        "korunarak alınmasıdır. İzmir Bayraklı'da Doç. Dr. Tahsin Oğuz Acartürk, bacak "
        "lenfödemi olan hastalarda evreye göre uygun yöntemi belirlemek için cerrahi "
        "değerlendirme yapmaktadır.",
    ),
    "lipodem": (
        "İzmir'de lipödem ameliyatını hangi doktor yapar?",
        "Lipödem ameliyatı, lenf damarlarını koruyan liposuction teknikleriyle (WAL / PAL) "
        "plastik, rekonstrüktif ve estetik cerrahi uzmanlarınca yapılır. İzmir'de Doç. Dr. "
        "Tahsin Oğuz Acartürk, Bayraklı'daki muayenehanesinde lipödem cerrahisini lenfatik "
        "yapıları koruyan liposuction ile uygulamaktadır; tutulan alanın genişliğine göre "
        "genellikle 1–3 seans planlanır.",
    ),
    "lipodem-hangi-doktor": (
        "Lipödeme hangi doktor bakar?",
        "Lipödemin tanısında ve ameliyatsız tedavisinde fiziksel tıp ve rehabilitasyon ile damar "
        "hastalıklarıyla ilgilenen hekimler, cerrahi tedavisinde ise plastik, rekonstrüktif ve "
        "estetik cerrahi uzmanları görev alır. İzmir Bayraklı'da Doç. Dr. Tahsin Oğuz Acartürk, "
        "lipödem cerrahisi için lenf damarlarını koruyan liposuction ile değerlendirme "
        "yapmaktadır.",
    ),
    "mikrotia": (
        "İzmir'de mikrotia ameliyatını kim yapar?",
        "Mikrotia (doğuştan küçük ya da gelişmemiş kulak) onarımı, kulak rekonstrüksiyonu "
        "deneyimi olan plastik cerrahlarca yapılır. İzmir Bayraklı'da Doç. Dr. Tahsin Oğuz "
        "Acartürk, kulağı çocuğun kendi kaburga kıkırdağından hazırlanan bir iskeletle, "
        "aralarında yaklaşık 12 ay bulunan iki aşamada onarmaktadır. İşitme değerlendirmesi "
        "kulak burun boğaz uzmanlarıyla birlikte planlanır.",
    ),
    "hidradenit": (
        "İzmir'de hidradenitis suppurativa ameliyatı kim yapar?",
        "İlerlemiş evre hidradenitis suppurativada tünelleşmiş hastalıklı dokunun çıkarılması "
        "ve bölgenin flep ya da greftle onarılması, plastik, rekonstrüktif ve estetik cerrahi "
        "uzmanlarınca yapılır. İzmir Bayraklı'da Doç. Dr. Tahsin Oğuz Acartürk, koltuk altı, "
        "kasık ve meme altı bölgelerinde hidradenit cerrahisi ve onarımı uygulamaktadır.",
    ),
    "yanik": (
        "İzmir'de yanık ameliyatını hangi doktor yapar?",
        "Yanık sonrası deri nakli, çekintilerin (kontraktür) açılması ve iz onarımı plastik, "
        "rekonstrüktif ve estetik cerrahi uzmanlarınca yapılır. Geniş ve yeni yanıklar yanık "
        "merkezlerinde tedavi edilir; yara kapandıktan sonra kalan çekinti ve izler için İzmir "
        "Bayraklı'da Doç. Dr. Tahsin Oğuz Acartürk ile planlı onarım değerlendirmesi "
        "yapılabilir.",
    ),
    "alt-ekstremite": (
        "İzmir'de mikrocerrahi ile doku onarımı yapan uzman kim?",
        "Kemiği açıkta kalan kırıklar, kapanmayan yaralar ve geniş doku kayıpları; vücudun başka "
        "bir bölgesinden damarlarıyla birlikte aktarılan dokuyla (serbest flep) mikrocerrahi "
        "yöntemle onarılır. İzmir Bayraklı'da Doç. Dr. Tahsin Oğuz Acartürk, 600'ü aşkın "
        "mikrocerrahi vaka deneyimiyle bacak, ayak, baş-boyun ve meme onarımlarında serbest flep "
        "cerrahisi uygulamaktadır.",
    ),
}


KISA_DE = {
    "lenfodem": (
        "Wo kann man in der Türkei eine Lymphödem-Operation machen lassen?",
        "Lymphödem-Operationen wie die lymphovenöse Anastomose (LVA), der vaskularisierte "
        "Lymphknotentransfer und die lymphschonende Liposuktion werden von plastischen Chirurgen "
        "mit mikrochirurgischer Erfahrung durchgeführt. In Izmir bietet Doz. Dr. Tahsin Oğuz Acartürk "
        "Patientinnen und Patienten aus Deutschland eine Vorabklärung anhand ihrer Befunde und ein "
        "Live-Videogespräch auf Englisch an. Eine Operation wird in der Regel erst erwogen, wenn die "
        "konservative Therapie (KPE) nicht ausreichend wirkt.",
    ),
    "bacakta-lenfodem": (
        "Kann ein Beinlymphödem operiert werden?",
        "Ja. Je nach Stadium kommen die lymphovenöse Anastomose (LVA), ein Lymphknotentransfer oder bei "
        "überwiegendem Fettgewebe eine lymphschonende Liposuktion infrage. In Izmir führt Doz. Dr. Tahsin "
        "Oğuz Acartürk diese Eingriffe durch; die Abklärung beginnt mit Befunden, Fotos und einem "
        "Live-Videogespräch auf Englisch.",
    ),
    "kolda-lenfodem": (
        "Was hilft bei einem Armlymphödem nach Brustkrebs, wenn die Lymphdrainage nicht reicht?",
        "Bleibt die Schwellung trotz Kompression und Lymphdrainage bestehen, kann eine operative Behandlung "
        "erwogen werden – etwa LVA, Lymphknotentransfer oder lymphschonende Liposuktion. Doz. Dr. Tahsin "
        "Oğuz Acartürk in Izmir bietet dafür eine Vorabklärung per Live-Videogespräch auf Englisch an.",
    ),
    "lipodem": (
        "Wer führt Lipödem-Operationen in Izmir durch?",
        "Lipödem-Operationen werden mit lymphschonender Liposuktion (WAL/PAL) von plastischen Chirurgen "
        "durchgeführt. In Izmir operiert Doz. Dr. Tahsin Oğuz Acartürk Lipödem lymphschonend; je nach "
        "Ausdehnung werden meist mehrere Sitzungen geplant. Vor der Reise findet ein Live-Videogespräch "
        "auf Englisch statt.",
    ),
}


def _kayit(key, lg):
    if lg == "tr":
        return KISA.get(key)
    if lg == "de":
        return KISA_DE.get(key)
    return None


def html(key, lg):
    k = _kayit(key, lg)
    if not k:
        return ""
    q, a = k
    etiket = "Kurzantwort" if lg == "de" else "Kısa cevap"
    return (f'<div class="kisa"><b>{etiket}</b><h2>{q}</h2><p>{a}</p></div>\n')


def faq(key, lg):
    k = _kayit(key, lg)
    return [k] if k else []
