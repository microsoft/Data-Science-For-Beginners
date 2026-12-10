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
Önemli bir konu, verilerin <b>nasıl saklanacağıdır</b> yani daha hızlı işlemeye olanak sağlayacak şekilde nasıl yapılandırılacağıdır. Yapılandırılmış ve yapılandırılmamış verileri saklayan farklı veritabanı türleri vardır; bunları <a href="../../2-Working-With-Data/README.md">kursumuzda inceleyeceğiz</a>.
</dd>
<dt>Büyük Veri</dt>
<dd>
Çoğu zaman nispeten basit bir yapıya sahip çok büyük miktarda veriyi saklamamız ve işlememiz gerekir. Bu verileri bir bilgisayar kümesinde dağıtık biçimde saklamak ve verimli bir şekilde işlemek için özel yaklaşımlar ve araçlar vardır.
</dd>
<dt>Makine Öğrenmesi</dt>
<dd>
Verileri anlamanın bir yolu, istenen bir sonucu tahmin edebilecek bir <b>model oluşturmaktır</b> Verilerden model geliştirmeye <b>makine öğrenmesi</b>denir. Daha fazla bilgi edinmek için şu müfredatımıza göz atabilirsiniz: <a href="https://aka.ms/ml-beginners">Yeni Başlayanlar için Makine Öğrenmesi</a> müfredatı.
</dd>
<dt>Yapay Zekâ</dt>
<dd>
Yapay zekâ (YZ) da verilere dayanır ve insan düşünce süreçlerini taklit eden yüksek karmaşıklıkta modeller oluşturmayı içerir. Makine öğrenmesi, yapay zekânın bir alanıdır. Yapay zekâ yöntemleri çoğu zaman yapılandırılmamış verileri (örneğin doğal dili) yapılandırılmış içgörülere dönüştürmemizi sağlar.
</dd>
<dt>Görselleştirme</dt>
<dd>
Çok büyük miktarda veri insanlar için anlaşılması güçtür; ancak bu verileri kullanarak yararlı görselleştirmeler oluşturduğumuzda onları daha iyi anlayabilir ve bazı sonuçlar çıkarabiliriz. Bu nedenle bilgileri görselleştirmenin birçok yolunu bilmek önemlidir; bu konuyu kursumuzun şu bölümünde ele alacağız: <a href="../../3-Data-Visualization/README.md">3. Bölüm</a> İlgili alanlar arasında <b>İnfografikler</b>ve <b>İnsan-Bilgisayar Etkileşimi</b> de genel olarak yer alır. 
</dd>
</dl>

## Veri Türleri

Daha önce de belirttiğimiz gibi veri her yerdedir. Yalnızca onu doğru şekilde yakalamamız gerekir!  Şu veri türleri arasında ayrım yapmak yararlıdır: **yapılandırılmış** ve **yapılandırılmamış** veriler. İlki genellikle iyi yapılandırılmış bir biçimde, çoğunlukla bir tablo veya tablolar dizisi olarak temsil edilirken ikincisi yalnızca bir dosya koleksiyonudur. Bazen **yarı yapılandırılmış** verilerden de söz edebiliriz; bunlar, büyük farklılıklar gösterebilen bir tür yapıya sahiptir.

| Yapılandırılmış                                                                   | Yarı yapılandırılmış                                                                                | Yapılandırılmamış                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Telefon numaralarıyla birlikte kişi listesi                                      | Bağlantılar içeren Wikipedia sayfaları                                                                     | Encyclopedia Britannica metni        |
| Son 20 yıl boyunca bir binanın tüm odalarındaki her dakikaya ait sıcaklık değerleri | Yazar, yayın tarihi ve özet bilgilerini içeren JSON biçiminde bilimsel makale koleksiyonu | Kurumsal belgeleri içeren dosya paylaşımı     |
| Binaya giren tüm kişilerin yaş ve cinsiyet verileri                  | İnternet sayfaları                                                                                 | Güvenlik kamerasından alınan ham video akışı |

## Veri Nereden Elde Edilir?

Çok sayıda olası veri kaynağı vardır ve bunların tümünü listelemek imkânsızdır! Bununla birlikte, veri elde edebileceğiniz yaygın kaynaklardan bazılarını sayalım:

