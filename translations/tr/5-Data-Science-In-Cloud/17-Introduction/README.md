# Veri Bilimine Giriş: the Cloud

|![ Sketchnote hazırlayan [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Bulutta Veri Bilimi: Giriş - _Görsel notları hazırlayan [@nitya](https://twitter.com/nitya)_ |


Bu derste bulutun temel ilkelerini öğrenecek, ardından veri bilimi projelerinizi çalıştırmak için bulut hizmetlerini kullanmanın neden ilginizi çekebileceğini görecek ve bulutta yürütülen veri bilimi projelerinden bazı örnekleri inceleyeceğiz. 


## [Ders Öncesi Test](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Bulut Nedir?

Bulut veya bulut bilişim, internet üzerinden bir altyapıda barındırılan çok çeşitli kullandıkça öde bilgi işlem hizmetlerinin sunulmasıdır. Bu hizmetler arasında depolama, veritabanları, ağ, yazılım, analiz ve akıllı hizmetler gibi çözümler bulunur. 

Genellikle genel, özel ve hibrit bulutları şöyle ayırt ederiz: 

* Genel bulut: İnternet üzerinden bilgi işlem kaynaklarını herkesin kullanımına sunan üçüncü taraf bir bulut hizmeti sağlayıcısına aittir ve onun tarafından işletilir. 
* Özel bulut: Hizmetleri ve altyapısı özel bir ağ üzerinde sürdürülen, yalnızca tek bir işletme veya kuruluş tarafından kullanılan bulut bilişim kaynaklarını ifade eder. 
* Hibrit bulut: Özel bulut veya şirket içi altyapıyı genel bulut hizmetlerine bağlayarak kuruluşların farklı iş yüklerinin ve verilerin nerede bulunacağını seçmesine olanak tanır.

Bulut bilişim hizmetlerinin çoğu üç kategoriye ayrılır: Hizmet Olarak Altyapı (IaaS), Hizmet Olarak Platform (PaaS) ve Hizmet Olarak Yazılım (SaaS).

* Hizmet Olarak Altyapı (IaaS): Kullanıcılar sunucular ve sanal makineler (VM), depolama, ağlar ve işletim sistemleri gibi bir BT altyapısını kiralar. 
* Hizmet Olarak Platform (PaaS): Kullanıcılar yazılım uygulamalarını geliştirmek, test etmek, sunmak ve yönetmek için bir ortam kiralar. Geliştirme için gereken sunucu, depolama, ağ ve veritabanlarından oluşan temel altyapının kurulumu veya yönetimiyle ilgilenmeleri gerekmez. 
* Hizmet Olarak Yazılım (SaaS): Kullanıcılar yazılım uygulamalarına internet üzerinden, isteğe bağlı ve genellikle abonelik esasına göre erişir. Yazılım uygulamasının barındırılması ve yönetimi, temel altyapı veya yazılım yükseltmeleri ve güvenlik yamaları gibi bakım işleriyle ilgilenmeleri gerekmez. 

En büyük bulut sağlayıcılarından bazıları Amazon Web Services, Google Cloud Platform ve Microsoft Azure'dur.

Sorumluluk paylaşılır: Bir sağlayıcı sunucuları ve yazılım
güncellemelerini yönetse bile yine de uygun veri izinlerine, erişim kontrollerine,
yapılandırma ve saklama kararlarına ihtiyaç duyarsınız. Kullandıkça öde bir harcama sınırı değildir.
Depolama ve tahsis edilmiş bir çıkarım uç noktası, hiçbir eğitim
işi çalışmadığında da ücretlendirilmeye devam edebilir.

## Veri Bilimi İçin Neden Bulut Seçilmeli? 

Geliştiriciler ve BT uzmanları, aşağıdakiler de dahil olmak üzere birçok nedenle bulutla çalışmayı tercih eder:

* Yenilik: Bulut sağlayıcılarının oluşturduğu yenilikçi hizmetleri doğrudan uygulamalarınıza entegre ederek uygulamalarınızı güçlendirebilirsiniz.
* Esneklik: Yalnızca ihtiyaç duyduğunuz hizmetler için ödeme yapar ve çok çeşitli hizmetler arasından seçim yapabilirsiniz. Genellikle kullandıkça öder ve hizmetlerinizi değişen ihtiyaçlarınıza göre uyarlarsınız. 
* Bütçe: Donanım ve yazılım satın almak, şirket içi veri merkezleri kurmak ve işletmek için başlangıç yatırımları yapmanız gerekmez; yalnızca kullandığınız kadar ödeyebilirsiniz. 
* Ölçeklenebilirlik: Kaynaklarınız projenizin ihtiyaçlarına göre ölçeklenebilir. Böylece uygulamalarınız her an dış etkenlere uyum sağlayarak daha fazla veya daha az bilgi işlem gücü, depolama ve bant genişliği kullanabilir. 
* Üretkenlik: Veri merkezlerini yönetmek gibi başkalarının üstlenebileceği görevlere zaman harcamak yerine işinize odaklanabilirsiniz. 
* Güvenilirlik: Bulut bilişim, verilerinizi sürekli yedeklemek için çeşitli yollar sunar ve kriz zamanlarında bile işinizin ve hizmetlerinizin devam etmesi için olağanüstü durum kurtarma planları oluşturabilirsiniz.
* Güvenlik: Projenizin güvenliğini güçlendiren ilke, teknoloji ve kontrollerden yararlanabilirsiniz. 

 Bunlar, insanların bulut hizmetlerini kullanmayı tercih etmelerinin en yaygın nedenlerinden bazılarıdır. Artık bulutun ne olduğunu ve temel faydalarını daha iyi anladığımıza göre veri bilimcilerin ve verilerle çalışan geliştiricilerin işlerine ve bulutun karşılaşabilecekleri çeşitli zorluklarda onlara nasıl yardımcı olabileceğine daha yakından bakalım: 

* Büyük miktarda veri depolamak: Büyük sunucular satın almak, yönetmek ve korumak yerine Azure Cosmos DB, Azure SQL Database ve Azure Data Lake Storage gibi çözümlerle verilerinizi doğrudan bulutta depolayabilirsiniz.
* Veri entegrasyonu gerçekleştirmek: Veri entegrasyonu, veri toplamadan harekete geçmeye geçiş yapmanızı sağlayan veri biliminin temel bir parçasıdır. Bulutta sunulan veri entegrasyonu hizmetleriyle Data Factory kullanarak çeşitli kaynaklardan gelen verileri tek bir veri ambarında toplayabilir, dönüştürebilir ve birleştirebilirsiniz. 
* Veri işlemek: Çok büyük miktarda veriyi işlemek yüksek bilgi işlem gücü gerektirir ve herkesin bunun için yeterince güçlü makinelere erişimi yoktur. Bu nedenle birçok kişi, çözümlerini çalıştırmak ve dağıtmak için doğrudan bulutun muazzam bilgi işlem gücünden yararlanmayı tercih eder. 
* Veri analizi hizmetlerini kullanmak: Azure Synapse Analytics, Azure Stream Analytics ve Azure Databricks gibi bulut hizmetleri, verilerinizi eyleme dönüştürülebilir içgörülere dönüştürmenize yardımcı olur. 
* Makine öğrenmesi ve veri zekâsı hizmetlerini kullanmak: Sıfırdan başlamak yerine AzureML gibi hizmetlerle bulut sağlayıcısının sunduğu makine öğrenmesi algoritmalarını kullanabilirsiniz. Ayrıca konuşmayı metne dönüştürme, metni konuşmaya dönüştürme, bilgisayarlı görü ve daha fazlası gibi bilişsel hizmetlerden yararlanabilirsiniz.

## Öğrenme hedefleri ve ön koşullar

Uzaktan bilgi işlemin/depolamanın ne zaman yararlı olduğunu açıklamak için veri yaşam döngüsünden yararlanın,
bulut hizmetlerindeki sorumlulukları ve maliyetleri karşılaştırın ve yerel
analizin ne zaman yeterli olduğunu belirleyin. Bu bir okuma/araştırma dersidir: hesap, dağıtım
veya ücretli kaynak gerekmez. Sonraki iki ders Azure Machine
Learning ile klasik tablo verileri üzerinde ML konusunu ele alır.

## Bulutta Veri Bilimi Örnekleri 

Birkaç senaryoya bakarak bunu daha somut hale getirelim. 
 
### Gerçek zamanlı sosyal medya duygu analizi

Bu, çalıştırılabilir bir alıştırma değil, geçmişe ait bir mimari örneğidir. Bu dersin
incelemesi itibarıyla (11 Aralık 2026), canlı X/Twitter verileri için ayrıca
doğrulanmış API erişimi, kullanım koşulları, gizlilik/onay kararları ve fiyatlandırma gerekir. Azure akış
kaynakları da maliyete yol açabilir. Bunları bu dersin araştırma
ödevi için sağlamayın; tasarımı tartışmak üzere uygun lisanslı statik bir örnek kullanın.

Makine öğrenmesine yeni başlayanların sıkça incelediği bir senaryoyla başlayacağız: gerçek zamanlı sosyal medya duygu analizi. 

Bir haber sitesi işlettiğinizi ve okuyucularınızın hangi içeriklerle ilgilenebileceğini anlamak için canlı verilerden yararlanmak istediğinizi varsayalım. Bu konuda daha fazla bilgi edinmek için okuyucularınızla ilgili konulardaki Twitter yayınlarının verileri üzerinde gerçek zamanlı duygu analizi yapan bir program oluşturabilirsiniz. 

Bakacağınız temel göstergeler, belirli konulardaki tweetlerin sayısı (hashtag'ler) ve belirtilen konularda duygu analizi yapan analiz araçlarıyla belirlenen duygu durumudur. 

Bu projeyi oluşturmak için gereken adımlar şunlardır: 

* Twitter'dan veri toplayacak akış girdisi için bir olay merkezi oluşturun 
* Twitter Streaming API'lerini çağıracak bir Twitter istemci uygulaması yapılandırın ve başlatın 
* Bir Stream Analytics işi oluşturun 
* İş girdisini ve sorguyu belirtin 
* Bir çıktı havuzu oluşturun ve iş çıktısını belirtin 
* İşi başlatın 

Sürecin tamamını görmek için şu kaynağa bakın: [belgeler](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Bilimsel makale analizi

Bu müfredatın yazarlarından [Dmitry Soshnikov](http://soshnikov.com)tarafından oluşturulan bir projenin başka bir örneğini ele alalım. 

Dmitry, COVID makalelerini analiz eden bir araç oluşturdu. Bu projeyi inceleyerek bilimsel makalelerden bilgi çıkaran, içgörüler elde eden ve araştırmacıların büyük makale koleksiyonlarında verimli bir şekilde gezinmesine yardımcı olan bir aracın nasıl oluşturulabileceğini göreceksiniz.

Bunun için kullanılan farklı adımlara bakalım: 

* Bilgileri şu araçla çıkarmak ve ön işlemek: [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* İşlemeyi paralelleştirmek için şu aracı kullanmak: [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) ile işlemeyi paralelleştirmek
* Bilgileri şu araçla depolamak ve sorgulamak: [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Power BI kullanarak veri keşfi ve görselleştirme için etkileşimli bir pano oluşturun

Sürecin tamamını görmek için şu kaynağı ziyaret edin: [Dmitry'nin blogu](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Gördüğünüz gibi, veri bilimi yapmak için bulut hizmetlerinden birçok şekilde yararlanabiliriz. 

## Dipnot

Kaynaklar:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Ders Sonrası Test

## [Ders sonrası test](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Ödev

[Pazar Araştırması](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->