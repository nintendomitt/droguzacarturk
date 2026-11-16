# -*- coding: utf-8 -*-
"""
Blog — Kasim/Aralik 2026 partisi, 15 yazi, tamami lenfodem.
Yayin: 17 Kasim – 1 Aralik 2026, gunde 1 (GitHub Action tarihe gore yayinlar).

KONU SECIMI: Google otomatik tamamlama (hl=tr, gl=tr; 16 Kasim 2026). Mevcut 82
yazi ve hizmet sayfalariyla cakismayan niyetler secildi; agirlik cerrahi niyette
(lenfodem ameliyati nasil yapilir / hangi evrede / liposuction) ve yerel niyette
("lenfodem tedavisi yapan devlet hastaneleri izmir").

KAYNAKLAR: Her kaynak 16 Kasim 2026'da acilip icerigi okundu (NHS, NCI, MSD
Manual, MedlinePlus Genetics, Macmillan, HSE). PMC/PubMed sayfalari bot
korumasi nedeniyle acilamadi; bu yuzden onlara dayanan iddia yazilmadi.

DIL: Hoca talebi — olculu, kurumsal; kesin sonuc vaadi, basari orani, fiyat yok.
Yazilar yalnizca DAHA ONCE yayinlanmis yazilara ic baglanti verir (gelecek
tarihli bir yaziya baglanti, yayin gunune kadar kirik link olurdu).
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

BLOG_KASIM = [

# ------------------------------------------------------------------ 1
{"slug": "lenfodem-ameliyati-nasil-yapilir", "sources": [S_NHS_TR, S_NCI, S_MSD],
 "date": "2026-11-17",
 "cat": "Lenfödem",
 "title": "Lenfödem Ameliyatı Nasıl Yapılır? Ameliyat Türleri ve Süreç",
 "ogtitle": "Lenfödem ameliyatı var mı, nasıl yapılır?",
 "desc": "Lenfödem ameliyatı var mı, nasıl yapılır? LVA, lenf nodu nakli ve lenf koruyucu liposuction; hangi hastaya hangi yöntem, ameliyat günü ve sonrası.",
 "h1": "Lenfödem ameliyatı nasıl yapılır?",
 "lead": "Evet, lenfödemin cerrahi tedavisi vardır ve <strong>tek bir ameliyat değil, üç ana yöntem</strong> söz konusudur: tıkalı lenf damarlarını toplardamarlara bağlayan <strong>LVA</strong>, sağlıklı lenf bezlerinin taşındığı <strong>lenf nodu nakli</strong> ve birikmiş sert dokuyu azaltan <strong>lenf koruyucu liposuction</strong>. Hangisinin uygun olduğu; lenfödemin evresine, süresine ve dokunun durumuna göre belirlenir.",
 "watopic": "lenfödem ameliyatı",
 "related": ["lenfodem", "lenfodem-evreleri"],
 "sections": [
  {"id": "var-mi", "tag": "Temel bilgi", "h2": "Lenfödemin ameliyatı var mı?", "body": [
   "Lenfödem tedavisinin temeli bası tedavisi, lenf drenajı, egzersiz ve cilt bakımından oluşan konservatif tedavidir. Bu yöntemlerle yeterli kontrol sağlanamayan ya da şişliği ilerleyen uygun hastalarda cerrahi seçenekler değerlendirilir.",
   "Cerrahi yöntemler iki gruba ayrılır. <strong>Fizyolojik ameliyatlar</strong> lenf akışını yeniden kurmayı hedefler; <strong>doku azaltıcı (eksizyonel) ameliyatlar</strong> ise yıllar içinde biriken yağ ve sertleşmiş dokuyu uzaklaştırır.",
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

# ------------------------------------------------------------------ 2
{"slug": "lenfodem-nasil-teshis-edilir", "sources": [S_NHS_DX, S_NCI, S_MSD],
 "date": "2026-11-18",
 "cat": "Lenfödem",
 "title": "Lenfödem Nasıl Teşhis Edilir? Hangi Tahlil ve Testler Yapılır?",
 "ogtitle": "Lenfödem nasıl teşhis edilir, kan tahlilinde çıkar mı?",
 "desc": "Lenfödem kan tahlilinde çıkmaz; tanı muayene ve ölçümle konur. Ultrason, lenfosintigrafi, ICG lenfografi ve MR'ın ne zaman gerektiğini anlatıyoruz.",
 "h1": "Lenfödem nasıl teşhis edilir?",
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

# ------------------------------------------------------------------ 3
{"slug": "lenfodemde-liposuction", "sources": [S_NHS_TR, S_NCI, S_MSD],
 "date": "2026-11-19",
 "cat": "Lenfödem",
 "title": "Lenfödemde Liposuction: Neyi Amaçlar, Kimlere Uygulanır?",
 "ogtitle": "Lenfödemde liposuction neyi amaçlar?",
 "desc": "Lenfödemde liposuction, yıllar içinde biriken yağ ve sertleşmiş dokuyu azaltır. Estetik liposuction'dan farkı, kimlere uygun olduğu ve sonrasında bası giysisi.",
 "h1": "Lenfödemde liposuction neyi amaçlar?",
 "lead": "Lenfödem uzun sürdüğünde kol veya bacakta yalnızca sıvı birikmez; zamanla <strong>yağ dokusu artar ve doku sertleşir</strong>. Bu aşamada bası tedavisi ve drenaj sıvıyı azaltabilir, ancak biriken dokuyu eritemez. Lenfödemde liposuction, bu fazla dokuyu <strong>lenf damarlarını koruyan ince kanüllerle</strong> uzaklaştırarak uzvun hacmini ve ağırlığını azaltmayı amaçlar.",
 "watopic": "lenfödemde liposuction",
 "related": ["lenfodem", "lenfodem-evreleri"],
 "sections": [
  {"id": "neden", "tag": "Mekanizma", "h2": "Neden yağ ve sert doku birikir?", "body": [
   "Lenf sıvısı dokuda uzun süre kaldığında iltihabi bir süreç başlatır. Bu süreç yağ hücrelerinin artmasına ve bağ dokusunun sertleşmesine (fibrozis) yol açar. Sonuçta şişlik bastırınca iz bırakmayan, sert ve ağır bir hâl alır.",
   ("ul", ["Erken evrede şişliğin büyük kısmı sıvıdır; bası ve drenajla azalır",
           "İleri evrede şişliğin büyük kısmı yağ ve sertleşmiş dokudur; bası ile kalıcı olarak küçülmez",
           "Bu doku, lenf akışını kuran ameliyatların etkisini de sınırlayabilir"])]},

  {"id": "fark", "tag": "Fark", "h2": "Estetik liposuction'dan farkı nedir?", "body": [
   ("table", ["", "Estetik liposuction", "Lenfödemde liposuction"],
    [["Amaç", "Vücut şeklini düzeltmek", "Uzvun hacmini ve ağırlığını azaltmak, işlevi kolaylaştırmak"],
     ["Alınan doku", "Normal yağ dokusu", "Lenfödemle artmış yağ ve sertleşmiş doku"],
     ["Teknik", "Bölgesel şekillendirme", "Uzvun çevresinde, lenf damarlarını koruyan yönde ve ince kanüllerle"],
     ["Sonrası", "Kısa süreli korse", "Uzun süreli, çoğu zaman ömür boyu bası giysisi"]]),
   ("note", "Lenfödemde liposuction bir estetik işlem değil, tedavinin bir parçasıdır. Ameliyat sonrasında bası giysisi kullanılmazsa şişlik yeniden artabilir.")]},

  {"id": "kimlere", "tag": "Uygunluk", "h2": "Kimlere uygulanır?", "body": [
   ("ul", ["Şişliği bastırınca iz bırakmayan, sertleşmiş ileri evre lenfödem hastaları",
           "Konservatif tedaviyi düzenli uygulamasına rağmen hacim farkı süren hastalar",
           "Ameliyat sonrası bası giysisini düzenli kullanabilecek hastalar",
           "Aktif enfeksiyonu olmayan, genel sağlık durumu ameliyata uygun hastalar"]),
   "Liposuction bazı hastalarda tek başına, bazı hastalarda ise <a href=\"lva-ameliyati.html\">LVA</a> veya <a href=\"lenf-nodu-transferi.html\">lenf nodu nakli</a> ile aynı tedavi planı içinde kullanılır. Önce biriken dokunun azaltılması, sonrasında yapılan mikrocerrahinin etkisini destekleyebilir."]},

  {"id": "sonrasi", "tag": "İyileşme", "h2": "Ameliyat sonrası süreç nasıldır?", "body": [
   "Ameliyattan hemen sonra bası sargısı veya giysisi uygulanır. İlk günlerde ödem ve morarma beklenen bulgulardır. Ölçüler oturduktan sonra kişiye özel bası giysisi hazırlanır ve düzenli kontrollerle takip edilir.",
   ("note", "Her türlü cerrahi ve girişimsel işlemin sonuçları kişiden kişiye farklılık gösterebilir. Uygunluğunuz muayene ve görüntüleme sonrasında değerlendirilir.")]}],
 "faqs": [
  ("Lenfödemde liposuction lenf damarlarına zarar verir mi?", "Lenf damarlarını korumak için ince ve künt uçlu kanüller kullanılır ve işlem damarların uzanım yönünde yapılır. Bu yaklaşım, lenf damarlarına verilecek zararı en aza indirmeyi amaçlar."),
  ("Liposuction'dan sonra çorap giymem gerekir mi?", "Evet. Lenfödemde liposuction sonrasında bası giysisi, sonucun korunması için gereklidir ve çoğu hastada uzun süreli kullanılır."),
  ("Erken evre lenfödemde liposuction yapılır mı?", "Genellikle hayır. Erken evrede şişliğin büyük kısmı sıvıdır ve bası tedavisi ile LVA gibi lenf akışını kuran yöntemler öne çıkar."),
  ("Liposuction tek başına yeterli mi?", "Bazı hastalarda yeterli olabilir, bazılarında mikrocerrahi ile birlikte planlanır. Karar evreye ve çalışan lenf damarlarının durumuna göre verilir.")]},

# ------------------------------------------------------------------ 4
{"slug": "lenfodemde-ucak-yolculugu", "sources": [S_HSE, S_MAC, S_NCI],
 "date": "2026-11-20",
 "cat": "Lenfödem",
 "title": "Lenfödemde Uçak Yolculuğu: Çorap, Egzersiz ve Dikkat Edilecekler",
 "ogtitle": "Lenfödem hastası uçağa binebilir mi?",
 "desc": "Lenfödem uçak yolculuğuna engel değildir. Uzun uçuşta bası giysisi, koltukta egzersiz, bavul taşıma ve tatilde cilt bakımı için pratik öneriler.",
 "h1": "Lenfödemde uçak yolculuğu",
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

# ------------------------------------------------------------------ 5
{"slug": "lenfodem-ameliyati-hangi-evrede", "sources": [S_NCI, S_NHS_TR, S_SP],
 "date": "2026-11-21",
 "cat": "Lenfödem",
 "title": "Lenfödem Ameliyatı Hangi Evrede Yapılır? Geç Kalmış Olabilir miyim?",
 "ogtitle": "Lenfödem ameliyatı hangi evrede yapılır?",
 "desc": "Lenfödem ameliyatı hangi evrede yapılır, geç kalınır mı? Erken evrede LVA, ileri evrede lenf nodu nakli ve liposuction; evreye göre cerrahi plan.",
 "h1": "Lenfödem ameliyatı hangi evrede yapılır?",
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

# ------------------------------------------------------------------ 6
{"slug": "primer-lenfodem", "sources": [S_MSD, S_MILROY, S_SP],
 "date": "2026-11-22",
 "cat": "Lenfödem",
 "title": "Primer Lenfödem Nedir? Doğuştan ve Gençlikte Başlayan Lenfödem",
 "ogtitle": "Primer (doğuştan) lenfödem nedir, neden olur?",
 "desc": "Primer lenfödem, lenf sisteminin gelişim farkından kaynaklanır. Doğuştan, ergenlikte ve 35 yaş sonrası başlayan tipler, Milroy hastalığı ve tedavi seçenekleri.",
 "h1": "Primer lenfödem nedir?",
 "lead": "Primer lenfödem, dışarıdan bir hasar olmadan <strong>lenf sisteminin doğuştan az gelişmiş ya da farklı gelişmiş olmasından</strong> kaynaklanan lenfödemdir. Doğumda, ergenlikte ya da yetişkinlikte ortaya çıkabilir ve çoğunlukla bacakları etkiler. Kanser tedavisi gibi bir nedene bağlı gelişen sekonder lenfödeme göre çok daha seyrektir.",
 "watopic": "primer (doğuştan) lenfödem",
 "related": ["lenfodem-neden-olur", "bacakta-lenfodem"],
 "sections": [
  {"id": "tipler", "tag": "Tipler", "h2": "Primer lenfödem tipleri", "body": [
   ("table", ["Tip", "Başlangıç yaşı", "Özellik"],
    [["Doğuştan (konjenital) lenfödem", "Doğumda veya 2 yaştan önce", "Milroy hastalığı bu gruptadır; genellikle iki bacak ve ayak sırtı tutulur"],
     ["Lenfödem prekoks", "2–35 yaş arası", "En sık tiptir; sıklıkla kızlarda ergenlikte veya gebelikte başlar"],
     ["Lenfödem tarda", "35 yaş sonrası", "Prekoksa benzer, genellikle daha hafif seyreder"]]),
   ("note", "Primer lenfödem bazı genetik sendromların da bir parçası olabilir. Bu durumda hekim başka bulguları da değerlendirir.")]},

  {"id": "milroy", "tag": "Genetik", "h2": "Milroy hastalığı ve kalıtım", "body": [
   "Milroy hastalığı, doğuştan lenfödemin ailesel bir formudur. Bazı ailelerde <strong>FLT4 (VEGFR-3)</strong> genindeki bir değişiklik lenf damarlarının küçük ya da eksik gelişmesine yol açar. Hastalık otozomal dominant geçer; yani ebeveynlerden birinde varsa çocuğa geçme olasılığı vardır.",
   ("ul", ["Her hastada gen değişikliği bulunmaz; bazı hastalarda neden bilinmez",
           "Gen değişikliğini taşıyan kişilerin bir kısmında belirti hiç ortaya çıkmayabilir",
           "Ailede bilinen bir gen değişikliği varsa genetik test tanıyı destekleyebilir"])]},

  {"id": "belirti", "tag": "Belirtiler", "h2": "Belirtiler nelerdir?", "body": [
   ("ul", ["Bir veya iki bacakta, ayak sırtından başlayan şişlik",
           "Ayak parmaklarında kalınlaşma, parmak üstündeki derinin tutulamaması",
           "Gün içinde artan ağırlık hissi",
           "Tekrarlayan cilt enfeksiyonları (<a href=\"erizipel-selulit-nedir.html\">selülit, erizipel</a>)"]),
   "Ergenlikte tek bacakta başlayan ve nedeni açıklanamayan şişlik, çoğu zaman uzun süre “su toplama” sanılarak geç fark edilir. Bu yaşta başlayan kalıcı şişlik mutlaka değerlendirilmelidir."]},

  {"id": "tedavi", "tag": "Tedavi", "h2": "Primer lenfödem nasıl tedavi edilir?", "body": [
   "Tedavinin temeli sekonder lenfödemde olduğu gibi bası tedavisi, cilt bakımı, egzersiz ve gerektiğinde lenf drenajıdır. Çocuklarda bası giysileri büyümeye göre düzenli olarak yenilenir.",
   "Cerrahi seçenekler, lenf damarlarının durumu görüntülemeyle değerlendirildikten sonra planlanır. Doğuştan lenfödemde cerrahinin rolü ve zamanlaması kişiden kişiye değişir; bu nedenle karar, lenfödem cerrahisinde deneyimli bir ekiple birlikte verilmelidir."]}],
 "faqs": [
  ("Primer lenfödem kalıtsal mı?", "Bazı tipleri kalıtsaldır; örneğin Milroy hastalığı otozomal dominant geçer. Ancak her primer lenfödem kalıtsal değildir ve bazı hastalarda neden bulunamaz."),
  ("Primer lenfödem hangi yaşta başlar?", "Doğumda, ergenlikte veya 35 yaşından sonra başlayabilir. En sık görülen tip, 2 ile 35 yaş arasında başlayan lenfödem prekokstur."),
  ("Bebeklerde lenfödem nasıl anlaşılır?", "Doğumda veya ilk aylarda iki ayak sırtında ve bacaklarda geçmeyen şişlik dikkat çekicidir. Bu durumda çocuk hekimi ve lenfödem konusunda deneyimli bir uzman değerlendirmesi gerekir."),
  ("Primer lenfödem ameliyat edilir mi?", "Uygun hastalarda edilebilir. Lenf damarlarının durumu görüntülemeyle değerlendirildikten sonra karar verilir.")]},

# ------------------------------------------------------------------ 7
{"slug": "lenfodem-ve-varis-farki", "sources": [S_MSD, S_MSD_CVI, S_NHS_VAR],
 "date": "2026-11-23",
 "cat": "Lenfödem",
 "title": "Lenfödem ve Varis Farkı: Bacaktaki Şişlik Hangisi?",
 "ogtitle": "Lenfödem mi, varis mi? Bacak şişliğinin ayırt edilmesi",
 "desc": "Lenfödem ile varis ve toplardamar yetmezliği nasıl ayırt edilir? Ayak sırtı tutulumu, şişliğin seyri, cilt değişiklikleri ve iki tablonun birlikte görülmesi.",
 "h1": "Lenfödem ve varis farkı",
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

# ------------------------------------------------------------------ 8
{"slug": "izmirde-lenfodem-tedavisi", "sources": [S_DER, S_NCI, S_NHS_TR],
 "date": "2026-11-24",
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

# ------------------------------------------------------------------ 9
{"slug": "kompleks-dekonjestif-tedavi", "sources": [S_NHS_TR, S_NCI, S_MSD],
 "date": "2026-11-25",
 "cat": "Lenfödem",
 "title": "Kompleks Dekonjestif Tedavi (KDT) Nedir? Lenfödemde Fizik Tedavi",
 "ogtitle": "Lenfödemde kompleks dekonjestif tedavi (KDT) nedir?",
 "desc": "Kompleks dekonjestif tedavi lenfödemin temel tedavisidir: lenf drenajı, bandajlama, egzersiz ve cilt bakımı. Yoğun ve idame fazları, süresi ve sınırları.",
 "h1": "Kompleks dekonjestif tedavi (KDT) nedir?",
 "lead": "Kompleks dekonjestif tedavi (KDT), lenfödemin <strong>temel konservatif tedavisidir</strong> ve dört bileşenden oluşur: <strong>manuel lenf drenajı, çok katlı bandajlama, egzersiz ve cilt bakımı</strong>. Önce birkaç hafta süren yoğun bir faz ile şişlik azaltılır, ardından hastanın kendi uyguladığı idame fazı ile kazanılan sonuç korunur. KDT lenfödemi ortadan kaldırmaz, ancak kontrol altına almayı sağlar.",
 "watopic": "lenfödemde kompleks dekonjestif tedavi",
 "related": ["lenfodem", "kolda-lenfodem"],
 "sections": [
  {"id": "bilesen", "tag": "Bileşenler", "h2": "KDT'nin dört bileşeni", "body": [
   ("table", ["Bileşen", "Ne işe yarar?"],
    [["<a href=\"lenf-drenaji-nedir.html\">Manuel lenf drenajı</a>", "Sıvıyı çalışan lenf bölgelerine doğru yönlendiren hafif, ritmik masaj"],
     ["<a href=\"lenfodemde-bandajlama.html\">Çok katlı bandajlama</a> / bası giysisi", "Sıvının geri dolmasını önler, kasların pompa etkisini artırır"],
     ["<a href=\"lenfodem-egzersizleri.html\">Egzersiz</a>", "Kas kasılmasıyla lenf akışını destekler"],
     ["Cilt bakımı", "Cildi sağlıklı tutar, enfeksiyon riskini azaltır"]]),
   "Bu dört bileşen birlikte uygulandığında etkilidir. Yalnızca masaj veya yalnızca çorap, KDT'nin yerini tutmaz."]},

  {"id": "faz", "tag": "Fazlar", "h2": "Yoğun faz ve idame fazı", "body": [
   ("steps", [
    ("1. YOĞUN FAZ", "Lenfödem terapisti eşliğinde, genellikle birkaç hafta boyunca neredeyse her gün drenaj ve bandajlama yapılır. Amaç uzvun hacmini azaltmaktır."),
    ("2. İDAME FAZI", "Hacim azaldıktan sonra kişiye özel bası giysisi ölçülür. Hasta basit kendi kendine drenaj, egzersiz ve cilt bakımını evde sürdürür."),
    ("3. TAKİP", "Birkaç ayda bir yapılan kontrollerle ölçüler izlenir, giysiler yenilenir.")]),
   ("note", "İdame fazı aksatıldığında şişlik yeniden artabilir. KDT'nin başarısı büyük ölçüde günlük alışkanlıklara bağlıdır.")]},

  {"id": "uygun", "tag": "Uygunluk", "h2": "Kimlere dikkatli uygulanır?", "body": [
   ("ul", ["Bacak atardamarlarında dolaşım bozukluğu olanlarda bası uygun olmayabilir",
           "Aktif cilt enfeksiyonu (selülit) varsa önce enfeksiyon tedavi edilir",
           "Kontrolsüz kalp yetmezliği ve derin ven trombozunda hekim değerlendirmesi gerekir"]),
   "Bu nedenle KDT, lenfödem konusunda eğitimli bir terapist ve hekim gözetiminde planlanmalıdır."]},

  {"id": "cerrahi", "tag": "Cerrahi ile ilişki", "h2": "KDT ve cerrahi birlikte mi kullanılır?", "body": [
   "Evet. KDT, cerrahi düşünülen hastalarda da tedavinin temelidir. Ameliyat öncesinde şişliğin azaltılması ve ameliyat sonrasında bası tedavisinin sürdürülmesi, sonucu destekler. KDT'ye rağmen şişliği ilerleyen veya sertleşen hastalarda <a href=\"lva-ameliyati.html\">LVA</a>, <a href=\"lenf-nodu-transferi.html\">lenf nodu nakli</a> ve lenf koruyucu liposuction değerlendirilebilir."]}],
 "faqs": [
  ("KDT kaç seans sürer?", "Yoğun faz genellikle birkaç hafta boyunca, neredeyse her gün uygulanır. Süre şişliğin derecesine ve yanıta göre değişir; ardından idame fazı evde sürdürülür."),
  ("KDT lenfödemi tamamen geçirir mi?", "Hayır. KDT lenfödemi ortadan kaldırmaz, ancak şişliği azaltıp kontrol altında tutmayı sağlar. Düzenli idame ile sonuç uzun süre korunabilir."),
  ("Evde lenf drenajı yapabilir miyim?", "Evet. İdame fazında terapistinizin öğrettiği basit kendi kendine drenaj teknikleri evde uygulanır."),
  ("KDT ile lenf drenaj cihazı aynı şey mi?", "Hayır. Cihazlar (aralıklı pnömatik kompresyon) bazı hastalarda destek olarak kullanılabilir, ancak KDT'nin dört bileşeninin yerini tutmaz.")]},

# ------------------------------------------------------------------ 10
{"slug": "rahim-kanseri-sonrasi-bacak-sismesi", "sources": [S_NCI, S_NHS_TR, S_MSD],
 "date": "2026-11-26",
 "cat": "Lenfödem",
 "title": "Rahim ve Yumurtalık Kanseri Sonrası Bacak Şişmesi: Lenfödem mi?",
 "ogtitle": "Jinekolojik kanser sonrası bacakta lenfödem",
 "desc": "Rahim, yumurtalık veya rahim ağzı kanseri ameliyatı ve radyoterapi sonrası bacakta ve kasıkta şişlik lenfödem olabilir. Belirtiler, erken fark etme ve tedavi.",
 "h1": "Rahim ve yumurtalık kanseri sonrası bacak şişmesi",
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

# ------------------------------------------------------------------ 11
{"slug": "lenfodemde-cilt-bakimi", "sources": [S_HSE, S_NCI, S_NHS_TR],
 "date": "2026-11-27",
 "cat": "Lenfödem",
 "title": "Lenfödemde Cilt Bakımı: Krem, Tırnak ve Enfeksiyondan Korunma",
 "ogtitle": "Lenfödemde cilt bakımı nasıl yapılır?",
 "desc": "Lenfödemde cilt bakımı enfeksiyon riskini azaltır. Hangi krem kullanılır, tırnak ve ayak bakımı, tıraş, kesik ve çiziklerde ne yapılmalı?",
 "h1": "Lenfödemde cilt bakımı",
 "lead": "Lenfödemli kol veya bacakta deri gerilir, kurur ve küçük çatlaklardan mikrop girmesi kolaylaşır. Bu nedenle <strong>günlük cilt bakımı</strong>, lenfödem tedavisinin dört temel bileşeninden biridir. Amaç cildi nemli ve sağlam tutmak, kesik ve çizikleri önlemek ve <strong>selülit gibi enfeksiyonları</strong> erken fark etmektir.",
 "watopic": "lenfödemde cilt bakımı",
 "related": ["kolda-lenfodem", "bacakta-lenfodem"],
 "sections": [
  {"id": "gunluk", "tag": "Günlük bakım", "h2": "Her gün yapılması gerekenler", "body": [
   ("ul", ["Cildi ılık suyla, parfümsüz ve nötr bir temizleyiciyle yıkayın; özellikle parmak aralarını iyice kurulayın",
           "Her gün kokusuz bir nemlendirici krem sürün; eczacınız uygun bir ürün önerebilir",
           "Bası giysinizi temiz ve kuru cilde giyin",
           "Cildinizi her gün kızarıklık, çatlak, kabarcık ve renk değişikliği açısından kontrol edin"]),
   ("note", "Lenfödem için özel bir “şişlik giderici krem” yoktur. Kremin görevi cildi nemli ve sağlam tutmaktır; şişliği azaltan tedavi bası, drenaj ve egzersizdir.")]},

  {"id": "koruma", "tag": "Korunma", "h2": "Cildi yaralanmalardan koruma", "body": [
   ("ul", ["Bahçe işlerinde ve ev işlerinde eldiven kullanın",
           "Tıraş için jilet yerine elektrikli tıraş makinesi tercih edin",
           "Tırnakları koparmak ya da yemek yerine tırnak makası ile kesin",
           "Bacakta lenfödem varsa üstü kapalı, ayağı saran ayakkabı giyin; çıplak ayakla dolaşmayın",
           "Ayak parmak aralarına mantara karşı pudra kullanmayı hekiminize sorun",
           "Sinek kovucu ve yüksek koruma faktörlü güneş kremi kullanın",
           "Sıkı yüzük, bilezik ve lastikli giysilerden kaçının"]),
   "Mümkünse lenfödemli koldan tansiyon ölçtürmeyin, kan aldırmayın ve iğne olmayın; sağlık çalışanına lenfödeminiz olduğunu söyleyin."]},

  {"id": "kesik", "tag": "İlk yardım", "h2": "Kesik, çizik veya böcek ısırığında", "body": [
   ("steps", [
    ("1. TEMİZLEYİN", "Yarayı hemen sabun ve suyla yıkayın."),
    ("2. KORUYUN", "Antiseptik krem sürüp temiz bir bantla kapatın."),
    ("3. İZLEYİN", "Sonraki günlerde kızarıklık, ısı artışı, ağrı veya şişlikte artış olup olmadığını takip edin.")]),
   ("note", "Lenfödemli bölgede kızarıklık, ısı artışı, ağrı ve 38 derece üzerinde ateş varsa bu <a href=\"erizipel-selulit-nedir.html\">selülit</a> olabilir. Beklemeden hekime başvurun; selülit hızlı ilerleyebilir ve antibiyotik tedavisi gerektirir.")]}],
 "faqs": [
  ("Lenfödemde hangi krem kullanılmalı?", "Kokusuz, cildi nemlendiren ve tahriş etmeyen bir krem yeterlidir. Kremin amacı şişliği azaltmak değil, cildin kurumasını ve çatlamasını önlemektir."),
  ("Lenfödemli bacağa ağda yapılır mı?", "Cildi tahriş edebilecek ve küçük yaralara yol açabilecek işlemlerden kaçınmak önerilir. Tüy almak için elektrikli tıraş makinesi daha güvenli bir seçenektir."),
  ("Lenfödemli koldan kan alınır mı?", "Mümkünse alınmaması önerilir. Kan alma, tansiyon ölçümü ve iğneler için diğer kol tercih edilmelidir."),
  ("Lenfödemde manikür ve pedikür yaptırabilir miyim?", "Yaptırabilirsiniz, ancak tırnak etlerinin kesilmemesine ve aletlerin temiz olmasına dikkat edin. Lenfödeminiz olduğunu belirtin.")]},

# ------------------------------------------------------------------ 12
{"slug": "lenfodem-kansere-donusur-mu", "sources": [S_MSD, S_NCI, S_SP],
 "date": "2026-11-28",
 "cat": "Lenfödem",
 "title": "Lenfödem Kansere Dönüşür mü? Stewart-Treves Sendromu",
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

# ------------------------------------------------------------------ 13
{"slug": "lenfodemde-sicak-hamam-sauna", "sources": [S_HSE, S_MAC, S_NCI],
 "date": "2026-11-29",
 "cat": "Lenfödem",
 "title": "Lenfödemde Hamam, Sauna ve Sıcak: Nelere Dikkat Edilmeli?",
 "ogtitle": "Lenfödem hastası hamama veya saunaya girebilir mi?",
 "desc": "Lenfödemde hamam, sauna, buhar odası ve çok sıcak banyo şişliği artırabilir. Sıcak havada, güneşte ve kaplıcada lenfödemli kol ve bacağı korumanın yolları.",
 "h1": "Lenfödemde hamam, sauna ve sıcak",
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

# ------------------------------------------------------------------ 14
{"slug": "lenfodem-ve-obezite", "sources": [S_NCI, S_HSE, S_NHS_TR],
 "date": "2026-11-30",
 "cat": "Lenfödem",
 "title": "Lenfödem ve Kilo: Obezite Lenfödemi Nasıl Etkiler?",
 "ogtitle": "Kilo vermek lenfödeme iyi gelir mi?",
 "desc": "Fazla kilo lenfödem riskini artırır ve tedaviyi zorlaştırır. Kilo vermenin lenfödeme etkisi, obeziteye bağlı lenfödem ve lenfödemli hastada güvenli egzersiz.",
 "h1": "Lenfödem ve kilo",
 "lead": "Fazla kilo, lenf sistemine ek yük bindirir. Kanser tedavisi sonrası <strong>lenfödem gelişme riskini artırır</strong>, var olan lenfödemi de kontrol etmeyi zorlaştırır. Bu nedenle sağlıklı kiloya ulaşmak ve korumak lenfödem tedavisinin bir parçasıdır. Ancak kilo vermek, lenf damarlarındaki yapısal bir hasarı tek başına onarmaz; diğer tedavilerle birlikte ele alınmalıdır.",
 "watopic": "lenfödem ve kilo kontrolü",
 "related": ["lenfodem-neden-olur", "lenfodem"],
 "sections": [
  {"id": "iliski", "tag": "İlişki", "h2": "Kilo ile lenfödem arasındaki ilişki", "body": [
   ("ul", ["Yağ dokusu arttıkça lenf sisteminin taşıması gereken sıvı miktarı artar",
           "Fazla yağ dokusu çevresinde oluşan iltihabi süreç lenf damarlarının çalışmasını zorlaştırabilir",
           "Lenfödem de zamanla dokuda yağ birikimine yol açar; iki durum birbirini besleyebilir",
           "Fazla kilo, kanser tedavisi sonrası lenfödem için bilinen bir risk etkenidir"]),
   "Çok ileri derecede kilo fazlalığı olan bazı kişilerde, herhangi bir ameliyat veya kanser tedavisi olmadan da bacaklarda lenfödem gelişebilir. Bu tabloya <strong>obeziteye bağlı lenfödem</strong> denir."]},

  {"id": "kilo-verme", "tag": "Kilo verme", "h2": "Kilo vermek lenfödeme iyi gelir mi?", "body": [
   "Kilo vermek lenf sistemi üzerindeki yükü azaltır, şişliği hafifletebilir ve bası tedavisinin etkisini artırabilir. Obeziteye bağlı lenfödemde belirgin kilo kaybı, şişlikte anlamlı düzelme sağlayabilir.",
   ("note", "Lenfödemi “geçiren” özel bir diyet yoktur. Dengeli beslenme, tuzun azaltılması ve sağlıklı kilo hedefi yeterlidir. Ayrıntı için <a href=\"lenfodemde-beslenme.html\">lenfödemde beslenme</a> yazımıza bakabilirsiniz.")]},

  {"id": "egzersiz", "tag": "Egzersiz", "h2": "Güvenli egzersiz nasıl olmalı?", "body": [
   ("ul", ["Haftanın çoğu günü 30 dakika kadar yürüyüş, yüzme veya bisiklet gibi orta tempolu aktiviteler",
           "Egzersiz sırasında bası giysisini kullanmak",
           "Ağırlık çalışmalarına hafif başlayıp kademeli artırmak",
           "Kanser tedavisinden sonra egzersize başlamadan önce hekime danışmak"]),
   "Lenfödeme özel hareketler için <a href=\"lenfodem-egzersizleri.html\">lenfödem egzersizleri</a> yazımız yol gösterebilir."]},

  {"id": "cerrahi", "tag": "Cerrahi", "h2": "Kilo ve lenfödem cerrahisi", "body": [
   "Lenfödem cerrahisi planlanan hastalarda kilo kontrolü, hem ameliyatın güvenliği hem de sonucun korunması açısından önemlidir. Ameliyat sonrası kilo artışı, kazanılan sonucu olumsuz etkileyebilir. Bu nedenle cerrahi değerlendirmede kilo hedefi de planın parçası olarak konuşulur."]}],
 "faqs": [
  ("Kilo vermek lenfödemi geçirir mi?", "Tek başına geçirmez, ancak lenf sistemi üzerindeki yükü azaltarak şişliği hafifletebilir ve diğer tedavilerin etkisini artırabilir. Obeziteye bağlı lenfödemde belirgin kilo kaybı anlamlı düzelme sağlayabilir."),
  ("Obezite lenfödem yapar mı?", "Çok ileri derecede kilo fazlalığı, herhangi bir ameliyat geçmişi olmadan da bacaklarda lenfödeme yol açabilir. Ayrıca kanser tedavisi sonrası lenfödem riskini artırır."),
  ("Lenfödemde hangi diyet uygulanmalı?", "Lenfödeme özel bir diyet yoktur. Dengeli beslenme, tuzun azaltılması ve sağlıklı kiloya ulaşmak önerilir."),
  ("Lenfödem hastası spor yapabilir mi?", "Evet. Düzenli egzersiz lenf akışını destekler. Bası giysisiyle, kademeli artırılan bir program önerilir; kanser tedavisi sonrası başlamadan önce hekime danışılmalıdır.")]},

# ------------------------------------------------------------------ 15
{"slug": "ayakta-lenfodem", "sources": [S_SP, S_MSD, S_NHS_DX],
 "date": "2026-12-01",
 "cat": "Lenfödem",
 "title": "Ayakta Lenfödem: Ayak Sırtı ve Parmaklarda Şişlik Neden Olur?",
 "ogtitle": "Ayakta lenfödem belirtileri ve Stemmer işareti",
 "desc": "Ayak sırtında ve parmaklarda geçmeyen şişlik lenfödemin erken bulgusu olabilir. Stemmer işareti nedir, ayakta lenfödem nasıl anlaşılır ve nasıl tedavi edilir?",
 "h1": "Ayakta lenfödem",
 "lead": "Bacak lenfödemi sıklıkla <strong>ayak sırtı ve ayak parmaklarından</strong> başlar. Parmakların “kutu” gibi kalınlaşması ve ikinci parmağın üstündeki derinin iki parmakla tutulup kaldırılamaması (<strong>Stemmer işareti</strong>), lenfödemi diğer ayak bileği şişliklerinden ayırmaya yardım eden önemli bir bulgudur. Ayaktaki şişlik geçmiyorsa değerlendirilmelidir.",
 "watopic": "ayakta lenfödem",
 "related": ["bacakta-lenfodem", "lenfodem-belirtileri"],
 "sections": [
  {"id": "belirti", "tag": "Belirtiler", "h2": "Ayakta lenfödem nasıl anlaşılır?", "body": [
   ("ul", ["Ayak sırtında yastık gibi kabarık, dolgun şişlik",
           "Ayak parmaklarında kalınlaşma, parmakların köşeli görünmesi",
           "Ayakkabının, özellikle akşamları dar gelmesi",
           "Parmak aralarında nem, çatlak ve mantar eğilimi",
           "İlerleyen dönemde deride kalınlaşma ve sertleşme"]),
   "Bu bulgular tek ayakta ya da iki ayakta birden görülebilir. Doğuştan veya gençlikte başlayan <a href=\"primer-lenfodem.html\">primer lenfödemde</a> ayak sırtı tutulumu özellikle belirgindir."]},

  {"id": "stemmer", "tag": "Muayene", "h2": "Stemmer işareti nedir?", "body": [
   "Hekim, ikinci ayak parmağının üstündeki deriyi baş ve işaret parmağıyla kıstırıp kaldırmaya çalışır. Normalde deri kolayca kaldırılır. Lenfödemde deri kalınlaştığı için tutulup kaldırılamaz; buna <strong>pozitif Stemmer işareti</strong> denir.",
   ("note", "Stemmer işaretinin olmaması lenfödemi tamamen dışlamaz. Erken evrede bu işaret henüz ortaya çıkmamış olabilir; tanı muayene ve ölçümle birlikte değerlendirilir.")]},

  {"id": "ayrim", "tag": "Ayrım", "h2": "Diğer ayak şişliklerinden farkı", "body": [
   ("table", ["Durum", "Ayırt ettiren özellik"],
    [["Toplardamar yetmezliği", "Şişlik ayak bileği çevresinde toplanır; ayak parmakları genellikle korunur"],
     ["Kalp, böbrek kaynaklı ödem", "Genellikle iki taraflıdır; bastırınca belirgin iz kalır, eşlik eden başka belirtiler olur"],
     ["Lipödem", "Yağ birikimi ayak bileğinde durur, ayak sırtı korunur; <a href=\"lipodem-mi-lenfodem-mi.html\">lipödem mi, lenfödem mi</a>"],
     ["Lenfödem", "Ayak sırtı ve parmaklar tutulur, Stemmer işareti sıklıkla pozitiftir"]]),
   ("note", "Bacakta tek taraflı, aniden başlayan, ağrılı şişlik pıhtı belirtisi olabilir ve acil değerlendirme gerektirir. Genel bir bakış için <a href=\"ayak-bacak-sismesi-ne-zaman-ciddi.html\">ayak ve bacak şişmesi ne zaman ciddidir</a> yazımıza bakabilirsiniz.")]},

  {"id": "tedavi", "tag": "Tedavi", "h2": "Ayakta lenfödem nasıl tedavi edilir?", "body": [
   "Ayak tutulumunda bası giysisi seçimi önemlidir; gerektiğinde parmakları da saran giysiler veya parmak bandajları kullanılır. Ayak bakımı, uygun ayakkabı ve parmak aralarının kuru tutulması enfeksiyon riskini azaltır.",
   "Kompleks dekonjestif tedaviye rağmen ilerleyen bacak lenfödeminde, uygun hastalarda <a href=\"lva-ameliyati.html\">LVA</a> ve <a href=\"lenf-nodu-transferi.html\">lenf nodu nakli</a> gibi cerrahi seçenekler değerlendirilebilir. Ayrıntılar için <a href=\"../bacakta-lenfodem.html\">bacakta lenfödem</a> sayfamıza bakabilirsiniz."]}],
 "faqs": [
  ("Ayak sırtında şişlik lenfödem mi?", "Olabilir. Ayak sırtı ve parmakları tutan, gün içinde artan ve zamanla sertleşen şişlik lenfödemi düşündürür. Kesin tanı muayene ile konur."),
  ("Stemmer işareti pozitifse ne anlama gelir?", "İkinci ayak parmağının üstündeki derinin kaldırılamaması, lenfödem lehine güçlü bir bulgudur. Negatif olması ise erken evre lenfödemi dışlamaz."),
  ("Ayakta lenfödem için hangi çorap kullanılır?", "Ayağı ve gerekirse parmakları da saran, kişiye özel ölçülen bası giysileri tercih edilir. Seçim hekim ve terapist değerlendirmesiyle yapılmalıdır."),
  ("Ayak parmaklarında lenfödem ameliyatla düzelir mi?", "Bacak lenfödeminin genel tedavisi içinde, uygun hastalarda cerrahi seçenekler değerlendirilebilir. Sonuçlar kişiden kişiye değişir ve karar muayene sonrasında verilir.")]},
]