* **Yapılandırılmış**
  - **Nesnelerin İnterneti** (IoT)sıcaklık veya basınç sensörleri gibi farklı sensörlerden gelen veriler de dahil olmak üzere çok sayıda yararlı veri sağlar. Örneğin bir ofis binası IoT sensörleriyle donatılmışsa maliyetleri en aza indirmek için ısıtmayı ve aydınlatmayı otomatik olarak kontrol edebiliriz. 
  - **Anketler** kullanıcılardan bir satın alma işleminden veya bir web sitesini ziyaret ettikten sonra doldurmalarını istediğimiz anketlerdir.
  - **Davranış analizi** örneğin bir kullanıcının bir sitede ne kadar ilerlediğini ve siteden ayrılmasının yaygın nedenini anlamamıza yardımcı olabilir.
* **Yapılandırılmamış**
  - **Metinler** genel bir duygu puanı elde etmek veya anahtar kelimeleri ve anlamsal anlamı çıkarmak gibi amaçlar için zengin bir içgörü kaynağı olabilir; örneğin: **duygu puanı**, ya da anahtar kelimelerin ve anlamsal anlamın çıkarılması.
  - **Görüntüler** veya **Video**. Bir güvenlik kamerası videosu, yoldaki trafiği tahmin etmek ve insanları olası trafik sıkışıklıkları hakkında bilgilendirmek için kullanılabilir.
  - Web sunucusu **günlükleri** sitemizin hangi sayfalarının en sık ve ne kadar süreyle ziyaret edildiğini anlamak için kullanılabilir.
* Yarı yapılandırılmış
  - **Sosyal ağ** grafikleri, kullanıcıların kişilikleri ve bilgi yaymadaki olası etkinlikleri hakkında harika veri kaynakları olabilir.
  - Bir partiden çok sayıda fotoğrafımız varsa birbirleriyle fotoğraf çektiren kişilerin grafiğini oluşturarak **grup dinamikleri** verilerini çıkarmaya çalışabiliriz.

Olası farklı veri kaynaklarını bilerek, durumu daha iyi anlamak ve iş süreçlerini iyileştirmek için veri bilimi tekniklerinin uygulanabileceği farklı senaryolar düşünebilirsiniz. 

## Verilerle Neler Yapabilirsiniz?

Veri biliminde, verinin yolculuğunun şu adımlarına odaklanırız:

<dl>
<dt>1) Veri Edinimi</dt>
<dd>
İlk adım verileri toplamaktır. Çoğu durumda bu, bir web uygulamasından veritabanına veri gelmesi gibi basit bir süreç olsa da bazen özel teknikler kullanmamız gerekir. Örneğin IoT sensörlerinden gelen veriler çok yoğun olabilir ve daha fazla işlem yapmadan önce tüm verileri toplamak için IoT Hub gibi ara belleğe alma uç noktalarını kullanmak iyi bir uygulamadır.
</dd>
<dt>2) Veri Depolama</dt>
<dd>
Özellikle büyük veriden söz ediyorsak verileri saklamak zor olabilir. Verileri nasıl saklayacağımıza karar verirken gelecekte onları nasıl sorgulamak isteyeceğimizi öngörmek mantıklıdır. Veriler çeşitli şekillerde saklanabilir:
<ul>
<li>İlişkisel bir veritabanı, tablo koleksiyonlarını saklar ve bunları sorgulamak için SQL adlı özel bir dil kullanır. Tablolar genellikle şema adı verilen farklı gruplar halinde düzenlenir. Çoğu durumda verileri şemaya uyacak şekilde özgün biçiminden dönüştürmemiz gerekir.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">Bir NoSQL</a> veritabanı, örneğin <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>verilere şema zorunluluğu getirmez ve hiyerarşik JSON belgeleri veya grafikler gibi daha karmaşık verilerin saklanmasına olanak tanır. Ancak NoSQL veritabanları SQL'in zengin sorgulama özelliklerine sahip değildir ve başvuru bütünlüğünü, yani verilerin tablolarda nasıl yapılandırılacağını ve tablolar arasındaki ilişkileri belirleyen kuralları zorunlu kılamaz.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Veri Gölü</a> depolaması, ham ve yapılandırılmamış biçimdeki büyük veri koleksiyonları için kullanılır. Veri gölleri çoğunlukla tüm verilerin tek bir makineye sığmadığı ve bir sunucu kümesinde saklanıp işlenmesi gerektiği büyük veri senaryolarında kullanılır. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> büyük verilerle birlikte sıklıkla kullanılan bir veri biçimidir.</li> 
</ul>
</dd>
<dt>3) Veri İşleme</dt>
<dd>
Bu, verilerin özgün biçiminden görselleştirme için kullanılabilecek bir biçime dönüştürülmesini içeren veri yolculuğunun en heyecan verici bölümüdür/model eğitimi. Metin veya görüntü gibi yapılandırılmamış verilerle çalışırken verilerden <b>özellikler</b> çıkarmak ve böylece verileri yapılandırılmış biçime dönüştürmek için bazı yapay zekâ tekniklerini kullanmamız gerekebilir.
</dd>
<dt>4) Görselleştirme / İnsan İçgörüleri</dt>
<dd>
Verileri anlamak için çoğu zaman onları görselleştirmemiz gerekir. Araçlarımız arasında birçok farklı görselleştirme tekniği bulunduğunda, bir içgörü elde etmek için doğru görünümü bulabiliriz. Bir veri bilimcinin çoğu zaman verileri defalarca görselleştirip ilişkiler arayarak "verilerle oynaması" gerekir. Ayrıca bir hipotezi test etmek veya farklı veri parçaları arasındaki korelasyonu kanıtlamak için istatistiksel teknikler kullanabiliriz.   
</dd>
<dt>5) Tahmine dayalı bir model eğitme</dt>
<dd>
Veri biliminin nihai amacı verilere dayalı kararlar verebilmek olduğundan, tahmine dayalı bir model oluşturmak için şu teknikleri kullanabiliriz: <a href="http://github.com/microsoft/ml-for-beginners">Makine Öğrenmesi</a> Böylece bu modeli, benzer yapılara sahip yeni veri kümelerini kullanarak tahminlerde bulunmak için kullanabiliriz.
</dd>
</dl>

