# -*- coding: utf-8 -*-
"""
Blog — Kasim/Aralik 2026 partisi, 15 yazi.
Yayin: 17 Kasim – 1 Aralik 2026, gunde 1 (GitHub Action tarihe gore yayinlar).
Dagilim: 9 lenfodem, 3 mikrotia, 3 hidradenit (kullanici istegi: hepsi lenfodem
olmasin; terim yerine hastanin sordugu sorular).

KONU SECIMI: Google otomatik tamamlama (hl=tr, gl=tr; 16 Kasim 2026): "lenfodem
ameliyati nasil yapilir", "lenfodem hangi tahlilde cikar", "lenfodem ve varis
farki", "lenfodem tedavisi yapan devlet hastaneleri izmir", "lenfodem kansere
donusur mu", "kopek memesi hastaligi kesin cozum", "hidradenitis suppurativa igne
tedavisi", "mikrotia ameliyati olanlar" vb. Basliklar hasta agzindan soru
olarak yazildi. Mevcut 82 yazi ve hizmet sayfalariyla cakisan niyetler alinmadi.

KAYNAKLAR: Her kaynak 16 Kasim 2026'da acilip icerigi okundu (NHS, NCI, MSD
Manual, Macmillan, HSE, CDC). StatPearls/PMC sayfalari bot korumasi nedeniyle bu
oturumda acilamadi; yalnizca daha once dogrulanmis StatPearls kaynaklari yeniden
kullanildi, onlara dayanan yeni bir sayisal iddia yazilmadi.

DIL: Hoca talebi — olculu, kurumsal; kesin sonuc vaadi, basari orani, fiyat yok;
mikrotia iki asama, arada 12 ay. Bloglarda dermatoloji ifadesi kalabilir.
Yazilar yalnizca DAHA ONCE yayinlanmis yazilara ic baglanti verir.
"""

S_NHS_TR = ("Lymphoedema: Treatment — NHS",
            "https://www.nhs.uk/conditions/lymphoedema/treatment/")
S_NHS_DX = ("Lymphoedema: Diagnosis — NHS",
            "https://www.nhs.uk/conditions/lymphoedema/diagnosis/")
S_NCI = ("Lymphedema and Cancer — National Cancer Institute (NCI)",
         "https://www.cancer.gov/about-cancer/treatment/side-effects/lymphedema")
S_MSD = ("Lymphedema — MSD Manual Professional Edition",
         "https://www.msdmanuals.com/professional/cardiovascular-disorders/lymphatic-disorders/lymphedema")
S_MSD_CVI = ("Chronic Venous Insufficiency and Post-Thrombotic Syndrome — MSD Manual Professional Edition",
             "https://www.msdmanuals.com/professional/cardiovascular-disorders/peripheral-venous-disorders/chronic-venous-insufficiency-and-post-thrombotic-syndrome")
S_NHS_VAR = ("Varicose veins — NHS",
             "https://www.nhs.uk/conditions/varicose-veins/")
S_MILROY = ("Milroy disease — MedlinePlus Genetics (ABD Ulusal Tıp Kütüphanesi)",
            "https://medlineplus.gov/genetics/condition/milroy-disease/")
S_MAC = ("Travelling with long-term treatment effects — Macmillan Cancer Support",
         "https://www.macmillan.org.uk/cancer-information-and-support/impacts-of-cancer/travel/long-term-treatment-effects")
S_HSE = ("Preventing lymphoedema — HSE (İrlanda Sağlık Hizmetleri)",
         "https://www.hse.ie/conditions/lymphoedema/prevention/")
S_SP = ("Lymphedema — StatPearls, NCBI Bookshelf",
        "https://www.ncbi.nlm.nih.gov/books/NBK537239/")
S_DER = ("Türkiye Lenfödem ve Lipödem Derneği",
         "https://lenfodemdernegi.org.tr/")

S_HS_NHS = ("Hidradenitis suppurativa (HS) — NHS",
            "https://www.nhs.uk/conditions/hidradenitis-suppurativa/")
S_HS_SP = ("Hidradenitis Suppurativa — StatPearls, NCBI Bookshelf",
           "https://www.ncbi.nlm.nih.gov/books/NBK534867/")
S_MIK_SP = ("Ear Microtia — StatPearls, NCBI Bookshelf",
            "https://www.ncbi.nlm.nih.gov/books/NBK563243/")
S_MIK_CDC = ("Anotia / Microtia — ABD Hastalık Kontrol ve Önleme Merkezleri (CDC)",
             "https://www.cdc.gov/birth-defects/about/anotia-microtia.html")

