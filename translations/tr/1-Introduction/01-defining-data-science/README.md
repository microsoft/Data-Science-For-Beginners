# Veri Bilimini Tanımlamak

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Veri Bilimini Tanımlamak - _Görsel not hazırlayan: [@nitya](https://twitter.com/nitya)_               |

---

[![Veri Bilimini Tanımlamak Videosu](../../../../translated_images/tr/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Ders öncesi testi](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Veri Nedir?

Günlük yaşamımızda sürekli verilerle çevriliyiz. Şu anda okuduğunuz metin veridir. Akıllı telefonunuzdaki arkadaşlarınızın telefon numaraları listesi de saatinizde gösterilen güncel saat de veridir. İnsanlar olarak paramızı sayarken veya arkadaşlarımıza mektup yazarken doğal olarak verilerle çalışırız.

Ancak bilgisayarların ortaya çıkmasıyla veri çok daha önemli hale geldi. Bilgisayarların temel görevi hesaplamalar yapmaktır, ancak çalışmak için verilere ihtiyaç duyarlar. Bu nedenle bilgisayarların verileri nasıl sakladığını ve işlediğini anlamamız gerekir.

İnternetin ortaya çıkmasıyla bilgisayarların veri işleme araçları olarak rolü arttı. Düşünürseniz, artık bilgisayarları gerçek hesaplamalardan çok veri işleme ve iletişim için kullanıyoruz. Bir arkadaşımıza e-posta yazdığımızda veya internette bilgi aradığımızda aslında veri oluşturuyor, saklıyor, aktarıyor ve işliyoruz.
> Bilgisayarları en son ne zaman gerçekten bir hesaplama yapmak için kullandığınızı hatırlıyor musunuz? 

## Veri Bilimi Nedir?

Şu kaynakta: [Wikipedia](https://en.wikipedia.org/wiki/Data_science), **Veri Bilimi** şöyle tanımlanır: *yapılandırılmış ve yapılandırılmamış verilerden bilgi ve içgörü çıkarmak için bilimsel yöntemler kullanan ve verilerden elde edilen bilgi ile eyleme dönüştürülebilir içgörüleri çok çeşitli uygulama alanlarında kullanan bilimsel bir alan*. 

Bu tanım, veri biliminin şu önemli yönlerini vurgular:

* Veri biliminin temel amacı, verilerden **bilgi çıkarmak** başka bir deyişle, verileri **anlamak** gizli ilişkileri bulmak ve bir **model oluşturmaktır**.
* Veri bilimi olasılık ve istatistik gibi **bilimsel yöntemler**, kullanır. Aslında *veri bilimi* terimi ilk ortaya atıldığında bazıları bunun istatistik için yeni ve gösterişli bir addan ibaret olduğunu savunmuştur. Günümüzde ise alanın çok daha geniş olduğu ortaya çıkmıştır.    
* Elde edilen bilgi, **eyleme dönüştürülebilir içgörüler**, yani gerçek iş durumlarında uygulayabileceğiniz pratik içgörüler üretmek için kullanılmalıdır.
* Hem **yapılandırılmış** hem de **yapılandırılmamış** verilerle çalışabilmeliyiz. Kursun ilerleyen bölümlerinde farklı veri türlerini yeniden ele alacağız.
* **Uygulama alanı** önemli bir kavramdır ve veri bilimcilerin finans, tıp veya pazarlama gibi problem alanlarında genellikle en azından bir miktar uzmanlığa sahip olması gerekir.

> Veri biliminin bir diğer önemli yönü, verilerin bilgisayarlarla nasıl toplanabileceğini, saklanabileceğini ve işlenebileceğini incelemesidir. İstatistik bize matematiksel temeller sunarken veri bilimi, verilerden gerçek içgörüler elde etmek için matematiksel kavramları uygular.

Veri bilimine bakmanın yollardan biri (bu yaklaşım [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) ile ilişkilendirilir; veri bilimini ayrı bir bilim paradigması olarak görmektir:

* **Ampirik**, çoğunlukla gözlemlere ve deney sonuçlarına dayanır
* **Teorik**, mevcut bilimsel bilgilerden yeni kavramlar ortaya çıkar
* **Hesaplamalı**, hesaplamalı deneylere dayanarak yeni ilkeler keşfederiz
* **Veri Odaklı**, verilerdeki ilişkileri ve örüntüleri keşfetmeye dayanır  

## İlgili Diğer Alanlar

Veri her yerde bulunduğundan, veri biliminin kendisi de birçok disiplinle kesişen geniş bir alandır.

<dl>
<dt>Veritabanları</dt>
<dd>
Kritik bir husus <b>verilerin nasıl depolanacağıdır</b> yani daha hızlı işlemeye olanak tanıyacak şekilde nasıl yapılandırılacağıdır. Yapılandırılmış ve yapılandırılmamış verileri depolayan farklı veritabanı türleri vardır; bunları <a href="../../2-Working-With-Data/README.md">dersimizde ele alacağız</a>.
</dd>
<dt>Büyük Veri</dt>
<dd>
Çoğu zaman, görece basit bir yapıya sahip çok büyük miktarda veriyi depolamamız ve işlememiz gerekir. Bu verileri bir bilgisayar kümesinde dağıtık biçimde depolamak ve verimli bir şekilde işlemek için özel yaklaşımlar ve araçlar vardır.
</dd>
<dt>Makine Öğrenimi</dt>
<dd>
Verileri anlamanın bir yolu <b>bir model oluşturmaktır</b> ; böylece model istenen bir sonucu tahmin edebilir. Verilerden model geliştirmeye <b>makine öğrenimi</b>denir. Bu konuda daha fazla bilgi edinmek için <a href="https://aka.ms/ml-beginners">Yeni Başlayanlar İçin Makine Öğrenimi</a> Müfredatımıza göz atabilirsiniz.
</dd>
<dt>Yapay Zekâ</dt>
<dd>
Yapay zekâ (YZ) akıl yürütme, algılama ve dil işleme gibi görevleri yerine getiren sistemler geliştirir. Bazı yaklaşımlar öğrenilmiş modeller kullanırken, diğerleri açık kurallardan yararlanır. Makine öğrenimi, yapay zekânın bir alanıdır. Bu sistemler metinlerden veya görüntülerden yapılandırılmış bilgiler çıkarmaya yardımcı olabilir, ancak tahminleri insana benzer bir anlayışa sahip olduklarını göstermez.
</dd>
<dt>Görselleştirme</dt>
<dd>
İnsanlar için çok büyük miktarda veriyi anlamak zordur; ancak bu verileri kullanarak yararlı görselleştirmeler oluşturduğumuzda verileri daha iyi anlayabilir ve bazı sonuçlara varabiliriz. Bu nedenle, bilgileri görselleştirmenin birçok yolunu bilmek önemlidir; bunları dersimizin <a href="../../3-Data-Visualization/README.md">3. Bölüm</a> 'ünde ele alacağız. İlgili alanlar arasında <b>infografikler</b>ve <b>genel olarak İnsan-Bilgisayar Etkileşimi</b> de bulunur. 
</dd>
</dl>

## Veri Türleri

Daha önce de belirttiğimiz gibi, veriler her yerde bulunur. Şu iki tür arasında ayrım yapmak yararlıdır: **yapılandırılmış** ve **yapılandırılmamış** temsil biçimleri. Yapılandırılmış veriler, genellikle bir tablo veya tablo koleksiyonu biçiminde, tanımlanmış bir şemayı izler. Düzyazı veya görsel gibi yapılandırılmamış içerikler doğrudan tablo biçiminde bir şemayı izlemez. **Yarı yapılandırılmış** veriler, mutlaka tek bir sabit tablo düzenini paylaşmaksızın adlandırılmış alanlar veya etiketler gibi özelliklerden yararlanır. Bir dosya bu temsil biçimlerinden herhangi birini içerebilir.

| Yapılandırılmış                                                                   | Yarı yapılandırılmış                                                                                | Yapılandırılmamış                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Telefon numaralarıyla birlikte kişi listesi                                      | Bağlantılar içeren Wikipedia sayfaları                                                                     | Encyclopedia Britannica metni        |
| Son 20 yılda her dakika bir binanın tüm odalarındaki sıcaklık | Yazarları, yayın tarihi ve özetiyle birlikte JSON biçiminde bilimsel makale koleksiyonu | Kurumsal belgelerin bulunduğu dosya paylaşımı     |
| Bir binaya saat başına giren ziyaretçi sayısı                              | İnternet sayfaları                                                                                 | İzin alınarak kullanılan görseller             |

## Veri Nereden Elde Edilir?

Çok sayıda olası veri kaynağı vardır ve bunların tümünü listelemek imkânsızdır! Bununla birlikte, veri elde edebileceğiniz yaygın kaynaklardan bazılarını sayalım:

* **Yapılandırılmış**
  - **Nesnelerin İnterneti** (IoT), sıcaklık veya basınç sensörleri gibi farklı sensörlerden gelen veriler de dahil olmak üzere, pek çok yararlı veri sağlar. Örneğin, bir ofis binasına IoT sensörleri yerleştirilmişse maliyetleri en aza indirmek için ısıtma ve aydınlatmayı otomatik olarak kontrol edebiliriz. 
  - **Anketler** kullanıcılardan satın alma işleminden sonra veya bir web sitesini ziyaret ettikten sonra doldurmalarını istediğimiz.
  - **Davranış analizi** örneğin, bir kullanıcının bir sitede ne kadar ilerlediğini ve siteden ayrılmasının tipik nedeninin ne olduğunu anlamamıza yardımcı olabilir.
* **Yapılandırılmamış**
  - **Metinler** zengin bir içgörü kaynağı olabilir; örneğin genel bir **duygu puanı**, veya anahtar sözcükleri ve anlamsal anlamı çıkarma.
  - **Görüntüler** veya **Videolar**. Bir güvenlik kamerasından alınan video, yoldaki trafiği tahmin etmek ve insanları olası trafik sıkışıklıkları hakkında bilgilendirmek için kullanılabilir.
* **Yarı yapılandırılmış**
  - Web sunucusu **günlükleri**, JSON kayıtları gibi, farklı sayfalara yapılan isteklerin sayısını belirlemeye yardımcı olabilir. Tek başına bir istek zaman damgası, bir kişinin bir sayfayı ne kadar süreyle okuduğunu göstermez.
  - **Sosyal ağ kayıtları** bağlantıları ve etkileşimleri açıklayabilir. Bir kişinin kişiliğini veya niyetlerini ortaya koymazlar. Kişisel verileri yalnızca uygun bir amaç ve izin dahilinde toplayıp analiz edin.

Olası farklı veri kaynaklarını bilerek, durumu daha iyi anlamak ve iş süreçlerini iyileştirmek için veri bilimi tekniklerinin uygulanabileceği farklı senaryolar düşünebilirsiniz. 

## Verilerle Neler Yapabilirsiniz?

Veri biliminde, verinin yolculuğunun şu adımlarına odaklanırız:

<dl>
<dt>1) Veri Toplama</dt>
<dd>
İlk adım verileri toplamaktır. Bu, çoğu durumda web uygulamasından veritabanına veri aktarılması gibi basit bir süreç olsa da bazen özel teknikler kullanmamız gerekir. Örneğin IoT sensörlerinden gelen veriler çok fazla olabilir ve daha fazla işleme geçmeden önce tüm verileri toplamak için IoT Hub gibi tamponlama uç noktalarını kullanmak iyi bir uygulamadır.
</dd>
<dt>2) Veri Depolama</dt>
<dd>
Verileri depolamak, özellikle büyük veriden söz ediyorsak zorlayıcı olabilir. Verilerin nasıl depolanacağına karar verirken, gelecekte verileri nasıl sorgulamak isteyeceğinizi öngörmek mantıklıdır. Veriler çeşitli şekillerde depolanabilir:
<ul>
<li>İlişkisel veritabanı, tablolardan oluşan bir koleksiyonu depolar ve bu tabloları sorgulamak için SQL adlı özel bir dil kullanır. Tablolar genellikle şema adı verilen farklı gruplar halinde düzenlenir. Çoğu durumda verileri, şemaya uyacak şekilde özgün biçiminden dönüştürmemiz gerekir.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> sistemleri belgeleri, anahtar-değer çiftlerini, grafikleri veya başka modelleri depolayabilir. Örneğin Azure Cosmos DB for NoSQL, JSON belgelerini depolar ve SQL benzeri sorguları destekler. Şema doğrulama, birleştirmeler ve ilişki kısıtlamaları ürüne göre değişir; esnek bir şema, verileri doğrulama gereksinimini ortadan kaldırmaz.</li>
<li>Bir <a href="https://en.wikipedia.org/wiki/Data_lake">veri gölü</a> yapılandırılmış, yarı yapılandırılmış ve yapılandırılmamış verileri özgün ya da işlenmiş biçimlerinde barındırabilir. Büyük koleksiyonlar dağıtık işleme gerektirebilir. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>örneğin, veri gölünde sıklıkla depolanan yapılandırılmış tablo verileri için sütun odaklı bir biçimdir.</li>
</ul>
</dd>
<dt>3) Veri İşleme</dt>
<dd>
Bu, veri yolculuğunun en heyecan verici kısmıdır; verilerin özgün biçimlerinden görselleştirme/model eğitimi için kullanılabilecek bir biçime dönüştürülmesini içerir. Metin veya görsel gibi yapılandırılmamış verilerle çalışırken, verilerden <b>özellikleri</b> çıkarmak ve böylece verileri yapılandırılmış biçime dönüştürmek için bazı yapay zekâ tekniklerini kullanmamız gerekebilir.
</dd>
<dt>4) Görselleştirme / İnsan İçgörüleri</dt>
<dd>
Verileri anlamak için çoğu zaman onları görselleştirmemiz gerekir. Farklı görselleştirmeler örüntüleri, boşlukları veya şaşırtıcı değerleri ortaya çıkarabilir. İstatistiksel teknikler hipotezleri değerlendirmeye ve ilişkileri nicelendirmeye yardımcı olur; ancak gözlemlenen bir korelasyon, nedenselliği kanıtlamaz.
</dd>
<dt>5) Tahmine Dayalı Model Eğitimi</dt>
<dd>
Veri biliminin nihai amacı verilere dayanarak karar verebilmek olduğundan, <a href="http://github.com/microsoft/ml-for-beginners">Makine Öğrenimi</a> tekniklerini kullanarak tahmine dayalı bir model oluşturmak isteyebiliriz. Daha sonra benzer yapılara sahip yeni veri kümeleriyle tahminler yapmak için bu modeli kullanabiliriz.
</dd>
</dl>

