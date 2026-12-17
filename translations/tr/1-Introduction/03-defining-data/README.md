# Veri Tanımlama

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Veri Tanımlama - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

Veriler, soruları araştırmak ve bilinçli kararları desteklemek için kullanılan olgulardan, gözlemlerden ve ölçümlerden oluşur. Bir **veri noktası** bir **veri kümesi**, içindeki tek bir gözlem veya değerdir; birbiriyle ilişkili verilerden oluşan bir koleksiyondur. Veri kümeleri, kaynaklarına ve amaçlarına bağlı olarak farklı biçimlere ve yapılara sahip olur. Örneğin aylık kazançlar bir elektronik tabloda yer alabilirken, bir akıllı saat kalp atış hızı ölçümlerini JavaScript Object Notation (**JSON**)biçiminde kaydedebilir; bu, adlandırılmış değerler ve iç içe nesneler için kullanılan bir metin biçimidir. Tek bir veri kümesi birkaç veri türü içerebilir.

Bu ders, veriyi özellikleri ve kaynaklarına göre tanımlama ve sınıflandırmaya odaklanmaktadır.

## Öğrenme hedefleri ve ön koşullar

Giriş derslerinin ardından temsilleri sınıflandıracak, nicelikleri kategori kodlarından ayırt edecek ve bir araştırmacının bakış açısından birincil ve ikincil verileri açıklayacaksınız. Programlama gerekmez. Dosya uzantılarını ezberlemek yerine sınıflandırmanızı gerekçelendirme alıştırması yapın.

## [Ders Öncesi Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Veri Nasıl Tanımlanır

### Ham Veri

Ham veri, analizde kullanılan dönüşümler uygulanmadan önce toplandığı biçimde saklanan veridir. Zaten bir yapıya sahip olabilir: Bir sensörün özgün CSV dışa aktarımı da ham veridir. Değişiklik yapmadan önce kaynak biçimini, birimleri ve eksik değerleri inceleyin ve özgün bir kopyasını saklayın. Yapılandırılmış, yarı yapılandırılmış ve yapılandırılmamış terimleri verilerin düzenlenişini tanımlar; analiz edilip edilmediğini değil.

### Nicel Veri

Nicel veri, bir veri setindeki sayısal gözlemlerdir ve tipik olarak analiz edilebilir, ölçülebilir ve matematiksel olarak kullanılabilir. Nicel veri örnekleri: bir ülkenin nüfusu, bir kişinin boyu veya bir şirketin üç aylık kazancı. Bazı ek analizlerle, nicel veriler Hava Kalitesi İndeksi'nin (AQI) mevsimsel trendlerini keşfetmek veya tipik bir iş günündeki yoğun saat trafiği olasılığını tahmin etmek için kullanılabilir.

### Nitel Veri

Nitel veriler, miktarlardan ziyade kategorileri veya nitelikleri tanımlar. Kategoriler nesnel olarak kaydedilebilir (bir arabanın modeli) veya öznel olabilir (bir kişinin görüşü). Telefon numarası bir tanımlayıcıdır, miktar değildir: telefon numaralarının ortalamasını almanın anlamlı bir yararı yoktur. Baştaki sıfırları ve uluslararası arama kodlarını korumak için tanımlayıcıları dizeler olarak saklayın. Zaman damgaları zamansal verilerdir: zaman damgaları arasındaki farklar süreleri ölçebilir. Serbest metin yorumları nitel içeriktir, ancak mutlaka sabit bir kategori kümesine ait olmaları gerekmez.

### Yapılandırılmış Veri

Yapılandırılmış veriler, genellikle satır ve sütunlardan oluşan, tanımlı bir şemayı izler. Her sütunun adlandırılmış bir anlamı ve beklenen bir türü vardır. Doğrulama kuralları, yararlı değerlerin sağlanmasına yardımcı olur: bir telefon numarası alanı uluslararası bir önek ve uygun sayıda rakam gerektirebilir; değeri, ... korumak için metin olarak saklamak `+` ve baştaki sıfırları. Bir kural, her ülkenin biçiminin aynı olduğunu varsaymak yerine amaca ve temsil edilen kişilere uygun olmalıdır.

Yapılandırılmış verinin bir avantajı, diğer yapılandırılmış verilerle ilişkili olacak şekilde düzenlenebilmesidir. Ancak, veriler belirli bir şekilde düzenlenmek üzere tasarlandığı için, genel yapısında değişiklik yapmak büyük çaba gerektirebilir. Örneğin, müşteri elektronik tablosuna boş bırakılmaması gereken bir e-posta sütunu eklemek, bu değerlerin var olan müşteri satırlarına nasıl eklenebileceğini çözmek anlamına gelir. 

Yapılandırılmış veri örnekleri: tutarlı bir tablo düzenine sahip elektronik tablo, ilişkisel tablo veya sabit bir şemaya göre dışa aktarılmış banka işlemleri. Telefon numarası bir alan değeridir, veri kümesi yapısı değildir; taranmış bir banka ekstresi, içeriği çıkarılana kadar tablo değil, bir görüntüdür.