Elbette gerçek verilere bağlı olarak bazı adımlar eksik olabilir (örneğin veriler zaten veritabanında bulunduğunda veya model eğitimine ihtiyacımız olmadığında)ya da bazı adımlar birkaç kez tekrarlanabilir (veri işleme gibi).

## Dijitalleştirme ve Dijital Dönüşüm

Son on yılda birçok işletme, iş kararları alırken verinin önemini anlamaya başladı. Veri bilimi ilkelerini bir işletmenin yönetimine uygulamak için öncelikle veri toplamak, yani iş süreçlerini dijital biçime dönüştürmek gerekir. Bu işleme şu ad verilir: **dijitalleştirme**.  Kararlara yön vermek için bu verilere veri bilimi tekniklerinin uygulanması, üretkenlikte önemli artışlara yol açabilir (hatta iş modelinde yön değişikliğine bile yol açabilir)bu sürece şu ad verilir: **dijital dönüşüm**.

Bir örnek ele alalım. Bir veri bilimi kursumuz olduğunu varsayalım (bu kurs gibi) bu kursu öğrencilere çevrim içi olarak sunuyor ve iyileştirmek için veri bilimini kullanmak istiyoruz. Bunu nasıl yapabiliriz?

"Neler dijitalleştirilebilir?" diye sorarak başlayabiliriz. En basit yol, her öğrencinin her modülü tamamlaması için geçen süreyi ölçmek ve her modülün sonunda çoktan seçmeli bir test yaparak edinilen bilgiyi ölçmek olabilir. Tüm öğrencilerin tamamlama sürelerinin ortalamasını alarak hangi modüllerin öğrenciler için en çok zorluğa neden olduğunu bulabilir ve bunları basitleştirmek için çalışabiliriz.

> Modüllerin uzunlukları farklı olabileceğinden bu yaklaşımın ideal olmadığını savunabilirsiniz. Süreyi modülün uzunluğuna bölmek muhtemelen daha adil olacaktır (karakter sayısı cinsinden)ve bunun yerine bu değerleri karşılaştırmak daha uygun olacaktır.

Çoktan seçmeli testlerin sonuçlarını analiz etmeye başladığımızda, öğrencilerin hangi kavramları anlamakta zorlandığını belirlemeye çalışabilir ve içeriği iyileştirmek için bu bilgileri kullanabiliriz. Bunu yapmak için testleri, her soru belirli bir kavrama veya bilgi parçasına karşılık gelecek şekilde tasarlamamız gerekir.

Daha da karmaşık bir analiz yapmak istersek, her modül için harcanan süreyi öğrencilerin yaş kategorilerine göre grafik üzerinde gösterebiliriz. Bazı yaş kategorilerindeki öğrencilerin modülü tamamlamasının uygunsuz derecede uzun sürdüğünü veya öğrencilerin modülü tamamlamadan ayrıldığını görebiliriz. Bu, modül için yaş önerileri sunmamıza ve yanlış beklentilerden kaynaklanan memnuniyetsizliği en aza indirmemize yardımcı olabilir.

## 🚀 Meydan Okuma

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