Elbette gerçek verilere bağlı olarak bazı adımlar eksik olabilir (örneğin veriler zaten veritabanında bulunduğunda veya model eğitimine ihtiyacımız olmadığında)ya da bazı adımlar birkaç kez tekrarlanabilir (veri işleme gibi).

## Dijitalleştirme ve Dijital Dönüşüm

Son on yılda birçok işletme, iş kararları alırken verinin önemini anlamaya başladı. Veri bilimi ilkelerini bir işletmenin yönetimine uygulamak için öncelikle veri toplamak, yani iş süreçlerini dijital biçime dönüştürmek gerekir. Bu işleme şu ad verilir: **dijitalleştirme**.  Kararlara yön vermek için bu verilere veri bilimi tekniklerinin uygulanması, üretkenlikte önemli artışlara yol açabilir (hatta iş modelinde yön değişikliğine bile yol açabilir)bu sürece şu ad verilir: **dijital dönüşüm**.

Bir örnek ele alalım. Bir veri bilimi kursumuz olduğunu varsayalım (bu kurs gibi) bu kursu öğrencilere çevrim içi olarak sunuyor ve iyileştirmek için veri bilimini kullanmak istiyoruz. Bunu nasıl yapabiliriz?

"Neler dijitalleştirilebilir?" diye sorarak başlayabiliriz. En basit yol, her öğrencinin her modülü tamamlaması için geçen süreyi ölçmek ve her modülün sonunda çoktan seçmeli bir test yaparak edinilen bilgiyi ölçmek olabilir. Tüm öğrencilerin tamamlama sürelerinin ortalamasını alarak hangi modüllerin öğrenciler için en çok zorluğa neden olduğunu bulabilir ve bunları basitleştirmek için çalışabiliriz.

