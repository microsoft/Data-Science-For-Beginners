# Veri Bilimine Giriş Lifecycle

|![ Sketchnote tarafından [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Veri Bilimi Yaşam Döngüsüne Giriş - _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

## [Ders Öncesi Sınav](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Öğrenme hedefleri ve ön koşullar

1–8. derslerde öğrendiklerinizi pekiştirin: veri yakalama, işleme ve bakım kararlarını birbirinden ayırın;
paydaşlara ölçülebilir sorular sorun ve bir veri kümesinin bu soruları yanıtlamaya uygun olup olmadığını değerlendirin.
Ödevde, derleme içindeki taksi CSV dosyası ve 7. derste öğrendiğiniz temel pandas bilgileri kullanılır
(veya bir elektronik tablo görüntüleyici). Bulut hesabına ihtiyacınız yoktur.

Bu noktada muhtemelen veri biliminin bir süreç olduğunu fark etmişsinizdir. Bu süreç 5 aşamaya ayrılabilir:

- Veri yakalama
- Veri işleme
- Analiz
- İletişim
- Bakım


Bu ders, yaşam döngüsünün 3 bölümüne odaklanıyor: veri yakalama, işleme ve bakım.

![Veri bilimi yaşam döngüsünün şeması](../../../../translated_images/tr/data-science-lifecycle.a1e362637503c4fb.webp)
> Fotoğraf: [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Veri yakalama

Ödeve başlamadan önce dersin Python ortamını kullanın ve
`notebook.ipynb` bu dersin dizinini çalışma dizini olarak belirleyip açın. Azure hesabı
gerekmez: taksi örneği zaten depoda bulunuyor.

Yaşam döngüsünün ilk aşaması çok önemlidir; çünkü sonraki aşamalar buna bağlıdır. Bu aşama, aslında iki aşamanın birleşimidir: verileri edinmek ve ele alınması gereken amaçları ve sorunları belirlemek. 
Projenin hedeflerini tanımlamak, sorun veya soru hakkında daha derin bir bağlam bilgisi edinmeyi gerektirir. Öncelikle, sorunlarının çözülmesine ihtiyaç duyan kişileri belirleyip onlarla iletişime geçmemiz gerekir. Bunlar, projeden kimin ya da neyin yararlanacağını ve bu kişilerin projeye ne için ve neden ihtiyaç duyduğunu belirlemeye yardımcı olabilecek bir işletmenin paydaşları veya proje sponsorları olabilir. İyi tanımlanmış bir hedef, kabul edilebilir bir sonucu belirlemek için ölçülebilir ve nicelendirilebilir olmalıdır. 

Bir veri bilimcinin sorabileceği sorular:

-	Bu sorun daha önce ele alındı mı? Neler keşfedildi?
-	Amacı ve hedefi, projeye dahil olan herkes anlıyor mu?
-	Belirsizlik var mı ve bu belirsizlik nasıl azaltılabilir?
-	Kısıtlamalar nelerdir?
-	Nihai sonuç nasıl görünebilir?
-	Ne kadar kaynak ((zaman, insan gücü, işlem gücü)) mevcut?

Sonraki adım, tanımlanan hedeflere ulaşmak için gereken verileri belirlemek, toplamak ve son olarak incelemektir. Veri edinme aşamasında veri bilimciler, verilerin miktarını ve kalitesini de değerlendirmelidir. Bunun için, edinilen verilerin istenen sonuca ulaşmayı destekleyip desteklemediğini doğrulamak üzere verilerin bir miktar incelenmesi gerekir.  

Bir veri bilimcinin veriler hakkında sorabileceği sorular:

-	Hangi veriler zaten elimde?
-	Bu verilerin sahibi kim?
-	Gizlilikle ilgili kaygılar nelerdir? 
-	Bu sorunu çözmek için yeterli verim var mı?
-	Verilerin kalitesi bu sorun için yeterli mi?
-	Bu veriler aracılığıyla ek bilgiler keşfedersem hedefleri değiştirmeyi veya yeniden tanımlamayı düşünmeli miyiz?

## İşleme

Yaşam döngüsünün işleme aşaması, verilerdeki örüntüleri keşfetmeye ve model oluşturmaya odaklanır. İşleme aşamasında kullanılan bazı teknikler, örüntüleri ortaya çıkarmak için istatistiksel yöntemlerden yararlanır. Büyük bir veri kümesiyle bu işi bir insanın yapması genellikle zahmetli olacağından, süreci hızlandırmak ve ağır işi üstlenmek için bilgisayarlardan yararlanılır. Veri bilimi ile makine öğreniminin kesiştiği aşama da budur. İlk derste öğrendiğiniz gibi makine öğrenimi, verileri anlamak için modeller oluşturma sürecidir. Modeller, sonuçları tahmin etmeye yardımcı olan ve verilerdeki değişkenler arasındaki ilişkilerin bir temsilidir.

Bu aşamada kullanılan yaygın teknikler, Yeni Başlayanlar İçin Makine Öğrenmesi müfredatında ele alınmaktadır. Bu teknikler hakkında daha fazla bilgi edinmek için bağlantıları izleyin:

- [Sınıflandırma](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Verileri daha verimli kullanmak amacıyla kategorilere ayırma.
- [Kümeleme](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Verileri benzer gruplar halinde bir araya getirme.
- [Regresyon](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Değerleri tahmin etmek veya öngörmek için değişkenler arasındaki ilişkileri belirleme.

## Bakım

Yaşam döngüsü şemasında bakımın veri yakalama ile işleme arasında yer aldığını fark etmiş olabilirsiniz. Bakım; proje süreci boyunca verileri yönetme, depolama ve güvenliğini sağlama işlerini kapsayan, devamlı bir süreçtir ve projenin tamamı boyunca göz önünde bulundurulmalıdır. 

### Verileri Depolama

Verilerin nasıl ve nerede depolandığına ilişkin kararlar, depolama maliyetini ve verilere ne kadar hızlı erişilebileceğini etkileyebilir. Bu tür kararları muhtemelen tek başına bir veri bilimci vermez; ancak verilerin depolanma biçimine bağlı olarak verilerle nasıl çalışacağı konusunda seçimler yapmak zorunda kalabilir.

Modern veri depolama sistemlerinin bu seçimleri etkileyebilecek bazı özellikleri şunlardır: 

**Şirket içi, şirket dışı, genel bulut veya özel bulut**

**Şirket içi** verileri kuruluşunuzun konumundaki altyapıda barındırmak ve yönetmek anlamına gelir; **şirket dışı** ise başka bir yerde barındırmak anlamına gelir. Genel bulut sağlayıcıları, müşteriler arasında temel altyapıyı paylaşırken kaynaklarını mantıksal olarak birbirinden ayırır. Yine de uygun bölgeleri, erişim denetimlerini, saklama ayarlarını ve veri koruma önlemlerini seçmeniz gerekir; bulutu kullanmak bu sorumlulukları ortadan kaldırmaz. Özel bulut tek bir kuruluşa hizmet eder ve şirket içinde veya dışında barındırılabilir. Bu seçenekleri [bulut derslerinde](../../5-Data-Science-In-Cloud/README.md).

**Soğuk ve sıcak veriler**

Modellerinizi eğitirken daha fazla eğitim verisine ihtiyaç duyabilirsiniz. Modelinizden memnunsanız, modelin amacına hizmet etmesi için daha fazla veri gelecektir. Her durumda, biriktirdiğiniz veriler arttıkça verileri depolama ve bunlara erişme maliyeti de artar. Soğuk veri olarak bilinen, nadiren kullanılan verileri sık erişilen sıcak verilerden ayırmak, donanım veya yazılım hizmetleri aracılığıyla daha ucuz bir veri depolama seçeneği olabilir. Soğuk verilere erişmek gerekirse, bu verileri getirmek sıcak verilere kıyasla biraz daha uzun sürebilir.

### Verileri Yönetme

Verilerle çalışırken, bazı verilerin [veri hazırlama](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) dersinde ele alınan tekniklerden yararlanılarak temizlenmesi gerektiğini fark edebilirsiniz. Doğruluğu yüksek modeller oluşturmak için, yeni veriler geldiğinde kalite tutarlılığını korumak üzere aynı uygulamalardan bazılarını kullanmak gerekir. Bazı projelerde, veriler son konumlarına taşınmadan önce temizleme, birleştirme ve sıkıştırma işlemleri için otomatik bir araç kullanılır. Azure Data Factory bu araçlardan birine örnektir.

### Verilerin Güvenliğini Sağlama

Veri güvenliğini sağlamanın temel amaçlarından biri, verilerle çalışan kişilerin hangi verilerin hangi bağlamda toplandığını ve kullanıldığını kontrol edebilmesini sağlamaktır. Verileri güvende tutmak; erişimi yalnızca ihtiyaç duyan kişilerle sınırlamayı, yerel yasa ve yönetmeliklere uymayı ve [etik dersinde](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

ele alındığı gibi etik standartları korumayı içerir. Güvenliği göz önünde bulunduran bir ekip şunları yapabilir:

- Tüm verilerin şifrelendiğini doğrulayın
- Müşterilere verilerinin nasıl kullanıldığı hakkında bilgi verin
- Projeden ayrılan kişilerin veri erişimini kaldırın 
- Verileri değiştirmelerine yalnızca belirli proje üyelerinin izin verin


## 🚀 Meydan Okuma

Veri Bilimi Yaşam Döngüsünün birçok farklı sürümü vardır. Her adımın adı ve aşama sayısı değişebilse de bu sürümlerin hepsi bu derste belirtilen süreçleri içerir.

Şunları inceleyin: [Team Data Science Process yaşam döngüsü](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) ve [Veri madenciliği için sektörler arası standart süreç](https://www.datascience-pm.com/crisp-dm-2/). İkisi arasındaki 3 benzerliği ve farkı belirtin.

|Team Data Science Process (TDSP)|Veri madenciliği için sektörler arası standart süreç (CRISP-DM)|
|--|--|
|![Team Data Science Yaşam Döngüsü](../../../../translated_images/tr/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Data Science Process Alliance görseli](../../../../translated_images/tr/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Görsel: [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Görsel: [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Ders Sonrası Sınav](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Gözden Geçirme ve Bireysel Çalışma

Veri Bilimi Yaşam Döngüsünü uygulamak, her aşamanın belirli bölümlerine odaklanabilecek farklı roller ve görevler içerir. Team Data Science Process, bir projede üstlenilebilecek rol ve görev türlerini açıklayan bazı kaynaklar sunar.

* [Team Data Science Process rolleri ve görevleri](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Veri bilimi görevlerini yürütme: keşif, modelleme ve dağıtım](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Ödev

[Bir Veri Kümesini Değerlendirme](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->