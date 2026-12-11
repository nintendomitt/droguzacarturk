# -*- coding: utf-8 -*-
"""
Blog — Aralik 2026 partisi, 15 yazi.
Yayin: 12 – 26 Aralik 2026, gunde 1 (GitHub Action tarihe gore yayinlar).
Dagilim: 6 lenfodem + 3 lipodem, 3 mikrotia, 3 hidradenit.

KONU SECIMI: Google otomatik tamamlama (hl=tr, gl=tr; 11 Aralik 2026) ve GSC
sorgulari (11 Kas – 10 Ara): "lenfodem olumculmudur", "lipodem nasil gecer /
tamamen gecer mi", "lipodem ameliyati zor mu", "lenfodem tek bacakta olur mu",
"kopek memesi hastaligi ne iyi gelir", "anotia nedir" vb. Mevcut 97 yazi ve
hizmet sayfalariyla ayni niyeti hedefleyen konular alinmadi.

KAYNAKLAR: Her kaynak 11 Aralik 2026'da acilip okundu: NHS (lymphoedema
overview/causes/prevention, lipoedema, liposuction, HS, pilonidal sinus), NCI
Lymphedema PDQ (saglik profesyoneli), AAD (HS tedavi), CDC (anotia/mikrotia),
MedlinePlus Genetics (kraniyofasiyal mikrozomi). StatPearls bu oturumda
reCAPTCHA verdi; yalnizca daha once dogrulanmis StatPearls mikrotia kaynagi
yeniden kullanildi, ona dayanan yeni sayisal iddia yazilmadi.

DIL: Hoca talebi — olculu, kurumsal; kesin sonuc vaadi, basari orani, fiyat yok;
mikrotia iki asama, arada 12 ay. Ic baglantilar yalnizca yayindaki yazilara ve
hizmet sayfalarina verilir.
"""
from _blog_kasim import S_NCI, S_NHS_TR, S_DER, S_HS_NHS, S_MIK_SP, S_MIK_CDC

S_NHS_LY = ("Lymphoedema — NHS", "https://www.nhs.uk/conditions/lymphoedema/")
S_NHS_CA = ("Lymphoedema: Causes — NHS", "https://www.nhs.uk/conditions/lymphoedema/causes/")
S_NHS_PR = ("Lymphoedema: Prevention — NHS", "https://www.nhs.uk/conditions/lymphoedema/prevention/")
S_NCI_HP = ("Lymphedema (PDQ®) – Health Professional Version — National Cancer Institute (NCI)",
            "https://www.cancer.gov/about-cancer/treatment/side-effects/lymphedema/lymphedema-hp-pdq")
S_NHS_LIP = ("Lipoedema — NHS", "https://www.nhs.uk/conditions/lipoedema/")
S_NHS_LIPO = ("Liposuction — NHS",
              "https://www.nhs.uk/tests-and-treatments/cosmetic-procedures/cosmetic-surgery/liposuction/")
S_AAD_HS = ("Hidradenitis suppurativa: Diagnosis and treatment — American Academy of Dermatology (AAD)",
            "https://www.aad.org/public/diseases/a-z/hidradenitis-suppurativa-treatment")
S_NHS_PIL = ("Pilonidal sinus — NHS", "https://www.nhs.uk/conditions/pilonidal-sinus/")
S_MLP_CFM = ("Craniofacial microsomia — MedlinePlus Genetics (ABD Ulusal Tıp Kütüphanesi)",
             "https://medlineplus.gov/genetics/condition/craniofacial-microsomia/")

UYARI = ("note", "Her türlü cerrahi ve girişimsel işlemin sonuçları kişiden kişiye farklılık gösterebilir. "
                 "Tedavi planı muayene sonrasında kişiye özel olarak belirlenir.")

