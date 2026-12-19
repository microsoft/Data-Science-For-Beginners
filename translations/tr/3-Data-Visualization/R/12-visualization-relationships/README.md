# İlişkileri Görselleştirme: Tüm About Honey 🍯

|![ Sketchnnotu: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/tr/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|İlişkileri Görselleştirme - _Görsel notu: [@nitya](https://twitter.com/nitya)_ |

Doğa odaklı örneklerimize devam ederek, şu kaynaktan türetilen bir veri kümesini kullanıp bal üretimi, koloni sayıları, verim ve fiyat arasındaki ilişkileri inceleyin: [Amerika Birleşik Devletleri Tarım Bakanlığı](https://www.nass.usda.gov/About_NASS/index.php). Satırlar bal çeşitlerini değil, eyaletleri ve yılları tanımlar.

Veri kümesi, raporlama yapan eyaletlere ait 626/eyalet-yıl gözlemi içerir ve 1998–2012 dönemini kapsar. Sütunlarda koloni sayıları, koloni başına verim, toplam üretim, stoklar, pound başına fiyat ve üretim değeri yer alır. Her eyalet her yıl verilerde bulunmaz.

Üretim ve fiyatın bir eyalet içinde nasıl değiştiğini sorabilir veya eyaletler arasında koloni başına verimi karşılaştırabilirsiniz. Dönem, şu raporlarla kısmen örtüşmektedir: [koloni çöküş bozukluğu](https://npic.orst.edu/envir/ccd.html), ancak bu veri kümesinde söz konusu bozukluğa, hastalıklara veya tek tek arıların sağlığına ilişkin doğrudan ölçümler bulunmamaktadır.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ds/quiz/22)

ggplot2'nin `geom_point()` ve `geom_line()` kullanarak [istatistiksel ilişkileri](https://ggplot2.tidyverse.org/)inceleyin. Önce tek tek gözlemlerle başlayın, ardından yıllık çizgi için gereken değerleri açıkça özetleyin.

## Saçılım grafikleri

Balın pound başına fiyatının eyalet bazında yıldan yıla nasıl değiştiğini göstermek için bir saçılım grafiği kullanın. ggplot2, `ggplot` ve `geom_point`kullanarak eyalet verilerini gruplandırır ve hem kategorik hem de sayısal veriler için veri noktalarını gösterir. 

Önce verileri içe aktaralım:

R'ı bu dersin dizininde, `ggplot2` önceden yüklenmiş olarak başlatın; bkz. [R kurulum ve doğrulama kılavuzu](../README.md). 626 gözlem, 1998–2012 döneminde raporlama yapan 44 eyaleti kapsar; kapsama alanı yıldan yıla değişir. Üretim pound, koloni başına verim pound/koloni ve fiyatlar nominal USD/pound cinsinden ölçülür (enflasyona göre düzeltilmemiştir). Bu tarihsel veri kümesi, arı sağlığındaki değişimlerin nedenlerini belirleyemez veya mevcut koşulları açıklayamaz.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Bal verilerinde yıl ve pound başına fiyat gibi birkaç ilginç sütun olduğunu fark ediyorsunuz. Bu verileri ABD eyaletlerine göre gruplandırarak inceleyelim:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Balın pound başına fiyatı ile üretildiği ABD eyaleti arasındaki ilişkiyi göstermek için temel bir saçılım grafiği oluşturun. Tüm eyaletleri gösterebilmek için `y` eksenini yeterince uzun tutun:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![saçılım grafiği 1](../../../../../translated_images/tr/scatter1.86b8900674d88b26.webp)

Şimdi her gözlemin hangi yılda kaydedildiğini göstermek için yılı sürekli bir renk ölçeğine eşleyin:

> Algısal olarak tekdüze olan [viridis ölçekleri](https://ggplot2.tidyverse.org/reference/scale_viridis.html), yaygın renk görme eksikliği türlerinde de kullanılabilecek şekilde tasarlanmıştır.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![saçılım grafiği 2](../../../../../translated_images/tr/scatter2.4d1cbc693bad20e2.webp)

Yalnızca renklere güvenmek yerine bir eyaletin gerçek değerlerini kontrol edin. Arizona'nın nominal fiyatı dönemin sonunda başına göre daha yüksektir, ancak her yıl artmamıştır. Kesin değerleri erişilebilir biçimde sunmak için tabloyu grafiğin yanında tutun:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Yılı kodlamanın başka bir yolu da nokta boyutunu kullanmaktır. Büyük noktalar daha yüksek fiyatları değil, daha sonraki yılları temsil eder; yatay konum yine fiyatı gösterir. Bu kodlamaları ayırt edebilmek için boyut açıklamasını grafikte tutun.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Noktaların boyutunun giderek arttığını görebilirsiniz.

![saçılım grafiği 3](../../../../../translated_images/tr/scatter3.722d21e6f20b3ea2.webp)

Üretimdeki değişimler fiyat örüntülerini açıklamaya yardımcı olabilir mi? Bu, incelenmesi gereken bir sorudur; bir sonuç değildir. Bu kayıtlar tek başlarına arzı, talebi, enflasyonu, raporlama değişikliklerini veya çevresel etkileri birbirinden ayıramaz. Önce yıllık özetleri karşılaştırın.

## Çizgi grafikleri

Soru: Balın pound başına fiyatı yıldan yıla açıkça artıyor mu? Bunu en kolay tek bir çizgi grafiği oluşturarak görebilirsiniz:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` raporlama yapan eyaletlerin fiyatlarının ağırlıksız ortalamasıdır; ağırlıklı ulusal fiyat değildir. `totalprod` ve `numcol` raporlama yapan eyaletlerin toplam değerleridir; `yieldpercol` toplam üretimin toplam koloni sayısına bölünmesiyle elde edilir. `geom_line()` yıllık özetleri yumuşatma veya güven bandı olmadan birbirine bağlar. Eyalet ortalamalarının çevresindeki bir aralık, ulusal toplamla ilgili belirsizliği ölçmez.

Eyalet fiyatlarının ortalaması, dönem genelinde çoğunlukla yükselir; ancak her yıl yükselmez. Örneğin fiyat, 2002'de yaklaşık $1.37/pound başına dolardan 2003'te $1.49/dolara çıkar, ardından 2004'te $1.28/dolara düşer. Raporlama yapan eyalet sayısı da 2004'te 44'ten 41'e değişir.

![çizgi grafiği 1](../../../../../translated_images/tr/line1.299b576fbb2a59e6.webp)

Raporlama yapan eyaletlerin bal üretimi 2002'den 2003'e arttı mı, azaldı mı? Yıllık toplamları karşılaştırın:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![çizgi grafiği 2](../../../../../translated_images/tr/line2.3b18fcda7176ceba.webp)

Üretim, 2002'de 171.265.000 pound iken 2003'te 181.372.000 pounda çıkar; her iki yılda da 44 eyalet veri raporlamıştır. Bu aralıkta hem üretim hem de eyalet fiyatlarının ortalaması yükselmiştir; basitçe “üretim azalırsa fiyat yükselir” açıklaması bu karşılaştırmayı açıklamaz.

Bu karşılaştırma, fiyat değişiminin nedenini belirlemez. Ardından, yıllık toplamların gizlediği örüntüleri görmek için eyalet düzeyindeki gözlemleri inceleyin.

## Yüzey grafikleri

Bir **yüzey grafiği** aynı grafiği gözlem grupları için ayrı panellerde tekrarlar (burada her panel bir yılı gösterir). Karşılaştırmayı kolaylaştırmak için aynı eksen değişkenlerini ve ölçeklerini kullanın. ggplot2, her eyalet-yıl/gözlemini bir nokta olarak çizer; farklı eyaletleri çizgiyle birleştirmeyin, çünkü bu eksen boyunca doğal bir sıralamaları yoktur.

Önerildiği gibi `facet_wrap` kullanarak bir yüzey grafiği oluşturun; bu öneri [ggplot2 belgelerinde yer alır](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Bu görselleştirmede koloni başına verimi ve koloni sayısını yıllara göre yan yana karşılaştırabilirsiniz; sütunlar için sarma değerini 3 olarak ayarlayın:

![yüzey grafiği](../../../../../translated_images/tr/facet.491ad90d61c2a7cc.webp)

Koloni sayıları veya verimleri alışılmadık derecede yüksek olan eyaletleri arayın ve ilgilendiğiniz noktaları tablodan doğrulayın. Birbirine benzeyen paneller, koşulların değişmediğini kanıtlamaz.

## Çift çizgili grafikler

Bir **çift eksenli çizgi grafik** tek bir yatay ekseni paylaşır, ancak her seriye ayrı bir dikey ölçek verir. R'ın `par()` ve `plot()` işlevleri, farklı birimlere sahip toplam koloni sayısını koloni başına verimle karşılaştırmanızı sağlar. Her çizgiyi kendi etiketli eksenine göre okuyun:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![üst üste bindirilmiş grafikler](../../../../../translated_images/tr/dual-line.fc4665f360a54018.webp)

Çift eksenlerde ölçekler birbirinden bağımsız seçilir; çizgilerin kesişmesi eşit değerler veya nedensellik anlamına gelmez. Alternatif olarak, dikey olarak hizalanmış ayrı grafikleri deneyin. Yukarıdaki tarihsel görseller açık toplamların ve saçılım grafiği yüzeylerinin kullanılmasından öncedir: bugünkü arı sağlığını değil, mevcut kodu, 1998–2012 dönemini ve raporlama yapan eyaletlerin değişen kapsamını yorumlayın.

Haydi arılar, haydi!!

🐝❤️

## 🚀 Meydan okuma

Bu derste, saçılım grafikleri ve çizgi ızgaralarının yüzey grafikleri de dahil olmak üzere başka kullanımlarını öğrendiniz. Farklı bir veri kümesiyle, belki de bu derslerden önce kullandığınız bir veri kümesiyle yüzey grafiği oluşturmayı deneyin. Bu grafiklerin oluşturulmasının ne kadar sürdüğünü ve bu tekniklerle kaç ızgara çizeceğinize karar verirken neden dikkatli olmanız gerektiğini not edin.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Gözden geçirme ve bireysel çalışma

Çizgi grafikleri basit veya oldukça karmaşık olabilir. Bunları oluşturmanın çeşitli yolları hakkında [ggplot2 belgelerini](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) biraz okuyun. Bu derste oluşturduğunuz çizgi grafiklerini, belgelerde listelenen diğer yöntemlerle geliştirmeyi deneyin.

## Ödev

[Arı kovanını keşfedin](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->