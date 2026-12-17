# -*- coding: utf-8 -*-
"""
Blog — Aralik/Ocak partisi, 15 yazi. Yayin: 27 Aralik 2026 – 10 Ocak 2027, gunde 1.

DUZEN (toplanti karari, 16 Aralik 2026): 5 gunluk bloklar; her blokta
lenfodem, lipodem, mikrotia, yanik, hidradenit birer yazi. Lenfodem ana odak:
her lenfodem yazisi hub sayfaya (lenfodem-lipodem-cerrahisi) baglanir.
Yanik icerikleri toplantida istenen alt konulardan secildi (doku genisletici,
sacli deri, yanik izi).

KONU SECIMI: Google otomatik tamamlama (hl=tr, gl=tr; 18 Aralik 2026) ve GSC
sorgulari (11 Kas – 10 Ara): "anotia nedir", "lipodem morarmasi", "erkeklerde
lipodem olur mu", "yanik izi gecer mi", "doku genisletici balon" vb.

KAYNAKLAR: 11 ve 18 Aralik 2026'da acilip okundu (NHS, NCI PDQ, AAD, CDC,
MedlinePlus Genetics, Queen Victoria Hospital NHS Trust bilgilendirme
brosuru). StatPearls bu donemde reCAPTCHA verdi; yalniz daha once dogrulanmis
StatPearls mikrotia kaynagi kullanildi, ona dayanan yeni sayisal iddia yok.

DIL: olculu, kurumsal; kesin sonuc vaadi, oran, fiyat yok. Mikrotia iki asama,
arada 12 ay. Ic linkler yalniz daha once yayinlanmis yazilara ve hizmet sayfalarina.
"""
from _blog_aralik import (S_NHS_LY, S_NHS_PR, S_NCI_HP, S_NHS_LIP, S_NHS_LIPO, S_AAD_HS,
                          S_MLP_CFM, UYARI)
from _blog_kasim import S_NCI, S_HS_NHS, S_MIK_SP, S_MIK_CDC, S_DER

S_NHS_BURN = ("Burns and scalds — NHS", "https://www.nhs.uk/conditions/burns-and-scalds/")
S_QVH_EXP = ("Tissue expansion — Queen Victoria Hospital NHS Foundation Trust (hasta bilgilendirme broşürü)",
             "https://www.qvh.nhs.uk/download/patient-information-leaflets/breast-tissue-expansion")

HUB = 'Lenfödemin cerrahi tedavi seçenekleri için <a href="../lenfodem-lipodem-cerrahisi.html">İzmir\'de lenfödem tedavisi ve cerrahisi</a> sayfamıza bakabilirsiniz.'

