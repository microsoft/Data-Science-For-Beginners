# Veri Bilimi Yaşam Döngüsü: Analizyzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Veri Bilimi Yaşam Döngüsü: Analiz - _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

## [Ders Öncesi Kısa Sınav](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Öğrenme hedefleri ve ön koşullar

Dersin Python ortamını kullanın ve bu dersteki not defterini
dizininde başlatın. 7. ve 14. derslerde öğrendiklerinizi temel alarak verileri özetleyecek, örnekleyecek ve
sorgulayacak; tutarsızlıkları belirleyecek ve örüntülerin neden tek başına nedenselliği veya temsil ediciliği kanıtlamadığını
açıklayacaksınız.

Veri yaşam döngüsünde analiz aşaması, mevcut verilerin bir soruya yanıt vermeyi destekleyip destekleyemeyeceğini araştırır. Daha fazla veya farklı kanıtlara ihtiyaç olduğunu ortaya çıkarabilir. Bu adım, bir modelin amaçlanan sorunu ele alıp almadığını da değerlendirebilir. Bu ders, modellemeden önce özellikleri, ilişkileri ve sınırlamaları keşfetmeye yönelik teknikler olan Keşifsel Veri Analizi (KVA): tekniklerine odaklanır.

 Bunun Python ve Pandas kitaplığıyla nasıl uygulanabileceğini göstermek için [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) üzerinden alınmış örnek bir veri kümesi kullanacağız. Bu veri kümesi, e-postalarda bulunan bazı yaygın sözcüklerin sayısını içerir; bu e-postaların kaynakları anonimdir. Takip etmek için bu dizindeki [not defterini](notebook.ipynb) kullanın.

## Keşifsel Veri Analizi

Yaşam döngüsünün veri yakalama aşamasında veriler edinilir, ayrıca ele alınacak sorunlar ve sorular belirlenir. Peki verilerin nihai sonucu destekleyebileceğini nasıl anlarız? 
Bir veri bilimcisinin verileri edinirken aşağıdaki soruları sorabileceğini hatırlayın:

-   Bu sorunu çözmek için yeterli verim var mı?
-   Veri, bu sorun için kabul edilebilir kalitede mi?
-   Bu veriler aracılığıyla ek bilgiler keşfedersem hedefleri değiştirmeyi veya yeniden tanımlamayı değerlendirmeli miyiz?
Keşifsel Veri Analizi, verileri tanıma sürecidir. Bu soruları yanıtlamak ve veri kümesiyle çalışmanın zorluklarını belirlemek için kullanılabilir. Bunu başarmak için kullanılan bazı tekniklere odaklanalım.

## Veri Profilleme, Tanımlayıcı İstatistikler ve Pandas

Bu sorunu çözmek için yeterli veriye sahip olup olmadığımızı nasıl değerlendiririz? Veri profilleme, tanımlayıcı istatistik teknikleriyle veri kümemiz hakkında genel bilgileri özetleyip derleyebilir. Veri profilleme elimizde nelerin bulunduğunu, tanımlayıcı istatistikler ise bunlardan kaç tane bulunduğunu anlamamıza yardımcı olur. 

Önceki derslerde pandas'ın [`describe()` yöntemini](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) sayısal sütunları özetlemek için kullandık. Bu yöntem; eksik olmayan değerlerin sayısını, en küçük ve en büyük değerleri, ortalamaları, standart sapmaları ve kantilleri bildirir. Bu özetler kapsamı ve olağandışı değerleri incelemenize yardımcı olur, ancak tek başlarına verilerin yeterli veya temsil edici olduğunu kanıtlamaz.

## Örnekleme ve Sorgulama

Büyük bir veri kümesinin tamamını incelemek zaman alabilir. Örneklem, verileri incelememize yardımcı olan daha küçük bir seçimdir. Daha büyük ve iyi tasarlanmış bir örneklem rastgele belirsizliği azaltabilir, ancak yalnızca boyutu artırmak seçim yanlılığını gidermez. Bir evrene genelleme yapmak, gözlemlerin nasıl seçildiğini anlamayı gerektirir. Not defteri, `random_state=42` on satırlık incelemenin tekrarlanabilir olması için bunu kullanır; bu, temel e-posta kaynağını temsil edici hâle getirmez.
Pandas'ta [`sample()` işlevi bulunur;](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) bu işlevde kaç rastgele örnek almak istediğinizi belirten bir bağımsız değişken iletebilir ve işlevi kullanabilirsiniz. 

Verileri genel olarak sorgulamak, aklınızdaki bazı genel soruları ve varsayımları yanıtlamanıza yardımcı olabilir. Örneklemenin aksine sorgular, sorularınız olan verilerin belirli bölümlerine odaklanmanızı ve bunları denetlemenizi sağlar. 
Pandas'ın [`query()` yöntemi](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtreler **satırları** bir koşula göre. Not defterinde, `email_df.query("the < to")` “to” sözcüğünün “the” sözcüğünden daha fazla geçtiği e-postaları seçer. Sütunları seçmek ise ayrı bir işlemdir; örneğin, `email_df[["the", "to"]]`.

## Görselleştirmelerle Keşif

Görselleştirmeler oluşturmaya başlamak için veriler tamamen temizlenip analiz edilene kadar beklemeniz gerekmez. Hatta keşif sırasında verilerin görsel bir temsilini kullanmak, verilerdeki örüntüleri, ilişkileri ve sorunları belirlemeye yardımcı olabilir. Ayrıca görselleştirmeler, verileri yönetmeyen kişilerle iletişim kurmanın bir yolunu sunar ve yakalama aşamasında ele alınmamış ek soruları paylaşmak ve netleştirmek için bir fırsat olabilir. Görsel keşfetmenin bazı popüler yolları hakkında daha fazla bilgi edinmek için [Görselleştirmeler bölümüne](../../3-Data-Visualization/README.md) bakın.

## Tutarsızlıkları belirlemek için keşif

Bu dersteki tüm konular eksik veya tutarsız değerleri belirlemeye yardımcı olabilir, ancak pandas bunlardan bazılarını denetlemek için işlevler sunar. [isna() veya isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) eksik değerleri denetleyebilir. Verilerinizde bu değerleri araştırırken önemli olan noktalardan biri, en başta neden bu hâle geldiklerini araştırmaktır. Bu, bunları gidermek için hangi [adımları atacağınıza](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Ders Sonu Kısa Sınav](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Ödev

[Yanıtları keşfetme](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->