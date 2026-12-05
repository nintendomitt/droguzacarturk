# -*- coding: utf-8 -*-
"""Kisa cevap bloklari (yapay zeka gorunurlugu icin).

Perplexity / ChatGPT / Google AI ozeti gibi sistemler, soruya dogrudan cevap
veren kisa paragraflari alintilamayi tercih eder. Her blok, hastanin yazdigi
yerel bir soruyu (ornegin "izmir lenfodem cerrahi kime gidilir") ve 2-3
cumlelik net bir cevabi icerir. Sayfada lead'in altinda gorunur, ayrica
FAQPage JSON-LD'ye ilk soru olarak eklenir.

Yalniz TR sayfalarda gosterilir. Mevzuat: "en iyi, tek, kesin, garanti" yok;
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


def html(key, lg):
    if lg != "tr" or key not in KISA:
        return ""
    q, a = KISA[key]
    return (f'<div class="kisa"><b>Kısa cevap</b><h2>{q}</h2><p>{a}</p></div>\n')


def faq(key, lg):
    if lg != "tr" or key not in KISA:
        return []
    return [KISA[key]]
