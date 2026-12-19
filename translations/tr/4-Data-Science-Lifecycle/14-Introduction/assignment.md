# Bir Veri Kümesini Değerlendirme

Bir müşteri, New York City’deki bir taksi müşterisinin mevsimsel harcama alışkanlıklarını incelemek için ekibinizden yardım istedi.

Şunu öğrenmek istiyorlar: **New York City’deki sarı taksi yolcuları kışın mı yoksa yazın mı sürücülere daha fazla bahşiş veriyor?**

Ekibiniz Veri Bilimi Yaşam Döngüsü’nün [Veri Yakalama](README.md#capturing) aşamasında ve veri kümesini ele almaktan siz sorumlusunuz. Size bir not defteri ve incelemeniz için [veri](../../../../data/taxi.csv) sağlandı.

Bu dizinde, [bir not defteri](notebook.ipynb) bulunuyor. Bu not defteri, [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
kurumundan alınan sarı taksi yolculuk verilerini Python kullanarak yükler. Taksi veri dosyasını bir metin düzenleyicide veya Excel gibi bir elektronik tablo yazılımında da açabilirsiniz.

## Talimatlar

- Bu veri kümesindeki verilerin soruyu yanıtlamaya yardımcı olup olamayacağını değerlendirin.
- Keşfet [NYC Open Data kataloğunu](https://data.cityofnewyork.us/browse). Müşterinin sorusunu yanıtlamaya potansiyel olarak yardımcı olabilecek ek bir veri kümesi belirleyin.
- Sorunu netleştirmek için müşteriye soracağınız üç soru yazın.

Daha fazla bilgi için [veri sözlüğüne](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) ve [kullanıcı kılavuzuna](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) başvurun.

## Değerlendirme Ölçütleri

| Ölçüt | Üstün | Yeterli | Geliştirilmeli |
| --- | --- | --- | --- |
| Veri uygunluğu | Tarihleri, birimleri, eksik değerleri ve 200 satırlık örneği kontrol eder; bu örneği NYC’deki tüm yolculuklardan ayırır. Kaydedilen bahşişlerin nakit bahşişleri içermediğini açıklar. | Tarihleri ve ilgili sütunları kontrol eder; en az bir sınırlamayı belirler. | Kontrol etmeden örneğin tüm yolculukları temsil ettiğini varsayar. |
| Ek kanıt | Ek bir veri kümesine atıfta bulunur ve birleştirme anahtarlarını, kapsamını ve soruyu yanıtlamaya nasıl yardımcı olacağını açıklar. | İlgili bir veri kümesini ve amacını belirler. | Herhangi bir kaynak sunmaz veya kaynakla soru arasında bağlantı kurmaz. |
| Paydaş soruları | “Daha fazla” ifadesinin anlamını kapsayan üç ayrı soru sorar ((tutar veya yüzde)), nüfus/zaman aralığı ve amaçlanan karar. | Kısmen örtüşen, konuyla ilgili üç soru sorar. | Konuyla ilgili üçten az soru sorar. |
| Sonuç | Mevsimsel bir nedensel etki iddiasında bulunmadan daha fazla kanıta ihtiyaç olup olmadığını gerekçelendirir. | Bir sınırlama belirterek sonuca varır. | Kanıta dayanmayan bir mevsimsel üstünlük iddiasında bulunur. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->