BLOG_OCAK = [

# ======================= BLOK 1: 27–31 Aralik =======================
{"slug": "lenfodemde-agirlik-kaldirmak", "sources": [S_NCI_HP, S_NHS_PR, S_NHS_LY],
 "date": "2026-12-27", "cat": "Lenfödem",
 "title": "Lenfödemde Ağırlık Kaldırmak Zararlı mı? Güvenli Egzersiz",
 "ogtitle": "Lenfödemde ağırlık kaldırmak zararlı mı?",
 "desc": "Lenfödemde ağırlık çalışması yasak değildir; kademeli ve denetimli direnç egzersizi güvenli kabul edilir. Nasıl başlanır, nelere dikkat edilir?",
 "h1": "Lenfödemde ağırlık kaldırmak zararlı mı?",
 "lead": "Lenfödemde ağırlık kaldırmak <strong>yasak değildir</strong>. Eskiden etkilenen kolun korunması için ağırlıktan tamamen kaçınılması önerilirdi; bugün ise meme kanseri sonrası lenfödemde <strong>kademeli artırılan ve denetimli</strong> direnç egzersizinin güvenli olduğu kabul edilir. Egzersiz sırasında bası giysisi kullanılması ve yükün yavaş artırılması önemlidir.",
 "watopic": "lenfödemde egzersiz",
 "related": ["lenfodem", "kolda-lenfodem"],
 "sections": [
  {"id": "bilim", "tag": "Bilimsel görüş", "h2": "Neden artık serbest?", "body": [
   "Kas kasılması lenf damarlarına pompa etkisi yaparak sıvının ilerlemesine yardım eder. Egzersizin lenfödemi kötüleştireceği yönündeki eski kaygılar yapılan çalışmalarda doğrulanmamıştır.",
   ("ul", ["Meme kanseri sonrası lenfödemde denetimli, kademeli direnç egzersizinin güvenli olduğu belirtilmektedir",
           "Denetimsiz egzersizin güvenliği hakkında yeterli veri yoktur",
           "Diğer kanser türlerinde egzersiz güvenliğine dair veri sınırlıdır"])]},
  {"id": "nasil", "tag": "Uygulama", "h2": "Nasıl başlanmalı?", "body": [
   ("steps", [("Değerlendirme", "Başlamadan önce kol veya bacak ölçümleriniz alınsın; fizyoterapistiniz uygun başlangıç yükünü belirlesin."),
              ("Bası giysisi", "Egzersiz sırasında bası kolluğu veya çorabı giyin."),
              ("Düşük yük, yavaş artış", "Çok hafif ağırlıkla başlayın; şişlikte artış yoksa yükü haftalar içinde azar azar artırın."),
              ("İzleme", "Egzersiz sonrası ağırlık hissi, gerginlik veya ölçümlerde artış olursa yükü azaltıp ekibinize danışın.")]),
   "Hareket önerileri için <a href=\"lenfodem-egzersizleri.html\">lenfödem egzersizleri</a> yazımıza bakabilirsiniz."]},
  {"id": "cerrahi", "tag": "Cerrahi", "h2": "Ameliyat olanlar ne zaman başlayabilir?", "body": [
   "LVA veya lenf nodu nakli sonrasında egzersize dönüş, yara iyileşmesi ve kontrol muayeneleri sonrasında hekiminizin önerisiyle planlanır. " + HUB,
   UYARI]}],
 "faqs": [
  ("Lenfödemli kolla spor salonuna gidebilir miyim?", "Evet; ancak program kademeli olmalı, mümkünse bir fizyoterapist eşliğinde başlanmalı ve egzersiz sırasında bası giysisi kullanılmalıdır."),
  ("Lenfödemde hangi sporlar uygundur?", "Yürüyüş, yüzme, hafif direnç egzersizleri ve esneme hareketleri genellikle uygundur. Program kişiye göre belirlenmelidir."),
  ("Ağırlık sonrası kolum şişerse ne yapmalıyım?", "Yükü azaltın, kolu yükseğe alın ve bası giysinizi kullanın. Şişlik devam ederse tedavi ekibinize başvurun."),
  ("Lenfödem riskim varsa ağırlık çalışabilir miyim?", "Lenf bezleri alınmış ve risk taşıyan hastalarda da denetimli, kademeli direnç egzersizi güvenli kabul edilmektedir.")]},

{"slug": "lipodemde-morarma", "sources": [S_NHS_LIP, S_DER],
 "date": "2026-12-28", "cat": "Lipödem",
 "title": "Lipödemde Morarma Neden Olur? Kolay Morarma ve Hassasiyet",
 "ogtitle": "Lipödemde kolay morarma neden olur?",
 "desc": "Lipödemde bacaklarda kolay morarma ve dokunmakla ağrı sık görülür. Neden olur, ne zaman başka bir nedenden şüphelenilmeli ve nasıl yönetilir?",
 "h1": "Lipödemde morarma neden olur?",
 "lead": "Lipödemde bacaklarda ve kollarda <strong>kolay morarma</strong>, dokunmakla ağrı ve ağırlık hissi sık görülen belirtilerdir. Hafif bir çarpma ya da sıkıştırma bile morluk bırakabilir. Bu bulgu, lipödemi sıradan kilo fazlalığından ayıran ipuçlarından biridir; ancak açıklanamayan yaygın morarmalarda başka nedenler de araştırılmalıdır.",
 "watopic": "lipödem belirtileri",
 "related": ["lipodem", "lipodem-belirtileri"],
 "sections": [
  {"id": "neden", "tag": "Neden", "h2": "Lipödemde morarmanın özellikleri", "body": [
   ("ul", ["Genellikle bacaklarda, kalça ve uyluklarda; bazen kollarda görülür",
           "Hafif temasla oluşur, kişi çoğu zaman nerede çarptığını hatırlamaz",
           "Dokunmakla ağrı ve hassasiyet eşlik eder",
           "Ayaklar ve eller çoğunlukla etkilenmez"]),
   "Lipödemin nedeni tam olarak bilinmemektedir; ergenlik, gebelik ve menopoz gibi hormonal dönemlerde belirtiler artabilir."]},
  {"id": "ayirim", "tag": "Dikkat", "h2": "Ne zaman başka bir neden düşünülmeli?", "body": [
   ("note", "Vücudun farklı yerlerinde açıklanamayan çok sayıda morluk, diş eti kanaması, burun kanaması veya kan sulandırıcı ilaç kullanımı varsa hekiminize başvurun; kan değerlerinizin incelenmesi gerekebilir."),
   "Bacakta aniden ortaya çıkan, kızarık, sıcak ve ağrılı şişlik ise enfeksiyon belirtisi olabilir ve beklemeden değerlendirilmelidir."]},
  {"id": "yonetim", "tag": "Yönetim", "h2": "Morarma ve ağrı nasıl azaltılır?", "body": [
   "Bası çorabı veya taytı ağrıyı azaltıp yürümeyi kolaylaştırabilir. Cildin nemlendirilmesi ve düzenli hareket destekleyicidir. Belirtileri belirgin hastalarda lenf damarlarını koruyan liposuction değerlendirilebilir.",
   "Lipödemin seyri için <a href=\"lipodem-tamamen-gecer-mi.html\">lipödem tamamen geçer mi</a> yazımıza, cerrahi için <a href=\"../lipodem-cerrahisi.html\">lipödem cerrahisi</a> sayfamıza bakabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Lipödemde morarma tehlikeli mi?", "Lipödeme bağlı kolay morarma genellikle tehlikeli değildir. Ancak açıklanamayan yaygın morarma ve kanama bulgularında başka nedenler araştırılmalıdır."),
  ("Lipödem morlukları geçer mi?", "Morluklar zamanla kaybolur, ancak lipödem devam ettiği sürece yeni morluklar oluşabilir."),
  ("Bası çorabı morarmayı artırır mı?", "Doğru ölçüde ve uygun sınıfta seçilen bası giysisi genellikle ağrı ve hassasiyeti azaltır. Rahatsızlık olursa ölçünün yeniden alınması gerekir."),
  ("Lipödem ameliyatı morarmayı azaltır mı?", "Liposuction ağrı ve hassasiyeti azaltmayı amaçlar; ameliyat sonrası ilk haftalarda ise geçici morarma beklenen bir bulgudur.")]},

{"slug": "anotia-nedir", "sources": [S_MIK_CDC, S_MLP_CFM, S_MIK_SP],
 "date": "2026-12-29", "cat": "Mikrotia",
 "title": "Anotia Nedir? Doğuştan Kulak Olmaması ve Tedavisi",
 "ogtitle": "Anotia nedir, mikrotiadan farkı ne?",
 "desc": "Anotia, dış kulağın doğuştan hiç gelişmemesidir ve mikrotianın en ileri tipidir. İşitme, kulak onarımı ve zamanlama hakkında bilinmesi gerekenler.",
 "h1": "Anotia nedir?",
 "lead": "Anotia, <strong>dış kulağın doğuştan tamamen gelişmemesidir</strong>. Mikrotianın dört tipinden en ileri olanı (tip 4) kabul edilir. Doğumda görülür; çoğu zaman tek kulağı etkiler. Tedavide önce işitme değerlendirilir, kulak onarımı ise çocuğun gelişimine göre ilerleyen yaşlarda planlanır.",
 "watopic": "anotia ve mikrotia",
 "related": ["mikrotia"],
 "sections": [
  {"id": "fark", "tag": "Tanım", "h2": "Anotia ile mikrotia arasındaki fark", "body": [
   ("table", ["Durum", "Dış kulak"],
    [["Mikrotia tip 1", "Kulak normal biçimde ama küçük"],
     ["Mikrotia tip 2–3", "Kulak yapıları kısmen gelişmiş veya yalnız küçük bir kalıntı var"],
     ["Anotia (tip 4)", "Dış kulak tamamen yok"]]),
   "Anotia ve mikrotia çoğu zaman yalnız dış kulağı etkiler; bazı çocuklarda kulak yolu dar ya da kapalıdır. Yüzün bir tarafında çene gelişimini de etkileyen <a href=\"hemifasiyal-mikrozomi-ve-mikrotia.html\">hemifasiyal mikrozomi</a> ile birlikte görülebilir."]},
  {"id": "ilk", "tag": "İlk adımlar", "h2": "Doğumdan sonra neler yapılır?", "body": [
   ("ul", ["Bebeğin işitmesi test edilir; tek taraflı işitme kaybı bile dil ve konuşma gelişimini etkileyebilir",
           "Gerekirse işitme cihazı önerilir",
           "Kulak içindeki yapıları görmek için ilerleyen dönemde tomografi planlanabilir",
           "Başka gelişim farklılıkları açısından genel muayene yapılır"]),
   "İşitme konusunda ayrıntılı bilgi için <a href=\"mikrotia-isitme-kaybi.html\">mikrotia ve işitme kaybı</a> yazımıza bakabilirsiniz."]},
  {"id": "onarim", "tag": "Onarım", "h2": "Anotiada kulak onarımı nasıl yapılır?", "body": [
   "Anotiada kulak iskeleti, çocuğun kendi kaburga kıkırdağından şekillendirilir. Kulak memesi kalıntısı olmadığı için planlama mikrotiaya göre farklılık gösterebilir. Onarım, aralarında yaklaşık 12 ay bulunan iki aşamada tamamlanır.",
   "Kaburga kıkırdağının alındığı bölge için <a href=\"mikrotia-kaburga-kikirdagi-alinan-yer.html\">kaburga kıkırdağı alınması zarar verir mi</a> yazımıza, genel süreç için <a href=\"../mikrotia-kulak-onarimi.html\">mikrotia kulak onarımı</a> sayfamıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Anotia ne sıklıkla görülür?", "Anotia ve mikrotia birlikte değerlendirildiğinde ABD verilerine göre yaklaşık 3.800 bebekten birinde görüldüğü tahmin edilmektedir."),
  ("Anotialı bebek duyar mı?", "İç kulak çoğu zaman normal gelişir. Etkilenen tarafta iletim tipi işitme kaybı sık görülür; bu nedenle doğumdan sonra işitme testi yapılır."),
  ("Anotia ameliyatı kaç yaşında yapılır?", "Zamanlama çocuğun gelişimine ve kaburga kıkırdağının yeterliliğine göre belirlenir; genellikle okul çağında planlanır."),
  ("Anotia kalıtsal mı?", "Çoğu durumda ailede tek kişide görülür ve nedeni bilinmez. Ailede benzer farklılıklar varsa genetik danışmanlık önerilir.")]},

{"slug": "doku-genisletici-balon-ile-yanik-onarimi", "sources": [S_QVH_EXP, S_NHS_BURN],
 "date": "2026-12-30", "cat": "Yanık",
 "title": "Doku Genişletici (Balon) ile Yanık İzi Onarımı Nasıl Yapılır?",
 "ogtitle": "Doku genişletici balon ile yanık onarımı",
 "desc": "Doku genişletici (balon), yanık izinin yanındaki sağlam deriyi genişleterek izin yerine benzer renk ve dokuda deri getirmeyi sağlar. Süreç, şişirme ve riskler.",
 "h1": "Doku genişletici (balon) ile yanık izi onarımı",
 "lead": "Doku genişletici, deri altına yerleştirilen ve haftalar içinde serum fizyolojik ile <strong>kademeli olarak şişirilen</strong> silikon bir balondur. Yanık izinin hemen yanındaki sağlam deri yavaşça genişletilir; ardından iz çıkarılır ve yerine bu genişletilmiş deri ilerletilir. Böylece onarım, rengi ve dokusu çevreye benzeyen deriyle yapılır.",
 "watopic": "yanık izi onarımı",
 "related": ["yanik"],
 "sections": [
  {"id": "nasil", "tag": "Süreç", "h2": "Süreç nasıl işler?", "body": [
   ("steps", [("Yerleştirme", "Balon, genel anestezi altında yanık izinin yanındaki sağlam derinin altına yerleştirilir."),
              ("Şişirme", "Yara iyileştikten sonra balon, deri altındaki bir valf aracılığıyla ince iğneyle serum fizyolojik verilerek kademeli şişirilir. Seanslar genellikle birkaç dakika sürer ve belirli aralıklarla tekrarlanır."),
              ("Bekleme", "Yeterli genişleme sağlandığında derinin yeni boyutuna alışması için bir süre beklenir."),
              ("İkinci ameliyat", "Balon çıkarılır, yanık izi alınır ve genişletilmiş deri izin yerine ilerletilerek kapatılır.")])]},
  {"id": "nerede", "tag": "Kullanım", "h2": "Hangi bölgelerde kullanılır?", "body": [
   ("ul", ["Saçlı deride yanık sonrası saçsız alanlar",
           "Yüz ve boyunda geniş yanık izleri",
           "Gövde ve uzuvlarda renk ve doku farkı belirgin izler"]),
   "Her yanık izi için uygun değildir; izin büyüklüğü, yeri ve çevresinde yeterli sağlam deri olup olmadığı değerlendirilir. Diğer seçenekler arasında deri grefti, lokal flepler ve yağ enjeksiyonu bulunur."]},
  {"id": "risk", "tag": "Riskler", "h2": "Olası sorunlar", "body": [
   ("ul", ["Şişirme sonrası bir iki gün gerginlik ve baskı hissi",
           "Balonun yabancı cisim olması nedeniyle enfeksiyon; bu durumda balonun çıkarılması gerekebilir",
           "Yara yerinde açılma; seyrek olarak balonun dışarıdan görünmesi",
           "Süreç boyunca bölgede geçici şişlik görünümü"]),
   "Yanık onarımı seçenekleri için <a href=\"../yanik-travma-onarimi.html\">yanık onarımı</a> sayfamıza bakabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Doku genişletici ağrılı mı?", "Şişirme sonrası gerginlik ve baskı hissi olur; çoğu hastada bir iki gün sürer ve basit ağrı kesicilerle kontrol edilir."),
  ("Doku genişletici ile tedavi ne kadar sürer?", "Süre bölgeye ve gereken genişlemeye göre değişir; yerleştirme ile son ameliyat arasında genellikle birkaç ay geçer."),
  ("Balon şişirme nerede yapılır?", "Şişirme ayakta tedavi olarak, muayene koşullarında yapılır."),
  ("Doku genişletici sonrası iz kalır mı?", "Her ameliyat iz bırakır; ancak amaç geniş yanık izinin yerine daha ince ve çevreyle uyumlu bir iz bırakmaktır.")]},

{"slug": "hidradenitte-antibiyotik-tedavisi", "sources": [S_HS_NHS, S_AAD_HS],
 "date": "2026-12-31", "cat": "Hidradenit",
 "title": "Köpek Memesinde Antibiyotik Ne Kadar Kullanılır?",
 "ogtitle": "Hidradenitte antibiyotik tedavisi ne kadar sürer?",
 "desc": "Hidradenitte antibiyotik iki amaçla kullanılır: kısa süreli enfeksiyon tedavisi ve aylarca süren düşük doz iltihap kontrolü. Neler bilinmeli?",
 "h1": "Köpek memesinde antibiyotik ne kadar kullanılır?",
 "lead": "Hidradenitis suppurativada (köpek memesi) antibiyotikler iki farklı amaçla kullanılır. Bakteriyel enfeksiyon kanıtlanırsa <strong>1–2 haftalık</strong> kısa bir kür verilir. Enfeksiyon yoksa düşük doz antibiyotik, iltihabı baskılamak ve yeni şişliklerin sayısını azaltmak için <strong>en az 3 ay</strong> kullanılabilir. Antibiyotik hastalığı ortadan kaldırmaz; kontrol altında tutmaya yardımcı olur.",
 "watopic": "hidradenit tedavisi",
 "related": ["hidradenit"],
 "sections": [
  {"id": "turler", "tag": "Tedavi", "h2": "Antibiyotik nasıl kullanılır?", "body": [
   ("table", ["Amaç", "Süre", "Not"],
    [["Enfeksiyon tedavisi", "1–2 hafta", "Testlerle bakteriyel enfeksiyon gösterildiğinde"],
     ["İltihap kontrolü", "En az 3 ay, düşük doz", "Yeni şişliklerin sayısını azaltmayı amaçlar"],
     ["Ağır hastalık", "Hekim planına göre", "Birden fazla antibiyotiğin birlikte kullanıldığı kombinasyonlar"]]),
   "Antibiyotikler krem şeklinde ya da ağızdan alınabilir. Antiseptik yıkama ürünleri çoğu zaman tedaviye eklenir."]},
  {"id": "sinir", "tag": "Sınırlar", "h2": "Antibiyotik neden tek başına yetmez?", "body": [
   "Hidradenit esasen bir enfeksiyon değil, kıl köklerinin tıkanmasıyla başlayan kronik bir iltihap hastalığıdır. Bu nedenle antibiyotik bırakıldığında şikâyetler tekrarlayabilir.",
   ("ul", ["Kilo verilmesi ve sigaranın bırakılması tedaviyi destekler",
           "Yetersiz yanıt durumunda biyolojik ilaçlar gündeme gelebilir",
           "Tünelleşmiş ve skarlaşmış alanlarda cerrahi tedavi değerlendirilir"]),
   "Ağır vakalarda kullanılan ilaçlar için <a href=\"kopek-memesinde-igne-tedavisi.html\">köpek memesinde iğne tedavisi</a> yazımıza bakabilirsiniz."]},
  {"id": "cerrahi", "tag": "Cerrahi", "h2": "Ne zaman cerrahi düşünülür?", "body": [
   "İlaçlarla kontrol edilemeyen, tünel ve skar oluşturmuş hastalıkta hastalıklı dokunun çıkarılması ve bölgenin onarımı uzun süreli kontrol için önemli bir seçenektir. Ayrıntılar için <a href=\"../hidradenit-onarimi.html\">hidradenit onarımı</a> sayfamıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Köpek memesi antibiyotikle geçer mi?", "Antibiyotik şikâyetleri azaltabilir, ancak hastalığı tamamen ortadan kaldırmaz. Bırakıldığında tekrarlama görülebilir."),
  ("Antibiyotiği kendi başıma bırakabilir miyim?", "Hayır. Süre ve doz hekim tarafından belirlenir; kendi başınıza bırakmayın veya değiştirmeyin."),
  ("Krem antibiyotik yeterli olur mu?", "Hafif hastalıkta krem antibiyotikler ve antiseptik yıkama yeterli olabilir; yaygın hastalıkta ağızdan tedavi gerekebilir."),
  ("Sıcak kompres işe yarar mı?", "Şişliklere ılık kompres uygulamak iltihabın boşalmasına yardımcı olabilir; bu bir destek uygulamasıdır, tedavinin yerini tutmaz.")]},

# ======================= BLOK 2: 1–5 Ocak =======================
{"slug": "bas-boyun-lenfodemi", "sources": [S_NCI_HP, S_NHS_LY, S_NHS_PR],
 "date": "2027-01-01", "cat": "Lenfödem",
 "title": "Baş ve Boyun Lenfödemi: Yüzde ve Boyunda Şişlik Neden Olur?",
 "ogtitle": "Baş ve boyun lenfödemi nedir?",
 "desc": "Baş-boyun kanseri tedavisinden sonra çene altında, boyunda veya yüzde şişlik lenfödem olabilir. İç ve dış lenfödem, belirtiler ve tedavi seçenekleri.",
 "h1": "Baş ve boyun lenfödemi",
 "lead": "Baş ve boyun kanserlerinin ameliyatı ve radyoterapisinden sonra <strong>çene altında, boyunda ve yüzde</strong> şişlik gelişebilir. Bu duruma baş-boyun lenfödemi denir. Dışarıdan görülen şişliğin yanında boğaz ve ağız içinde de ödem olabilir; bu durum yutma, ses ve konuşmada değişikliklere yol açabilir.",
 "watopic": "baş boyun lenfödemi",
 "related": ["lenfodem", "bas-boyun"],
 "sections": [
  {"id": "turler", "tag": "Türler", "h2": "İç ve dış lenfödem", "body": [
   ("table", ["Tür", "Belirtiler"],
    [["Dış lenfödem", "Çene altında, boyunda ve yüzde görülen şişlik, ağırlık hissi"],
     ["İç lenfödem", "Ağız ve boğaz içinde şişlik; yutma güçlüğü, ses değişikliği, nadiren nefes darlığı"]]),
   "Bu hastaların önemli bir kısmında iç ve dış lenfödem birlikte görülür. Ameliyat sonrası radyoterapi alınması risk etkenlerindendir."]},
  {"id": "tedavi", "tag": "Tedavi", "h2": "Nasıl tedavi edilir?", "body": [
   ("ul", ["Yüz ve boyun için uyarlanmış manuel lenf drenajı",
           "Boyun ve çene için özel bası giysileri",
           "Yutma ve ses için konuşma terapisti desteği",
           "Ağız ve diş bakımına özen",
           "Seçilmiş hastalarda çene altı bölgede fazla dokuyu azaltmaya yönelik cerrahi"]),
   ("note", "Nefes darlığı veya yutmada belirgin güçlük gelişirse beklemeden hekiminize başvurun.")]},
  {"id": "onarim", "tag": "Onarım", "h2": "Baş-boyun onarımı ile ilişkisi", "body": [
   "Baş-boyun kanseri tedavisinden sonra doku kaybı ve şekil bozukluklarının onarımı da gündeme gelebilir. Bu konuda <a href=\"../bas-boyun-cene-rekonstruksiyonu.html\">baş, boyun ve çene rekonstrüksiyonu</a> sayfamıza bakabilirsiniz. " + HUB,
   UYARI]}],
 "faqs": [
  ("Radyoterapiden sonra boynumun şişmesi normal mi?", "Tedaviden sonra geçici şişlik görülebilir; aylar içinde geçmeyen veya artan şişlik lenfödem açısından değerlendirilmelidir."),
  ("Yüzde lenfödem geçer mi?", "Lenfödem kronik bir durumdur; ancak lenf drenajı, bası ve egzersizle belirtiler çoğu zaman belirgin ölçüde azaltılabilir."),
  ("Baş-boyun lenfödemi yutmayı etkiler mi?", "İç lenfödemde ağız ve boğaz içindeki şişlik yutma güçlüğüne ve ses değişikliğine yol açabilir."),
  ("Hangi doktora gidilir?", "Kanser tedavi ekibiniz ilk adımdır; fiziksel tıp ve rehabilitasyon, konuşma terapisi ve gerektiğinde plastik cerrahi birlikte görev alır.")]},

{"slug": "lipodem-erkeklerde-olur-mu", "sources": [S_NHS_LIP, S_DER],
 "date": "2027-01-02", "cat": "Lipödem",
 "title": "Lipödem Erkeklerde Olur mu? Neden Kadınlarda Sık Görülür?",
 "ogtitle": "Lipödem erkeklerde olur mu?",
 "desc": "Lipödem neredeyse yalnızca kadınlarda görülür ve hormonal dönemlerle ilişkilidir. Erkekte bacakta yağ birikimi ve şişliğin diğer nedenleri.",
 "h1": "Lipödem erkeklerde olur mu?",
 "lead": "Lipödem <strong>neredeyse yalnızca kadınlarda</strong> görülür. Belirtilerin ergenlik, gebelik ve menopoz gibi hormonal dönemlerde başlaması ya da artması, hastalığın kadın hormonlarıyla ilişkili olduğunu düşündürmektedir. Erkeklerde çok nadirdir; bu nedenle erkekte bacaklarda yağ birikimi ve şişlik görüldüğünde önce başka nedenler araştırılır.",
 "watopic": "lipödem",
 "related": ["lipodem-nedir", "lipodem"],
 "sections": [
  {"id": "neden", "tag": "Neden", "h2": "Neden çoğunlukla kadınlarda?", "body": [
   ("ul", ["Ergenlikte başlaması",
           "Gebelikte ve menopozda belirgin artış",
           "Doğum kontrol hapı kullanımıyla ilişkili artış bildirilmesi",
           "Bazı ailelerde birden fazla kadında görülmesi"]),
   "Lipödem fazla kilodan kaynaklanmaz; normal kilodaki kadınlarda da görülür."]},
  {"id": "erkek", "tag": "Erkekler", "h2": "Erkekte bacakta yağlanma ve şişlik neden olabilir?", "body": [
   ("table", ["Olası neden", "İpucu"],
    [["Lenfödem", "Genellikle tek tarafta belirgin, ayak sırtı ve parmaklar da şişer"],
     ["Toplardamar yetmezliği", "Varis, ayak bileğinde renk değişikliği"],
     ["Hormonal durumlar", "Hekimin değerlendirmesiyle hormon tetkikleri gerekebilir"],
     ["Genel yağlanma", "Yağ dağılımı yalnız bacaklarla sınırlı değil"]]),
   "Lipödem ile lenfödemi ayırt etmek için <a href=\"lipodem-mi-lenfodem-mi.html\">lipödem mi lenfödem mi</a> yazımıza bakabilirsiniz."]},
  {"id": "tedavi", "tag": "Tedavi", "h2": "Tedavi farklı mı?", "body": [
   "Tanı konduğunda tedavi ilkeleri cinsiyetten bağımsızdır: bası tedavisi, hareket, cilt bakımı ve belirtileri belirgin hastalarda lenf damarlarını koruyan liposuction. Ayrıntılar için <a href=\"../lipodem-cerrahisi.html\">lipödem cerrahisi</a> sayfamıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Erkeklerde lipödem hiç görülmez mi?", "Çok nadir de olsa bildirilmiştir; genellikle hormonal bir durumla birlikte görülür. Tanı için ayrıntılı değerlendirme gerekir."),
  ("Lipödem genetik mi?", "Bazı ailelerde birden fazla kadında görülür; ailesel yatkınlık olabileceği düşünülmektedir."),
  ("Lipödem kilo vermekle geçer mi?", "Hayır. Lipödemli yağ dokusu diyete beklenen ölçüde yanıt vermez; kilo kontrolü yine de genel sağlık için önemlidir."),
  ("Lipödem hangi yaşta başlar?", "Çoğu zaman ergenlikte başlar; gebelik ve menopozda belirginleşebilir.")]},

{"slug": "mikrotia-kulak-yolu-kapali", "sources": [S_MIK_CDC, S_MIK_SP],
 "date": "2027-01-03", "cat": "Mikrotia",
 "title": "Mikrotiada Kulak Yolu Kapalıysa Ne Yapılır? (Atrezi)",
 "ogtitle": "Mikrotiada kulak yolu kapalı: atrezi",
 "desc": "Mikrotialı bazı çocuklarda kulak yolu dar ya da kapalıdır (atrezi). İşitme nasıl değerlendirilir, hangi seçenekler var, onarım nasıl planlanır?",
 "h1": "Mikrotiada kulak yolu kapalıysa ne yapılır?",
 "lead": "Mikrotia çoğu zaman yalnızca dış kulağın görünümünü etkiler; ancak bazı çocuklarda <strong>kulak yolu dar ya da tamamen kapalıdır</strong>. Bu durumda etkilenen tarafta iletim tipi işitme kaybı olur. Önce işitme değerlendirilir; gerekirse işitme cihazıyla dil ve konuşma gelişimi desteklenir. Kulak kepçesinin onarımı ve kulak yolu ile ilgili kararlar kulak burun boğaz ekibiyle birlikte planlanır.",
 "watopic": "mikrotia ve işitme",
 "related": ["mikrotia"],
 "sections": [
  {"id": "neden", "tag": "Durum", "h2": "Kulak yolu kapalı olunca ne olur?", "body": [
   "Ses dalgaları kulak zarına ulaşamadığı için etkilenen tarafta işitme azalır. İç kulak çoğu zaman normal geliştiği için kemik yoluyla işitme korunur.",
   ("note", "Tek taraflı işitme kaybı bile çocuğun dil, iletişim ve sosyal becerilerinin gelişimini etkileyebilir; bu nedenle işitme erken dönemde değerlendirilmelidir.")]},
  {"id": "secenek", "tag": "Seçenekler", "h2": "Hangi seçenekler var?", "body": [
   ("ul", ["Doğumdan sonra işitme testi; çocuk büyüdükçe tekrarlanan ölçümler",
           "Gerekirse kemik yolu ile çalışan işitme cihazları",
           "İç kulak yapılarını görmek için ilerleyen dönemde tomografi",
           "Uygun çocuklarda kulak yolunu açmaya yönelik cerrahi seçeneklerin kulak burun boğaz uzmanınca değerlendirilmesi"])]},
  {"id": "planlama", "tag": "Planlama", "h2": "Kulak onarımıyla birlikte nasıl planlanır?", "body": [
   "Kulak kepçesi, çocuğun kendi kaburga kıkırdağından şekillendirilen iskeletle aralarında yaklaşık 12 ay bulunan iki aşamada onarılır. Kulak yolu ile ilgili bir ameliyat düşünülüyorsa, iki ekibin sıralamayı birlikte belirlemesi önemlidir; çünkü kulak onarımında derinin ve kan dolaşımının korunması gerekir.",
   "İşitme için <a href=\"mikrotia-isitme-kaybi.html\">mikrotia ve işitme kaybı</a> yazımıza, onarım için <a href=\"../mikrotia-kulak-onarimi.html\">mikrotia kulak onarımı</a> sayfamıza bakabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Kulak yolu kapalı bebek duyar mı?", "İç kulak çoğu zaman normal olduğu için diğer kulaktan ve kemik yoluyla duyar; etkilenen tarafta işitme azalır."),
  ("Kulak yolu ameliyatla açılabilir mi?", "Bazı çocuklarda mümkündür; uygunluk tomografi ve işitme testleriyle kulak burun boğaz uzmanınca değerlendirilir."),
  ("Önce kulak mı onarılır, kulak yolu mu açılır?", "Sıralama ekipler tarafından birlikte belirlenir; kulak kepçesi onarımında derinin korunması önemlidir."),
  ("İşitme cihazı ne zaman takılır?", "Gereklilik ve zamanlama işitme testlerine göre odyoloji ve kulak burun boğaz ekibi tarafından belirlenir.")]},

{"slug": "sacli-deri-yanik-izi", "sources": [S_QVH_EXP, S_NHS_BURN],
 "date": "2027-01-04", "cat": "Yanık",
 "title": "Saçlı Derideki Yanık İzine Saç Çıkar mı? Saçsız Alan Onarımı",
 "ogtitle": "Saçlı deride yanık izi ve saçsız alan onarımı",
 "desc": "Derin yanıklar saç köklerini yok ettiği için iz bölgesinde saç çıkmaz. Doku genişletici, lokal flep ve saç ekimi gibi seçeneklerle saçsız alanın onarımı.",
 "h1": "Saçlı derideki yanık izine saç çıkar mı?",
 "lead": "Yüzeyel yanıklarda saç kökleri korunduğu için saç zamanla yeniden çıkabilir. Ancak <strong>derin yanıklar saç köklerini yok eder</strong>; iyileşen iz bölgesinde kalıcı saçsızlık kalır. Bu alanlar, çevredeki saçlı derinin <strong>doku genişletici (balon)</strong> ile genişletilmesi, lokal flepler veya uygun durumlarda saç ekimiyle onarılabilir.",
 "watopic": "saçlı deride yanık izi",
 "related": ["yanik"],
 "sections": [
  {"id": "neden", "tag": "Neden", "h2": "Neden saç çıkmaz?", "body": [
   "Saç kökleri derinin orta-derin katmanında yer alır. Yanık bu katmana ulaştığında kökler zarar görür ve iyileşen dokuda saç oluşmaz. İz dokusu ayrıca normal deriden daha ince ve hassastır."]},
  {"id": "secenek", "tag": "Seçenekler", "h2": "Saçsız alan nasıl onarılır?", "body": [
   ("table", ["Yöntem", "Ne zaman uygun?"],
    [["Doku genişletici (balon)", "Geniş saçsız alanlarda; çevredeki saçlı deri genişletilip izin yerine ilerletilir"],
     ["Lokal flep", "Daha küçük alanlarda; komşu saçlı deri döndürülerek kapatılır"],
     ["İzin çıkarılıp kapatılması", "Dar, şerit şeklindeki izlerde"],
     ["Saç ekimi", "Küçük alanlarda veya onarım sonrası ince düzeltmelerde; iz dokusunun kanlanması değerlendirilir"]]),
   "Doku genişletici sürecinin ayrıntıları için <a href=\"doku-genisletici-balon-ile-yanik-onarimi.html\">doku genişletici ile yanık onarımı</a> yazımıza bakabilirsiniz."]},
  {"id": "zaman", "tag": "Zamanlama", "h2": "Ne zaman ameliyat yapılır?", "body": [
   "Onarım genellikle yanık yarası tamamen kapanıp iz dokusu olgunlaştıktan sonra planlanır. Çocuklarda büyüme ve okul dönemi de zamanlamada dikkate alınır.",
   "Yeni ve geniş yanıklar acil olarak yanık merkezlerinde tedavi edilir. Planlı onarım seçenekleri için <a href=\"../yanik-travma-onarimi.html\">yanık onarımı</a> sayfamıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Yanık izine saç ekimi yapılır mı?", "Bazı durumlarda yapılabilir; ancak iz dokusunun kanlanması normal deriden zayıf olduğu için uygunluk muayeneyle değerlendirilir."),
  ("Saçlı deri onarımı kaç ameliyat gerektirir?", "Doku genişletici kullanıldığında genellikle en az iki ameliyat gerekir: balonun yerleştirilmesi ve izin onarımı."),
  ("Balon şişirilirken başım şişik görünür mü?", "Evet, genişletme süresince bölgede geçici bir kabarıklık olur; ikinci ameliyattan sonra ortadan kalkar."),
  ("Çocuklarda yapılabilir mi?", "Evet; zamanlama çocuğun yaşı, büyümesi ve okul dönemi dikkate alınarak planlanır.")]},

{"slug": "hidradenitte-biyolojik-ilac", "sources": [S_HS_NHS, S_AAD_HS],
 "date": "2027-01-05", "cat": "Hidradenit",
 "title": "Hidradenitte Biyolojik İlaç Nedir? Kimlere Verilir?",
 "ogtitle": "Hidradenitte biyolojik ilaç tedavisi",
 "desc": "Ağır hidradenitte adalimumab ve infliximab gibi bağışıklık sistemini düzenleyen ilaçlar kullanılabilir. Kimlere verilir, cerrahiyle ilişkisi nedir?",
 "h1": "Hidradenitte biyolojik ilaç nedir?",
 "lead": "Biyolojik ilaçlar, iltihabı yöneten bağışıklık sistemi sinyallerini hedefleyen ilaçlardır. Hidradenitis suppurativada <strong>adalimumab</strong> ve <strong>infliximab</strong> gibi ilaçlar, diğer tedavilere yanıt vermeyen ağır hastalıkta kullanılabilir. Bu ilaçlar dermatoloji uzmanı tarafından başlanır ve düzenli aralıklarla enjeksiyon veya damar yoluyla verilir.",
 "watopic": "hidradenit tedavisi",
 "related": ["hidradenit"],
 "sections": [
  {"id": "kimlere", "tag": "Uygunluk", "h2": "Kimlere verilir?", "body": [
   ("ul", ["Antibiyotik ve diğer ilaçlara yeterli yanıt vermeyen hastalar",
           "Sık tekrarlayan, yaygın ve ağrılı şişlikleri olanlar",
           "Hekimin değerlendirmesiyle enfeksiyon taraması tamamlanmış olanlar"]),
   ("note", "Bağışıklık sistemini baskılayan ilaçların enfeksiyon riski gibi yan etkileri vardır; bu nedenle tedavi uzman hekim tarafından planlanır ve izlenir.")]},
  {"id": "cerrahi", "tag": "Cerrahi", "h2": "Biyolojik ilaç ve cerrahi birlikte mi?", "body": [
   "Biyolojik ilaçlar iltihabı ve yeni şişliklerin oluşumunu azaltabilir; ancak oluşmuş tünelleri ve kalın skar dokusunu ortadan kaldırmaz. Bu nedenle ileri evrede ilaç tedavisi ile hastalıklı dokunun cerrahi olarak çıkarılması birlikte planlanabilir.",
   "Cerrahi için <a href=\"hidradenitis-suppurativa-ameliyati.html\">hidradenitis suppurativa ameliyatı</a> yazımıza ve <a href=\"../hidradenit-onarimi.html\">hidradenit onarımı</a> sayfamıza bakabilirsiniz."]},
  {"id": "yasam", "tag": "Destek", "h2": "İlaç tedavisini destekleyen adımlar", "body": [
   ("ul", ["Sigaranın bırakılması", "Fazla kilonun verilmesi", "Bol, pamuklu giysiler", "Etkilenen bölgede tıraştan kaçınma"]),
   "Beslenme için <a href=\"kopek-memesi-hastaliginda-beslenme.html\">köpek memesi hastalığında beslenme</a> yazımıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Biyolojik ilaç köpek memesini tamamen geçirir mi?", "Belirtileri belirgin ölçüde azaltabilir; ancak oluşmuş tünel ve skarlar için cerrahi gerekebilir."),
  ("Biyolojik ilaç nasıl uygulanır?", "Düzenli aralıklarla deri altına enjeksiyon veya damar yoluyla verilir; uygulama evde ya da hastanede olabilir."),
  ("Biyolojik ilaç kullanırken ameliyat olunur mu?", "Olabilir; ameliyat zamanlaması ilaç tedavisini yürüten hekimle birlikte planlanır."),
  ("Yan etkileri nelerdir?", "Bağışıklık baskılandığı için enfeksiyon riski artabilir. Tedavi öncesi taramalar ve düzenli kontroller bu nedenle yapılır.")]},

# ======================= BLOK 3: 6–10 Ocak =======================
{"slug": "lenfodemde-cilt-bakimi", "sources": [S_NHS_PR, S_NHS_LY, S_NCI],
 "date": "2027-01-06", "cat": "Lenfödem",
 "title": "Lenfödemde Cilt Bakımı: Hangi Krem, Nelere Dikkat Edilmeli?",
 "ogtitle": "Lenfödemde cilt bakımı nasıl yapılır?",
 "desc": "Lenfödemli kol veya bacakta cilt enfeksiyona yatkındır. Nemlendirme, kesik ve böcek ısırıklarından korunma, tırnak ve ayak bakımı için pratik öneriler.",
 "h1": "Lenfödemde cilt bakımı",
 "lead": "Lenfödemli bölgede biriken sıvı, cildi <strong>enfeksiyona daha yatkın</strong> hale getirir. Küçük bir kesik ya da böcek ısırığı selülite yol açabilir ve her enfeksiyon lenfödemi kötüleştirebilir. Bu yüzden cildi temiz ve nemli tutmak, yaralanmalardan korunmak ve küçük yaraları hemen temizlemek tedavinin önemli bir parçasıdır.",
 "watopic": "lenfödemde cilt bakımı",
 "related": ["lenfodem", "bacakta-lenfodem"],
 "sections": [
  {"id": "gunluk", "tag": "Günlük bakım", "h2": "Günlük cilt bakımı", "body": [
   ("ul", ["Cildi sabun yerine yumuşak, sabunsuz temizleyicilerle yıkayın ve iyice kurulayın",
           "Her gün nemlendirici kullanın; kuruluk ve çatlaklar mikrop girişine yol açar",
           "Çok sıcak banyo, sauna ve güneşlenme şişliği artırabilir",
           "Güneş koruyucu kullanın, güneş yanığından kaçının"])]},
  {"id": "korunma", "tag": "Korunma", "h2": "Yaralanmalardan korunma", "body": [
   ("ul", ["Bahçe ve ev işlerinde eldiven kullanın",
           "Böcek kovucu kullanın",
           "Tırnakları makasla değil tırnak keskisiyle kısaltın",
           "Bacakta lenfödem varsa çıplak ayakla yürümeyin, uygun ayakkabı giyin; mantar enfeksiyonuna karşı ayak bakımına özen gösterin",
           "Tıraş için elektrikli tıraş makinesi tercih edin",
           "Mümkünse etkilenen bölgeden iğne yapılmasından ve tansiyon ölçülmesinden kaçının"]),
   "Tansiyon ve iğne konusu için <a href=\"lenfodemli-koldan-tansiyon-olculur-mu.html\">lenfödemli koldan tansiyon ölçülür mü</a> yazımıza bakabilirsiniz."]},
  {"id": "enfeksiyon", "tag": "Enfeksiyon", "h2": "Ne zaman hekime başvurmalı?", "body": [
   ("note", "Kızarıklık, ısı artışı, artan ağrı ve şişlik, ateş veya titreme gelişirse beklemeden hekime başvurun. Bunlar selülit belirtisi olabilir."),
   "Enfeksiyonlar için <a href=\"erizipel-selulit-nedir.html\">erizipel ve selülit</a> yazımıza göz atabilirsiniz. Sık enfeksiyon geçiren hastalarda cerrahi seçenekler de değerlendirilebilir. " + HUB]}],
 "faqs": [
  ("Lenfödemde hangi krem kullanılmalı?", "Parfümsüz, cildi kurutmayan nemlendiriciler tercih edilir. Hekiminiz cildinize uygun bir ürün önerebilir."),
  ("Lenfödemli bacağa ağda yapılır mı?", "Cildi tahriş eden ve küçük yaralara yol açabilen yöntemlerden kaçınmak önerilir; elektrikli tıraş makinesi daha güvenlidir."),
  ("Lenfödemde manikür ve pedikür yapılır mı?", "Yapılabilir; ancak tırnak etleri kesilmemeli, aletler temiz olmalı ve lenfödem olduğunuz belirtilmelidir."),
  ("Cilt bakımı lenfödemi geçirir mi?", "Hayır, ancak enfeksiyon riskini azaltarak lenfödemin kötüleşmesini önlemeye yardımcı olur.")]},

{"slug": "lipodem-ameliyati-icin-kilo-vermek", "sources": [S_NHS_LIPO, S_NHS_LIP],
 "date": "2027-01-07", "cat": "Lipödem",
 "title": "Lipödem Ameliyatından Önce Kilo Vermek Gerekir mi?",
 "ogtitle": "Lipödem ameliyatı öncesi kilo vermek",
 "desc": "Liposuction obezite tedavisi değildir. Lipödem ameliyatı öncesi sağlıklı kiloya yaklaşmak neden önemlidir, kilo verince bacaklar neden yine incelmez?",
 "h1": "Lipödem ameliyatından önce kilo vermek gerekir mi?",
 "lead": "Liposuction <strong>obezitenin tedavisi değildir</strong>. Lipödemde ameliyat, hastalıklı yağ dokusunu azaltmayı amaçlar; ancak lipödeme eklenmiş genel bir kilo fazlalığı varsa ameliyat öncesinde sağlıklı kiloya yaklaşmak hem güvenliği artırır hem de sonucu daha anlamlı kılar. Kilo verildiğinde bacakların yine orantısız kalması ise lipödemin tipik bir özelliğidir.",
 "watopic": "lipödem ameliyatı",
 "related": ["lipodem", "lipodem-diyeti"],
 "sections": [
  {"id": "neden", "tag": "Neden", "h2": "Neden önemli?", "body": [
   ("ul", ["Ameliyat ve anestezi riskleri fazla kiloyla artar",
           "Ameliyattan sonra kilo alındığında kalan dokuda yeniden artış olabilir",
           "Kilo verildikten sonra lipödeme ait dokunun sınırları daha net değerlendirilir",
           "Liposuction, yaşam düzeni değişikliklerinin yetersiz kaldığı durumlar için uygundur"])]},
  {"id": "fark", "tag": "Ayrım", "h2": "Kilo verdim ama bacaklarım incelmedi", "body": [
   "Lipödemli yağ dokusu diyet ve egzersize beklenen ölçüde yanıt vermez. Bu nedenle kilo veren hastalarda üst gövde incelirken bacaklar geniş kalabilir; bu durum lipödem tanısını destekleyen bir bulgudur.",
   "Beslenme için <a href=\"../lipodem-diyeti.html\">lipödem diyeti</a> sayfamıza, orantısızlık için <a href=\"zayifliyorum-bacaklarim-incelmiyor.html\">zayıflıyorum ama bacaklarım incelmiyor</a> yazımıza bakabilirsiniz."]},
  {"id": "plan", "tag": "Planlama", "h2": "Ameliyat planı nasıl yapılır?", "body": [
   "Muayenede vücut ağırlığı, lipödemin evresi, ağrı ve hareket kısıtlılığı birlikte değerlendirilir. Gerekirse ameliyat öncesinde beslenme ve egzersiz programı önerilir. Ayrıntılar için <a href=\"lipodem-liposuction-estetik-liposuctiondan-farki.html\">lipödem liposuction'ı estetik liposuction'dan farklı mı</a> yazımıza ve <a href=\"../lipodem-cerrahisi.html\">lipödem cerrahisi</a> sayfamıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Lipödem ameliyatı için kilo sınırı var mı?", "Kişiye göre değerlendirilir; genel sağlık durumu, ameliyat riski ve beklenen fayda birlikte ele alınır."),
  ("Liposuction ile kilo verilir mi?", "Liposuction bir kilo verme yöntemi değildir; lipödemde hastalıklı yağ dokusunu azaltmayı amaçlar."),
  ("Ameliyattan sonra kilo alırsam ne olur?", "Kalan yağ dokusunda artış olabilir; bu nedenle ameliyat sonrası sağlıklı kilonun korunması önerilir."),
  ("Lipödemde hangi diyet önerilir?", "Kanıtlanmış özel bir diyet yoktur; dengeli ve sürdürülebilir beslenme önerilir.")]},

{"slug": "mikrotia-iki-kulakta-olur-mu", "sources": [S_MIK_CDC, S_MLP_CFM, S_MIK_SP],
 "date": "2027-01-08", "cat": "Mikrotia",
 "title": "Mikrotia İki Kulakta Olur mu? Çift Taraflı Mikrotia",
 "ogtitle": "Mikrotia iki kulakta olur mu?",
 "desc": "Mikrotia çoğunlukla tek kulakta görülür; daha az sıklıkla iki kulak etkilenir. Çift taraflı mikrotiada işitme, eşlik eden durumlar ve onarım planı.",
 "h1": "Mikrotia iki kulakta olur mu?",
 "lead": "Mikrotia bir ya da iki kulağı etkileyebilir; ancak çocukların çoğunda <strong>yalnızca bir kulak</strong> etkilenir. İki kulağın birlikte etkilendiği çift taraflı mikrotiada işitme önceliklidir: dil ve konuşma gelişimini korumak için işitme desteği erken dönemde planlanır. Kulak onarımları ise ayrı ameliyatlarda yapılır.",
 "watopic": "mikrotia",
 "related": ["mikrotia"],
 "sections": [
  {"id": "isitme", "tag": "İşitme", "h2": "Çift taraflı mikrotiada işitme", "body": [
   "Her iki kulak yolu dar veya kapalıysa çocuk her iki taraftan iletim tipi işitme kaybı yaşar. Bu durumda kemik yolu ile çalışan işitme cihazları erken dönemde gündeme gelir.",
   ("note", "İşitme desteğinin gecikmesi dil ve konuşma gelişimini etkileyebilir; çift taraflı mikrotialı bebeklerde işitme değerlendirmesi ilk aylarda yapılmalıdır.")]},
  {"id": "eslik", "tag": "Değerlendirme", "h2": "Eşlik eden durumlar", "body": [
   "İki kulağın birlikte etkilenmesi, mikrotianın bir sendromun parçası olabileceğini düşündürebilir. Yüz asimetrisi, çene gelişimi, böbrek, kalp veya omurga farklılıkları açısından değerlendirme ve gerekirse genetik danışmanlık önerilir.",
   "Ayrıntılar için <a href=\"mikrotia-kalitsal-mi.html\">mikrotia kalıtsal mı</a> ve <a href=\"hemifasiyal-mikrozomi-ve-mikrotia.html\">hemifasiyal mikrozomi</a> yazılarımıza bakabilirsiniz."]},
  {"id": "onarim", "tag": "Onarım", "h2": "İki kulak nasıl onarılır?", "body": [
   "Her kulak, çocuğun kendi kaburga kıkırdağından hazırlanan iskeletle ve aralarında yaklaşık 12 ay bulunan iki aşamada onarılır. İki taraf aynı anda değil, ayrı ameliyatlarda planlanır; her biri için kıkırdak alınması gerekir.",
   "Kıkırdak alınan bölge için <a href=\"mikrotia-kaburga-kikirdagi-alinan-yer.html\">kaburga kıkırdağı alınması zarar verir mi</a> yazımıza, genel süreç için <a href=\"../mikrotia-kulak-onarimi.html\">mikrotia kulak onarımı</a> sayfamıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Mikrotia daha çok tek kulakta mı görülür?", "Tek taraflı mikrotia, çift taraflı mikrotiadan daha sık görülür."),
  ("Çift taraflı mikrotialı çocuk konuşmayı öğrenir mi?", "Uygun işitme desteği erken sağlandığında çocukların büyük kısmı dil ve konuşma becerilerini geliştirebilir."),
  ("İki kulak aynı ameliyatta onarılır mı?", "Genellikle hayır; her kulak ayrı ameliyatlarda ve kendi iki aşamalı planıyla onarılır."),
  ("Çift taraflı mikrotia sendrom mu demektir?", "Her zaman değil; ancak eşlik eden durumlar açısından değerlendirme önerilir.")]},

{"slug": "yanik-izi-gecer-mi", "sources": [S_NHS_BURN, S_QVH_EXP],
 "date": "2027-01-09", "cat": "Yanık",
 "title": "Yanık İzi Geçer mi? Ne Zaman Ameliyat Gerekir?",
 "ogtitle": "Yanık izi geçer mi, ne zaman ameliyat gerekir?",
 "desc": "Yüzeyel yanıklar çoğu zaman iz bırakmadan iyileşir; derin yanık izleri ise kalıcıdır ama zamanla yumuşar. İz bakımı, kontraktür ve cerrahi seçenekler.",
 "h1": "Yanık izi geçer mi?",
 "lead": "Küçük ve yüzeyel yanıklar genellikle yaklaşık <strong>iki hafta</strong> içinde iyileşir ve çoğu zaman belirgin iz bırakmaz. Derin yanıkların izi ise kalıcıdır; ancak iz ilk aylarda kırmızı ve kabarık olup zamanla yumuşar, solar. İz hareketi kısıtlıyorsa (çekinti/kontraktür) ya da belirgin şekil bozukluğu bırakıyorsa cerrahi onarım gündeme gelir.",
 "watopic": "yanık izi",
 "related": ["yanik"],
 "sections": [
  {"id": "ilk", "tag": "İlk yardım", "h2": "İz kalmaması için ilk adım: doğru ilk yardım", "body": [
   ("steps", [("Soğutma", "Yanığı mümkün olan en kısa sürede 20 dakika boyunca serin akan su altında tutun."),
              ("Takıları çıkarın", "Yanık bölgesine yakın giysi ve takıları çıkarın; yapışmış olanları çekmeyin."),
              ("Örtün", "Soğuduktan sonra streç film ile sarmadan üzerini örtün."),
              ("Yapmayın", "Krem, yağ, tereyağı sürmeyin; su toplamış kabarcıkları patlatmayın.")]),
   ("note", "Geniş veya derin yanıklarda, yüz ve genital bölge yanıklarında, kimyasal ve elektrik yanıklarında beklemeden acil servise başvurun.")]},
  {"id": "iz", "tag": "İz bakımı", "h2": "İz zamanla nasıl değişir?", "body": [
   ("ul", ["İz ilk aylarda kırmızı, hafif kabarık ve kaşıntılı olabilir",
           "Yara tamamen kapandıktan sonra parfümsüz nemlendiriciyle masaj ve güneşten korunma izin olgunlaşmasına yardımcı olur",
           "İzin yumuşayıp solması iki yıla kadar sürebilir",
           "Bazı kişilerde kalın, kaşıntılı (hipertrofik) veya sınırlarını aşan (keloid) iz gelişebilir"])]},
  {"id": "cerrahi", "tag": "Cerrahi", "h2": "Ne zaman ameliyat gerekir?", "body": [
   ("table", ["Durum", "Olası yaklaşım"],
    [["Eklem hareketini kısıtlayan çekinti", "Z-plasti, deri grefti veya flep ile çekintinin açılması"],
     ["Geniş, renk ve doku farkı belirgin iz", "Doku genişletici ile çevre derinin kullanılması"],
     ["Saçlı deride saçsız alan", "Doku genişletici, lokal flep"],
     ["Çökük veya ince iz", "Yağ enjeksiyonu ile destek"]]),
   "Doku genişletici için <a href=\"doku-genisletici-balon-ile-yanik-onarimi.html\">doku genişletici ile yanık onarımı</a> yazımıza, tüm seçenekler için <a href=\"../yanik-travma-onarimi.html\">yanık onarımı</a> sayfamıza bakabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Yanık izi kremi izi geçirir mi?", "Nemlendirme ve masaj izin yumuşamasına yardımcı olabilir; ancak derin yanık izini tamamen ortadan kaldırmaz."),
  ("Yanık izi ameliyatı ne zaman yapılır?", "Genellikle yara kapanıp iz olgunlaştıktan sonra planlanır; hareketi kısıtlayan çekintilerde daha erken müdahale gerekebilir."),
  ("Yanık izi güneşte koyulaşır mı?", "Evet, yeni izler güneşte koyulaşabilir; yüksek korumalı güneş koruyucu kullanılması önerilir."),
  ("Su toplayan yanık iz bırakır mı?", "Yüzeyel yanıklarda su toplaması sık görülür ve çoğu iz bırakmadan iyileşir; kabarcıkları patlatmayın.")]},

{"slug": "hidradenit-ve-crohn", "sources": [S_HS_NHS, S_AAD_HS],
 "date": "2027-01-10", "cat": "Hidradenit",
 "title": "Hidradenit ve Crohn Hastalığı Arasında İlişki Var mı?",
 "ogtitle": "Hidradenit ve Crohn hastalığı ilişkisi",
 "desc": "Hidradenit nadiren Crohn hastalığıyla birlikte görülebilir; özellikle kasık ve makat çevresindeki tutulumda. Hangi belirtiler değerlendirme gerektirir?",
 "h1": "Hidradenit ve Crohn hastalığı arasında ilişki var mı?",
 "lead": "Hidradenitis suppurativa nadir durumlarda <strong>Crohn hastalığı</strong> ile birlikte görülebilir. Bu birliktelik özellikle hastalık kasık ve makat çevresinde yerleştiğinde akla gelir. Crohn, sindirim sisteminde iltihaba yol açan uzun süreli bir hastalıktır; her iki durumda da bağışıklık sisteminin iltihap yanıtı rol oynar.",
 "watopic": "hidradenit",
 "related": ["hidradenit"],
 "sections": [
  {"id": "belirti", "tag": "Belirtiler", "h2": "Hangi belirtiler değerlendirme gerektirir?", "body": [
   ("ul", ["Uzun süren ishal, kanlı dışkı",
           "Karın ağrısı ve kramplar",
           "Açıklanamayan kilo kaybı ve halsizlik",
           "Makat çevresinde tekrarlayan apse veya akıntılı yollar"]),
   ("note", "Bu belirtiler varsa gastroenteroloji değerlendirmesi önerilir. Makat çevresindeki akıntılı yollar hidradenit, Crohn veya anal fistülden kaynaklanabilir; ayırım tedavi planı için önemlidir.")]},
  {"id": "tedavi", "tag": "Tedavi", "h2": "Tedavi nasıl etkilenir?", "body": [
   "İki hastalık birlikte olduğunda tedavi, dermatoloji ve gastroenteroloji ekiplerince birlikte planlanır. Bazı biyolojik ilaçlar her iki hastalıkta da kullanılmaktadır.",
   "Biyolojik ilaçlar için <a href=\"hidradenitte-biyolojik-ilac.html\">hidradenitte biyolojik ilaç</a> yazımıza bakabilirsiniz."]},
  {"id": "cerrahi", "tag": "Cerrahi", "h2": "Cerrahi planlamada önemi", "body": [
   "Kasık ve makat çevresindeki hidradenit için cerrahi planlanırken eşlik eden bir bağırsak hastalığının dışlanması ya da kontrol altında olması önemlidir. Benzer görünen durumlar için <a href=\"kopek-memesi-ve-kil-donmesi.html\">köpek memesi ile kıl dönmesi</a> yazımıza, cerrahi tedavi için <a href=\"../hidradenit-onarimi.html\">hidradenit onarımı</a> sayfamıza göz atabilirsiniz.",
   UYARI]}],
 "faqs": [
  ("Hidradenit olan herkeste Crohn olur mu?", "Hayır. Birliktelik nadirdir; ancak bağırsak belirtileri varsa değerlendirme yapılmalıdır."),
  ("Crohn hastasıyım, koltuk altımda şişlikler var. Bağlantılı mı?", "Olabilir; hidradenit ve Crohn birlikte görülebilir. Dermatoloji değerlendirmesi önerilir."),
  ("Hidradenit bulaşıcı mı?", "Hayır. Hidradenit bulaşıcı değildir ve kişisel hijyen eksikliğinden kaynaklanmaz."),
  ("Hangi doktora gidilmeli?", "Cilt bulguları için dermatoloji, bağırsak belirtileri için gastroenteroloji, cerrahi tedavi için genel cerrahi veya plastik cerrahi değerlendirmesi uygundur.")]},
]
