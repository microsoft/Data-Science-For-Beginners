# Veri Etiğine Giriş

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Veri Bilimi Etiği - _Görsel not: [@nitya](https://twitter.com/nitya)_ |

---

Hepimiz verileştirilmiş bir dünyada yaşayan veri vatandaşlarıyız.

Veri pazar yerleri, kuruluşların veri kümelerini takas etmesine olanak tanır. **Uygulama Geliştiricileri**, olarak, veriye dayalı içgörüleri ve algoritma tabanlı otomasyonu kullanıcı deneyimlerine entegre edebiliriz; ancak verilerin mevcut olması, kullanım izni, kalitesi veya amaca uygunluğu olduğu anlamına gelmez. Algoritmaların büyük ölçekte kullanılması durumunda ortaya çıkabilecek olası zararları da dikkate almalıyız.

için **Veri Bilimcileri**, kişisel ve davranışsal verilerden oluşan büyük koleksiyonlar, ayrıntılı profilleme yapılmasını mümkün kılar. Bu profiller, insanlar bunun nasıl gerçekleştiğini anlamadan kararları etkileyebilir. Bu durum; gizlilik, özerklik, bilgilendirilmiş rıza ve verilerin toplanmasının gerçekten gerekli olup olmadığı konusunda sorular doğurur. Buradaki ilkeler, dünya genelindeki veri hacmine ilişkin belirli bir tahmine bağlı değildir.

Veri etiği, _gerekli koruyucu çerçevelerdir_ ve olası zararları ve istenmeyen sonuçları en aza indirmemize yardımcı olur. Aşağıdaki 2020 Gartner görseli, sektörün bu konulara gösterdiği ilgiye dair tarihsel bir örnektir; güncel bir tahmin değildir.

![Gartner'ın Yapay Zekâ için Hype Cycle'ı - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

Bu derste, veri etiğinin büyüleyici alanını; temel kavramlardan ve zorluklardan vaka çalışmalarına ve yönetişim gibi uygulamalı yapay zekâ kavramlarına kadar inceleyeceğiz. Bunlar, veri ve yapay zekâyla çalışan ekiplerde ve kuruluşlarda bir etik kültürü oluşturmaya yardımcı olur.




## Öğrenme hedefleri ve ön koşullar

Etkilenen kişileri belirlemek, etik kaygıları hukuki tespitlerden ayırmak ve pratik koruma önlemleri önermek için 01. dersteki veri bilimi sürecinden yararlanın. Programlama veya hesap gerekmez. Tarihsel örnekler ilkeleri açıklar; güncel hukuki tavsiye niteliğinde değildir.

## [Ders öncesi sınav](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Temel Tanımlar

Temel terminolojiyi anlayarak başlayalım.

“Etik” sözcüğü, [Yunanca “ethikos” sözcüğünden](https://en.wikipedia.org/wiki/Ethics) (ve onun kökü olan “ethos”tan) gelir; _karakter veya ahlaki doğa_. 

**Etik,** toplumdaki davranışlarımızı yöneten ortak değerler ve ahlaki ilkelerle ilgilidir. Etik, yasalara değil,
“doğru ve yanlış” konusunda yaygın biçimde kabul gören normlara dayanır. Bununla birlikte, etik değerlendirmeler uyumu teşvik eden kurumsal yönetişim girişimlerini ve devlet düzenlemelerini etkileyebilir.

**Veri Etiği,** etiğin [yeni bir dalıdır](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) ve “veriler, algoritmalar ve bunlarla ilişkili _uygulamalarla ilgili ahlaki sorunları inceler ve değerlendirir”._". Burada, **"veri"** üretme, kaydetme, düzenleme, işleme, yayma, paylaşma ve kullanmayla ilgili eylemlere odaklanır; **"algoritmalar"** yapay zekâya, aracılara, makine öğrenmesine ve robotlara odaklanır; **"uygulamalar"** ise sorumlu yenilik, programlama, bilgisayar korsanlığı ve etik kuralları gibi konulara odaklanır.

**Uygulamalı Etik,** ahlaki değerlendirmelerin [pratikte uygulanmasıdır](https://en.wikipedia.org/wiki/Applied_ethics). Etik sorunları _gerçek dünyadaki eylemler, ürünler ve süreçler içinde_, inceleme, ardından bunları etik değerlerimizle uyumlu tutmak için düzeltici önlemler alma sürecidir.

**Etik Kültür,** uygulamalı etiği [_işleyişe geçirmeyi_ ifade eder](https://hbr.org/2019/05/how-to-design-an-ethical-organization) ve etik ilkelerimizin ve uygulamalarımızın kuruluşun tamamında tutarlı ve ölçeklenebilir biçimde benimsenmesini sağlamayı amaçlar. Başarılı etik kültürleri, kuruluş genelinde geçerli etik ilkeler tanımlar, uyum için anlamlı teşvikler sağlar ve kuruluşun her düzeyinde arzu edilen davranışları teşvik edip yaygınlaştırarak etik normları pekiştirir.


## Etik Kavramları

Bu bölümde, **ortak değerler** (ilkeler) ve **etik zorluklar** (sorunlar) gibi veri etiği kavramlarını ele alacak ve **vaka çalışmalarını** inceleyerek bu kavramları gerçek dünya bağlamlarında anlamanıza yardımcı olacağız.

### 1. Etik İlkeler

Her veri etiği stratejisi, _etik ilkeleri_ tanımlamakla başlar: Bunlar, veri ve yapay zekâ projelerimizde kabul edilebilir davranışları açıklayan ve uyumlu eylemlere yön veren “ortak değerlerdir”. Bu ilkeleri birey veya ekip düzeyinde tanımlayabilirsiniz. Ancak çoğu büyük kuruluş, bunları kurumsal düzeyde belirlenen ve tüm ekiplerde tutarlı biçimde uygulanan bir _etik yapay zekâ_ misyon beyanında veya çerçevesinde ortaya koyar.

**Örnek:** Microsoft'un [Sorumlu Yapay Zekâ](https://www.microsoft.com/en-us/ai/responsible-ai) misyon beyanı şöyledir: _"İnsanları ön planda tutan etik ilkeler doğrultusunda yapay zekânın ilerlemesine bağlıyız"_ - aşağıdaki çerçevede 6 etik ilke belirlenmiştir:

![Microsoft'ta Sorumlu Yapay Zekâ](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Bu ilkeleri kısaca inceleyelim. _Şeffaflık_ ve _hesap verebilirlik_ diğer ilkelerin üzerine inşa edildiği temel değerlerdir; bu nedenle buradan başlayalım:

* [**Hesap verebilirlik,**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) uygulayıcıları _sorumlu kılar_ ve veri ve yapay zekâ faaliyetlerinin bu etik ilkelere uygun olmasını gerektirir.
* [**Şeffaflık,**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) veri ve yapay zekâ eylemlerinin kullanıcılar için _anlaşılır_ (ve yorumlanabilir) olmasını sağlar; kararların ne olduğunu ve neden alındığını açıklar.
* [**Adalet,**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) yapay zekânın _herkese_ adil davranmasını sağlamaya, veri ve sistemlerdeki sistemik veya örtük sosyo-teknik önyargıları ele almaya odaklanır.
* [**Güvenilirlik ve Emniyet,**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) yapay zekânın tanımlanan değerlere _tutarlı biçimde_ uygun davranmasını sağlayarak olası zararları veya istenmeyen sonuçları en aza indirir.
* [**Gizlilik ve Güvenlik,**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) veri kökenini anlamayı ve kullanıcılara _veri gizliliği ile ilgili korumalar_ sunmayı kapsar.
* [**Kapsayıcılık,**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) yapay zekâ çözümlerini bilinçli biçimde tasarlamayı ve bunları _geniş bir yelpazedeki insan gereksinimlerine_ ve yeteneklerine uyarlamayı kapsar.

> 🚨 Veri etiği misyon beyanınızın ne olabileceğini düşünün. Diğer kuruluşların etik yapay zekâ çerçevelerini inceleyin. İşte şu kuruluşlardan örnekler: [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles)ve [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Hangi ortak değerleri paylaşıyorlar? Bu ilkeler, faaliyet gösterdikleri yapay zekâ ürünü veya sektörüyle nasıl bağlantılı?

### 2. Etik Zorluklar

Etik ilkeleri tanımladıktan sonraki adım, veri ve yapay zekâ eylemlerimizin bu ortak değerlerle uyumlu olup olmadığını değerlendirmektir. Eylemlerinizi iki kategoride düşünün: _veri toplama_ ve _algoritma tasarımı_. 

Veri toplama eylemleri muhtemelen **kişisel verileri** veya kişiyi tanımlayabilir bilgileri ((PII)) yaşayan ve kimliği belirlenebilir kişiler hakkında içerecektir. Buna, [kişisel olmayan çeşitli veri öğeleri](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) de dahildir; bu veriler _bir araya geldiklerinde_ bir kişiyi tanımlar. Etik zorluklar; _veri gizliliğiyle_, _veri sahipliğiyle_, ve _bilgilendirilmiş rıza_ ve _fikri mülkiyet hakları_ gibi kullanıcılarla ilgili konularla bağlantılı olabilir.

Algoritma tasarımında, **veri kümeleri**, toplanıp düzenlenir, ardından bunlar gerçek dünya bağlamlarında sonuçları tahmin eden veya kararları otomatikleştiren **veri modellerini** eğitmek ve devreye almak için kullanılır. Etik zorluklar; _veri kümesi önyargısı_, _veri kalitesi_ sorunları, _adaletsizlik_ ve _yanlış temsilden_ kaynaklanabilir; bunların bazıları algoritmalardaki sistemik sorunlardır.

Her iki durumda da etik zorluklar, eylemlerimizin ortak değerlerimizle çatışabileceği alanları gösterir. Bu kaygıları saptamak, azaltmak, en aza indirmek veya ortadan kaldırmak için eylemlerimize ilişkin ahlaki “evet/hayır” soruları sormalı ve gerektiğinde düzeltici önlemler almalıyız. Bazı etik zorluklara ve bunların ortaya çıkardığı ahlaki sorulara bakalım:


#### 2.1 Veri Sahipliği

Veri toplama, genellikle veri öznelerinin kimliğini belirleyebilecek kişisel verileri içerir. [Veri sahipliği,](https://permission.io/blog/data-ownership) verilerin oluşturulması, işlenmesi ve yayılmasıyla ilgili _denetim_ ve [_kullanıcı haklarıyla_](https://permission.io/blog/data-ownership) ilgilidir. 

Sormamız gereken ahlaki sorular şunlardır: 

 * Verilerin sahibi kim? (kullanıcı mı, kuruluş mu)
 * Veri öznelerinin hangi hakları var? (ör. erişim, silme, taşınabilirlik)
 * Kuruluşların hangi hakları var? (ör. kötü niyetli kullanıcı yorumlarını düzeltme)

#### 2.2 Bilgilendirilmiş Rıza

[Bilgilendirilmiş rıza,](https://legaldictionary.net/informed-consent/) kullanıcıların bir eylemi kabul etmesini ifade eder; (örneğin veri toplanmasını,) ilgili gerçekleri, _tam olarak anlayarak_ kabul etmelerini. Bu gerçekler, amaç, olası riskler ve alternatifleri içerir. 

Burada ele alınabilecek sorular şunlardır:

 * Kullanıcı, (veri öznesi,) verilerin toplanması ve kullanılması için izin verdi mi?
 * Kullanıcı, verilerin hangi amaçla toplandığını anladı mı?
 * Kullanıcı, katılımının olası risklerini anladı mı?

#### 2.3 Fikri Mülkiyet

[Fikri mülkiyet,](https://en.wikipedia.org/wiki/Intellectual_property) insanların girişimleri sonucunda ortaya çıkan ve _ekonomik değeri olabilecek_ maddi olmayan yaratımları ifade eder. 

Burada ele alınabilecek sorular şunlardır:

 * Toplanan verilerin kullanıcı veya işletme açısından ekonomik değeri var mı?
 * Kullanıcının **burada** fikri mülkiyet hakkı var mı?
 * Kuruluşun **burada** fikri mülkiyet hakkı var mı?
 * Bu haklar varsa onları nasıl koruyoruz?

#### 2.4 Veri Gizliliği

[Veri gizliliği](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) veya bilgi gizliliği, kişiyi tanımlayabilir bilgiler söz konusu olduğunda kullanıcı gizliliğinin korunmasını ve kullanıcı kimliğinin güvence altına alınmasını ifade eder. 

Burada ele alınabilecek sorular şunlardır:

 * Kullanıcıların (kişisel) verileri saldırılara ve sızıntılara karşı güvende mi?
 * Kullanıcıların verilerine yalnızca yetkili kullanıcılar ve bağlamlar erişebiliyor mu?
 * Veriler paylaşıldığında veya yayımlandığında kullanıcıların anonimliği korunuyor mu?
 * Bu veri kümesi başka bilgilerle ilişkilendirilerek birinin kimliği yeniden belirlenebilir mi?


#### 2.5 Unutulma Hakkı

“ [Unutulma Hakkı](https://en.wikipedia.org/wiki/Right_to_be_forgotten) ” veya [Silme Hakkı](https://www.gdpreu.org/right-to-be-forgotten/) kullanıcılara ek kişisel veri koruması sağlar. Özellikle kullanıcılara, belirli koşullar altında kişisel verilerinin internet aramalarından ve başka konumlardan silinmesini veya kaldırılmasını talep etme hakkı verir; _bu sayede_ geçmişteki eylemlerinin aleyhlerine kullanılmadığı yeni bir çevrimiçi başlangıç yapabilirler.

Burada ele alınabilecek sorular şunlardır:

 * Sistem, veri öznelerinin silme talep etmesine izin veriyor mu?
 * Kullanıcının rızasını geri çekmesi, otomatik silme işlemini tetiklemeli mi?
 * Veriler rıza olmadan veya yasa dışı yollarla mı toplandı?
 * Veri gizliliğine ilişkin devlet düzenlemelerine uyuyor muyuz?


#### 2.6 Veri Kümesi Önyargısı

Veri kümesi veya [Toplama Önyargısı,](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) algoritma geliştirme için verilerin _temsil gücü olmayan_ bir alt kümesinin seçilmesiyle ilgilidir; bu da farklı gruplar için sonuçlarda olası adaletsizlik yaratır. Önyargı türleri arasında seçim veya örnekleme önyargısı, gönüllü önyargısı ve ölçüm aracı önyargısı bulunur. 

Burada ele alınabilecek sorular şunlardır:

 * Temsil gücü olan bir veri öznesi grubu oluşturduk mu?
 * Topladığımız veya düzenlediğimiz veri kümesini çeşitli önyargılar açısından test ettik mi?
 * Tespit edilen önyargıları azaltabilir veya ortadan kaldırabilir miyiz?

#### 2.7 Veri Kalitesi

[Veri Kalitesi,](https://lakefs.io/data-quality-testing/) algoritmalarımızı geliştirmek için kullanılan düzenlenmiş veri kümesinin geçerliliğini inceler; özelliklerin ve kayıtların, yapay zekâ amacımız için gereken doğruluk ve tutarlılık düzeyini karşılayıp karşılamadığını denetler.

Burada ele alınabilecek sorular şunlardır:

 * Kullanım senaryomuz için geçerli _özellikleri_ yakaladık mı?
 * Veriler farklı veri kaynaklarında _tutarlı biçimde_ mi toplandı?
 * Veri kümesi, çeşitli koşullar veya senaryolar için _eksiksiz_ mi?
 * Bilgiler gerçekliği yansıtacak şekilde _doğru_ biçimde mi kaydedildi?

#### 2.8 Algoritmik Adalet

[Algoritmik Adalet,](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) algoritma tasarımının veri öznelerinin belirli alt gruplarına sistematik olarak ayrımcılık yapıp yapmadığını inceler; bu da [olası zararlara](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) yol açabilir: _kaynak tahsisi_ (söz konusu olduğunda, kaynaklar bu gruba verilmeyebilir veya bu gruptan esirgenebilir;) ve _hizmet kalitesi_ (söz konusu olduğunda, yapay zekâ bazı alt gruplar için diğerlerine kıyasla daha az doğru olabilir.). 

Burada ele alınabilecek sorular şunlardır:

 * Model doğruluğunu farklı alt gruplar ve koşullar için değerlendirdik mi?
 * Sistemi olası zararlar açısından titizlikle inceledik mi (ör. kalıp yargılar)?
 * Belirlenen zararları azaltmak için verileri gözden geçirebilir veya modelleri yeniden eğitebilir miyiz?

Daha fazla bilgi edinmek için [Yapay Zekâ Adaleti kontrol listeleri](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) gibi kaynakları inceleyin.

#### 2.9 Yanlış Temsil

[Verilerin Yanlış Temsili,](https://www.sciencedirect.com/topics/computer-science/misrepresentation) istenen bir anlatıyı desteklemek için dürüstçe raporlanan verilerden elde edilen içgörüleri yanıltıcı biçimde aktarıp aktarmadığımızı sorgulamayı ifade eder. 

Burada ele alınabilecek sorular şunlardır:

 * Eksik veya hatalı veri mi raporluyoruz?
 * Verileri yanıltıcı sonuçlara yöneltecek şekilde mi görselleştiriyoruz?
 * Sonuçları manipüle etmek için seçici istatistik teknikleri mi kullanıyoruz?
 * Farklı bir sonuca varılmasını sağlayabilecek alternatif açıklamalar var mı?

#### 2.10 Özgür Seçim

“ [Özgür Seçim Yanılsaması,](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) sistemlerdeki “seçim mimarileri”, insanlara seçenekler ve denetim sunuyormuş gibi görünürken karar verme algoritmalarıyla onları tercih edilen bir sonuca yönelttiğinde ortaya çıkar. Bu [karanlık tasarım örüntüleri](https://www.darkpatterns.org/) kullanıcılara toplumsal ve ekonomik zarar verebilir. Kullanıcı kararları davranış profillerini etkilediğinden, bu eylemler gelecekteki seçimleri yönlendirerek zararların etkisini artırabilir veya genişletebilir.

Burada ele alınabilecek sorular şunlardır:

 * Kullanıcı bu seçimi yapmanın sonuçlarını anladı mı?
 * Kullanıcı (alternatif) seçeneklerin ve her birinin artı ve eksilerinin farkında mıydı?
 * Kullanıcı daha sonra otomatikleştirilmiş veya etkilenmiş bir seçimi geri alabilir mi?

### 3. Vaka Çalışmaları

Bu etik zorlukları gerçek dünya bağlamında ele almak için, bu tür etik ihlalleri göz ardı edildiğinde bireyler ve toplum üzerindeki olası zararları ve sonuçları vurgulayan vaka çalışmalarına bakmak faydalıdır. 

İşte birkaç örnek:

| Etik Zorluk | Vaka Çalışması  | 
|--- |--- |
| **Bilgilendirilmiş Onam** | 1972 - [Tuskegee Frengi Araştırması](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) Araştırmaya katılan Afrikalı Amerikalı erkeklere ücretsiz tıbbi bakım sözü verilmişti _ancak yanıltılmışlardı_ araştırmacılar deneklere teşhislerini veya tedavi seçeneklerinin mevcut olduğunu bildirmemişti. Çok sayıda denek öldü; eşleri veya çocukları da etkilendi. Araştırma 40 yıl sürdü. | 
| **Veri Gizliliği** |  2007 - [Netflix veri ödülü](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) araştırmacılara _50 bin müşterinin 10 milyon anonimleştirilmiş film puanını_ öneri algoritmalarını geliştirmeye yardımcı olmak için sağladı. Ancak araştırmacılar anonimleştirilmiş verileri, _harici veri kümelerindeki_ (ör. IMDb yorumlarındaki) kişiyi tanımlayabilecek verilerle eşleştirebildi ve böylece bazı Netflix abonelerinin kimliğini fiilen ortaya çıkardı.|
| **Veri Toplama Yanlılığı**  | 2013 - Boston Şehri [Street Bump uygulamasını geliştirdi](https://www.boston.gov/transportation/street-bump), vatandaşların çukurları bildirmesine olanak tanıyan bu uygulama şehre yol sorunlarını bulup çözmek için daha iyi veriler sağlıyordu. Ancak, [düşük gelir grubundaki kişilerin otomobil ve telefonlara erişimi daha kısıtlıydı](https://hbr.org/2013/04/the-hidden-biases-in-big-data), bu nedenle yollarındaki sorunlar uygulamada görünmez kalıyordu. Geliştiriciler akademisyenlerle birlikte çalışarak _eşit erişim ve dijital uçurum_ sorunlarını adalet adına ele aldı. |
| **Algoritmik Adalet** | 2018 - [Gender Shades araştırması](http://gendershades.org/overview.html) ticari sınıflandırıcılarda değerlendirilen cilt tonu ve ikili cinsiyet grupları arasındaki hata oranı farklılıklarını ölçtü. 2019'da Apple Card hakkında yapılan ayrı şikâyetler adalet konusunda kaygılar doğurdu; [New York düzenleyicisinin 2021](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) incelemesi ise **hukuka aykırı ayrımcılığa dair kanıt** bulmadı, ancak şeffaflık ve müşteri hizmetleriyle ilgili eksiklikler belirledi. Bir iddia, ölçülen bir eşitsizlik ve hukuki bir tespiti birbirinden ayırın. |
| **Verilerin Yanlış Sunulması** | 2020 - [Georgia Halk Sağlığı Departmanı COVID-19 grafiklerini yayımladı](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) ve x eksenindeki kronolojik olmayan sıralama, doğrulanmış vaka eğilimleri hakkında vatandaşları yanıltıyor gibi görünüyordu. Bu, görselleştirme hileleriyle yanlış sunuma örnek teşkil eder. |
| **Özgür Seçim Yanılsaması** | 2020 - Öğrenme uygulaması [ABCmouse ödeme yaptı $FTC'nin şikâyetini sonuçlandırmak için 10 milyon dolar](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) ; şikâyette, ebeveynlerin iptal edemedikleri abonelikler için ödeme yapmaya mecbur bırakıldıkları belirtiliyordu. Bu, kullanıcıların potansiyel olarak zararlı seçimlere yönlendirildiği tercih mimarilerindeki karanlık tasarımlara örnektir. |
| **Veri Gizliliği ve Kullanıcı Hakları** | 2021'de yayımlanan ve [530 milyondan fazla kullanıcının Facebook verilerinin açığa çıktığını bildiren haberler](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) bildirim ve şeffaflık hakkında sorular doğurdu. Bu olay, ayrı bir [2019 $FTC'nin 5 milyar dolarlık gizlilik uzlaşmasının](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook)nedeni değildi. Belgelenmiş olayları, hukuki tespitleri ve kendi etik değerlendirmenizi birbirinden ayırın. |

Daha fazla vaka çalışmasını incelemek ister misiniz? Şu kaynaklara göz atın:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - farklı sektörlerden etik ikilemler. 
* [Veri Bilimi Etiği dersi](https://www.coursera.org/learn/data-science-ethics#syllabus) - dönüm noktası niteliğindeki vaka çalışmaları ele alınıyor.
* [İşlerin ters gittiği örnekler](https://deon.drivendata.org/examples/) - örneklerle Deon kontrol listesi

> 🚨 Gördüğünüz vaka çalışmalarını düşünün: Hayatınızda benzer bir etik zorlukla karşılaştınız mı veya bundan etkilendiniz mi? Bu bölümde ele aldığımız etik zorluklardan birini örnekleyen başka en az bir vaka çalışması düşünebilir misiniz?

## Uygulamalı Etik

Etik kavramlarını, zorlukları ve gerçek dünya bağlamındaki vaka çalışmalarını ele aldık. Peki projelerimizde etik ilkeleri ve uygulamaları _hayata_ geçirmeye nasıl başlarız? Daha iyi yönetişim için bu uygulamaları nasıl _işler hale_ getiririz? Gerçek dünyadan bazı çözümleri inceleyelim: 

### 1. Meslek Kuralları

Meslek kuralları, kuruluşların üyelerini etik ilkelerini ve misyon bildirilerini desteklemeye "teşvik etmesi" için bir seçenektir. Kurallar, profesyonel davranışa yönelik _ahlaki yönergelerdir_ ve çalışanların ya da üyelerin kuruluşlarının ilkeleriyle uyumlu kararlar almasına yardımcı olur. Ancak bunların başarısı üyelerin gönüllü uyumuna bağlıdır; yine de birçok kuruluş üyelerin uyumunu teşvik etmek için ek ödüller ve yaptırımlar sunar.

Örnekler:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Etik Kuralları
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Davranış Kuralları (2013'te oluşturuldu)
 * [ACM Etik ve Mesleki Davranış Kuralları](https://www.acm.org/code-of-ethics) (1993'ten beri)

> 🚨 Profesyonel bir mühendislik veya veri bilimi kuruluşuna üye misiniz? Profesyonel etik kuralları tanımlayıp tanımlamadıklarını görmek için sitelerini inceleyin. Bu, etik ilkeleri hakkında ne söylüyor? Üyeleri kurallara uymaya nasıl "teşvik ediyorlar"?

### 2. Etik Kontrol Listeleri

Meslek kuralları uygulayıcıların uyması gereken _etik davranışı_ tanımlasa da, bu kuralların [bilinen sınırlamaları vardır](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) ve özellikle büyük ölçekli projelerde uygulanmaları güçtür. Bunun yerine birçok veri bilimi uzmanı [kontrol listelerini savunur](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md); bunlar **ilkeleri uygulamalara bağlayabilir** ve bunu daha belirli, uygulanabilir yollarla yapabilir. 

Kontrol listeleri soruları "evet/hayır" görevlerine dönüştürür; böylece bu görevler işler hale getirilebilir ve standart ürün yayımlama süreçlerinin parçası olarak izlenebilir. 

Örnekler:

 * [Deon](https://deon.drivendata.org/) - kolay entegrasyon için bir komut satırı aracıyla birlikte sunulan ve [sektör önerilerinden](https://deon.drivendata.org/#checklist-citations) oluşturulmuş, genel amaçlı bir veri etiği kontrol listesi.
 * [Gizlilik Denetimi Kontrol Listesi](https://cyber.harvard.edu/ecommerce/privacyaudit.html) - hukuki ve toplumsal riskler açısından bilgi işleme uygulamalarına yönelik genel rehberlik sunar.
 * [Yapay Zekâ Adaleti Kontrol Listesi](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) - adalet kontrollerinin yapay zekâ geliştirme döngülerine benimsenmesini ve entegre edilmesini desteklemek üzere yapay zekâ uygulayıcıları tarafından oluşturulmuştur.
 * [Veri ve yapay zekâ etiğine ilişkin 22 soru](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) - tasarım, uygulama ve kurumsal bağlamlardaki etik sorunları ilk aşamada incelemek üzere yapılandırılmış, daha açık uçlu bir çerçeve.

### 3. Etik Düzenlemeler

Etik, ortak değerleri tanımlamak ve doğru olanı yapmaktır _gönüllü olarak_. **Uyum** ise _yasaya uymakla_ ve yasanın tanımlandığı durumlarla ilgilidir. **Yönetişim** kuruluşların etik ilkeleri uygulamak ve yürürlükteki yasalara uymak için işleyişlerini düzenleme biçimlerinin tümünü kapsar.

Günümüzde kuruluşlarda yönetişim iki biçimde görülür. İlk olarak, **etik yapay zekâ** ilkelerini tanımlamak ve kuruluşun yapay zekâyla ilgili tüm projelerinde bu ilkelerin benimsenmesini uygulamaya koyacak yöntemler oluşturmakla ilgilidir. İkinci olarak, kuruluşun faaliyet gösterdiği bölgelerde hükümetlerin zorunlu kıldığı tüm **veri koruma düzenlemelerine** uymakla ilgilidir.

Veri koruma ve gizlilik düzenlemelerine örnekler:

 * `1974`, [ABD Gizlilik Yasası](https://www.justice.gov/opcl/privacy-act-1974) kişisel bilgilerin _federal hükümet tarafından._ toplanmasını, kullanılmasını ve açıklanmasını düzenler.
 * `1996`, [ABD Sağlık Sigortası Taşınabilirliği ve Sorumluluğu Yasası (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) kişisel sağlık verilerini korur.
 * `1998`, [ABD Çocukların Çevrimiçi Gizliliğini Koruma Yasası (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) 13 yaşın altındaki çocukların verilerinin gizliliğini korur.
 * `2018`, [Genel Veri Koruma Tüzüğü (GDPR)](https://gdpr-info.eu/) kullanıcı hakları ile veri koruması ve gizliliği sağlar.
 * `2018`, [California Tüketici Gizliliği Yasası (CCPA)](https://www.oag.ca.gov/privacy/ccpa) tüketicilere verileri üzerinde daha fazla _hak_ tanır; bu veriler (kişisel) verilerdir.
 * `2021`, Çin'in [Kişisel Bilgilerin Korunması Yasası](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) kabul edildi ve 1 Kasım 2021'de yürürlüğe girdi. Bu, tarihsel bir dönüm noktasıdır; günümüzdeki tüm yükümlülüklerin özeti değildir. Yetki alanınız ve tarih itibarıyla geçerli olan yasayı ve düzenleyici kurumun rehberliğini kontrol edin.

> 🚨 Avrupa Birliği'nin tanımladığı GDPR, yani (Genel Veri Koruma Tüzüğü) günümüzde veri gizliliği alanındaki en etkili düzenlemelerden biri olmaya devam ediyor. Bu düzenlemenin vatandaşların dijital gizliliğini ve kişisel verilerini korumak için [8 kullanıcı hakkı](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) tanımladığını biliyor muydunuz? Bunların neler olduğunu ve neden önemli olduklarını öğrenin.


### 4. Etik Kültürü

Arada hâlâ elle tutulamayan bir uçurum bulunduğunu unutmayın: _uyum_ ("yasanın lafzını" karşılayacak kadarını yapmak) ile [sistemik sorunları](https://www.coursera.org/learn/data-science-ethics/home/week/4) (kurumsallaşma, bilgi asimetrisi ve dağıtımsal adaletsizlik gibi sorunları ele almak) yapay zekânın bir silaha dönüştürülmesini hızlandırabilir. 

İkincisi, [etik kültürleri tanımlamaya yönelik işbirlikçi yaklaşımlar](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) gerektirir; bu yaklaşımlar duygusal bağlar ve tutarlı, ortak değerler oluşturur _kuruluşlar_ genelinde. Bu da sektörde daha fazla [resmî veri etiği kültürüne](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) ihtiyaç duyulduğu anlamına gelir; böylece _herkes_ etik kaygıları süreç başında dile getirmek için [Andon ipini çekebilir](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (ve) etik değerlendirmelerini _ör. işe alımda_ (yapmayı) yapay zekâ projelerinde ekip oluşturmanın temel ölçütlerinden biri haline getirebilir.

---

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Gözden Geçirme ve Bireysel Çalışma 

Dersler ve kitaplar temel etik kavramlarını ve zorluklarını anlamaya yardımcı olurken, vaka çalışmaları ve araçlar gerçek dünya bağlamında uygulamalı etik pratiklerine yardımcı olur. Başlamak için birkaç kaynak:

* [Yeni Başlayanlar için Makine Öğrenmesi](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) - Microsoft'tan Adalet üzerine ders.
* [Sorumlu Yapay Zekâ İlkeleri](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) - Microsoft Learn'den ücretsiz öğrenme programı.
* [Etik ve Veri Bilimi](https://resources.oreilly.com/examples/0636920203964) - O'Reilly e-kitabı (M. Loukides, H. Mason ve diğerleri)
* [Veri Bilimi Etiği](https://www.coursera.org/learn/data-science-ethics#syllabus) - Michigan Üniversitesi'nden çevrimiçi ders.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - Texas Üniversitesi'nden vaka çalışmaları.

## Ödev

[Bir Veri Etiği Vaka Çalışması Yazın](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->