### Yapılandırılmamış Veri

Yapılandırılmamış içerik, sabit bir alanlar tablosuna doğrudan uymaz. Örnekler arasında müşteri yorumlarındaki düz yazılar, ses kayıtları veya fotoğraflar yer alır. Bu dosyaların yine de teknik biçimleri ve kodlama kuralları vardır; “yapılandırılmamış” demek “hiçbir yapısı yok” demek değildir.

Bu içeriği tablo olarak analiz etmek için önce sözcük sayıları veya görsel boyutları gibi özellikleri çıkarabilirsiniz. Orijinal içeriği koruyun ve bu özelliklerin nasıl elde edildiğini belgeleyin. Adlandırılmış sıcaklık ve basınç alanları içeren bir sensör kaydı, bazı değerler eksik veya geçersiz olsa bile genellikle yapılandırılmış ya da yarı yapılandırılmıştır.

Yapılandırılmamış veri örnekleri: metin dosyaları, kısa mesajlar, video dosyaları

### Yarı Yapılandırılmış Veri

Yarı yapılandırılmış veri, yapılandırılmış ile yapılandırılmamış verinin birleşimi özellikler taşır. Genellikle satır ve sütun formatına uymasa da yapılandırılmış şekilde düzenlenmiş olup sabit format veya kurallar seti izleyebilir. Yapı, iyi tanımlanmış bir hiyerarşiden yeni bilgilerin kolayca entegre edilmesine izin veren daha esnek yapılara kadar kaynaklar arasında değişebilir. Meta veriler, verinin nasıl düzenlendiği ve saklandığını belirlemeye yardımcı olan göstergelerdir ve veri tipine göre farklı isimler taşıyabilir. Meta verilerin bazı yaygın isimleri etiketler, elementler, varlıklar ve niteliklerdir. Örneğin, tipik bir e-posta mesajının bir konusu, gövdesi ve alıcıları vardır ve kim tarafından ya da ne zaman gönderildiğine göre düzenlenebilir. 

Yarı yapılandırılmış veri örnekleri: HTML ve iç içe geçmiş JavaScript Nesne Gösterimi (JSON). Tutarlı sütunlara sahip bir CSV genellikle yapılandırılmış tablo verisidir; bir JSON belgesi katı bir şemaya da uyabilir. Yalnızca dosya uzantısını değil, gerçek gösterimi ve alanları sınıflandırın. Tek bir veri kümesi nicel miktarları, kategorik tanımlayıcıları ve yapılandırılmamış yorumları bir arada içerebilir.

## Veri Kaynakları 

Veri kaynağı, verilerin üretildiği veya elde edildiği yerdir. **Birincil veri** araştırmacının mevcut çalışması için doğrudan toplanır; **ikincil veri** daha önce veya başka biri tarafından toplanmış ve yeniden kullanılır. Ayrım, verilerin bir API ya da dosya aracılığıyla gelip gelmediğine değil, soruyu kimin sorduğuna ve verilerin neden toplandığına bağlıdır. Yağmur ormanı gözlemleri, saha araştırma ekibi için birincil, bunları yeniden kullanan başka bir ekip için ikincil olabilir.

Veritabanları yaygın bir kaynaktır ve veriyi barındırmak ve yönetmek için veritabanı yönetim sistemi gerektirir; kullanıcılar veriyi keşfetmek için sorgu adı verilen komutları kullanır. Dosyalar da ses, görüntü ve video dosyaları ile Excel gibi elektronik tablolar olabilir. İnternet kaynakları veri barındırma için yaygın yerlerdir; burada hem veritabanları hem de dosyalar bulunabilir. Uygulama programlama arayüzleri (API'ler), programcıların veriyi dış kullanıcılarla internet üzerinden paylaşmanın yollarını oluşturmasını sağlar, web kazıma ise bir web sayfasından veri çıkarır. [Veri ile Çalışma](../../../../../../../../../2-Working-With-Data) dersleri çeşitli veri kaynaklarının nasıl kullanılacağını anlatır. 

## Sonuç

Bu derste şunları öğrendik:

- Veri nedir
- Verinin nasıl tanımlandığı
- Veri nasıl sınıflandırılır ve kategorize edilir
- Veri nerede bulunur

## 🚀 Meydan Okuma

Kaggle'ın [veri kümesi arama aracını](https://www.kaggle.com/datasets) 3–5 veri kümesi bulmak için kullanın. Her veri kümesinin lisansını ve erişim gerekliliklerini kontrol edin, ardından gerçek içeriğini sınıflandırın:

- Hangi alanlar nicel, nitel veya zamansaldır? Bir veri kümesi üçünü de içerebilir.
- Veri yapılandırılmış, yapılandırılmamış veya yarı yapılandırılmış mı?

## [Ders Sonrası Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## İnceleme & Kendi Kendine Çalışma

- Bu Microsoft Learn ünitesi, [Veri formatlarını tanımlama](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) yapılandırılmış, yarı yapılandırılmış ve yapılandırılmamış verinin detaylı bir dökümünü sunar.

## Ödev

[Veri Setlerini Sınıflandırma](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->