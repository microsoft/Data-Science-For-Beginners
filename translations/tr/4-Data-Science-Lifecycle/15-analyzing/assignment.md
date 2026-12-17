# Yanıtları keşfetme

Bu, önceki dersin [ödevinin](../14-Introduction/assignment.md)devamıdır; veri kümesine kısaca göz atmıştık. Şimdi verileri daha ayrıntılı inceleyeceğiz.

Müşterinin öğrenmek istediği soru yine şu: **New York City'deki sarı taksi yolcuları kışın mı yoksa yazın mı sürücülere daha fazla bahşiş veriyor??**

Ekibiniz Veri Bilimi Yaşam Döngüsü'nün [Analiz](README.md) aşamasında; bu aşamada veri kümesi üzerinde keşifsel veri analizi yapmaktan sorumlusunuz. Size, Ocak ve Temmuz 2019'dan 200 taksi işlemi içeren bir not defteri ve veri kümesi verildi.

## Yönergeler

Bu dizinde bir [not defteri](assignment.ipynb) ve [Taxi & Limousine Commission'dan](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Veriler hakkında daha fazla bilgi için [veri kümesinin sözlüğüne](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) ve [kullanım kılavuzuna](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) başvurun.


Bu dersteki bazı teknikleri kullanarak not defterinde kendi keşifsel veri analizinizi yapın (isterseniz hücre ekleyin) ve aşağıdaki soruları yanıtlayın:

- Verilerdeki başka hangi etkenler bahşiş miktarını etkileyebilir?
- Müşterinin sorularını yanıtlamak için hangi sütunlara büyük olasılıkla ihtiyaç duyulmayacak?
- Şimdiye kadar sağlananlara dayanarak, veriler mevsimsel bahşiş verme davranışına dair herhangi bir kanıt sunuyor gibi görünüyor mu?


## Değerlendirme ölçütleri

| Ölçüt | Üstün | Yeterli | Geliştirilmeli |
| --- | --- | --- | --- |
| Tekrarlanabilir inceleme | Not defteri bu dizinden çalışır; 200 satırı, tarihleri, eksik değerleri ve ölçü birimlerini kontrol eder, ayrıca tüm filtrelemeleri belgeler. | Kod çalışır ve temel özetleri içerir. | Sonuçlar tekrarlanamaz veya filtrelemeler açıklanmamıştır. |
| Karşılaştırmalar | Ocak ve Temmuz'u özetler ve etiketli bir grafik kullanarak karşılaştırır; bahşiş miktarı ile bahşiş yüzdesini birbirinden ayırır ve sıfır ücretleri açıkça ele alır. | Uygun bir özet kullanarak etiketli bir karşılaştırma yapar. | Birbiriyle uyumsuz nicelikleri karşılaştırır veya ölçü birimlerini belirsiz bırakır. |
| Yanlılık ve karıştırıcı etkenler | Ödeme türünü tartışır (nakit bahşişler kaydedilmez), ücretleri/yolculuk sürelerini ve küçük, temsili olmayan örneklemi. | İlgili en az bir karıştırıcı etkeni veya örnekleme sınırlamasını açıklar. | Korelasyonu, mevsimin bahşiş vermeye neden olduğunun kanıtı sayar. |
| Yanıt | Her üç soruyu da kanıt ve belirsizlikleri belirterek yanıtlar; “yeterli kanıt yok” demek kabul edilebilir. | Soruları bazı kanıtlara dayanarak yanıtlar. | Kış/ya da yaz sonucunu destek olmadan dayatır. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->