> Modüllerin uzunlukları farklı olabileceğinden bu yaklaşımın ideal olmadığını savunabilirsiniz. Süreyi modülün uzunluğuna bölmek muhtemelen daha adil olacaktır (karakter sayısı cinsinden)ve bunun yerine bu değerleri karşılaştırmak daha uygun olacaktır.

Çoktan seçmeli testlerin sonuçlarını analiz etmeye başladığımızda, öğrencilerin hangi kavramları anlamakta zorlandığını belirlemeye çalışabilir ve içeriği iyileştirmek için bu bilgileri kullanabiliriz. Bunu yapmak için testleri, her soru belirli bir kavrama veya bilgi parçasına karşılık gelecek şekilde tasarlamamız gerekir.

Uygun şekilde toplanabildiği durumlarda cihaz türü veya sessiz bir çalışma alanına erişim gibi öğrenme koşulları arasında tamamlama örüntülerini de karşılaştırabiliriz. Tamamlama süresi tek başına yeterliliği ölçmez: önceki deneyim, erişilebilirlik, kesintiler ve bağlantı sorunları bu süreyi etkileyebilir. Kursu değiştirmeden önce ölçümleri, öğrenenlerden gönüllü olarak alınan geri bildirimlerle birlikte değerlendirin; öğrenenleri yaşlarına veya başka bir demografik kategorilerine göre dışlamayın.