BLOG_ARALIK = [

# 1 ---------------------------------------------------------------- LIPODEM
{"slug": "lipodem-tamamen-gecer-mi", "sources": [S_NHS_LIP, S_NHS_LIPO, S_DER],
 "date": "2026-12-12",
 "cat": "Lipödem",
 "title": "Lipödem Tamamen Geçer mi? Tedaviden Ne Beklenmeli?",
 "ogtitle": "Lipödem tamamen geçer mi?",
 "desc": "Lipödem kendiliğinden geçmez; ancak bası tedavisi, hareket, cilt bakımı ve uygun hastalarda liposuction ile ağrı ve hacim kontrol altına alınabilir.",
 "h1": "Lipödem tamamen geçer mi?",
 "lead": "Lipödem kendiliğinden geçen bir durum değildir ve bugün için onu tamamen ortadan kaldıran bir ilaç yoktur. Buna karşın <strong>bası tedavisi, düzenli hareket, cilt bakımı</strong> ve belirtileri belirgin hastalarda <strong>lenf damarlarını koruyan liposuction</strong> ile ağrı, ağırlık hissi ve hacim önemli ölçüde kontrol altına alınabilir. Amaç, hastalığın ilerlemesini durdurmak ve günlük yaşamı rahatlatmaktır.",
 "watopic": "lipödem tedavisi",
 "related": ["lipodem", "ameliyatsiz-lipodem-tedavisi"],
 "sections": [
  {"id": "neden", "tag": "Seyir", "h2": "Lipödem neden kendiliğinden geçmez?", "body": [
   "Lipödemde bacaklarda, kalçada ve bazen kollarda yağ dokusu orantısız biçimde birikir. Bu doku diyet ve egzersize beklenen ölçüde yanıt vermez; kilo verildiğinde bile bacaklar üst gövdeye göre geniş kalır.",
   "Ergenlik, gebelik ve menopoz gibi hormonal dönemlerde belirtiler artabilir. Bu nedenle tedavi, tek seferlik bir işlemden çok uzun süreli bir plan olarak düşünülmelidir.",
   ("ul", ["Lipödem fazla kilodan kaynaklanmaz; normal kilodaki kadınlarda da görülür",
           "Genellikle iki tarafı eşit etkiler, ayaklar ve eller çoğu zaman korunur",
           "Ağrı, dokunmakla hassasiyet ve kolay morarma sık görülür"])]},

  {"id": "kontrol", "tag": "Tedavi", "h2": "Belirtiler nasıl kontrol altına alınır?", "body": [
   ("table", ["Yöntem", "Ne sağlar?"],
    [["Bası çorabı veya bandaj", "Ağrı ve ağırlık hissini azaltır, yürümeyi kolaylaştırır"],
     ["Düzenli hareket, yüzme, yürüyüş", "Kas pompasını çalıştırır, kondisyonu korur"],
     ["Dengeli beslenme ve sağlıklı kilo", "Lipödeme eklenebilecek yağlanmayı sınırlar"],
     ["Cilt bakımı (nemlendirici)", "Kuruluğu ve çatlamayı önler"],
     ["Lenf damarlarını koruyan liposuction", "Biriken hastalıklı yağ dokusunu azaltır; belirtileri belirgin hastalarda değerlendirilir"]]),
   "Ameliyatsız yöntemlerin ayrıntıları için <a href=\"../ameliyatsiz-lipodem-tedavisi.html\">ameliyatsız lipödem tedavisi</a> sayfamıza bakabilirsiniz."]},

  {"id": "cerrahi", "tag": "Cerrahi", "h2": "Liposuction lipödemi bitirir mi?", "body": [
   "Liposuction, lipödemde biriken yağ dokusunu azaltarak ağrı ve hacim yükünü hafifletmeyi amaçlar. Geniş alanlarda birden fazla seans gerekebilir. Ameliyattan sonra bası giysisi, hareket ve kilo kontrolü sürdürüldüğünde elde edilen kazanım daha kalıcı olur.",
   "Seans planı için <a href=\"lipodem-ameliyati-kac-seans.html\">lipödem ameliyatı kaç seans sürer</a> yazımıza, iyileşme dönemi için <a href=\"lipodem-ameliyati-sonrasi-iyilesme.html\">lipödem ameliyatı sonrası iyileşme</a> yazımıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Lipödem kilo verince geçer mi?", "Hayır. Kilo vermek genel sağlık ve eklenen yağlanma için yararlıdır, ancak lipödemli yağ dokusu diyete beklenen ölçüde yanıt vermez. Bacaklardaki orantısızlık çoğu zaman devam eder."),
  ("Lipödem ilerler mi?", "Lipödem bazı kişilerde yıllar içinde ilerleyebilir, bazı kişilerde ise uzun süre hafif kalır. Hormonal dönemler belirtileri artırabilir. Erken tanı ve düzenli tedavi ilerlemeyi yavaşlatmaya yardımcı olur."),
  ("Lipödem ameliyatından sonra yağ geri gelir mi?", "Liposuction ile alınan yağ dokusu genellikle geri gelmez. Ancak kilo alımı veya hormonal değişikliklerle kalan dokuda artış olabilir; bu nedenle ameliyat sonrası yaşam düzeni önemlidir."),
  ("Lipödem için hangi doktora gidilir?", "Tanı ve ameliyatsız tedavi fiziksel tıp ve rehabilitasyon ile damar hastalıklarıyla ilgilenen hekimlerce, cerrahi tedavi plastik, rekonstrüktif ve estetik cerrahi uzmanlarınca yürütülür.")]},

# 2 ---------------------------------------------------------------- LENFODEM
{"slug": "lenfodemli-koldan-tansiyon-olculur-mu", "sources": [S_NHS_PR, S_NCI, S_NHS_LY],
 "date": "2026-12-13",
 "cat": "Lenfödem",
 "title": "Lenfödemli Koldan Tansiyon Ölçülür mü, Kan Alınır mı?",
 "ogtitle": "Lenfödemli koldan tansiyon ölçülür mü?",
 "desc": "Lenfödem olan veya risk taşıyan koldan mümkünse tansiyon ölçülmemesi, iğne yapılmaması önerilir. Neden, hangi durumlarda ve neler yapılabilir?",
 "h1": "Lenfödemli koldan tansiyon ölçülür mü, kan alınır mı?",
 "lead": "Lenfödem olan ya da lenf bezleri alındığı için risk taşıyan koldan <strong>mümkün olduğunca tansiyon ölçülmemesi, kan alınmaması ve iğne yapılmaması</strong> önerilir. Bunun temel nedeni, ciltteki küçük bir delikten girebilecek mikropların enfeksiyona yol açabilmesi ve enfeksiyonun lenfödemi kötüleştirebilmesidir. Diğer kol veya bacak kullanılabiliyorsa tercih edilmelidir.",
 "watopic": "kol lenfödeminde günlük yaşam",
 "related": ["kolda-lenfodem", "lenfodem-belirtileri"],
 "sections": [
  {"id": "neden", "tag": "Neden", "h2": "Neden önerilmiyor?", "body": [
   "Lenfödemli kolda biriken sıvı dokuyu enfeksiyona daha açık hale getirir. Cildi delen her işlem bakterilerin içeri girmesine fırsat verebilir. Sık görülen deri enfeksiyonu olan selülit hem lenfödemi kötüleştirebilir hem de lenf damarlarına ek zarar verebilir.",
   "Tansiyon aletinin manşonu ise kolu bir süre sıkıştırır. Bu baskının lenfödemi başlattığına dair kanıt sınırlı olsa da, birçok merkez önlem olarak etkilenen kolun kullanılmamasını önerir."]},

  {"id": "pratik", "tag": "Günlük yaşam", "h2": "Pratikte ne yapmalı?", "body": [
   ("ul", ["Hastane ve laboratuvarda işlem öncesi hangi kolunuzda lenfödem ya da risk olduğunu söyleyin",
           "Mümkünse tansiyonu ve kan almayı diğer koldan yaptırın",
           "Her iki kolda da risk varsa, işlemin bacaktan yapılıp yapılamayacağını hekiminize sorun",
           "Acil durumlarda tedavinin gecikmemesi önceliklidir; bu kural acil müdahaleyi engellememelidir",
           "Bahçe ve ev işlerinde eldiven kullanın, kesik ve sıyrıkları hemen antiseptikle temizleyin"]),
   ("note", "Kolda kızarıklık, ısı artışı, ağrı ve ateş gelişirse beklemeden hekime başvurun; bu bulgular selülit belirtisi olabilir.")]},

  {"id": "takip", "tag": "Takip", "h2": "Bu önlemler yeterli mi?", "body": [
   "Cilt bakımı ve enfeksiyondan korunma, lenfödem tedavisinin önemli bir parçasıdır; ancak tek başına yeterli değildir. Bası tedavisi, egzersiz ve gerektiğinde cerrahi değerlendirme birlikte planlanır.",
   "Erken evre kol lenfödeminde cerrahi seçenekler için <a href=\"lva-ameliyati.html\">LVA ameliyatı</a> yazımıza, genel tedavi çerçevesi için <a href=\"../kolda-lenfodem.html\">kolda lenfödem</a> sayfamıza bakabilirsiniz."]}],
 "faqs": [
  ("Meme kanseri ameliyatı olan koldan tansiyon ölçülür mü?", "Koltuk altı lenf bezleri alınan koldan mümkünse tansiyon ölçülmemesi önerilir. Diğer kol kullanılabiliyorsa tercih edilir; işlem öncesi sağlık ekibine bilgi verilmelidir."),
  ("Lenfödemli kola aşı yapılır mı?", "Mümkünse aşı ve enjeksiyonlar diğer koldan ya da başka bir bölgeden yapılmalıdır. Bu konuda tedavi ekibinizin önerisine uyun."),
  ("Yanlışlıkla lenfödemli koldan kan alındı, ne yapmalıyım?", "Delinen bölgeyi temiz tutun ve sonraki günlerde kızarıklık, ısı artışı, şişlikte artış veya ateş olup olmadığını izleyin. Bu belirtiler gelişirse hekime başvurun."),
  ("Lenfödemli kolda saat veya yüzük takılır mı?", "Sıkı takı, saat ve dar giysiler önerilmez. Kolda baskı izi bırakmayan, gevşek seçenekler tercih edilmelidir.")]},

# 3 ---------------------------------------------------------------- HIDRADENIT
{"slug": "kopek-memesinde-lazer-epilasyon", "sources": [S_AAD_HS, S_HS_NHS],
 "date": "2026-12-14",
 "cat": "Hidradenit",
 "title": "Köpek Memesi Hastalığında Lazer Epilasyon İşe Yarar mı?",
 "ogtitle": "Hidradenitte lazer epilasyon işe yarar mı?",
 "desc": "Hidradenitis suppurativada (köpek memesi) lazer epilasyon yeni şişliklerin sayısını azaltabilir. Kimlere uygun, kaç seans, sınırları neler?",
 "h1": "Köpek memesi hastalığında lazer epilasyon işe yarar mı?",
 "lead": "Hidradenitis suppurativa (halk arasında köpek memesi) <strong>tıkanan kıl köklerinden</strong> başlar. Bu nedenle etkilenen bölgedeki kılları azaltan <strong>lazer epilasyon</strong>, bazı hastalarda yeni şişlik ve iltihaplı kabarıkların sayısını azaltabilir. Lazer, ilaç tedavisine destek olan bir yöntemdir; yerleşmiş tüneller ve yaygın skar dokusu için tek başına yeterli değildir.",
 "watopic": "hidradenit tedavisi",
 "related": ["hidradenit"],
 "sections": [
  {"id": "nasil", "tag": "Mekanizma", "h2": "Lazer epilasyon nasıl yardımcı olur?", "body": [
   "Hidradenitte koltuk altı, kasık, meme altı ve kalça gibi kıllı ve ter bezlerinin yoğun olduğu bölgelerde kıl kökleri tıkanır ve iltihaplanır. Lazer, kıl köklerini azaltarak bu sürecin başladığı yapıyı hedefler.",
   ("ul", ["Seanslar genellikle 4–6 hafta arayla yapılır",
           "Etkinin görülmesi aylar sürebilir",
           "Seans sayısı kıl yoğunluğuna ve cilt tipine göre değişir",
           "Aktif, akıntılı ve çok ağrılı alanlarda önce iltihabın kontrol altına alınması gerekir"])]},

  {"id": "sinir", "tag": "Sınırlar", "h2": "Lazer epilasyonun sınırları", "body": [
   "Lazer epilasyon erken ve orta evrede, özellikle tünelleşme başlamadan önce daha anlamlıdır. Derin tüneller (sinüs yolları) ve kalın skar dokusu geliştiyse lazer bu yapıları ortadan kaldırmaz.",
   ("table", ["Durum", "Öne çıkan yaklaşım"],
    [["Erken evre, ara ara çıkan şişlikler", "İlaç tedavisi, cilt bakımı, gerektiğinde lazer epilasyon"],
     ["Sık tekrarlayan, yayılan şişlikler", "Dermatolojik ilaç tedavileri ve biyolojik ajanlar"],
     ["Tünelleşmiş, skarlı alanlar", "Hastalıklı dokunun cerrahi olarak çıkarılması ve bölgenin onarımı"]]),
   "Tıraşın ve deodorantın etkisi için <a href=\"kopek-memesinde-tiras-deodorant.html\">köpek memesinde tıraş ve deodorant</a> yazımıza bakabilirsiniz."]},

  {"id": "cerrahi", "tag": "Cerrahi", "h2": "Tünelleşmiş hastalıkta ne yapılır?", "body": [
   "İleri evrede tünelleşmiş ve skarlaşmış dokunun bütünüyle çıkarılması, ardından bölgenin flep veya greftle onarılması uzun süreli kontrol için önemli bir seçenektir. Ayrıntılar için <a href=\"hidradenitis-suppurativa-ameliyati.html\">hidradenitis suppurativa ameliyatı</a> yazımıza ve <a href=\"../hidradenit-onarimi.html\">hidradenit onarımı</a> sayfamıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Köpek memesi olan bölgeye lazer epilasyon yapılır mı?", "Yapılabilir; ancak aktif iltihaplı ve akıntılı dönemde değil, hastalık kontrol altındayken planlanması önerilir. Uygunluğu hekiminiz değerlendirmelidir."),
  ("Lazer epilasyon köpek memesini tamamen geçirir mi?", "Hayır. Lazer yeni şişliklerin sayısını azaltmaya yardımcı olabilir, ancak hastalığın kendisini ve yerleşmiş tünelleri ortadan kaldırmaz."),
  ("Kaç seans lazer gerekir?", "Seans sayısı kişiye göre değişir. Seanslar genellikle 4–6 hafta arayla yapılır ve sonuç aylar içinde görülür."),
  ("Lazer yerine ağda veya jilet kullanılabilir mi?", "Etkilenen bölgede tıraş ve ağda cildi tahriş edebilir. Kıl giderme yöntemini hekiminizle konuşmanız önerilir.")]},

# 4 ---------------------------------------------------------------- LENFODEM
{"slug": "lenfodemde-liposuction", "sources": [S_NCI_HP, S_NHS_TR, S_NHS_LIPO],
 "date": "2026-12-15",
 "cat": "Lenfödem",
 "title": "Lenfödemde Liposuction Yapılır mı? Kimlere Uygun?",
 "ogtitle": "Lenfödemde liposuction kimlere uygun?",
 "desc": "İleri evre lenfödemde şişliğin büyük kısmı yağ dokusuna dönüşür. Bu hastalarda liposuction bir seçenektir. Kimlere uygun, sonrası nasıl?",
 "h1": "Lenfödemde liposuction yapılır mı?",
 "lead": "Evet. Uzun süren lenfödemde kol veya bacaktaki şişliğin önemli bir bölümü zamanla sıvıdan <strong>yağ dokusuna</strong> dönüşür. Parmakla bastırınca çukur bırakmayan bu tür şişlikte, fazla yağ dokusunu almak için <strong>liposuction</strong> bir tedavi seçeneğidir. Liposuction sonrasında bası giysisinin düzenli kullanımı tedavinin ayrılmaz bir parçasıdır.",
 "watopic": "lenfödemde liposuction",
 "related": ["lenfodem", "lenfodem-evreleri"],
 "sections": [
  {"id": "kimler", "tag": "Uygunluk", "h2": "Kimler için uygundur?", "body": [
   "Liposuction, sıvının ağırlıkta olduğu erken evre lenfödem için değil, dokunun yağ birikimiyle sertleştiği ileri evre için düşünülür. Bu ayrım muayene, ölçüm ve görüntüleme ile yapılır.",
   ("table", ["Bulgu", "Ne düşündürür?"],
    [["Parmakla bastırınca çukur kalıyor", "Sıvı ağırlıklı şişlik; LVA gibi mikrocerrahi seçenekler daha ön planda"],
     ["Çukur kalmıyor, doku dolgun ve sert", "Yağ dokusu ağırlıklı şişlik; liposuction değerlendirilebilir"],
     ["İki özellik birlikte", "Liposuction ve mikrocerrahinin birlikte planlandığı yaklaşımlar gündeme gelebilir"]])]},

  {"id": "sonra", "tag": "Sonrası", "h2": "Ameliyattan sonra neler beklenir?", "body": [
   ("ul", ["Ameliyattan hemen sonra bası giysisi veya bandaj uygulanır",
           "Bası giysisi uzun süreli kullanılır; bırakılması şişliğin geri gelmesine yol açabilir",
           "Fazla deri kalırsa ayrıca deri fazlasının alınması gerekebilir",
           "Morarma ve şişlik haftalar içinde azalır"]),
   "Yayımlanmış çalışmalarda, uygun seçilmiş hastalarda liposuction sonrası kol hacminde belirgin azalma ve erizipel ataklarında azalma bildirilmiştir. Sonuçlar kişiden kişiye farklılık gösterir."]},

  {"id": "diger", "tag": "Seçenekler", "h2": "Diğer cerrahi seçeneklerle ilişkisi", "body": [
   "Lenfödem cerrahisinde üç ana yaklaşım vardır: lenf akışını yeniden kuran <a href=\"lva-ameliyati.html\">LVA</a>, yeni lenf yolları sağlamayı amaçlayan <a href=\"lenf-nodu-transferi.html\">lenf nodu nakli</a> ve fazla dokuyu azaltan liposuction. Hangi yöntemin seçileceği evreye ve görüntüleme bulgularına göre belirlenir.",
   "Genel çerçeve için <a href=\"../lenfodem-lipodem-cerrahisi.html\">lenfödem cerrahisi</a> sayfamıza bakabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Lenfödem liposuction ile tamamen geçer mi?", "Liposuction biriken fazla dokuyu azaltır, ancak lenf sisteminin işlevini yeniden kurmaz. Bu nedenle sonrasında bası giysisi kullanımı sürdürülür."),
  ("Lenfödemde liposuction ile estetik liposuction aynı mı?", "Teknik benzerlik olsa da amaç ve planlama farklıdır. Lenfödemde hedef, hastalıklı dokuyu lenf damarlarını koruyarak azaltmak ve hacim farkını gidermektir."),
  ("Erken evre lenfödemde liposuction yapılır mı?", "Genellikle hayır. Sıvının ağırlıkta olduğu erken evrede bası tedavisi ve uygun hastalarda LVA gibi mikrocerrahi seçenekler ön plandadır."),
  ("Liposuction sonrası bası giysisi ne kadar kullanılır?", "Bası giysisi uzun süreli kullanılır. Kullanım süresi ve şekli, kontrol muayenelerinde hekiminizce belirlenir.")]},

# 5 ---------------------------------------------------------------- MIKROTIA
{"slug": "mikrotia-kalitsal-mi", "sources": [S_MIK_CDC, S_MLP_CFM, S_MIK_SP],
 "date": "2026-12-16",
 "cat": "Mikrotia",
 "title": "Mikrotia Kalıtsal mı? Bir Sonraki Çocukta Tekrarlar mı?",
 "ogtitle": "Mikrotia kalıtsal mı, kardeşte görülür mü?",
 "desc": "Mikrotia çoğu zaman ailede tek kişide görülür ve nedeni bilinmez. Hangi durumlarda genetik danışmanlık önerilir, sonraki gebelikte risk nedir?",
 "h1": "Mikrotia kalıtsal mı?",
 "lead": "Mikrotia (doğuştan küçük ya da gelişmemiş kulak) çocukların çoğunda <strong>ailede tek kişide</strong> görülür ve nedeni çoğu zaman bilinmez. Bazı çocuklarda ise genetik değişiklikler, kromozom farklılıkları veya bir sendromun parçası olarak ortaya çıkabilir. Ailede başka bireylerde de kulak ya da yüz gelişim farklılığı varsa <strong>genetik danışmanlık</strong> faydalı olur.",
 "watopic": "mikrotia",
 "related": ["mikrotia"],
 "sections": [
  {"id": "neden", "tag": "Nedenler", "h2": "Mikrotiaya ne yol açar?", "body": [
   "Dış kulak, gebeliğin ilk haftalarında gelişir. Bu dönemde gelişimi etkileyen bir süreç mikrotiaya yol açabilir. Bilinen nedenler sınırlıdır:",
   ("ul", ["Bebeğin genlerinde veya kromozomlarında değişiklikler",
           "Gebelikte izotretinoin gibi bazı ilaçların kullanımı",
           "Araştırmalarda gebelik öncesi diyabet ve karbonhidrat ile folik asit yönünden düşük beslenme risk artışıyla ilişkilendirilmiştir"]),
   "Gebelikte yapılan ya da yapılmayan bir şeyin çoğu zaman mikrotiaya yol açmadığını bilmek, ailelerin suçluluk duygusunu hafifletmek açısından önemlidir. Ayrıntılar için <a href=\"mikrotia-neden-olur.html\">mikrotia neden olur</a> yazımıza bakabilirsiniz."]},

  {"id": "aile", "tag": "Aile", "h2": "Kardeşlerde ya da sonraki gebelikte görülür mü?", "body": [
   "Mikrotia çoğu ailede tekrar etmez. Ancak bazı ailelerde birden fazla bireyde görülebilir. Mikrotiayla sık birlikte görülen kraniyofasiyal mikrozomide, olguların çoğu ailede tek kişide görülürken küçük bir bölümünde ailesel geçiş tanımlanmıştır.",
   ("ul", ["Ailede başka bireylerde kulak, çene veya yüz asimetrisi varsa",
           "Çocukta kalp, böbrek veya omurga gibi başka gelişim farklılıkları da varsa",
           "Her iki kulak birden etkilenmişse",
           "Bu durumlarda genetik değerlendirme ve danışmanlık önerilir"])]},

  {"id": "tedavi", "tag": "Tedavi", "h2": "Kalıtsal olup olmaması tedaviyi değiştirir mi?", "body": [
   "Kulak onarımının planı kalıtımdan çok kulağın tipine, işitme durumuna ve çocuğun gelişimine göre belirlenir. Onarım, çocuğun kendi kaburga kıkırdağından şekillendirilen bir iskeletle, aralarında yaklaşık 12 ay bulunan iki aşamada yapılır.",
   "Süreç için <a href=\"mikrotia-ameliyati-nasil-yapilir.html\">mikrotia ameliyatı nasıl yapılır</a> yazımıza ve <a href=\"../mikrotia-kulak-onarimi.html\">mikrotia kulak onarımı</a> sayfamıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Mikrotia genetik midir?", "Çoğu çocukta mikrotia ailede tek kişide görülür ve nedeni bilinmez. Bazı çocuklarda genetik değişiklikler veya bir sendrom söz konusu olabilir; bu durumda genetik değerlendirme önerilir."),
  ("Mikrotialı çocuğum olduysa ikinci çocukta da olur mu?", "Çoğu ailede tekrar etmez. Ailede başka bireylerde benzer farklılıklar varsa, risk hakkında genetik danışmanlık almak faydalı olur."),
  ("Mikrotialı bir yetişkinin çocuğunda mikrotia olur mu?", "Çoğu durumda olmaz; ancak ailesel geçişin olduğu nadir durumlar vardır. Bu soru genetik danışmanlıkta kişiye özel olarak değerlendirilir."),
  ("Mikrotia gebelikte önlenebilir mi?", "Çoğu durumda önlenemez. Gebelik öncesi diyabetin kontrolü, yeterli folik asit alımı ve gebelikte ilaçların hekim onayıyla kullanılması genel olarak önerilir.")]},

# 6 ---------------------------------------------------------------- LIPODEM
{"slug": "lipodem-liposuction-estetik-liposuctiondan-farki", "sources": [S_NHS_LIPO, S_NHS_LIP, S_DER],
 "date": "2026-12-17",
 "cat": "Lipödem",
 "title": "Lipödem Liposuction'ı Estetik Liposuction'dan Farklı mı?",
 "ogtitle": "Lipödem liposuction ile estetik liposuction farkı",
 "desc": "Lipödem ameliyatı ile estetik liposuction arasında amaç, alan, teknik ve sonrası bakımda önemli farklar vardır. Lenf damarlarını koruyan liposuction nedir?",
 "h1": "Lipödem liposuction'ı estetik liposuction'dan farklı mı?",
 "lead": "Her ikisi de yağ dokusunun ince kanüllerle alınmasına dayanır; ancak <strong>amaç, planlama ve sonrası bakım</strong> farklıdır. Estetik liposuction vücut şeklini değiştirmeyi hedefler. Lipödem cerrahisinde ise amaç, ağrı ve ağırlık hissine yol açan hastalıklı yağ dokusunu <strong>lenf damarlarını koruyarak</strong> azaltmak ve hastalığın yükünü hafifletmektir.",
 "watopic": "lipödem ameliyatı",
 "related": ["lipodem", "lipodem-nedir"],
 "sections": [
  {"id": "fark", "tag": "Karşılaştırma", "h2": "Temel farklar", "body": [
   ("table", ["", "Estetik liposuction", "Lipödem cerrahisi"],
    [["Amaç", "Vücut hatlarını şekillendirmek", "Ağrı, hassasiyet ve hacim yükünü azaltmak"],
     ["Alan", "Genellikle sınırlı bölgeler", "Çoğu zaman bacakların büyük bölümü, bazen kollar"],
     ["Teknik öncelik", "Biçim ve simetri", "Lenf damarlarının korunması, dokuya nazik yaklaşım"],
     ["Seans", "Çoğunlukla tek seans", "Alan genişliğine göre birden fazla seans gerekebilir"],
     ["Sonrası", "Birkaç hafta korse", "Bası giysisi ve hareket programı daha uzun süre"]])]},

  {"id": "lenf", "tag": "Lenf damarları", "h2": "Lenf damarlarını korumak neden önemli?", "body": [
   "Bacaklardaki lenf damarları, yağ dokusunun içinden geçerek sıvıyı yukarı taşır. Lipödemde zaten hassas olan bu sistemin cerrahi sırasında zarar görmesi, ameliyat sonrası kalıcı şişliğe yol açabilir.",
   ("ul", ["Bölgeye önce sıvı verilerek doku hazırlanır",
           "Damarlara zarar vermemek için kanül bacak ekseni boyunca, nazik hareketlerle kullanılır",
           "Su destekli (WAL) veya güç destekli (PAL) teknikler tercih edilebilir"])]},

  {"id": "kimler", "tag": "Uygunluk", "h2": "Kimler lipödem cerrahisine adaydır?", "body": [
   "Liposuction obezitenin tedavisi değildir. Lipödem tanısı konmuş, bası tedavisi ve yaşam düzeni değişikliklerine rağmen ağrı ve hareket kısıtlılığı süren hastalarda değerlendirilir.",
   "Ameliyat sonrası süreç için <a href=\"lipodem-ameliyati-sonrasi-iyilesme.html\">lipödem ameliyatı sonrası iyileşme</a> yazımıza ve <a href=\"../lipodem-cerrahisi.html\">lipödem cerrahisi</a> sayfamıza bakabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Lipödem ameliyatı estetik ameliyat mı?", "Hayır. Lipödem cerrahisi, ağrı ve hareket kısıtlılığına yol açan bir hastalığın tedavisi olarak planlanır. Görünümde düzelme olabilir, ancak birincil amaç belirtilerin azaltılmasıdır."),
  ("Estetik liposuction lipödemi düzeltir mi?", "Lenf damarlarının korunmasına öncelik vermeyen, sınırlı bölgelere yapılan işlemler lipödemin yükünü yeterince azaltmayabilir ve lenf sistemine zarar verebilir. Lipödem tanısı varsa planlama buna göre yapılmalıdır."),
  ("Lipödem ameliyatında ne kadar yağ alınır?", "Alınacak miktar alanın genişliğine, hastanın genel durumuna ve güvenlik sınırlarına göre belirlenir. Gerekirse işlem birden fazla seansa bölünür."),
  ("Lipödem ameliyatından sonra kaç hafta bası giysisi giyilir?", "Bası giysisi ameliyattan hemen sonra başlanır ve haftalarca kullanılır; süre ve şekil kontrol muayenelerinde belirlenir.")]},

# 7 ---------------------------------------------------------------- LENFODEM
{"slug": "lenfodem-ameliyati-sonrasi-basi-giysisi", "sources": [S_NCI_HP, S_NHS_TR, S_NCI],
 "date": "2026-12-18",
 "cat": "Lenfödem",
 "title": "Lenfödem Ameliyatından Sonra Bası Giysisi Bırakılır mı?",
 "ogtitle": "Lenfödem ameliyatından sonra bası giysisi",
 "desc": "LVA, lenf nodu nakli veya liposuction sonrası bası giysisi ne zaman, ne kadar kullanılır? Bırakılabilir mi? Ameliyat türüne göre beklentiler.",
 "h1": "Lenfödem ameliyatından sonra bası giysisi bırakılır mı?",
 "lead": "Lenfödem ameliyatından sonra bası giysisi <strong>hemen bırakılmaz</strong>; ameliyatın türüne, lenfödemin evresine ve kontrol ölçümlerine göre aşamalı olarak düzenlenir. LVA ve lenf nodu naklinden sonra bazı hastalarda bası ihtiyacı zamanla azalabilir. <strong>Liposuction</strong> sonrasında ise bası giysisi uzun süreli tedavinin parçası olarak kullanılmaya devam eder.",
 "watopic": "lenfödem ameliyatı sonrası",
 "related": ["lenfodem", "kolda-lenfodem"],
 "sections": [
  {"id": "tur", "tag": "Ameliyat türü", "h2": "Ameliyat türüne göre bası", "body": [
   ("table", ["Ameliyat", "Bası giysisi"],
    [["LVA (lenfatikovenöz anastomoz)", "İyileşme döneminde kullanılır; ölçümlere göre zamanla azaltılabilir"],
     ["Lenf nodu nakli", "Yeni lenf yollarının gelişmesi aylar sürer; bu dönemde bası sürdürülür"],
     ["Liposuction", "Uzun süreli kullanılır; bırakılması şişliğin geri gelmesine yol açabilir"],
     ["Birleşik yaklaşımlar", "Plan, uygulanan yöntemlerin her birine göre kişiye özel yapılır"]])]},

  {"id": "ne-zaman", "tag": "Zamanlama", "h2": "Bası ne zaman azaltılabilir?", "body": [
   "Karar, kol veya bacağın düzenli çevre ve hacim ölçümlerine göre verilir. Şişlik azaldıysa ve bası azaltıldığında geri gelmiyorsa, giysinin kullanım süresi veya sınıfı adım adım düşürülebilir.",
   ("ul", ["Gece kullanımı bırakılıp gündüz sürdürülebilir",
           "Daha düşük basınç sınıfına geçilebilir",
           "Uzun yolculuk ve yoğun fiziksel aktivitede kullanılmaya devam edilebilir",
           "Ölçümlerde artış olursa önceki düzene dönülür"]),
   ("note", "Bası giysisini kendi başınıza bırakmayın. Değişiklikler kontrol muayenesinde ve ölçümlerle planlanmalıdır.")]},

  {"id": "takip", "tag": "Takip", "h2": "Ameliyat sonrası takipte başka neler var?", "body": [
   "Bası tedavisinin yanında cilt bakımı, egzersiz ve enfeksiyondan korunma sürdürülür. İlk aylardaki süreç için <a href=\"lenfodem-ameliyati-sonrasi-ilk-6-ay.html\">lenfödem ameliyatı sonrası ilk 6 ay</a> yazımıza, giysi seçimi için <a href=\"lenfodem-corabi-basi-giysisi.html\">lenfödem çorabı ve bası giysisi</a> yazımıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("LVA ameliyatından sonra bası çorabı giymeye devam edecek miyim?", "İyileşme döneminde bası sürdürülür. Sonrasında ölçümlerde şişlik kontrol altındaysa bası ihtiyacı azalabilir; bu karar kontrol muayenelerinde verilir."),
  ("Lenfödem ameliyatı bası giysisinden kurtulmak için mi yapılır?", "Ameliyatın amacı şişliği, ağırlık hissini ve enfeksiyon ataklarını azaltmaktır. Bazı hastalarda bası ihtiyacı azalır; ancak bu her hasta için beklenen bir sonuç değildir."),
  ("Liposuction sonrası bası giysisi neden bırakılmaz?", "Liposuction fazla dokuyu azaltır ama lenf sisteminin işlevini yeniden kurmaz. Bası giysisi, sıvının yeniden birikmesini önlemek için tedavinin parçası olarak sürdürülür."),
  ("Bası giysisi ne sıklıkla yenilenir?", "Giysiler zamanla esnekliğini kaybeder. Yenileme sıklığı kullanım yoğunluğuna ve ölçümlerdeki değişikliğe göre belirlenir.")]},

# 8 ---------------------------------------------------------------- HIDRADENIT
{"slug": "kopek-memesi-hastaliginda-beslenme", "sources": [S_AAD_HS, S_HS_NHS],
 "date": "2026-12-19",
 "cat": "Hidradenit",
 "title": "Köpek Memesi Hastalığına Ne İyi Gelir? Beslenme ve Kilo",
 "ogtitle": "Köpek memesi hastalığında beslenme",
 "desc": "Hidradenitis suppurativada (köpek memesi) özel diyetin etkisi kanıtlanmamıştır; kilo vermek ve sigarayı bırakmak ise belirtileri hafifletebilir.",
 "h1": "Köpek memesi hastalığına ne iyi gelir: beslenme ve kilo",
 "lead": "Hidradenitis suppurativa (köpek memesi) için <strong>etkisi kanıtlanmış özel bir diyet yoktur</strong>; bu konudaki çalışmalar küçük ve sonuçları birbiriyle çelişkilidir. Buna karşın <strong>fazla kilonun verilmesi</strong> ve <strong>sigaranın bırakılması</strong> belirtileri hafifletebilir. Bitkisel karışımlar ve takviyeler ise hekim önerisi olmadan kullanılmamalıdır.",
 "watopic": "hidradenit tedavisi",
 "related": ["hidradenit"],
 "sections": [
  {"id": "kilo", "tag": "Kilo", "h2": "Kilo vermek neden önemli?", "body": [
   "Fazla kilo ve sigara, hidradenitle güçlü biçimde ilişkilidir ve belirtileri ağırlaştırır. Kilo verildiğinde deri kıvrımlarındaki sürtünme ve nem azalır; bu da koltuk altı, kasık ve meme altındaki şişliklerin daha az tetiklenmesine yardımcı olabilir.",
   ("ul", ["Hızlı değil, sürdürülebilir kilo kaybı hedeflenmelidir",
           "Bol ve rahat, pamuklu giysiler sürtünmeyi azaltır",
           "Sigara bırakma desteği tedavinin önemli bir parçasıdır"]),
   "Sigaranın etkisi için <a href=\"hidradenitis-suppurativa-ve-sigara.html\">hidradenitis suppurativa ve sigara</a> yazımıza bakabilirsiniz."]},

  {"id": "diyet", "tag": "Diyet", "h2": "Belirli besinlerden kaçınmak gerekir mi?", "body": [
   "Beslenmenin hidradenit üzerine etkisini inceleyen çalışmalar az sayıda hastayla yapılmıştır ve sonuçlar birbirini tutmamaktadır. Akdeniz tipi beslenmeyi değerlendiren iki çalışma bile farklı sonuçlar vermiştir.",
   "Belirli bir besinden sonra şişliklerinizin arttığını fark ediyorsanız, bu besini bir süre azaltıp etkisini gözlemlemeyi hekiminizle birlikte planlayabilirsiniz. Tek bir besini suçlamak yerine dengeli ve çeşitli beslenme önerilir."]},

  {"id": "takviye", "tag": "Takviyeler", "h2": "Çinko ve D vitamini işe yarar mı?", "body": [
   "Çinko ve D vitamini takviyeleri bazı çalışmalarda umut verici bulunmuştur. Ancak fazla alındığında sağlık sorunlarına yol açabilir ve bazı ilaçlarla etkileşebilir. Bu nedenle doz ve süre mutlaka hekim tarafından belirlenmelidir.",
   ("note", "Beslenme ve takviyeler ilaç tedavisinin yerini tutmaz. Tünelleşmiş ve sık tekrarlayan hastalıkta cerrahi seçenekler için <a href=\"../hidradenit-onarimi.html\">hidradenit onarımı</a> sayfamıza bakabilirsiniz.")]}],
 "faqs": [
  ("Köpek memesi hastalığında süt ürünleri yasak mı?", "Süt ürünlerinin etkisi konusunda kanıt yetersizdir. Belirli bir besinle şişliklerinizin arttığını düşünüyorsanız, hekiminizle birlikte değerlendirmeniz önerilir."),
  ("Kilo verince köpek memesi geçer mi?", "Kilo vermek belirtileri hafifletebilir, ancak hastalığı tek başına ortadan kaldırmaz. İlaç tedavisi ve gerektiğinde cerrahi ile birlikte değerlendirilir."),
  ("Köpek memesine bitkisel karışımlar iyi gelir mi?", "Bitkisel karışımların etkisi bilimsel olarak gösterilmemiştir ve bazıları cildi tahriş edebilir. Kullanmadan önce hekiminize danışın."),
  ("Çinko takviyesi kullanabilir miyim?", "Çinko bazı çalışmalarda yararlı bulunmuştur; ancak doz ve süre hekim tarafından belirlenmelidir. Bulantı gibi yan etkiler görülebilir.")]},

# 9 ---------------------------------------------------------------- LENFODEM
{"slug": "lenfodem-olumcul-mu", "sources": [S_NHS_LY, S_NCI, S_NHS_PR],
 "date": "2026-12-20",
 "cat": "Lenfödem",
 "title": "Lenfödem Ölümcül mü? Tehlikeli Olduğu Durumlar",
 "ogtitle": "Lenfödem ölümcül müdür?",
 "desc": "Lenfödem tek başına ölümcül bir hastalık değildir; ancak tedavi edilmeyen selülit ciddi olabilir. Hangi belirtilerde hemen hekime başvurulmalı?",
 "h1": "Lenfödem ölümcül mü?",
 "lead": "Lenfödem <strong>tek başına ölümcül bir hastalık değildir</strong>. Ancak uzun süreli ve tedavi edilmeyen lenfödem, özellikle <strong>selülit</strong> gibi deri enfeksiyonlarına yatkınlığı artırır ve bu enfeksiyonlar zamanında tedavi edilmezse ciddi sonuçlara yol açabilir. Erken tanı, düzenli tedavi ve enfeksiyondan korunma bu riskleri belirgin biçimde azaltır.",
 "watopic": "lenfödem",
 "related": ["lenfodem-belirtileri", "lenfodem"],
 "sections": [
  {"id": "risk", "tag": "Riskler", "h2": "Lenfödem hangi durumlarda tehlikeli olabilir?", "body": [
   ("table", ["Durum", "Neden önemli?"],
    [["Selülit / erizipel", "En sık görülen komplikasyondur; tedavi gecikirse hastanede damar yoluyla antibiyotik gerekebilir"],
     ["Tekrarlayan enfeksiyonlar", "Her atak lenf damarlarına ek zarar verip şişliği artırabilir"],
     ["Cilt yaraları ve sıvı sızması", "Enfeksiyonun giriş kapısı olabilir"],
     ["Uzun süreli lenfödemde nadir tümörler", "Çok nadir görülür; yeni gelişen morumsu lekeler hekime gösterilmelidir"]]),
   "Kanserle ilişkisi için <a href=\"lenfodem-kansere-donusur-mu.html\">lenfödem kansere dönüşür mü</a> yazımıza, enfeksiyonlar için <a href=\"erizipel-selulit-nedir.html\">erizipel ve selülit</a> yazımıza bakabilirsiniz."]},

  {"id": "acil", "tag": "Acil", "h2": "Hangi belirtilerde hemen hekime başvurmalı?", "body": [
   ("ul", ["Şişlik olan bölgede yeni başlayan kızarıklık ve ısı artışı",
           "Ağrının ve şişliğin hızla artması",
           "Ateş, titreme, halsizlik",
           "Tek bacakta aniden başlayan ağrılı şişlik (pıhtı olasılığı)"]),
   ("note", "Bu belirtiler gelişirse beklemeden hekime veya acil servise başvurun. Selülit çoğu zaman ağızdan antibiyotikle tedavi edilir, ancak ağır durumlarda hastane tedavisi gerekebilir.")]},

  {"id": "korunma", "tag": "Korunma", "h2": "Riskleri azaltmak için neler yapılabilir?", "body": [
   "Cildi temiz ve nemli tutmak, kesik ve sıyrıkları hemen temizlemek, böcek ısırıklarından korunmak, düzenli bası tedavisi ve hareket enfeksiyon riskini azaltır. Tekrarlayan enfeksiyon geçiren hastalarda cerrahi seçeneklerin değerlendirilmesi de gündeme gelebilir.",
   "Cerrahi tedavi için <a href=\"../lenfodem-lipodem-cerrahisi.html\">lenfödem cerrahisi</a> sayfamıza göz atabilirsiniz."]}],
 "faqs": [
  ("Lenfödem hayatı kısaltır mı?", "Lenfödem tek başına yaşam süresini kısaltan bir hastalık olarak bilinmez. Önemli olan enfeksiyonların önlenmesi ve zamanında tedavi edilmesidir."),
  ("Lenfödemde en tehlikeli komplikasyon nedir?", "En sık ve önemli komplikasyon selülittir. Kızarıklık, ısı artışı, ağrı ve ateş gelişirse beklemeden hekime başvurulmalıdır."),
  ("Lenfödem tedavi edilmezse ne olur?", "Tedavi edilmeyen lenfödem genellikle zamanla kötüleşir; şişlik kalıcı hale gelir, deri kalınlaşır ve enfeksiyon atakları sıklaşabilir."),
  ("Lenfödem bulaşıcı mı?", "Hayır. Lenfödem bulaşıcı bir hastalık değildir.")]},

# 10 ---------------------------------------------------------------- MIKROTIA
{"slug": "hemifasiyal-mikrozomi-ve-mikrotia", "sources": [S_MLP_CFM, S_MIK_CDC],
 "date": "2026-12-21",
 "cat": "Mikrotia",
 "title": "Hemifasiyal Mikrozomi Nedir? Mikrotia ile İlişkisi",
 "ogtitle": "Hemifasiyal mikrozomi ve mikrotia",
 "desc": "Hemifasiyal (kraniyofasiyal) mikrozomi yüzün bir tarafında çene ve kulak gelişiminin az olmasıdır. Mikrotia ile ilişkisi, belirtileri ve tedavi planı.",
 "h1": "Hemifasiyal mikrozomi nedir?",
 "lead": "Hemifasiyal mikrozomi (kraniyofasiyal mikrozomi), yüzün bir tarafındaki yapıların, özellikle <strong>alt çene ve kulağın</strong>, diğer tarafa göre daha az gelişmesidir. Bu çocukların çoğunda bir ya da iki kulakta <strong>mikrotia</strong>, kulak önünde deri çıkıntıları veya dar ya da kapalı kulak yolu görülür. Mikrotialı her çocukta yüz asimetrisinin de değerlendirilmesi önemlidir.",
 "watopic": "mikrotia",
 "related": ["mikrotia", "bas-boyun"],
 "sections": [
  {"id": "ne", "tag": "Tanım", "h2": "Hangi yapılar etkilenir?", "body": [
   "Bu durum, gebeliğin erken döneminde yüz ve boyun yapılarını oluşturan birinci ve ikinci faringeal arkların gelişimindeki farklılıktan kaynaklanır. Bu arklar alt çeneyi, çiğneme ve mimik kaslarını, dış kulağı ve orta kulak kemiklerini oluşturur.",
   ("ul", ["Alt veya üst çenenin bir tarafta küçük olması; diş, beslenme ve konuşma sorunları",
           "Dış kulağın küçük veya gelişmemiş olması (mikrotia, anotia)",
           "Kulak önünde deri çıkıntıları, dar veya kapalı kulak yolu ve işitme kaybı",
           "Daha az sıklıkla göz, omurga, böbrek veya kalp farklılıkları"])]},

  {"id": "iliski", "tag": "Mikrotia", "h2": "Mikrotialı çocukta neden önemli?", "body": [
   "Mikrotia tek başına görülebileceği gibi hemifasiyal mikrozominin bir parçası da olabilir. Hafif yüz asimetrisi bebeklikte fark edilmeyebilir ve çene büyüdükçe belirginleşebilir. Bu nedenle mikrotialı çocukların yüz gelişimi düzenli olarak izlenmelidir.",
   ("note", "Hemifasiyal mikrozomi çoğu ailede tek kişide görülür ve kalıtsal değildir; az sayıda ailede ailesel geçiş tanımlanmıştır.")]},

  {"id": "tedavi", "tag": "Tedavi", "h2": "Tedavi nasıl planlanır?", "body": [
   "Tedavi; kulak, çene, işitme ve dişleri birlikte değerlendiren bir ekip yaklaşımıyla, çocuğun büyüme dönemleri dikkate alınarak planlanır.",
   ("table", ["Sorun", "Yaklaşım"],
    [["İşitme kaybı", "Erken işitme testi; gerektiğinde işitme cihazı"],
     ["Mikrotia", "Kaburga kıkırdağıyla, aralarında yaklaşık 12 ay bulunan iki aşamalı kulak onarımı"],
     ["Çene asimetrisi", "Büyümeye göre ortodontik ve cerrahi planlama"],
     ["Yüz yumuşak doku farkı", "Yağ enjeksiyonu veya doku aktarımı ile hacim onarımı"]]),
   "Kulak onarımı için <a href=\"../mikrotia-kulak-onarimi.html\">mikrotia kulak onarımı</a>, işitme için <a href=\"mikrotia-isitme-kaybi.html\">mikrotia ve işitme kaybı</a> sayfalarımıza bakabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Hemifasiyal mikrozomi ile Goldenhar sendromu aynı mı?", "Goldenhar sendromu, hemifasiyal mikrozomiye gözde iyi huylu kitlelerin (epibulber dermoid) eşlik ettiği bir formu tanımlamak için kullanılır. Bu terimler zaman zaman birbirinin yerine kullanılır."),
  ("Hemifasiyal mikrozomi ne sıklıkla görülür?", "Yaklaşık 5.600 ile 26.550 yenidoğandan birinde görüldüğü tahmin edilmektedir; hafif durumlar tanı almayabileceği için gerçek sıklık daha yüksek olabilir."),
  ("Yüzdeki asimetri büyüdükçe artar mı?", "Çene büyüdükçe asimetri belirginleşebilir. Bu nedenle çocukluk boyunca düzenli takip önerilir."),
  ("Mikrotia ameliyatı yüz asimetrisi varken yapılabilir mi?", "Evet. Kulak onarımı ve çene tedavisinin zamanlaması ekip tarafından birlikte planlanır.")]},

# 11 ---------------------------------------------------------------- LIPODEM
{"slug": "lipodem-ameliyati-zor-mu", "sources": [S_NHS_LIPO, S_NHS_LIP],
 "date": "2026-12-22",
 "cat": "Lipödem",
 "title": "Lipödem Ameliyatı Zor mu? Ameliyat Günü Neler Olur?",
 "ogtitle": "Lipödem ameliyatı zor mu, nasıl geçer?",
 "desc": "Lipödem ameliyatı kaç saat sürer, hangi anestezi uygulanır, ağrı olur mu, ne zaman yürünür? Ameliyat günü ve ilk haftaya dair bilinmesi gerekenler.",
 "h1": "Lipödem ameliyatı zor mu?",
 "lead": "Lipödem ameliyatı, hastanın en çok merak ettiği konulardan biri olan ağrı ve hareket açısından genellikle <strong>yönetilebilir</strong> bir süreçtir. İşlem çoğunlukla genel anestezi altında yapılır ve alanın genişliğine göre birkaç saat sürer. Hastalar genellikle aynı gün ya da ertesi gün ayağa kalkar ve yürür; ilk günlerde morarma, şişlik ve gerginlik beklenen bulgulardır.",
 "watopic": "lipödem ameliyatı",
 "related": ["lipodem"],
 "sections": [
  {"id": "gun", "tag": "Ameliyat günü", "h2": "Ameliyat günü neler olur?", "body": [
   ("steps", [("Hazırlık", "Ameliyat öncesi muayene ve tahliller tamamlanır; işlem yapılacak alanlar ayakta işaretlenir."),
              ("Anestezi", "Çoğunlukla genel anestezi uygulanır; alt vücut için bölgesel anestezi de seçilebilir."),
              ("Sıvı verilmesi", "Bölgeye kanamayı, morarmayı ve şişliği azaltan bir sıvı verilir."),
              ("Yağ dokusunun alınması", "İnce kanüllerle, lenf damarlarını korumaya özen gösterilerek yağ dokusu alınır."),
              ("Bası giysisi", "İşlem bitiminde bası giysisi giydirilir; çoğu hasta bir gece hastanede kalır.")])]},

  {"id": "ilk-hafta", "tag": "İlk hafta", "h2": "İlk günler zor geçer mi?", "body": [
   ("ul", ["Ağrı genellikle ağrı kesicilerle kontrol altına alınır",
           "Morarma ve şişlik beklenen bulgulardır; haftalar içinde azalır",
           "Kesi yerlerinden ilk günlerde sıvı gelmesi olağandır",
           "Erken yürümek pıhtı riskini azaltır ve iyileşmeyi destekler",
           "İlk 24 saat yanınızda bir yakınınızın bulunması önerilir"]),
   ("note", "Bacakta tek taraflı ağrılı şişlik, nefes darlığı veya ateş gelişirse beklemeden hekime başvurun.")]},

  {"id": "donus", "tag": "Dönüş", "h2": "Günlük yaşama ne zaman dönülür?", "body": [
   "Masa başı işe dönüş çoğu hastada birkaç gün ile iki hafta arasında mümkündür. Hafif egzersize genellikle 3–4. haftada başlanır; ağır sporlar için daha uzun süre beklenir. Sonuçların netleşmesi için şişliğin tamamen inmesi aylar sürebilir.",
   "Ayrıntılı iyileşme takvimi için <a href=\"lipodem-ameliyati-sonrasi-iyilesme.html\">lipödem ameliyatı sonrası iyileşme</a> yazımıza, seans planı için <a href=\"lipodem-ameliyati-kac-seans.html\">lipödem ameliyatı kaç seans</a> yazımıza bakabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Lipödem ameliyatı kaç saat sürer?", "Süre, işlem yapılacak alanın genişliğine göre değişir; çoğu işlem birkaç saat sürer. Geniş alanlarda ameliyat birden fazla seansa bölünebilir."),
  ("Lipödem ameliyatında hastanede kaç gün kalınır?", "Çoğu hasta bir gece hastanede kalır. Süre, alınan doku miktarına ve genel duruma göre belirlenir."),
  ("Lipödem ameliyatından sonra ne zaman yürünür?", "Hastalar genellikle aynı gün veya ertesi gün yürümeye başlar. Erken hareket iyileşmeyi destekler."),
  ("Lipödem ameliyatının riskleri nelerdir?", "Morarma, şişlik, geçici uyuşukluk ve düzensizlik gibi yan etkiler görülebilir; nadiren kanama, enfeksiyon ve pıhtı gelişebilir. Riskler muayenede kişiye özel olarak konuşulur.")]},

# 12 ---------------------------------------------------------------- LENFODEM
{"slug": "lenfodemde-kilo-vermek", "sources": [S_NHS_CA, S_NHS_PR, S_NCI_HP],
 "date": "2026-12-23",
 "cat": "Lenfödem",
 "title": "Lenfödemde Kilo Vermek Şişliği Azaltır mı?",
 "ogtitle": "Lenfödemde kilo vermek işe yarar mı?",
 "desc": "Fazla kilo lenf akışını zorlaştırır ve lenfödem riskini artırır. Kilo vermek şişliği azaltabilir mi, nasıl planlanmalı, ameliyat öncesi neden önemli?",
 "h1": "Lenfödemde kilo vermek şişliği azaltır mı?",
 "lead": "Fazla kilo, lenf kanallarındaki akışı yavaşlatarak hem lenfödem riskini artırır hem de var olan lenfödemi ağırlaştırabilir. Özellikle obeziteyle ilişkili lenfödemde <strong>kilo vermeye başlamak bile şişlikte belirgin fark</strong> yaratabilir. Kanser sonrası lenfödemde ise kilo kontrolü, bası tedavisi ve egzersizle birlikte tedavinin destekleyici bir parçasıdır.",
 "watopic": "lenfödem ve kilo",
 "related": ["lenfodem-neden-olur", "lenfodem"],
 "sections": [
  {"id": "neden", "tag": "İlişki", "h2": "Kilo ile lenfödem arasındaki ilişki", "body": [
   "Fazla yağ dokusunun lenf kanallarını bir şekilde etkileyerek sıvı akışını azalttığı düşünülmektedir. Ciddi obezitede, belirgin bir neden olmadan da bacaklarda lenfödem gelişebilir.",
   ("ul", ["Vücut kitle indeksinin 25 ve üzerinde olması, kanser sonrası lenfödem için tanımlanmış risk etkenleri arasındadır",
           "Obeziteyle ilişkili lenfödemde kilo kaybı tedavinin temel parçasıdır",
           "Kanser sonrası lenfödemde kilo kaybının etkisi araştırılmaya devam etmektedir"])]},

  {"id": "nasil", "tag": "Plan", "h2": "Kilo verirken nelere dikkat etmeli?", "body": [
   ("ul", ["Hızlı diyetler yerine sürdürülebilir, dengeli beslenme tercih edilmeli",
           "Tuz kısıtlaması tek başına lenfödemi tedavi etmez; genel beslenme düzeni önemlidir",
           "Egzersiz sırasında bası giysisi kullanılmalı",
           "Kilo verme sürecini hekiminiz ve gerekirse bir diyetisyenle birlikte planlayın"]),
   "Beslenme için <a href=\"lenfodemde-beslenme.html\">lenfödemde beslenme</a>, hareket için <a href=\"lenfodem-egzersizleri.html\">lenfödem egzersizleri</a> yazılarımıza bakabilirsiniz."]},

  {"id": "cerrahi", "tag": "Cerrahi", "h2": "Ameliyat öncesi kilo neden önemli?", "body": [
   "Lenfödem cerrahisi planlanan hastalarda sağlıklı kiloya yaklaşmak, ameliyat ve anestezi risklerini azaltır ve iyileşmeyi destekler. Kilo verildikten sonra kalan şişliğin ne kadarının sıvı, ne kadarının yağ dokusu olduğu daha net değerlendirilebilir.",
   "Cerrahi seçenekler için <a href=\"../bacakta-lenfodem.html\">bacakta lenfödem</a> sayfamıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Kilo verince lenfödem geçer mi?", "Obeziteyle ilişkili lenfödemde kilo kaybı şişliği belirgin azaltabilir. Kanser sonrası lenfödemde ise kilo kontrolü destekleyicidir; bası tedavisi ve egzersizle birlikte uygulanır."),
  ("Lenfödemde hangi diyet uygulanmalı?", "Lenfödem için özel bir diyet yoktur. Dengeli, sürdürülebilir beslenme ve sağlıklı kilonun korunması önerilir."),
  ("Lenfödemde tuz yasak mı?", "Tuzun azaltılması genel sağlık için yararlıdır, ancak tek başına lenfödemi tedavi etmez."),
  ("Lenfödem ameliyatından önce kilo vermem gerekir mi?", "Fazla kilo varsa, sağlıklı kiloya yaklaşmak ameliyat risklerini azaltır. Bu konu muayenede kişiye özel olarak değerlendirilir.")]},

# 13 ---------------------------------------------------------------- HIDRADENIT
{"slug": "kopek-memesi-ve-kil-donmesi", "sources": [S_HS_NHS, S_NHS_PIL],
 "date": "2026-12-24",
 "cat": "Hidradenit",
 "title": "Köpek Memesi ile Kıl Dönmesi Aynı mı? Farkları ve İlişkisi",
 "ogtitle": "Köpek memesi ve kıl dönmesi (pilonidal sinüs)",
 "desc": "Hidradenitis suppurativa (köpek memesi) ile kıl dönmesi (pilonidal sinüs) farklı hastalıklardır ama sıklıkla birlikte görülür. Farkları, ilişkisi ve tedavisi.",
 "h1": "Köpek memesi ile kıl dönmesi aynı mı?",
 "lead": "Hayır, ama yakın akrabadırlar. <strong>Kıl dönmesi (pilonidal sinüs)</strong>, kalça arasındaki çizginin üst kısmında kılların deri altına girmesiyle oluşan bir tüneldir. <strong>Köpek memesi (hidradenitis suppurativa)</strong> ise koltuk altı, kasık, meme altı ve kalça gibi birçok bölgede tekrarlayan şişlik ve tüneller yapan kronik bir hastalıktır. Hidradenitli hastaların önemli bir kısmında kıl dönmesi de gelişir.",
 "watopic": "hidradenit ve kıl dönmesi",
 "related": ["hidradenit"],
 "sections": [
  {"id": "fark", "tag": "Farklar", "h2": "İki hastalık arasındaki farklar", "body": [
   ("table", ["", "Kıl dönmesi", "Köpek memesi (hidradenit)"],
    [["Yer", "Kalça arası çizginin üst kısmı", "Koltuk altı, kasık, genital bölge, meme altı, kalça"],
     ["Bölge sayısı", "Genellikle tek bölge", "Çoğu zaman birden fazla bölge"],
     ["Sıklık", "Erkeklerde daha sık", "Kadınlarda daha sık"],
     ["Seyir", "Enfekte olunca belirti verir", "Kronik, ataklar halinde tekrarlar"],
     ["Tedavi", "Drenaj, sinüsün çıkarılması", "İlaç tedavileri, ileri evrede geniş cerrahi ve onarım"]])]},

  {"id": "iliski", "tag": "İlişki", "h2": "Neden birlikte görülürler?", "body": [
   "Her iki hastalıkta da kıl kökleri ve sürtünme önemli rol oynar; kıl kökünün tıkanması ve deri altına giren kıllar iltihaplı tünellere yol açar. Bu ortak zemin nedeniyle hidradenitli hastalarda kıl dönmesi sık görülür.",
   ("ul", ["Uzun süre oturmak ve sürtünme her ikisini de kötüleştirebilir",
           "Fazla kilo ve sigara hidradenitin belirtilerini ağırlaştırır",
           "Kıl dönmesi ameliyatından sonra aynı bölgede tekrar eden ve başka bölgelere de yayılan şişlikler hidradenit açısından değerlendirilmelidir"])]},

  {"id": "tedavi", "tag": "Tedavi", "h2": "Tedavi nasıl planlanır?", "body": [
   "Kıl dönmesinde enfekte apse genellikle açılarak boşaltılır; tekrarlayan durumlarda sinüs cerrahi olarak çıkarılır. Geniş alanlarda bölgenin plastik cerrahi yöntemlerle onarılması gerekebilir.",
   "Hidradenitte erken evrede ilaç tedavileri öne çıkar; tünelleşmiş ileri evrede hastalıklı dokunun bütünüyle çıkarılması ve bölgenin flep veya greftle onarılması uzun süreli kontrol için önemli bir seçenektir. Benzer görünen diğer durumlar için <a href=\"hidradenit-mi-ciban-mi-kist-mi.html\">hidradenit mi, çıban mı, kist mi</a> yazımıza bakabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Kıl dönmesi köpek memesine dönüşür mü?", "Kıl dönmesi köpek memesine dönüşmez; ikisi ayrı hastalıklardır. Ancak hidradenitli hastalarda kıl dönmesi sık görülür."),
  ("Kalçada çıkan çıban köpek memesi mi?", "Kalça arası çizgide tek bir şişlik çoğunlukla kıl dönmesidir. Kalça, kasık ve koltuk altında tekrarlayan çok sayıda şişlik varsa hidradenit düşünülür."),
  ("Kıl dönmesi ameliyatından sonra tekrar çıktı, neden?", "Kıl dönmesi ameliyat sonrası tekrarlayabilir. Tekrarlayan ve başka bölgelere de yayılan şişliklerde hidradenit açısından değerlendirme önerilir."),
  ("Hangi doktora gidilmeli?", "Tanı ve ilaç tedavisi için dermatoloji, cerrahi tedavi ve onarım için genel cerrahi veya plastik cerrahi değerlendirmesi uygundur.")]},

# 14 ---------------------------------------------------------------- LENFODEM
{"slug": "lenfodem-tek-bacakta-olur-mu", "sources": [S_NHS_CA, S_NHS_LY, S_NCI],
 "date": "2026-12-25",
 "cat": "Lenfödem",
 "title": "Lenfödem Tek Bacakta Olur mu? Tek Taraflı Şişliğin Nedenleri",
 "ogtitle": "Lenfödem tek bacakta olur mu?",
 "desc": "Lenfödem çoğu zaman tek bacakta başlar. Tek taraflı bacak şişliğinin lenfödem, pıhtı ve diğer nedenleri; hangi durumda acil başvurulmalı?",
 "h1": "Lenfödem tek bacakta olur mu?",
 "lead": "Evet. Lenfödem çoğu zaman <strong>tek bacakta</strong> başlar; özellikle kasık veya leğen kemiği içindeki lenf bezlerinin ameliyat ya da radyoterapiyle etkilendiği durumlarda şişlik o tarafın bacağında görülür. Doğuştan (primer) lenfödem de bir veya iki bacağı etkileyebilir. Ancak tek bacakta <strong>aniden başlayan, ağrılı</strong> şişlik pıhtı belirtisi olabileceğinden önce bu olasılık dışlanmalıdır.",
 "watopic": "tek bacakta şişlik",
 "related": ["bacakta-lenfodem", "lenfodem-belirtileri"],
 "sections": [
  {"id": "nedenler", "tag": "Nedenler", "h2": "Tek bacakta şişliğin olası nedenleri", "body": [
   ("table", ["Neden", "Tipik özellik"],
    [["Lenfödem", "Yavaş gelişir; ağırlık hissi, akşam artan, zamanla sabah da geçmeyen şişlik"],
     ["Derin ven trombozu (pıhtı)", "Ani başlar; ağrı, sıcaklık, kızarıklık eşlik edebilir"],
     ["Selülit", "Kızarıklık, ısı artışı, ağrı ve ateş"],
     ["Varis ve toplardamar yetmezliği", "Görünür damarlar, ayak bileğinde renk değişikliği"],
     ["Travma ve kas yaralanması", "Darbe veya zorlanma sonrası başlar"]]),
   ("note", "Tek bacakta aniden başlayan ağrılı şişlikte, özellikle nefes darlığı da varsa, beklemeden acil servise başvurun.")]},

  {"id": "lenfodem", "tag": "Lenfödem", "h2": "Tek taraflı lenfödem neden olur?", "body": [
   ("ul", ["Rahim, yumurtalık, prostat veya cilt kanseri nedeniyle kasık ve leğen lenf bezlerinin alınması",
           "Bu bölgeye uygulanan radyoterapi",
           "Bacakta ağır geçirilmiş selülit veya travma",
           "Doğuştan lenf sistemi gelişim farklılığı (primer lenfödem)",
           "Uzun süreli hareketsizlik ve toplardamar hastalıkları"]),
   "Jinekolojik kanser sonrası şişlik için <a href=\"rahim-kanseri-sonrasi-bacak-sismesi.html\">rahim ameliyatından sonra bacak şişmesi</a> yazımıza, varisle farkı için <a href=\"lenfodem-ve-varis-farki.html\">lenfödem ve varis farkı</a> yazımıza bakabilirsiniz."]},

  {"id": "tani", "tag": "Tanı ve tedavi", "h2": "Tanı ve tedavi nasıl yapılır?", "body": [
   "Tanıda öncelikle pıhtı ve diğer nedenler dışlanır; ardından muayene, iki bacağın çevre ölçümleri ve gerektiğinde lenfosintigrafi veya ICG lenfografi ile lenf akışı değerlendirilir. Tedavi bası, egzersiz ve cilt bakımıyla başlar; uygun hastalarda cerrahi seçenekler değerlendirilir.",
   "Ayrıntılar için <a href=\"../bacakta-lenfodem.html\">bacakta lenfödem</a> sayfamıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Lenfödem neden tek bacakta olur?", "Lenf bezlerinin alınması veya radyoterapi genellikle bir tarafı etkiler; şişlik de o tarafın bacağında görülür. Primer lenfödem de tek bacakla başlayabilir."),
  ("Tek bacak şişmesi tehlikeli mi?", "Aniden başlayan ağrılı tek taraflı şişlik pıhtı belirtisi olabilir ve acil değerlendirme gerektirir. Yavaş gelişen şişlik ise lenfödem başta olmak üzere diğer nedenler açısından incelenmelidir."),
  ("Tek bacaktaki lenfödem diğer bacağa geçer mi?", "Lenfödem bulaşmaz ve kendiliğinden diğer bacağa geçmez; ancak her iki taraf da risk altındaysa zamanla diğer bacakta da şişlik gelişebilir."),
  ("Tek bacakta şişlik için hangi doktora gidilir?", "Önce pıhtı ve damar hastalıklarının dışlanması için kalp-damar cerrahisi veya iç hastalıkları uygundur. Lenfödem tanısında fiziksel tıp ve rehabilitasyon, cerrahi tedavide plastik cerrahi görev alır.")]},

# 15 ---------------------------------------------------------------- MIKROTIA
{"slug": "mikrotia-kaburga-kikirdagi-alinan-yer", "sources": [S_MIK_SP, S_MIK_CDC],
 "date": "2026-12-26",
 "cat": "Mikrotia",
 "title": "Mikrotia Ameliyatında Kaburgadan Kıkırdak Alınması Zarar Verir mi?",
 "ogtitle": "Mikrotiada kaburga kıkırdağı alınan yer",
 "desc": "Mikrotia ameliyatında kulak iskeleti için kaburga kıkırdağı alınır. Göğüste iz kalır mı, ağrı olur mu, nefes almayı etkiler mi, büyümeyi bozar mı?",
 "h1": "Mikrotia ameliyatında kaburgadan kıkırdak alınması zarar verir mi?",
 "lead": "Mikrotia onarımında kulağın iskeleti, çocuğun <strong>kendi kaburga kıkırdağından</strong> şekillendirilir. Kıkırdak, göğsün yan-alt kısmından küçük bir kesiyle alınır. Ailelerin en sık sorduğu ağrı, iz ve nefes alma konusunda: ilk günlerde göğüste ağrı beklenen bir bulgudur ve ağrı kesicilerle kontrol altına alınır; kesi yerinde ince bir iz kalır. Kıkırdağın alınması solunum işlevini bozmaz.",
 "watopic": "mikrotia ameliyatı",
 "related": ["mikrotia"],
 "sections": [
  {"id": "neden", "tag": "Neden kaburga", "h2": "Neden kaburga kıkırdağı kullanılır?", "body": [
   "Kaburga kıkırdağı, kulak iskeletini oluşturacak kadar hacimli ve şekillendirilebilir bir dokudur. Çocuğun kendi dokusu olduğu için vücut tarafından benimsenir ve çocukla birlikte büyüme özelliği gösterir.",
   "Implant ile karşılaştırma için <a href=\"mikrotia-kaburga-kikirdagi-mi-implant-mi.html\">kaburga kıkırdağı mı, implant mı</a> yazımıza bakabilirsiniz."]},

  {"id": "iz", "tag": "Göğüs", "h2": "Göğüste neler beklenir?", "body": [
   ("table", ["Konu", "Beklenen"],
    [["Ağrı", "İlk günlerde en belirgin; ağrı kesicilerle kontrol edilir, haftalar içinde azalır"],
     ["İz", "Göğüs yan-alt kısmında ince bir kesi izi; zamanla solar"],
     ["Nefes alma", "Derin nefes almak ilk günlerde ağrılı olabilir; solunum işlevi etkilenmez"],
     ["Göğüs şekli", "Yeterli kıkırdak gelişimi beklendiği için ameliyat zamanlaması buna göre seçilir"],
     ["Hareket", "Koşma ve temas sporlarına dönüş hekim önerisiyle planlanır"]]),
   ("note", "Ameliyat zamanı, kaburga kıkırdağının kulak iskeleti için yeterli büyüklüğe ulaşmasına göre belirlenir. Bu nedenle onarım küçük yaşta değil, okul çağında planlanır.")]},

  {"id": "surec", "tag": "Süreç", "h2": "İki aşamalı onarımdaki yeri", "body": [
   "Onarım, aralarında yaklaşık 12 ay bulunan iki aşamada yapılır. Birinci aşamada kaburga kıkırdağından hazırlanan iskelet deri altına yerleştirilir; mevcut kulak memesi doğru konuma taşınır ve iskeletle bütünleşir. İkinci aşamada kulak başın yan yüzünden ayrılarak arkasına destek sağlanır.",
   "Süreç için <a href=\"mikrotia-ameliyati-nasil-yapilir.html\">mikrotia ameliyatı nasıl yapılır</a> yazımıza ve <a href=\"../mikrotia-kulak-onarimi.html\">mikrotia kulak onarımı</a> sayfamıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Kaburgadan kıkırdak alınınca kaburga eksik mi kalır?", "Kıkırdak, kaburganın ön kısmındaki kıkırdaklı bölümden alınır; kemik yapı yerinde kalır. Göğüs duvarının bütünlüğü korunacak şekilde planlanır."),
  ("Göğüsteki iz büyüdükçe belirginleşir mi?", "İz genellikle zamanla solar. İz bakımı ve güneşten korunma konusunda kontrol muayenelerinde öneriler verilir."),
  ("Kaburga kıkırdağı alınan yer ne kadar ağrır?", "Ağrı ilk günlerde en belirgindir ve ağrı kesicilerle kontrol altına alınır; haftalar içinde azalır."),
  ("Her iki kulak için de kaburga kıkırdağı alınır mı?", "Her iki kulakta mikrotia varsa, onarımlar ayrı ameliyatlarda planlanır ve her biri için kıkırdak alınması gerekir.")]},
]