BLOG_KASIM = [

{"slug": "lenfodem-ameliyati-nasil-yapilir", "sources": [S_NHS_TR, S_NCI, S_MSD],
 "date": "2026-11-17",
 "cat": "Lenfödem",
 "title": "Lenfödem Ameliyatı Var mı, Nasıl Yapılır?",
 "ogtitle": "Lenfödem ameliyatı var mı, nasıl yapılır?",
 "desc": "Lenfödem ameliyatı var mı, nasıl yapılır? LVA, lenf nodu nakli ve lenf koruyucu liposuction; hangi hastaya hangi yöntem, ameliyat günü ve sonrası.",
 "h1": "Lenfödem ameliyatı nasıl yapılır?",
 "lead": "Evet, lenfödemin cerrahi tedavisi vardır ve <strong>tek bir ameliyat değil, üç ana yöntem</strong> söz konusudur: tıkalı lenf damarlarını toplardamarlara bağlayan <strong>LVA</strong>, sağlıklı lenf bezlerinin taşındığı <strong>lenf nodu nakli</strong> ve birikmiş sert dokuyu azaltan <strong>lenf koruyucu liposuction</strong>. Hangisinin uygun olduğu; lenfödemin evresine, süresine ve dokunun durumuna göre belirlenir.",
 "watopic": "lenfödem ameliyatı",
 "related": ["lenfodem", "lenfodem-evreleri"],
 "sections": [
  {"id": "var-mi", "tag": "Temel bilgi", "h2": "Lenfödemin ameliyatı var mı?", "body": [
   "Lenfödem tedavisinin temeli bası tedavisi, lenf drenajı, egzersiz ve cilt bakımından oluşan konservatif tedavidir. Bu yöntemlerle yeterli kontrol sağlanamayan ya da şişliği ilerleyen uygun hastalarda cerrahi seçenekler değerlendirilir.",
   "Cerrahi yöntemler iki gruba ayrılır. <strong>Birinci grup</strong> tıkanan lenf akışını yeniden kurmayı hedefler; <strong>ikinci grup</strong> ise yıllar içinde biriken yağ ve sertleşmiş dokuyu uzaklaştırır.",
   ("note", "Lenfödem cerrahisi, konservatif tedavinin yerine geçmez; onu tamamlar. Ameliyattan sonra da bası giysisi ve takip, tedavinin parçası olmaya devam eder.")]},

  {"id": "turler", "tag": "Yöntemler", "h2": "Lenfödem ameliyatı türleri nelerdir?", "body": [
   ("table", ["Yöntem", "Ne yapılır?", "Kimlerde düşünülür?"],
    [["<a href=\"lva-ameliyati.html\">LVA (lenfatikovenöz anastomoz)</a>", "Tıkalı lenf damarı, mikroskop altında yakındaki ince bir toplardamara bağlanır; lenf için yeni bir yol açılır", "Lenf damarlarının hâlâ çalıştığı, genellikle erken ve orta evre hastalar"],
     ["<a href=\"lenf-nodu-transferi.html\">Lenf nodu nakli</a>", "Vücudun başka bir bölgesinden damarlarıyla birlikte alınan lenf bezleri, etkilenen bölgeye taşınır", "Lenf bezleri çıkarılmış ya da lenf kanalları ileri derecede hasar görmüş hastalar"],
     ["Lenf koruyucu liposuction", "Yıllar içinde biriken yağ ve sertleşmiş doku, lenf damarlarını koruyan ince kanüllerle alınır", "Şişliğin büyük kısmı sıvıdan değil, sertleşmiş dokudan oluşan ileri evre hastalar"]]),
   "Bu yöntemler tek başına ya da aynı plan içinde birlikte kullanılabilir. Örneğin önce sertleşmiş doku azaltılıp ardından lenf akışını destekleyen bir mikrocerrahi planlanabilir."]},

  {"id": "nasil", "tag": "Süreç", "h2": "Ameliyat nasıl planlanır ve yapılır?", "body": [
   ("steps", [
    ("1. DEĞERLENDİRME", "Muayene, kol veya bacağın ölçülmesi ve gerektiğinde <a href=\"lenfosintigrafi-nedir.html\">lenfosintigrafi</a> ya da <a href=\"icg-lenfografi.html\">ICG lenfografi</a> ile lenf damarlarının durumu belirlenir."),
    ("2. PLAN", "Evre, şişliğin sıvı mı doku mu olduğu ve çalışan lenf damarı sayısına göre yöntem seçilir."),
    ("3. AMELİYAT", "LVA'da 2–3 santimetrelik küçük kesilerden, 1 milimetreden ince damarlar mikroskop altında birleştirilir. Lenf nodu naklinde verici bölgeden alınan doku, damarları bağlanarak yerleştirilir."),
    ("4. TAKİP", "Ameliyat sonrası bası giysisi, bakım ve düzenli ölçümlerle sonuç izlenir.")]),
   "Ameliyat öncesi hazırlık ve ilk aylar için ayrıntılı bilgiye <a href=\"lenfodem-ameliyati-oncesi-hazirlik.html\">ameliyat öncesi hazırlık</a> ve <a href=\"lenfodem-ameliyati-sonrasi-ilk-6-ay.html\">ameliyat sonrası ilk 6 ay</a> yazılarından ulaşabilirsiniz."]},

  {"id": "beklenti", "tag": "Beklenti", "h2": "Ameliyattan ne beklenmeli?", "body": [
   "Cerrahinin amacı; şişliği ve ağırlık hissini azaltmak, tekrarlayan enfeksiyonları seyreltmek ve günlük yaşamı kolaylaştırmaktır. Etki kişiden kişiye değişir ve LVA gibi yöntemlerde iyileşme aylar içinde kademeli olarak ortaya çıkar.",
   ("ul", ["Liposuction sonrasında bası giysisi uzun süreli, çoğu zaman ömür boyu kullanılır",
           "Mikrocerrahi sonrasında bazı hastalarda bası ihtiyacı zamanla azalabilir",
           "Düzenli kontroller, sonucun korunmasında belirleyicidir"]),
   ("note", "Her türlü cerrahi ve girişimsel işlemin sonuçları kişiden kişiye farklılık gösterebilir. Hangi yöntemin size uygun olduğu ancak muayene ve görüntüleme sonrasında belirlenebilir.")]}],
 "faqs": [
  ("Lenfödem ameliyatı kaç saat sürer?", "Yönteme göre değişir. Tek bölgede yapılan LVA genellikle birkaç saat sürer; lenf nodu nakli ve birleşik planlar daha uzun sürebilir. Süre, muayene sonrasında yapılan plana göre netleşir."),
  ("Lenfödem ameliyatı kalıcı mı?", "Amaç uzun süreli kontrol sağlamaktır. Mikrocerrahi ile kurulan yeni lenf yolları çalışmaya devam ettiği sürece etki sürer; liposuction sonrasında sonucun korunması için bası giysisi gerekir. Sonuçlar kişiden kişiye değişir."),
  ("Her lenfödem hastası ameliyat olabilir mi?", "Hayır. Ameliyat kararı evreye, genel sağlık durumuna, aktif enfeksiyon olup olmamasına ve görüntüleme bulgularına göre verilir. Bazı hastalarda konservatif tedavi tek başına yeterli olabilir."),
  ("Ameliyattan sonra çorap giymeye devam edecek miyim?", "Çoğu hastada evet; özellikle ilk aylarda bası giysisi tedavinin parçasıdır. Mikrocerrahi sonrası bazı hastalarda ihtiyaç azalabilir, liposuction sonrası ise genellikle uzun süreli kullanım gerekir.")]},

{"slug": "lenfodem-hangi-tahlilde-cikar", "sources": [S_NHS_DX, S_NCI, S_MSD],
 "date": "2026-11-19",
 "cat": "Lenfödem",
 "title": "Lenfödem Hangi Tahlilde Çıkar? Lenfödem Nasıl Anlaşılır?",
 "ogtitle": "Lenfödem nasıl teşhis edilir, kan tahlilinde çıkar mı?",
 "desc": "Lenfödem kan tahlilinde çıkmaz; tanı muayene ve ölçümle konur. Ultrason, lenfosintigrafi, ICG lenfografi ve MR'ın ne zaman gerektiğini anlatıyoruz.",
 "h1": "Lenfödem hangi tahlilde çıkar, nasıl anlaşılır?",
 "lead": "Lenfödem çoğu zaman <strong>muayene, öykü ve kol ya da bacağın ölçülmesiyle</strong> teşhis edilir. Lenfödemi doğrudan gösteren bir kan tahlili yoktur; kan testleri ve ultrason daha çok şişliğe yol açabilecek <strong>diğer nedenleri dışlamak</strong> için istenir. Tanı kesinleşmediğinde veya ameliyat planlanacaksa lenf damarlarını gösteren görüntüleme yöntemleri kullanılır.",
 "watopic": "lenfödem teşhisi ve değerlendirme",
 "related": ["lenfodem-belirtileri", "lenfodem-evreleri"],
 "sections": [
  {"id": "muayene", "tag": "İlk adım", "h2": "Muayenede neye bakılır?", "body": [
   "Hekim önce şişliğin ne zaman başladığını, kanser tedavisi, ameliyat, radyoterapi ya da enfeksiyon geçmişini ve ailede benzer şişlik olup olmadığını sorar. Ardından iki tarafı karşılaştırarak inceler.",
   ("ul", ["Şişliğin tek taraflı mı, iki taraflı mı olduğu",
           "Bastırınca iz kalıp kalmadığı (erken evrede kalır, ileri evrede kalmaz)",
           "Ayak ve el sırtının, parmakların tutulup tutulmadığı",
           "Deride kalınlaşma, sertleşme, kıvrım ve renk değişikliği",
           "Kol veya bacak çevresinin belirli noktalardan mezura ile ölçülmesi"]),
   "Bu bulgular çoğu hastada tanı için yeterlidir ve aynı zamanda lenfödemin <a href=\"../lenfodem-evreleri.html\">evresini</a> belirlemeye yardım eder."]},

  {"id": "tahlil", "tag": "Tahlil", "h2": "Lenfödem kan tahlilinde çıkar mı?", "body": [
   "Hayır. Lenfödemi gösteren özel bir kan değeri yoktur. Ancak bacak şişliğinin kalp, böbrek, karaciğer ya da tiroid kaynaklı olup olmadığını anlamak için hekim bazı kan tahlilleri isteyebilir.",
   ("note", "Bu nedenle “tahlillerim temiz çıktı, demek ki bir şeyim yok” düşüncesi lenfödem için doğru değildir. Tanı, tahlilden çok muayene ve ölçümle konur.")]},

  {"id": "testler", "tag": "Görüntüleme", "h2": "Hangi testler ne zaman gerekir?", "body": [
   ("table", ["Test", "Ne gösterir?", "Ne zaman istenir?"],
    [["Doppler ultrason", "Toplardamarlardaki pıhtı veya yetmezliği", "Özellikle yeni başlayan bacak şişliğinde, pıhtıyı dışlamak için"],
     ["<a href=\"lenfosintigrafi-nedir.html\">Lenfosintigrafi</a>", "Lenf sıvısının akışını ve tıkanıklıkları", "Tanı şüpheli olduğunda veya neden araştırılırken"],
     ["<a href=\"icg-lenfografi.html\">ICG lenfografi</a>", "Ciltaltındaki çalışan lenf damarlarının haritasını", "LVA gibi bir ameliyat planlanırken"],
     ["MR / MR lenfanjiyografi", "Dokudaki sıvı ve yağ dağılımını, lenf yapılarını", "Karmaşık ya da doğuştan lenfödemde"],
     ["Hacim ölçümü ve biyoempedans", "Uzuvdaki sıvı miktarını ve değişimini", "Takipte ve risk altındaki hastalarda erken tespit için"]]),
   "Meme kanseri tedavisi sonrasında beklenenden çok daha belirgin ya da yıllar sonra aniden başlayan bir şişlikte, hekim kanserin tekrarını da araştırabilir. Bu nedenle yeni ortaya çıkan her şişlik değerlendirilmelidir."]},

  {"id": "kime", "tag": "Başvuru", "h2": "Teşhis için kime başvurulur?", "body": [
   "İlk değerlendirme fiziksel tıp ve rehabilitasyon, kalp-damar cerrahisi veya plastik cerrahi polikliniklerinde yapılabilir. Cerrahi seçenekler değerlendirilecekse lenfödem mikrocerrahisi yapan bir plastik cerraha başvurmak, görüntülemenin de buna göre planlanmasını sağlar. Ayrıntı için <a href=\"../lenfodeme-hangi-bolum-bakar.html\">lenfödeme hangi bölüm bakar</a> sayfamıza bakabilirsiniz."]}],
 "faqs": [
  ("Lenfödem hangi tahlilde çıkar?", "Lenfödemi gösteren bir kan tahlili yoktur. Tanı muayene ve ölçümle konur; kan tahlilleri şişliğe yol açabilecek başka hastalıkları dışlamak için istenir."),
  ("Lenfödem ultrasonda görünür mü?", "Ultrason ciltaltındaki sıvı ve doku değişikliklerini gösterebilir; asıl görevi ise pıhtı ve toplardamar yetmezliği gibi diğer nedenleri dışlamaktır. Lenf akışını göstermek için lenfosintigrafi veya ICG lenfografi kullanılır."),
  ("Lenfosintigrafi her hastaya gerekli mi?", "Hayır. Çoğu hastada muayene yeterlidir. Tanı şüpheli olduğunda, neden araştırılırken ya da ameliyat planlanırken istenir."),
  ("Erken evre lenfödem ölçümle anlaşılabilir mi?", "Evet. İki taraf arasındaki küçük farklar mezura, hacim ölçümü veya biyoempedans ile belirlenebilir. Kanser tedavisi sonrası risk altındaki hastalarda düzenli ölçüm erken tespiti kolaylaştırır.")]},

{"slug": "lenfodem-hastasi-ucaga-binebilir-mi", "sources": [S_HSE, S_MAC, S_NCI],
 "date": "2026-11-21",
 "cat": "Lenfödem",
 "title": "Lenfödem Hastası Uçağa Binebilir mi? Yolculukta Dikkat Edilecekler",
 "ogtitle": "Lenfödem hastası uçağa binebilir mi?",
 "desc": "Lenfödem uçak yolculuğuna engel değildir. Uzun uçuşta bası giysisi, koltukta egzersiz, bavul taşıma ve tatilde cilt bakımı için pratik öneriler.",
 "h1": "Lenfödem hastası uçağa binebilir mi?",
 "lead": "Lenfödem <strong>uçak yolculuğuna engel değildir</strong>. Ancak uzun süre hareketsiz oturmak, kabin basıncı ve ağır bavul taşımak bazı kişilerde şişliği artırabilir. Yolculuktan önce plan yapmak, uçuş boyunca hareket etmek ve gerekiyorsa <strong>bası giysisi</strong> kullanmak bu riski azaltır.",
 "watopic": "lenfödemde seyahat",
 "related": ["kolda-lenfodem", "bacakta-lenfodem"],
 "sections": [
  {"id": "once", "tag": "Hazırlık", "h2": "Yolculuktan önce", "body": [
   ("ul", ["<strong>4 saatten uzun</strong> bir uçuş planlıyorsanız hekiminize veya lenfödem terapistinize danışın; bası giysisi önerilebilir",
           "Bası giysisinin size özel ölçülmüş ve iyi oturan bir giysi olması gerekir; yeni bir giysiyi ilk kez yolculukta denemeyin",
           "Mümkünse koridor tarafında koltuk seçin; kalkıp yürümek kolaylaşır",
           "Tekerlekli bavul kullanın; yolculuk öncesi ağır temizlik ve taşıma işlerini birkaç güne yayın",
           "Aşı gerekiyorsa lenfödemli koldan yapılmamasını isteyin"]),
   ("note", "Seyahat öncesi eviniz için yapılan yoğun temizlik ve ağır bavul taşıma da şişliği tetikleyebilir. Bu işler için yardım istemek yolculuğu kolaylaştırır.")]},

  {"id": "ucusta", "tag": "Uçuş", "h2": "Uçuş sırasında", "body": [
   ("ul", ["Saat başı kalkıp kısa yürüyüşler yapın",
           "Otururken ayak bileklerinizi çevirin, ayak parmaklarınızı açıp kapatın, dizlerinizi kaldırın",
           "Kolda lenfödem varsa yumuşak bir topu sıkıp bırakın, kolunuzu ara ara yukarı kaldırın",
           "Önünüzdeki koltuğun altına eşya koymayın; bacaklarınıza yer kalsın",
           "Bol su için; kafein ve alkolü sınırlayın",
           "Bol ve rahat kıyafet, sıkmayan ayakkabı tercih edin"]),
   "Omuz çantası ve el bagajını lenfödemli taraftan değil, diğer kol ile taşıyın; bagaj dolabına kaldırmak için yardım isteyin."]},

  {"id": "tatilde", "tag": "Tatil", "h2": "Tatil boyunca", "body": [
   ("ul", ["Cildinizi her gün nemlendirin; güneş yanığından korunun",
           "Bacakta lenfödem varsa kumsalda ve havuz kenarında çıplak ayakla yürümeyin",
           "Küçük bir kesik veya çizikte hemen sabunlu suyla temizleyip antiseptik krem sürün",
           "Böcek ısırıklarına karşı kovucu kullanın",
           "Yüzmek lenfödem için faydalıdır; havuz ve deniz sonrası duş alıp nemlendirici sürün",
           "Sauna ve çok sıcak banyodan kaçının; etkilenen bölgeyi serin tutun"]),
   ("note", "Lenfödemli kol veya bacakta kızarıklık, ısı artışı, ağrı ve ateş fark ederseniz beklemeden bir hekime başvurun. Bu bulgular <a href=\"erizipel-selulit-nedir.html\">selülit</a> gibi bir enfeksiyonu düşündürür ve erken tedavi gerektirir. Hekiminizle seyahatte yanınızda antibiyotik bulundurmanın gerekip gerekmediğini konuşabilirsiniz.")]}],
 "faqs": [
  ("Lenfödem hastası uçağa binebilir mi?", "Evet. Lenfödem uçak yolculuğuna engel değildir. Uzun uçuşlarda hareket etmek, su içmek ve gerekiyorsa bası giysisi kullanmak şişliğin artmasını önlemeye yardım eder."),
  ("Uçakta lenfödem çorabı giymeli miyim?", "Bunu hekiminiz veya terapistiniz belirler. Özellikle 4 saati aşan uçuşlarda bası giysisi önerilebilir; giysinin size özel ölçülmüş olması önemlidir."),
  ("Lenfödem riski olan kişi uçakla seyahat edebilir mi?", "Evet. Kanser tedavisi sonrası risk altındaysanız uzun uçuş öncesi hekiminize danışmanız ve uçuş boyunca hareket etmeniz önerilir."),
  ("Tatilde denize girebilir miyim?", "Evet, yüzmek lenfödem için faydalı bir egzersizdir. Sonrasında duş alıp cildinizi nemlendirin; bacakta lenfödem varsa çıplak ayakla yürümekten kaçının.")]},

{"slug": "lenfodem-ameliyati-icin-gec-mi", "sources": [S_NCI, S_NHS_TR, S_SP],
 "date": "2026-11-23",
 "cat": "Lenfödem",
 "title": "Yıllardır Lenfödemim Var, Ameliyat İçin Geç mi Kaldım?",
 "ogtitle": "Lenfödem ameliyatı için geç mi kaldım?",
 "desc": "Lenfödem ameliyatı hangi evrede yapılır, geç kalınır mı? Erken evrede LVA, ileri evrede lenf nodu nakli ve liposuction; evreye göre cerrahi plan.",
 "h1": "Yıllardır lenfödemim var, ameliyat için geç mi kaldım?",
 "lead": "Lenfödemde cerrahi, tek bir evreye ait değildir; <strong>evre, hangi ameliyatın seçileceğini belirler</strong>. Lenf damarlarının henüz çalıştığı erken evrelerde lenf akışını yeniden kuran mikrocerrahi öne çıkar. İleri evrede ise sertleşmiş dokuyu azaltan yöntemler ve gerektiğinde lenf nodu nakli planlanır. Bu nedenle “geç kaldım” düşüncesi çoğu zaman doğru değildir; ancak erken değerlendirme seçenekleri artırır.",
 "watopic": "lenfödem ameliyatı için uygunluk değerlendirmesi",
 "related": ["lenfodem-evreleri", "lenfodem"],
 "sections": [
  {"id": "evreler", "tag": "Evreler", "h2": "Evreye göre cerrahi seçenekler", "body": [
   ("table", ["Evre", "Dokunun durumu", "Öne çıkan cerrahi seçenek"],
    [["Evre 0–1", "Şişlik yumuşak, bastırınca iz kalır; yükseltince azalır", "Konservatif tedavi; uygun hastalarda <a href=\"lva-ameliyati.html\">LVA</a>"],
     ["Evre 2", "Doku sertleşmeye başlar; yükseltmek artık yetmez", "LVA, <a href=\"lenf-nodu-transferi.html\">lenf nodu nakli</a> veya ikisi birlikte"],
     ["Evre 2 geç – Evre 3", "Belirgin sertleşme, yağ birikimi, deri kalınlaşması", "Lenf koruyucu liposuction; uygun hastada mikrocerrahi ile birlikte"]]),
   "Bu tablo genel bir çerçevedir. Aynı evredeki iki hastada çalışan lenf damarı sayısı farklı olabilir; plan bu farka göre kişiselleştirilir."]},

  {"id": "erken", "tag": "Zamanlama", "h2": "Neden erken değerlendirme önemli?", "body": [
   "Lenfödem tedavi edilmediğinde lenf damarları zamanla kasılma yeteneğini kaybeder ve dokuda sertleşme artar. LVA gibi yöntemler çalışan lenf damarlarına ihtiyaç duyduğu için, bu damarlar korunmuşken yapılan değerlendirme daha fazla seçenek sunar.",
   ("ul", ["Kanser tedavisi sonrası kol veya bacakta ilk ağırlık hissi bile değerlendirilmeye değer",
           "Şişliğin yıllar içinde sertleşmesi beklenmeden hekime başvurmak önemlidir",
           "Erken evrede başlanan konservatif tedavi, cerrahinin etkisini de destekler"])]},

  {"id": "gec", "tag": "İleri evre", "h2": "Yıllardır lenfödemim var, geç mi kaldım?", "body": [
   "Hayır, çoğu zaman geç değildir. İleri evrede amaç değişir: biriken dokunun azaltılması, uzvun hafiflemesi ve tekrarlayan enfeksiyonların seyrekleşmesi hedeflenir. Bu hastalarda lenf koruyucu liposuction ve gerektiğinde lenf nodu nakli önemli seçeneklerdir.",
   ("note", "Her türlü cerrahi ve girişimsel işlemin sonuçları kişiden kişiye farklılık gösterebilir. Uygun yöntem ancak muayene ve görüntüleme sonrasında belirlenir.")]}],
 "faqs": [
  ("Lenfödem ameliyatı için en uygun zaman ne zaman?", "Lenf damarlarının hâlâ çalıştığı erken dönemde mikrocerrahi seçenekleri daha geniştir. Ancak ileri evrede de cerrahi seçenekler vardır; zamanlama muayene ve görüntüleme ile belirlenir."),
  ("Evre 3 lenfödem ameliyat edilir mi?", "Edilebilir. Bu evrede şişliğin önemli kısmı sertleşmiş dokudur; lenf koruyucu liposuction öne çıkar ve uygun hastalarda mikrocerrahi ile birlikte planlanabilir."),
  ("Önce fizik tedavi mi, ameliyat mı?", "Konservatif tedavi tedavinin temelidir ve çoğu zaman ilk adımdır. Ameliyat düşünülen hastalarda da ameliyat öncesi ve sonrasında bası tedavisi sürdürülür."),
  ("Ameliyata uygun olup olmadığım nasıl anlaşılır?", "Muayene, ölçüm ve gerektiğinde ICG lenfografi veya lenfosintigrafi ile çalışan lenf damarları değerlendirilir. Karar bu bulgulara göre verilir.")]},

{"slug": "lenfodem-ve-varis-farki", "sources": [S_MSD, S_MSD_CVI, S_NHS_VAR],
 "date": "2026-11-26",
 "cat": "Lenfödem",
 "title": "Bacağımdaki Şişlik Varis mi, Lenfödem mi? Farkı Nasıl Anlaşılır?",
 "ogtitle": "Lenfödem mi, varis mi? Bacak şişliğinin ayırt edilmesi",
 "desc": "Lenfödem ile varis ve toplardamar yetmezliği nasıl ayırt edilir? Ayak sırtı tutulumu, şişliğin seyri, cilt değişiklikleri ve iki tablonun birlikte görülmesi.",
 "h1": "Bacağımdaki şişlik varis mi, lenfödem mi?",
 "lead": "Varis ve toplardamar yetmezliğinde sorun <strong>kirli kanın kalbe dönüşündedir</strong>; lenfödemde ise <strong>lenf sıvısının taşınmasında</strong>. İkisi de bacakta şişlik yapar ama seyirleri farklıdır: toplardamar kaynaklı şişlik genellikle ayak bileği çevresinde toplanır ve gece dinlenince belirgin azalır; lenfödem ise sıklıkla <strong>ayak sırtı ve parmakları</strong> da tutar ve zamanla sertleşir. Uzun süren toplardamar yetmezliği lenfödeme de yol açabilir.",
 "watopic": "bacak şişliği: lenfödem mi varis mi",
 "related": ["bacakta-lenfodem", "lenfodem-belirtileri"],
 "sections": [
  {"id": "tablo", "tag": "Karşılaştırma", "h2": "Lenfödem ile varis arasındaki farklar", "body": [
   ("table", ["", "Varis / toplardamar yetmezliği", "Lenfödem"],
    [["Sorunun kaynağı", "Toplardamar kapakçıkları", "Lenf damarları ve lenf bezleri"],
     ["Görünüm", "Kıvrımlı, mavi-mor şişkin damarlar", "Damar görünmeyebilir; uzvun tamamında dolgunluk"],
     ["Ayak sırtı ve parmaklar", "Genellikle korunur", "Sıklıkla tutulur; parmak üstü derisi tutulamaz"],
     ["Gün içindeki seyir", "Akşam artar, sabah belirgin azalır", "Erken evrede azalır; ilerledikçe sabah da sürer"],
     ["Cilt", "Ayak bileğinde kahverengi lekelenme, yara", "Kalınlaşma, sertleşme, portakal kabuğu görünümü"],
     ["Tanı", "Doppler ultrason", "Muayene, ölçüm; gerekirse lenfosintigrafi"]]),
   ("note", "Bu tablo genel bir yol göstericidir. Bacakta yeni başlayan, özellikle tek taraflı ve ağrılı şişlikte önce toplardamar pıhtısı dışlanmalıdır; bu durum acil değerlendirme gerektirir.")]},

  {"id": "birlikte", "tag": "Birliktelik", "h2": "İkisi birlikte olabilir mi?", "body": [
   "Evet. Uzun süren toplardamar yetmezliğinde damarlardan dokuya sızan sıvı miktarı artar ve lenf sistemi bu yükü taşıyamaz hâle gelebilir. Zamanla tabloya lenfödem eklenir. Bu birlikteliğe <strong>flebolenfödem</strong> denir.",
   "Bu hastalarda yalnızca varis tedavisi şişliği tamamen geçirmeyebilir; lenfödem tedavisinin de plana eklenmesi gerekir."]},

  {"id": "corap", "tag": "Bası", "h2": "Varis çorabı ile lenfödem çorabı aynı mı?", "body": [
   "Aynı değildir. Varis çorapları genellikle yuvarlak örgülü ve daha esnektir. Lenfödemde, özellikle şişliğin belirgin olduğu durumlarda, şekli bozulmuş uzvu daha iyi kavrayan <strong>düz örgü</strong> ve kişiye özel ölçülen giysiler tercih edilir. Ayrıntı için <a href=\"lenfodem-corabi-basi-giysisi.html\">lenfödem çorabı ve bası giysisi</a> yazımıza bakabilirsiniz.",
   ("note", "Bacak atardamarlarında dolaşım sorunu olan kişilerde bası giysisi uygun olmayabilir. Bu nedenle çorap seçimi hekim değerlendirmesiyle yapılmalıdır.")]}],
 "faqs": [
  ("Bacağımdaki şişlik varis mi lenfödem mi, nasıl anlarım?", "Ayak sırtı ve parmaklar şişiyorsa, şişlik sabah da sürüyor ve doku sertleşiyorsa lenfödem akla gelir. Kesin ayrım muayene ve Doppler ultrason ile yapılır."),
  ("Varis lenfödeme dönüşür mü?", "Uzun süren toplardamar yetmezliği lenf sistemine ek yük bindirir ve zamanla lenfödem gelişebilir. Bu duruma flebolenfödem denir."),
  ("Varis ameliyatı lenfödemi geçirir mi?", "Toplardamar sorunu düzeltilince şişliğin toplardamar kaynaklı kısmı azalabilir. Lenfödem yerleşmişse ayrıca lenfödem tedavisi gerekir."),
  ("Lenfödem için hangi bölüme gidilir?", "Fiziksel tıp ve rehabilitasyon, kalp-damar cerrahisi ve plastik cerrahi lenfödemle ilgilenir. Cerrahi seçenekler için lenfödem mikrocerrahisi yapan bir plastik cerraha başvurulabilir.")]},

{"slug": "izmirde-lenfodem-tedavisi", "sources": [S_DER, S_NCI, S_NHS_TR],
 "date": "2026-11-25",
 "cat": "Lenfödem",
 "title": "İzmir'de Lenfödem Tedavisi: Nereye Başvurulur, Süreç Nasıl İşler?",
 "ogtitle": "İzmir'de lenfödem tedavisi için nereye başvurulur?",
 "desc": "İzmir'de lenfödem tedavisi için devlet ve özel seçenekler: fizik tedavi, bası tedavisi ve lenfödem cerrahisi için hangi bölüme nasıl başvurulur?",
 "h1": "İzmir'de lenfödem tedavisi: nereye başvurulur?",
 "lead": "İzmir'de lenfödem tedavisi iki ana basamakta yürür: <strong>konservatif tedavi</strong> (bası, lenf drenajı, egzersiz) ve uygun hastalarda <strong>cerrahi tedavi</strong> (LVA, lenf nodu nakli, lenf koruyucu liposuction). Konservatif tedavi devlet ve üniversite hastanelerinin fiziksel tıp ve rehabilitasyon birimlerinde yürütülür; cerrahi seçenekler için lenfödem mikrocerrahisi yapan bir plastik cerrah değerlendirmesi gerekir.",
 "watopic": "İzmir'de lenfödem tedavisi",
 "related": ["lenfodem", "lenfodem-hangi-doktor"],
 "sections": [
  {"id": "devlet", "tag": "Devlet", "h2": "Devlet ve üniversite hastanelerinde lenfödem tedavisi", "body": [
   "İzmir'deki üniversite ve eğitim-araştırma hastanelerinin <strong>fiziksel tıp ve rehabilitasyon</strong> poliklinikleri lenfödemin konservatif tedavisini yürütür; bazı hastanelerde ayrı lenfödem birimleri bulunur. Randevular Merkezi Hekim Randevu Sistemi (MHRS) üzerinden alınır.",
   ("ul", ["Kanser tedaviniz bir hastanede sürüyorsa, ilk adım genellikle o hastanedeki onkoloji ekibinizin yönlendirmesidir",
           "Bası giysileri hekim raporu ve reçete ile temin edilir; güncel ödeme koşulları için hastanenizden ve SGK'dan bilgi almanız önerilir",
           "Türkiye Lenfödem ve Lipödem Derneği'nin internet sitesi, hastalar için bilgi ve merkez yönlendirmesi sunar"])]},

  {"id": "bolum", "tag": "Bölüm", "h2": "Hangi bölüm ne yapar?", "body": [
   ("table", ["Bölüm", "Lenfödemde rolü"],
    [["Fiziksel tıp ve rehabilitasyon", "Tanı, kompleks dekonjestif tedavi, bası giysisi reçetesi, egzersiz programı"],
     ["Kalp-damar cerrahisi", "Toplardamar yetmezliği ve pıhtı gibi diğer nedenlerin değerlendirilmesi"],
     ["Plastik, rekonstrüktif ve estetik cerrahi", "Lenfödem mikrocerrahisi (LVA, lenf nodu nakli) ve lenf koruyucu liposuction"],
     ["Onkoloji", "Kanser tedavisi sonrası takip, tekrarın dışlanması"]]),
   "Bu bölümler birbirinin alternatifi değil, tamamlayıcısıdır. En iyi sonuç için konservatif tedavi ve cerrahi değerlendirme birlikte planlanmalıdır."]},

  {"id": "cerrahi", "tag": "Cerrahi", "h2": "İzmir'de lenfödem cerrahisi değerlendirmesi", "body": [
   "Doç. Dr. Tahsin Oğuz Acartürk, <strong>İzmir Bayraklı</strong>'daki muayenehanesinde lenfödemin cerrahi tedavisi için değerlendirme yapmaktadır. Değerlendirmede evre, şişliğin sıvı mı doku mu olduğu ve çalışan lenf damarları incelenir; uygun hastalarda LVA, lenf nodu nakli ve lenf koruyucu liposuction seçenekleri konuşulur.",
   ("ul", ["Varsa kanser ameliyatı ve radyoterapi raporlarınızı getirin",
           "Önceki görüntüleme sonuçları (lenfosintigrafi, MR, Doppler) değerlendirmeyi hızlandırır",
           "Kullandığınız bası giysisi ve aldığınız fizik tedavi hakkında bilgi verin"]),
   "Cerrahi seçeneklerin genel çerçevesi için <a href=\"../lenfodem-lipodem-cerrahisi.html\">lenfödem cerrahisi</a> sayfamıza bakabilirsiniz.",
   ("note", "Her türlü cerrahi ve girişimsel işlemin sonuçları kişiden kişiye farklılık gösterebilir. Tedavi planı muayene sonrasında kişiye özel olarak belirlenir.")]}],
 "faqs": [
  ("İzmir'de lenfödem tedavisi yapan devlet hastaneleri hangileri?", "İzmir'deki üniversite ve eğitim-araştırma hastanelerinin fiziksel tıp ve rehabilitasyon poliklinikleri lenfödemin konservatif tedavisini yürütür. Randevu MHRS üzerinden alınır; hangi hastanede lenfödem birimi bulunduğunu randevu sırasında öğrenebilirsiniz."),
  ("İzmir'de lenfödem ameliyatı yapılıyor mu?", "Evet. Lenfödem cerrahisi, mikrocerrahi deneyimi olan plastik cerrahlar tarafından yapılır. Doç. Dr. Tahsin Oğuz Acartürk, İzmir Bayraklı'da lenfödem cerrahisi için değerlendirme yapmaktadır."),
  ("Lenfödem için önce hangi doktora gitmeliyim?", "Yeni başlayan şişlikte önce diğer nedenlerin dışlanması ve tanı için fiziksel tıp ve rehabilitasyon veya kalp-damar cerrahisi uygundur. Cerrahi seçenekler için plastik cerrahi değerlendirmesi gerekir."),
  ("Yurt dışından İzmir'e lenfödem tedavisi için gelinebilir mi?", "Evet. Ön değerlendirme, gönderilen raporlar ve fotoğraflar üzerinden çevrim içi yapılabilir; muayene ve tedavi planı sonrasında süreç birlikte belirlenir.")]},

{"slug": "rahim-kanseri-sonrasi-bacak-sismesi", "sources": [S_NCI, S_NHS_TR, S_MSD],
 "date": "2026-11-28",
 "cat": "Lenfödem",
 "title": "Rahim Ameliyatından Sonra Bacağım Şişiyor: Lenfödem mi?",
 "ogtitle": "Jinekolojik kanser sonrası bacakta lenfödem",
 "desc": "Rahim, yumurtalık veya rahim ağzı kanseri ameliyatı ve radyoterapi sonrası bacakta ve kasıkta şişlik lenfödem olabilir. Belirtiler, erken fark etme ve tedavi.",
 "h1": "Rahim ameliyatından sonra bacak şişmesi lenfödem mi?",
 "lead": "Rahim, yumurtalık, rahim ağzı, vajina ve vulva kanserlerinde ameliyat sırasında <strong>kasık ve leğen kemiği içindeki lenf bezleri</strong> çıkarılabilir ya da bu bölgeye radyoterapi uygulanabilir. Bu tedavilerden aylar, hatta yıllar sonra bir veya iki bacakta, kasıkta ya da genital bölgede kalıcı şişlik gelişirse bu <strong>sekonder lenfödem</strong> olabilir. Erken fark edildiğinde kontrol altına almak daha kolaydır.",
 "watopic": "jinekolojik kanser sonrası bacak lenfödemi",
 "related": ["bacakta-lenfodem", "lenfodem-belirtileri"],
 "sections": [
  {"id": "neden", "tag": "Neden", "h2": "Neden bacakta lenfödem gelişir?", "body": [
   "Bacaklardan ve genital bölgeden gelen lenf sıvısı, kasık ve leğen kemiği içindeki lenf bezlerinden geçerek dolaşıma katılır. Kanser tedavisinde bu bezlerin çıkarılması veya radyoterapiyle skarlaşması, sıvının akış yolunu daraltır.",
   ("ul", ["Çıkarılan lenf bezi sayısı arttıkça risk artar",
           "Ameliyata radyoterapinin eklenmesi riski artırır",
           "Fazla kilo, ameliyat sonrası enfeksiyon ve yavaş yara iyileşmesi ek risk etkenleridir",
           "Benzer tablo prostat, mesane ve kalın bağırsak kanseri tedavisi sonrasında da görülebilir"])]},

  {"id": "belirti", "tag": "Belirtiler", "h2": "Hangi belirtilere dikkat etmeli?", "body": [
   ("ul", ["Bir bacakta veya iki bacakta ağırlık ve dolgunluk hissi",
           "Akşamları belirginleşen, sabah tamamen geçmeyen şişlik",
           "Kasıkta, alt karında veya genital bölgede şişlik ve gerginlik",
           "Pantolon paçasının veya ayakkabının daralması",
           "Bacakta karıncalanma, hareket kısıtlılığı"]),
   ("note", "Tek bacakta aniden başlayan, ağrılı ve kızarık şişlik pıhtı veya enfeksiyon belirtisi olabilir; beklemeden hekime başvurun. Kanser tedavisinden yıllar sonra ortaya çıkan yeni şişlikte hekiminiz hastalığın tekrarını da araştırabilir.")]},

  {"id": "tedavi", "tag": "Tedavi", "h2": "Nasıl tedavi edilir?", "body": [
   "Tedavi, kol lenfödeminde olduğu gibi kompleks dekonjestif tedavi ile başlar: lenf drenajı, bandajlama, bası giysisi, egzersiz ve cilt bakımı. Genital bölge tutulumunda bası giysileri buna göre özel olarak seçilir.",
   "Bacak lenfödeminde, uygun hastalarda <a href=\"lva-ameliyati.html\">LVA</a> ile tıkalı lenf damarları toplardamarlara bağlanabilir; lenf bezleri çıkarılmış hastalarda <a href=\"lenf-nodu-transferi.html\">lenf nodu nakli</a> düşünülebilir. İleri evrede sertleşmiş doku lenf koruyucu liposuction ile azaltılabilir. Ayrıntı için <a href=\"../bacakta-lenfodem.html\">bacakta lenfödem</a> sayfamıza bakabilirsiniz.",
   ("note", "Her türlü cerrahi ve girişimsel işlemin sonuçları kişiden kişiye farklılık gösterebilir. Tedavi planı onkoloji ekibinizle birlikte belirlenir.")]}],
 "faqs": [
  ("Rahim ameliyatından sonra bacak şişmesi normal mi?", "Ameliyattan sonraki ilk haftalarda hafif şişlik görülebilir ve çoğu zaman geriler. Aylarca süren veya zamanla artan şişlik lenfödem açısından değerlendirilmelidir."),
  ("Jinekolojik kanser sonrası lenfödem ne zaman başlar?", "Tedaviden kısa süre sonra başlayabileceği gibi yıllar sonra da ortaya çıkabilir. Bu nedenle tedavi bittikten sonra da bacaklardaki değişiklikler takip edilmelidir."),
  ("Genital bölgede lenfödem olur mu?", "Evet. Leğen kemiği içindeki lenf bezlerini etkileyen tedavilerden sonra genital bölge ve alt karında da lenfödem gelişebilir. Bu durum özel bası giysileri ve planlı tedavi gerektirir."),
  ("Bacak lenfödemi ameliyatla tedavi edilebilir mi?", "Uygun hastalarda LVA, lenf nodu nakli ve lenf koruyucu liposuction gibi cerrahi seçenekler değerlendirilebilir. Karar evreye ve görüntüleme bulgularına göre verilir.")]},

{"slug": "lenfodem-kansere-donusur-mu", "sources": [S_MSD, S_NCI, S_SP],
 "date": "2026-11-30",
 "cat": "Lenfödem",
 "title": "Lenfödem Kansere Dönüşür mü? Merak Edilenler",
 "ogtitle": "Lenfödem kansere dönüşür mü?",
 "desc": "Lenfödem kanser değildir ve çok büyük çoğunlukta kansere dönüşmez. Uzun süren lenfödemde nadir görülen Stewart-Treves sendromu ve uyarıcı belirtiler.",
 "h1": "Lenfödem kansere dönüşür mü?",
 "lead": "Hayır, <strong>lenfödem bir kanser değildir</strong> ve hastaların çok büyük çoğunluğunda kansere dönüşmez. Çok uzun süredir devam eden lenfödemde <strong>son derece nadir</strong> olarak lenf damarlarından köken alan bir tümör gelişebilir; buna <strong>Stewart-Treves sendromu</strong> denir. Bu nadir tablo nedeniyle endişelenmek yerine, lenfödemi tedavi altında tutmak ve ciltteki yeni değişiklikleri hekime göstermek yeterlidir.",
 "watopic": "lenfödem ve kanser riski",
 "related": ["lenfodem", "lenfodem-belirtileri"],
 "sections": [
  {"id": "fark", "tag": "Ayrım", "h2": "Lenfödem, lenfoma ve kanser aynı şey değil", "body": [
   "Lenfödem, lenf sıvısının dokuda birikmesiyle oluşan bir dolaşım sorunudur. Lenfoma ise lenf sisteminin kanseridir. İsim benzerliği nedeniyle karıştırılırlar; ayrıntılı karşılaştırma için <a href=\"lenfodem-mi-lenfoma-mi.html\">lenfödem mi, lenfoma mı</a> yazımıza bakabilirsiniz.",
   "Lenfödem çoğu zaman kanser tedavisinin bir yan etkisi olarak ortaya çıkar; ama kendisi bir kanser değildir."]},

  {"id": "stewart", "tag": "Nadir durum", "h2": "Stewart-Treves sendromu nedir?", "body": [
   "Stewart-Treves sendromu, uzun yıllar süren lenfödemli bir kol veya bacakta gelişen, lenf damarlarından köken alan nadir ve ciddi bir tümördür (lenfanjiyosarkom). İlk olarak meme kanseri ameliyatı sonrası kol lenfödemi olan hastalarda tanımlanmıştır; daha seyrek olarak diğer kanser tedavileri ve radyoterapi sonrasında da bildirilmiştir.",
   ("ul", ["Lenfödemli bölgede mor-kırmızı, morluğa benzeyen ama geçmeyen lekeler",
           "Kabarık, kolay kanayan küçük kitleler",
           "Kısa sürede çoğalan veya büyüyen cilt lezyonları"]),
   ("note", "Bu belirtilerden birini fark ederseniz hekiminize başvurun. Tanı deri biyopsisi ile konur; erken değerlendirme önemlidir.")]},

  {"id": "yeni", "tag": "Takip", "h2": "Ne zaman ek araştırma gerekir?", "body": [
   "Kanser tedavisinden sonra beklenenden çok daha belirgin ya da yıllar sonra aniden başlayan veya hızla artan bir şişlikte, hekim yalnızca lenfödemi değil kanserin tekrarını da araştırabilir. Bu nedenle yeni ortaya çıkan ya da davranışı değişen her şişlik değerlendirilmelidir.",
   "Lenfödemi tedavi altında tutmak, cildi sağlıklı korumak ve düzenli kontrollere gitmek, hem lenfödemin ilerlemesini yavaşlatır hem de ciltteki değişikliklerin erken fark edilmesini sağlar."]}],
 "faqs": [
  ("Lenfödem kanser midir?", "Hayır. Lenfödem, lenf sıvısının birikmesiyle oluşan bir dolaşım sorunudur. Çoğu zaman kanser tedavisinin bir yan etkisidir ama kendisi kanser değildir."),
  ("Lenfödem kansere dönüşür mü?", "Hastaların çok büyük çoğunluğunda dönüşmez. Çok uzun süren lenfödemde nadiren Stewart-Treves sendromu denen bir tümör gelişebilir; ciltte geçmeyen mor-kırmızı lekeler hekime gösterilmelidir."),
  ("Lenfödem kanserin tekrar ettiğini mi gösterir?", "Çoğu zaman hayır. Ancak tedaviden yıllar sonra aniden başlayan veya hızla artan şişlikte hekim tekrar olasılığını da araştırabilir."),
  ("Lenfödemi tedavi etmek kanser riskini etkiler mi?", "Lenfödemin tedavi altında tutulması cilt sağlığını korur ve değişikliklerin erken fark edilmesini kolaylaştırır. Düzenli takip bu açıdan önemlidir.")]},

{"slug": "lenfodem-hastasi-hamama-girebilir-mi", "sources": [S_HSE, S_MAC, S_NCI],
 "date": "2026-12-01",
 "cat": "Lenfödem",
 "title": "Lenfödem Hastası Hamama, Saunaya Girebilir mi?",
 "ogtitle": "Lenfödem hastası hamama veya saunaya girebilir mi?",
 "desc": "Lenfödemde hamam, sauna, buhar odası ve çok sıcak banyo şişliği artırabilir. Sıcak havada, güneşte ve kaplıcada lenfödemli kol ve bacağı korumanın yolları.",
 "h1": "Lenfödem hastası hamama, saunaya girebilir mi?",
 "lead": "Sıcak, damarları genişletir ve dokuya sızan sıvı miktarını artırır; lenf sistemi zaten zorlanan bir kol veya bacakta bu, <strong>şişliğin artmasına</strong> yol açabilir. Bu nedenle lenfödemde <strong>hamam, sauna, buhar odası ve çok sıcak banyodan kaçınılması</strong> önerilir. Ilık duş, serin ortam ve güneşten korunma daha güvenli seçeneklerdir.",
 "watopic": "lenfödemde sıcak ve hamam",
 "related": ["kolda-lenfodem", "bacakta-lenfodem"],
 "sections": [
  {"id": "neden", "tag": "Neden", "h2": "Sıcak neden şişliği artırır?", "body": [
   "Yüksek sıcaklıkta vücut ısısını dağıtmak için ciltteki damarlar genişler ve dokuya geçen sıvı artar. Sağlıklı bir lenf sistemi bu fazlalığı taşıyabilir; lenfödemde ise taşıma kapasitesi azaldığı için sıvı birikir.",
   ("ul", ["Lenfödemde şişliğin sıcak havalarda arttığı sık görülür",
           "Uzun süre sıcakta kalmak cildi kurutur ve tahriş eder",
           "Güneş yanığı hem şişliği hem enfeksiyon riskini artırır"])]},

  {"id": "kacin", "tag": "Kaçının", "h2": "Nelerden kaçınmalı?", "body": [
   ("table", ["Ortam", "Öneri"],
    [["Hamam ve kese", "Sıcak bölümde uzun süre kalmayın; lenfödemli bölgeye sert kese yapmayın"],
     ["Sauna ve buhar odası", "Kaçınılması önerilir"],
     ["Çok sıcak banyo veya duş", "Ilık suyla kısa duş tercih edin"],
     ["Kaplıca", "Sıcak havuzlarda uzun süre kalmayın; serin suda yüzmek daha uygundur"],
     ["Solaryum ve güneşlenme", "Kaçının; yüksek koruma faktörlü güneş kremi kullanın"],
     ["Sıcak su torbası, ısıtıcı ped", "Lenfödemli bölgeye doğrudan ısı uygulamayın"]])]},

  {"id": "yaz", "tag": "Yaz", "h2": "Sıcak havalarda ne yapılabilir?", "body": [
   ("ul", ["Bol ve açık renkli, nefes alan kıyafetler giyin",
           "Bası giysinizi kullanmaya devam edin; sıcakta çıkarmak şişliği artırabilir",
           "Gün içinde bacakları yükseltip dinlendirin",
           "Bol su için; tuzu azaltın",
           "Serin suda yüzmek, sıcak havada lenfödem için iyi bir egzersizdir"]),
   ("note", "Sıcaktan sonra lenfödemli bölgede kızarıklık, ısı artışı ve ağrı geçmiyorsa ya da ateş eşlik ediyorsa bu bir enfeksiyon belirtisi olabilir; hekime başvurun.")]}],
 "faqs": [
  ("Lenfödem hastası hamama girebilir mi?", "Hamamın sıcak bölümünde uzun süre kalmak şişliği artırabilir. Hamama gidilecekse sıcak bölümde kısa kalmak, lenfödemli bölgeye sert kese yapmamak ve sonrasında cildi nemlendirmek önerilir."),
  ("Lenfödemde sauna zararlı mı?", "Sauna ve buhar odası şişliği artırabileceği için kaçınılması önerilir."),
  ("Lenfödemde sıcak su torbası kullanılır mı?", "Lenfödemli bölgeye doğrudan ısı uygulanması önerilmez; sıcak su torbası ve ısıtıcı pedlerden kaçının."),
  ("Yazın lenfödem çorabı giymek zorunda mıyım?", "Çoğu hastada evet. Sıcak havada çorabı bırakmak şişliği artırabilir; ince ve nefes alan bası giysisi seçenekleri için terapistinize danışın.")]},

# ------------------------------------------------------------------ H1
{"slug": "kopek-memesi-hastaliginin-kesin-cozumu-var-mi", "sources": [S_HS_NHS, S_HS_SP],
 "date": "2026-11-18",
 "cat": "Hidradenit",
 "title": "Köpek Memesi Hastalığının Kesin Çözümü Var mı?",
 "ogtitle": "Köpek memesi hastalığı tamamen geçer mi?",
 "desc": "Köpek memesi için tek seferde her şeyi bitiren bir çözüm yoktur; ancak doğru tedaviyle hastalık uzun süre kontrol altına alınabilir. Seçenekler ve beklentiler.",
 "h1": "Köpek memesi hastalığının kesin çözümü var mı?",
 "lead": "Açık söylemek gerekirse, köpek memesi hastalığı (hidradenitis suppurativa) için <strong>herkeste tek seferde her şeyi bitiren bir çözüm yoktur</strong>. Ancak bu, yapılacak bir şey olmadığı anlamına gelmez. Erken dönemde ilaç tedavileri, yerleşmiş tünellerde ise <strong>hastalıklı dokunun ameliyatla çıkarılması</strong> sayesinde hastaların önemli bir kısmında şikâyetler uzun süre kontrol altına alınabilir.",
 "watopic": "köpek memesi (hidradenit) tedavisi",
 "related": ["hidradenit"],
 "sections": [
  {"id": "neden", "tag": "Neden zor?", "h2": "Neden “kesin çözüm” demek zor?", "body": [
   "Köpek memesi, kıl köklerinin tıkanmasıyla başlayan ve uzun süre devam edebilen bir iltihabi hastalıktır. Koltuk altı, kasık, meme altı ve kalça gibi birden fazla bölgeyi etkileyebilir. Bir bölge tedavi edildiğinde başka bir bölgede yeni şişlikler çıkabilir.",
   ("ul", ["Hastalığın kesin nedeni tam olarak bilinmez",
           "Sigara ve fazla kilo şikâyetleri belirgin şekilde artırır",
           "Yaklaşık her üç hastadan birinde ailede de benzer şikâyet bulunur",
           "Bulaşıcı değildir ve hijyen eksikliğinden kaynaklanmaz"])]},

  {"id": "secenek", "tag": "Seçenekler", "h2": "Hangi tedaviler var?", "body": [
   ("table", ["Dönem", "Öne çıkan tedavi"],
    [["Erken dönem, ara ara çıkan şişlikler", "Antiseptik yıkama, antibiyotik kür ve krem tedavileri"],
     ["Sık tekrarlayan, yaygın şikâyetler", "Uzun süreli ilaç tedavileri; uygun hastalarda <a href=\"hidradenitis-suppurativa-ameliyati.html\">cerrahi</a> değerlendirmesi"],
     ["Deri altında tüneller oluşmuş, akıntılı bölgeler", "Hastalıklı dokunun tamamen çıkarılması ve bölgenin onarılması"]]),
   "İlaçlar iltihabı azaltır ama oluşmuş tünelleri ortadan kaldırmaz. Tüneller yerleştiğinde, o bölgedeki hastalıklı dokunun tamamen çıkarılması tekrarı azaltmada önemli bir seçenektir."]},

  {"id": "ameliyat", "tag": "Cerrahi", "h2": "Ameliyat kesin çözüm müdür?", "body": [
   "Hastalıklı dokunun sınırlarıyla birlikte tamamen çıkarıldığı ameliyatlarda, <strong>ameliyat edilen bölgede</strong> tekrar riski belirgin şekilde azalır. Ancak hastalık başka bölgelerde ortaya çıkabileceği için ameliyat sonrasında da takip ve gerekiyorsa ilaç tedavisi sürer.",
   "Ayrıntı için <a href=\"hidradenitis-suppurativa-tekrarlar-mi.html\">ameliyattan sonra tekrarlar mı</a> yazımıza bakabilirsiniz.",
   ("note", "Her türlü cerrahi ve girişimsel işlemin sonuçları kişiden kişiye farklılık gösterebilir. Tedavi planı muayene sonrasında, hastalığın evresine göre belirlenir.")]},

  {"id": "siz", "tag": "Günlük yaşam", "h2": "Siz neler yapabilirsiniz?", "body": [
   ("ul", ["Sigara içiyorsanız bırakmak",
           "Fazla kilonuz varsa kilo vermek",
           "Bol ve pamuklu kıyafetler giymek",
           "Hastalıklı bölgeyi jiletle tıraş etmemek",
           "Şişlikleri sıkmamak, patlatmaya çalışmamak"]),
   "Bu adımlar tek başına hastalığı geçirmez, ancak tedavinin etkisini belirgin şekilde destekler."]}],
 "faqs": [
  ("Köpek memesi tamamen geçer mi?", "Bazı hastalarda tedaviyle şikâyetler uzun süre tamamen durabilir; ancak hastalık tekrarlayabilen bir yapıdadır. Amaç uzun süreli kontrol sağlamaktır."),
  ("Köpek memesi ameliyatla kökünden temizlenir mi?", "Ameliyat edilen bölgede hastalıklı doku tamamen çıkarıldığında o bölgede tekrar riski belirgin azalır. Başka bölgelerde hastalık ortaya çıkabileceği için takip sürer."),
  ("Köpek memesi kendiliğinden geçer mi?", "Bazı şişlikler kendiliğinden söner, ancak hastalık genellikle tekrar eder. Tekrarlayan şişliklerde tedavi için hekime başvurmak gerekir."),
  ("Köpek memesi için hangi doktora gidilir?", "İlaç tedavisi için dermatoloji, yerleşmiş tünellerin cerrahi tedavisi için plastik cerrahi değerlendirmesi uygundur. Ayrıntı için hangi doktora gidilir yazımıza bakabilirsiniz.")]},

# ------------------------------------------------------------------ M1
{"slug": "mikrotia-ameliyati-ile-yapilan-kulak-normal-gorunur-mu", "sources": [S_MIK_SP, S_MIK_CDC],
 "date": "2026-11-20",
 "cat": "Mikrotia",
 "title": "Mikrotia Ameliyatıyla Yapılan Kulak Normal Kulak Gibi Olur mu?",
 "ogtitle": "Ameliyatla yapılan kulak gerçek kulak gibi görünür mü?",
 "desc": "Kaburga kıkırdağından yapılan kulak nasıl görünür, dokununca nasıl hissedilir, çocukla büyür mü, gözlük takılabilir mi? Ailelerin en çok sorduğu sorular.",
 "h1": "Mikrotia ameliyatıyla yapılan kulak normal kulak gibi olur mu?",
 "lead": "Ailelerin en çok sorduğu sorulardan biri budur. Çocuğun <strong>kendi kaburga kıkırdağından</strong> şekillendirilen kulak, canlı bir dokudur; çocukla birlikte yaşar ve büyür. Amaç, diğer kulakla <strong>boyut, konum ve şekil açısından uyumlu</strong>, günlük yaşamda dikkat çekmeyen bir kulak elde etmektir. Ancak yapılan kulak, doğuştan gelen bir kulağın birebir kopyası değildir; bunu baştan bilmek beklentiyi doğru kurmaya yardım eder.",
 "watopic": "mikrotia ameliyatı ile kulak yapımı",
 "related": ["mikrotia"],
 "sections": [
  {"id": "gorunum", "tag": "Görünüm", "h2": "Nasıl görünür?", "body": [
   ("ul", ["Kulak, diğer kulağın ölçüleri ve konumu esas alınarak planlanır",
           "Kıvrımlar ve çıkıntılar kıkırdak iskelete işlenir; deri bu iskeletin üzerini örter",
           "Birinci aşamada mevcut kulak memesi doğru konuma taşınır ve iskeletle bütünleşir",
           "İkinci aşamada kulak başın yan yüzünden kaldırılır ve arkası şekillendirilir"]),
   "Aşamaların ayrıntısı için <a href=\"mikrotia-ameliyati-nasil-yapilir.html\">mikrotia ameliyatı nasıl yapılır</a> yazımıza bakabilirsiniz."]},

  {"id": "his", "tag": "Dokunma", "h2": "Dokununca nasıl hissedilir?", "body": [
   "Kaburga kıkırdağı, kulak kıkırdağına göre daha serttir; bu nedenle yeni kulak dokunulduğunda diğer kulaktan biraz daha sert hissedilebilir. Deride his zamanla büyük ölçüde geri gelir; ilk aylarda uyuşukluk olması beklenen bir durumdur."]},

  {"id": "buyume", "tag": "Büyüme", "h2": "Kulak çocukla birlikte büyür mü?", "body": [
   "Çocuğun kendi dokusu kullanıldığı için yeni kulak canlıdır ve çocukla birlikte büyümeye devam eder. Bu nedenle ameliyat, kaburga kıkırdağının yeterli olduğu ve kulağın yetişkin boyutuna büyük ölçüde ulaştığı yaşta planlanır."]},

  {"id": "gunluk", "tag": "Günlük yaşam", "h2": "Gözlük, kulaklık, maske takılabilir mi?", "body": [
   ("ul", ["İkinci aşama tamamlanıp iyileşme sağlandıktan sonra gözlük ve maske takılabilir",
           "Kulak içine takılan kulaklıklar, kulak yolu yoksa kullanılamaz; kulak üstü kulaklık tercih edilebilir",
           "İyileşme döneminden sonra spor yapılabilir; temas sporları için hekiminize danışın"]),
   ("note", "Her türlü cerrahi ve girişimsel işlemin sonuçları kişiden kişiye farklılık gösterebilir. Sonuç; mikrotianın tipine, cildin durumuna ve iyileşmeye göre değişir.")]}],
 "faqs": [
  ("Yapılan kulak diğer kulakla aynı olur mu?", "Amaç boyut, konum ve şekil açısından uyumlu bir kulaktır. Doğuştan gelen kulağın birebir kopyası değildir, ancak günlük yaşamda dikkat çekmeyecek bir görünüm hedeflenir."),
  ("Yeni kulak kırılır mı, zarar görür mü?", "Kıkırdak iskelet canlı dokudur ve iyileştikten sonra günlük yaşama dayanıklıdır. İlk aylarda darbe ve basıdan korunması gerekir."),
  ("Kaburgada iz kalır mı?", "Kıkırdağın alındığı göğüs bölgesinde bir ameliyat izi kalır. Bu iz zamanla soluklaşır ve çoğunlukla giysi altında kalır."),
  ("Kulak çocukla büyür mü?", "Evet. Çocuğun kendi dokusu kullanıldığı için kulak canlıdır ve çocukla birlikte büyür.")]},

# ------------------------------------------------------------------ H2
{"slug": "kopek-memesinde-igne-tedavisi", "sources": [S_HS_NHS, S_HS_SP],
 "date": "2026-11-22",
 "cat": "Hidradenit",
 "title": "Köpek Memesinde İğne Tedavisi Nedir? Kimlere Uygulanır?",
 "ogtitle": "Köpek memesi (hidradenit) iğne tedavisi nedir?",
 "desc": "Köpek memesinde iğne tedavisi, bağışıklık sistemini düzenleyen ilaçlarla yapılır. Kimlere uygulanır, nelere dikkat edilir, ameliyatla ilişkisi nedir?",
 "h1": "Köpek memesinde iğne tedavisi nedir?",
 "lead": "Halk arasında “iğne tedavisi” denen yöntem, köpek memesinin (hidradenitis suppurativa) ağır seyrettiği hastalarda kullanılan ve <strong>bağışıklık sistemini düzenleyen biyolojik ilaçlardır</strong>. Düzenli aralıklarla deri altına iğne ya da damar yoluyla serum şeklinde uygulanır. Diğer tedavilere yanıt vermeyen hastalarda iltihabı azaltmada etkili olabilir; ancak <strong>oluşmuş tünelleri ortadan kaldırmaz</strong>.",
 "watopic": "köpek memesi iğne tedavisi",
 "related": ["hidradenit"],
 "sections": [
  {"id": "nedir", "tag": "Tanım", "h2": "İğne tedavisi nedir?", "body": [
   "Bu ilaçlar, hastalıktaki iltihabı yöneten bağışıklık sinyallerini baskılar. Adalimumab ve infliksimab bu grupta en bilinen ilaçlardır. Tedavi uzun süreli planlanır ve düzenli kontrollerle izlenir.",
   ("note", "Bağışıklığı baskılayan ilaçların enfeksiyon riskini artırmak gibi yan etkileri olabilir. Bu nedenle tedavi, dermatoloji uzmanı tarafından, diğer tedaviler yetersiz kaldığında ve gerekli tetkikler yapıldıktan sonra başlanır.")]},

  {"id": "kimlere", "tag": "Uygunluk", "h2": "Kimlere uygulanır?", "body": [
   ("ul", ["Orta ve ağır şiddette, yaygın hastalığı olanlar",
           "Antibiyotik ve diğer ilaç tedavilerine yeterli yanıt alınamayanlar",
           "Sık alevlenmeler nedeniyle günlük yaşamı belirgin etkilenenler"]),
   "Tedaviye başlamadan önce gizli enfeksiyonların (örneğin verem) araştırılması gibi kontroller yapılır."]},

  {"id": "cerrahi", "tag": "Cerrahi ile ilişki", "h2": "İğne tedavisi ameliyatın yerine geçer mi?", "body": [
   ("table", ["", "İğne tedavisi", "Cerrahi"],
    [["Etki", "İltihabı ve yeni şişliklerin oluşmasını azaltır", "Yerleşmiş tünelleri ve hastalıklı dokuyu çıkarır"],
     ["Uygun olduğu durum", "Yaygın, aktif hastalık", "Tünel oluşmuş, sürekli akıntılı bölgeler"],
     ["Süre", "Uzun süreli, düzenli uygulama", "Bölgeye özel, planlı ameliyat"]]),
   "Bu iki tedavi birbirinin alternatifi değildir; çoğu zaman birlikte kullanılır. İlaçla iltihabı yatıştırılan bir hastada, kalıcı tünel bulunan bölgelerin <a href=\"hidradenitis-suppurativa-ameliyati.html\">ameliyatla</a> temizlenmesi planlanabilir.",
   ("note", "Her türlü cerrahi ve girişimsel işlemin sonuçları kişiden kişiye farklılık gösterebilir.")]}],
 "faqs": [
  ("Köpek memesi iğnesi hastalığı tamamen geçirir mi?", "İltihabı ve alevlenmeleri azaltabilir, ancak oluşmuş tünelleri ortadan kaldırmaz. Bu bölgeler için cerrahi gerekebilir."),
  ("İğne tedavisi ne kadar sürer?", "Uzun süreli planlanan bir tedavidir. Süre ve aralıklar, yanıta ve yan etkilere göre hekim tarafından belirlenir."),
  ("İğne tedavisinin yan etkisi var mı?", "Bağışıklığı baskıladığı için enfeksiyon riskini artırabilir. Bu nedenle tedavi öncesi tetkikler yapılır ve düzenli kontrol gerekir."),
  ("İğne tedavisi alırken ameliyat olunabilir mi?", "Evet, çoğu zaman iki tedavi birlikte planlanır. Ameliyat zamanlaması ilacı yazan hekimle birlikte belirlenir.")]},

# ------------------------------------------------------------------ M2
{"slug": "kulagi-farkli-olan-cocuga-nasil-anlatilir", "sources": [S_MIK_CDC, S_MIK_SP],
 "date": "2026-11-24",
 "cat": "Mikrotia",
 "title": "Kulağı Farklı Olan Çocuğa Nasıl Anlatılır? Okul ve Arkadaşlar",
 "ogtitle": "Mikrotiası olan çocuğa durumu nasıl anlatmalı?",
 "desc": "Doğuştan kulağı farklı olan çocuğa durumu nasıl anlatmalı? Okuldaki arkadaşların soruları, öğretmenle iletişim, özgüven ve ameliyata hazırlık.",
 "h1": "Kulağı farklı olan çocuğa nasıl anlatılır?",
 "lead": "Mikrotiası olan çocukların büyük çoğunluğu sağlıklı gelişir ve normal bir okul hayatı sürdürür. Yine de okul çağına yaklaşıldığında <strong>arkadaşların soruları ve çocuğun kendini farklı hissetmesi</strong> aileleri düşündürebilir. Durumu çocuğun yaşına uygun, sakin ve açık bir dille konuşmak; öğretmenle iş birliği yapmak ve ameliyat sürecine çocuğu da dahil etmek bu dönemi kolaylaştırır.",
 "watopic": "mikrotia: çocuk ve aile için bilgilendirme",
 "related": ["mikrotia"],
 "sections": [
  {"id": "nasil", "tag": "Konuşmak", "h2": "Çocukla nasıl konuşmalı?", "body": [
   ("ul", ["Durumu saklamak yerine yaşına uygun, kısa ve doğru cümlelerle anlatın: “Kulağın anne karnındayken biraz farklı gelişti.”",
           "Bunun kimsenin suçu olmadığını vurgulayın",
           "Sorularını yanıtlayın; bilmediğiniz bir şey varsa birlikte hekime sormayı önerin",
           "Arkadaşlarından gelebilecek sorulara kısa bir cevap hazırlamasına yardım edin"]),
   ("note", "Çocuklar çoğu zaman ailelerinin tepkisini örnek alır. Sakin ve doğal bir yaklaşım, çocuğun da durumu doğal karşılamasını kolaylaştırır.")]},

  {"id": "okul", "tag": "Okul", "h2": "Okulda nelere dikkat edilmeli?", "body": [
   ("ul", ["Öğretmene durumu kısaca anlatın; sınıf içinde çocuğu öne çıkarmadan destek olmasını isteyin",
           "Tek kulakta işitme azlığı varsa, çocuğun iyi duyan kulağı sınıfa ve öğretmene dönük olacak şekilde oturması faydalıdır",
           "Gürültülü ortamlarda zorlanabileceğini öğretmenin bilmesi önemlidir",
           "Alay veya dışlanma fark ederseniz okul rehberlik servisiyle görüşün"]),
   "İşitmeyle ilgili ayrıntılar için <a href=\"mikrotia-isitme-kaybi.html\">mikrotiada işitme kaybı</a> yazımıza bakabilirsiniz."]},

  {"id": "ameliyat", "tag": "Ameliyata hazırlık", "h2": "Ameliyata çocuğu nasıl hazırlamalı?", "body": [
   "Mikrotia ameliyatı genellikle çocuğun ne olacağını anlayabileceği yaşta yapılır. Bu nedenle çocuğu sürece dahil etmek önemlidir.",
   ("ul", ["Ameliyatın neden yapılacağını ve hastanede neler olacağını sade bir dille anlatın",
           "Muayeneye birlikte gelin; çocuğun da hekime soru sormasına fırsat verin",
           "Ameliyattan sonraki bandaj ve dinlenme dönemini önceden konuşun",
           "Okul tatillerini ameliyat planlamasında değerlendirin"]),
   "Ameliyat sonrası bakım için <a href=\"mikrotia-ameliyati-sonrasi.html\">mikrotia ameliyatı sonrası</a> yazımız yol gösterir."]},

  {"id": "destek", "tag": "Destek", "h2": "Ne zaman destek almalı?", "body": [
   "Çocuğunuz okula gitmek istemiyor, içine kapanıyor ya da kulağını sürekli saklamaya çalışıyorsa bir çocuk psikoloğundan destek almak faydalı olabilir. Benzer deneyimi yaşamış ailelerle tanışmak da hem aileye hem çocuğa güç verebilir."]}],
 "faqs": [
  ("Mikrotiası olan çocuk normal okula gidebilir mi?", "Evet. Mikrotiası olan çocukların büyük çoğunluğu normal gelişir ve normal okula gider. İşitme durumu varsa öğretmenin bilgilendirilmesi önemlidir."),
  ("Çocuğuma kulağı hakkında ne zaman konuşmalıyım?", "Çocuk sormaya başladığında, yaşına uygun ve doğru bir dille konuşmak önerilir. Durumu saklamak yerine doğal karşılamak çocuğa güven verir."),
  ("Ameliyat çocuğun özgüvenine katkı sağlar mı?", "Pek çok çocuk için kulağın diğer kulakla uyumlu hâle gelmesi önemlidir. Ameliyat kararı, çocuğun da görüşü alınarak verilmelidir."),
  ("Okulda alay edilirse ne yapmalıyım?", "Öğretmen ve okul rehberlik servisiyle görüşün. Gerekirse çocuk psikoloğundan destek almak faydalı olabilir.")]},

# ------------------------------------------------------------------ H3
{"slug": "kopek-memesinde-tiras-deodorant", "sources": [S_HS_NHS, S_HS_SP],
 "date": "2026-11-27",
 "cat": "Hidradenit",
 "title": "Köpek Memesinde Tıraş, Ağda ve Deodorant: Nelere Dikkat Edilmeli?",
 "ogtitle": "Köpek memesi hastalığında tıraş ve deodorant kullanımı",
 "desc": "Köpek memesi hastalığında koltuk altı tıraşı, ağda, deodorant, giyim ve günlük bakım nasıl olmalı? Şikâyetleri artırabilecek alışkanlıklar ve pratik öneriler.",
 "h1": "Köpek memesinde tıraş, ağda ve deodorant",
 "lead": "Köpek memesi (hidradenitis suppurativa) kıl köklerinin tıkanmasıyla başlar; bu nedenle koltuk altı ve kasık bölgesine yapılan günlük bakım şikâyetleri etkileyebilir. <strong>Hastalıklı bölgeyi jiletle tıraş etmemek</strong>, cildi sürtünmeden korumak ve <strong>bol kıyafetler giymek</strong> önerilir. Bu alışkanlıklar hastalığı geçirmez, ama alevlenmeleri azaltmaya yardımcı olabilir.",
 "watopic": "köpek memesinde günlük bakım",
 "related": ["hidradenit"],
 "sections": [
  {"id": "tiras", "tag": "Tıraş", "h2": "Tıraş ve ağda yapılır mı?", "body": [
   ("table", ["Yöntem", "Öneri"],
    [["Jiletle tıraş", "Hastalıklı bölgede kaçınılması önerilir; cildi tahriş eder ve kıl dönmesine yol açabilir"],
     ["Ağda", "Aktif şişlik veya yara varken yapılmamalı; cildi zorlar"],
     ["Elektrikli tıraş makinesi veya makasla kısaltma", "Daha az tahriş eden seçeneklerdir"],
     ["Lazer epilasyon", "Bazı hastalarda düşünülebilir; uygunluğu için hekiminize danışın"]]),
   ("note", "Açık yara veya akıntılı şişlik olan bölgede tüy alma işlemi yapmayın.")]},

  {"id": "deodorant", "tag": "Deodorant", "h2": "Deodorant ve parfüm kullanılabilir mi?", "body": [
   "Deodorant kullanımının hastalığa neden olduğu gösterilmemiştir. Ancak cildi yakan, alkollü veya yoğun kokulu ürünler, özellikle açık yaraların olduğu dönemde tahrişi artırabilir.",
   ("ul", ["Açık yara veya akıntı varsa o bölgeye deodorant sürmeyin",
           "Cildinizi tahriş etmeyen, kokusuz ürünleri tercih edin",
           "Hekiminiz önerdiyse antiseptik yıkama ürünlerini düzenli kullanın"])]},

  {"id": "giyim", "tag": "Giyim", "h2": "Giyim ve günlük bakım", "body": [
   ("ul", ["Bol, pamuklu ve nefes alan kıyafetler giyin; sıkı iç çamaşırı ve dar paçalardan kaçının",
           "Terledikten sonra bölgeyi yıkayıp iyice kurulayın",
           "Ağrılı şişliklere ılık kompres uygulamak akıntının boşalmasına yardım edebilir",
           "Şişlikleri sıkmayın, iğneyle patlatmaya çalışmayın",
           "Sigarayı bırakmak ve fazla kiloyu vermek hastalığın seyrini olumlu etkiler"]),
   "Evde yapılabilecekler ve sınırları için <a href=\"koltuk-alti-cibanina-ne-iyi-gelir.html\">koltuk altı çıbanına ne iyi gelir</a> yazımıza bakabilirsiniz. Şikâyetleri sık tekrarlayan ve deri altında tüneller oluşmuş hastalarda cerrahi tedavi değerlendirilebilir."]}],
 "faqs": [
  ("Köpek memesi olan koltuk altı tıraş edilir mi?", "Hastalıklı bölgeyi jiletle tıraş etmekten kaçınılması önerilir. Elektrikli tıraş makinesi veya makasla kısaltmak daha az tahriş eder."),
  ("Deodorant köpek memesi yapar mı?", "Deodorantın hastalığa neden olduğu gösterilmemiştir. Ancak açık yara varken veya cildi tahriş ediyorsa kullanılmaması önerilir."),
  ("Köpek memesinde lazer epilasyon yapılır mı?", "Bazı hastalarda düşünülebilir. Uygunluğu ve zamanlaması için hekiminize danışmanız gerekir; aktif yara varken yapılmaz."),
  ("Köpek memesine sıcak kompres iyi gelir mi?", "Ilık kompres ağrılı şişliklerde rahatlama sağlayabilir ve akıntının boşalmasına yardım edebilir. Hastalığı tedavi etmez.")]},

# ------------------------------------------------------------------ M3
{"slug": "yetiskinlikte-mikrotia-ameliyati", "sources": [S_MIK_SP, S_MIK_CDC],
 "date": "2026-11-29",
 "cat": "Mikrotia",
 "title": "Büyük Yaşta Mikrotia Ameliyatı Olur mu? Yetişkinlikte Kulak Yapımı",
 "ogtitle": "Mikrotia ameliyatı kaç yaşına kadar yapılır?",
 "desc": "Çocukken ameliyat olmamış gençler ve yetişkinler için mikrotia ameliyatı mümkün mü? Yetişkinlikte kaburga kıkırdağı, süreç ve dikkat edilmesi gerekenler.",
 "h1": "Büyük yaşta mikrotia ameliyatı olur mu?",
 "lead": "Evet. Mikrotia ameliyatı için ideal dönem çoğu zaman okul çağıdır, ancak çocukken ameliyat olmamış <strong>gençler ve yetişkinler de</strong> kendi kaburga kıkırdağıyla kulak yapımı için değerlendirilebilir. Yetişkinlikte kıkırdağın yapısı değiştiği için planlama buna göre yapılır; kararı vermek için yaşınız değil, dokunuzun durumu belirleyicidir.",
 "watopic": "yetişkinlikte mikrotia ameliyatı",
 "related": ["mikrotia"],
 "sections": [
  {"id": "neden", "tag": "Neden geç?", "h2": "Neden bazı hastalar büyük yaşta başvurur?", "body": [
   ("ul", ["Çocuklukta ameliyat imkânına veya bilgisine ulaşamamış olmak",
           "Ameliyat kararını kendisi vermek istemiş olmak",
           "Daha önce yapılmış bir onarımın sonucundan memnun olmamak",
           "İşitme tedavisiyle birlikte planlama yapmak istemek"]),
   "Bu nedenlerin hiçbiri ameliyat için geç kalındığı anlamına gelmez."]},

  {"id": "fark", "tag": "Farklar", "h2": "Yetişkinlikte ne değişir?", "body": [
   ("table", ["", "Çocukluk", "Yetişkinlik"],
    [["Kaburga kıkırdağı", "Daha esnek, şekil vermesi daha kolay", "Yaşla birlikte sertleşebilir ve kireçlenebilir"],
     ["Planlama", "Kıkırdak miktarı ve boy esas alınır", "Kıkırdağın yapısı ameliyat öncesi değerlendirilir"],
     ["Karar", "Aile ve çocuk birlikte verir", "Hasta kendisi verir"]]),
   "Kıkırdağın yapısı bazen ameliyat öncesinde görüntüleme ile değerlendirilir. Bu değerlendirme, iskeletin nasıl şekillendirileceğini planlamaya yardım eder."]},

  {"id": "surec", "tag": "Süreç", "h2": "Süreç nasıl işler?", "body": [
   "Yetişkinlerde de onarım, aralarında yaklaşık 12 ay bulunan iki aşamada tamamlanır. Birinci aşamada kaburga kıkırdağından şekillendirilen iskelet yerleştirilir ve mevcut kulak memesi doğru konuma taşınır; ikinci aşamada kulak başın yan yüzünden kaldırılır.",
   ("ul", ["İşitme durumu kulak burun boğaz ekibiyle birlikte değerlendirilir",
           "Sigara içiliyorsa bırakılması, dokuların iyileşmesi açısından önemlidir",
           "İş ve sosyal yaşam, ameliyat sonrası dinlenme dönemine göre planlanır"]),
   "Doktor seçimi ve ilk görüşmede sorulabilecek sorular için <a href=\"mikrotia-doktoru-nasil-secilir.html\">mikrotia doktoru nasıl seçilir</a> yazımıza bakabilirsiniz.",
   ("note", "Her türlü cerrahi ve girişimsel işlemin sonuçları kişiden kişiye farklılık gösterebilir. Uygunluk muayene sonrasında belirlenir.")]}],
 "faqs": [
  ("Mikrotia ameliyatı kaç yaşına kadar yapılır?", "Belirli bir üst yaş sınırı yoktur. Genel sağlık durumu ve kaburga kıkırdağının yapısı uygun olan gençler ve yetişkinler de değerlendirilebilir."),
  ("Yetişkinlikte kendi kıkırdağımla kulak yapılabilir mi?", "Çoğu hastada evet. Kıkırdak yaşla sertleşebildiği için planlama buna göre yapılır."),
  ("Daha önce ameliyat oldum, sonuçtan memnun değilim. Ne yapılabilir?", "Önceki onarımın düzeltilmesi (revizyon) mümkün olabilir. Seçenekler, mevcut doku ve önceki ameliyatın türüne göre değerlendirilir."),
  ("Yetişkinlikte ameliyat kaç aşamada yapılır?", "Çocuklarda olduğu gibi, aralarında yaklaşık 12 ay bulunan iki aşamada tamamlanır.")]},
]