## Öğrenme hedefleri ve ön koşullar

Veri bilimi sürecini açıklayacak, bir gözlemi gerekçelendirilmiş bir sonuçtan ayırt edecek ve bir metin örneğini edinimden görselleştirmeye kadar izleyeceksiniz. Önceden istatistik bilgisi gerekmez; isteğe bağlı not defteri için temel Python bilgisi yardımcı olur. Kök [kurulum kılavuzu](../../INSTALLATION.md).

Veri toplamadan önce bir amaç, izinler ve saklama süresi belirleyin. Yararlı bir analiz, net bir görselleştirme veya kararla sona erebilir; tahmine dayalı bir model eğitmek her zaman gerekli değildir.

## 🚀 Meydan Okuma

### Kurulum ve beklenen sonuç

Kök [kurulum kılavuzunu takip edin](../../INSTALLATION.md) ve not defteri çekirdeğinizi seçmeden önce gereksinimlerini yükleyin. Her not defterini kendi dizininden çalıştırın. Varsayılan olarak canlı Wikipedia erişimi gerekir; not defteri, çevrimdışı olduğunuzda kaydedilmiş bir HTML makalesini `WIKIPEDIA_HTML` ile nasıl sağlayacağınızı açıklar. Erişilemeyen bir makale, boş ama başarılı bir analiz değil, engellenmiş bir edinim adımıdır.

Not defteri, altında boş olmayan makale metni, anahtar kelime puanları, bir çubuk grafik ve bir kelime bulutu üretir `outputs` (veya `COURSE_OUTPUT_DIR`). İzlenen çizimin üzerine hiçbir zaman yazmaz. [referans not defteri](solution/notebook.ipynb) Makine Öğrenimini analiz eder; sıralamalar alınan makaleye bağlıdır. En az üç ifadeyi karşılaştırın ve bir anahtar kelime puanının neden bilimsel bir sonuç olmadığını açıklayın.

Bu meydan okumada, metinleri inceleyerek Veri Bilimi alanıyla ilgili kavramları bulmaya çalışacağız. Veri Bilimi hakkındaki bir Wikipedia makalesini indirip metni işleyecek, ardından aşağıdaki gibi bir kelime bulutu oluşturacağız:

![Veri Bilimi için Kelime Bulutu](../../../../translated_images/tr/ds_wordcloud.664a7c07dca57de0.webp)

Kodu incelemek için [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') adresini ziyaret edin. Ayrıca kodu çalıştırarak tüm veri dönüşümlerini gerçek zamanlı olarak nasıl gerçekleştirdiğini görebilirsiniz. 

> Jupyter Notebook'ta kodu nasıl çalıştıracağınızı bilmiyorsanız, [bu makaleye](https://soshnikov.com/education/how-to-execute-notebooks-from-github/) göz atın.



## [Ders sonrası sınavı](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Ödevler

* **Görev 1**: Büyük Veri ve Makine Öğrenimi alanlarıyla ilgili kavramları bulmak için yukarıdaki kodu değiştirin
* **Görev 2**: [Veri Bilimi Senaryoları Hakkında Düşünün](assignment.md)

## Katkıda Bulunanlar

Bu ders ♥️ ile [Dmitry Soshnikov](http://soshnikov.com) tarafından hazırlanmıştır

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->