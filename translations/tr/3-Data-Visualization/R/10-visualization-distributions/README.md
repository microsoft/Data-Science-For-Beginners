# Dağılımları Görselleştirme

|![Dağılımları ve histogramları özetleyen sketchnote](../../../../../translated_images/tr/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Dağılımları Görselleştirme - _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

Önceki derste şüpheli kanat açıklığı değerlerini inceleyip kuş kategorilerini uzunluklarına göre karşılaştırdınız. Burada, listelenen türler arasındaki ölçümlerin nasıl dağıldığını keşfedeceksiniz. Şüpheli bir değer araştırılmalıdır; aykırı değer otomatik olarak hata anlamına gelmez.

## [Ders öncesi sınav](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Kuşlar veri kümesini keşfedin

Verileri incelemenin bir başka yolu da dağılımlarına, yani verilerin bir eksen boyunca nasıl düzenlendiğine bakmaktır. Örneğin, Minnesota kuşları için bu veri kümesindeki maksimum kanat açıklığı veya maksimum vücut kütlesinin genel dağılımını öğrenmek isteyebilirsiniz. 

Bu dersin dizininde R'ı şu komutla başlatın: `ggplot2` zaten yüklü (bkz. [R kurulum ve doğrulama kılavuzu](../README.md)). Vücut kütlesi histogramlarında tüm kuşları tutun: 09. dersin yalnızca kanat açıklığına uygulanan filtresi kütle için geçerli değildir.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Kara karınlı ağaç ördeği | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Tarçın rengi ağaç ördeği       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Kar kazı                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross kazı                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Büyük ak alınlı kaz  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Genel olarak, önceki derste yaptığımız gibi bir dağılım grafiği kullanarak verilerin nasıl dağıldığına hızlıca bakabilirsiniz:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![takımlara göre maksimum uzunluk](../../../../../translated_images/tr/max-length-per-order.e5b283d952c78c12.webp)

Her nokta, biyolojik takımlara göre gruplanmış bir türün santimetre cinsinden maksimum uzunluğunu gösterir. Bir ölçüm aralığına kaç türün düştüğünü görmek için histogram kullanın.

## Histogramlarla çalışma

Bir **histogram** sayısal değerleri **aralıklar**, adı verilen dilimlere böler ve her dilimdeki gözlemleri sayar. Adlandırılmış kategorileri gösteren çubuk grafiğin aksine, yatay ekseni sayısal bir ölçeği izler. ggplot2'de bu çubukları `geom_histogram()` çizer. Burada her satır tek bir kuşu değil, bir türü sayar.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![tüm veri kümesindeki dağılım](../../../../../translated_images/tr/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Listelenen türlerin çoğunun maksimum vücut kütlesi 2.000 g'ın altındadır. Daha ince ayrıntıları görmek için 10 yerine 30 dilim deneyin. Dilim seçimleri görselleştirmeyi değiştirir, altta yatan gözlemleri değil:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![30 dilimli dağılım](../../../../../translated_images/tr/distribution-30bins.6a3921ea7a421bf7.webp)

Dağılımın tamamı **sağa çarpıktır**: gözlemlerin çoğu alt uçta yer alır ve daha büyük kütlelere doğru uzun bir kuyruk uzanır. Daha küçük türleri incelemek için bir alt küme seçin; ancak filtreyi açıkça belirtin, çünkü yeni grafik artık tüm türleri temsil etmez.

Verilerinizi, maksimum vücut kütlesi 1 gramdan büyük ve 60 gramdan küçük olan kuşları içerecek şekilde filtreleyin ve 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![filtrelenmiş histogram](../../../../../translated_images/tr/filtered-histogram.6bf5d2bfd8253322.webp)

✅ 443 türün tümüne geri dönmek için `data=birds` yerine `data=birds_filtered_1`kullanın. Aynı ölçümü seçmek için `aes(x=MaxBodyMass)` kullanın.

Histogramda deneyebileceğiniz bazı güzel renk ve etiket iyileştirmeleri de var:

Bir **2B histogram** iki sayısal ekseni dikdörtgen dilimlere böler. Her dikdörtgenin rengi, ilgili aralık çiftine kaç gözlemin düştüğünü gösterir. Gram cinsinden maksimum vücut kütlesini santimetre cinsinden maksimum uzunlukla karşılaştırın:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Renk ölçeği korelasyonun gücünü değil, tür sayısını gösterir. Gözlemlerin nerede kümelendiğini inceleyin, ardından görünen ilişkinin farklı dilim seçimlerinde de sürüp sürmediğini kontrol edin.

![2B grafik](../../../../../translated_images/tr/2d-plot.c504786f439bd7eb.webp)

Histogramlar sayısal veriler için varsayılan olarak iyi çalışır. Metin verilerine göre dağılımları görmek gerekirse ne yapabilirsiniz? 

## Metin verilerini kullanarak veri kümesindeki dağılımları keşfedin 

Bu veri kümesinde kuş kategorisi, cinsi, türü ve familyasının yanı sıra koruma durumuyla ilgili de iyi bilgiler bulunuyor. Bu koruma bilgilerini inceleyelim. Kuşların koruma durumlarına göre dağılımı nasıl?

> ✅ Veri kümesinde koruma durumunu açıklamak için birkaç kısaltma kullanılmıştır. Bu kısaltmalar, türlerin durumlarını kataloglayan bir kuruluş olan [IUCN Kırmızı Liste Kategorileri](https://www.iucnredlist.org/)tarafından belirlenmiştir.
> 
> - CR: Kritik tehlikede
> - EN: Tehlikede
> - EX: Soyu tükenmiş
> - LC: Asgari endişe
> - NT: Tehdide yakın
> - VU: Hassas

Ortak dilim kenarlarını kullanarak minimum kanat açıklıklarını koruma durumuna göre gruplayın. Yığılmış histogram sayıları dikey olarak toplar; üst üste bindirme ise şeffaf çubukları yüksekliklerini toplamadan üst üste çizer. Orijinal durum kodlarını koruyun ve etiketleri tesadüfi sıralarına göre değil, adlarına göre eşleyin.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![kanat açıklığı ve koruma durumu birleştirmesi](../../../../../translated_images/tr/wingspan-conservation-collation.4024e9aa6910866a.webp)

193 türlük alt kümede LC=179, NT=10, VU=3 ve EN=1 bulunuyor. Ham sayılar çoğunlukla LC grubunu yansıtır; kanat açıklığının koruma durumunu öngördüğünü kanıtlamaz. Eski görseller önceki sürümleri gösteriyor; geçerli kodun ortak dilim etiketlerini ve toplamlarını kullanın.

## Yoğunluk grafikleri

Bir **çekirdek yoğunluk tahmini (KDE)** sayısal bir dağılımın düzgünleştirilmiş tahminini çizer. Dikey eksen bir sayım değil, olasılık yoğunluğudur: normalize edilmiş eğrinin altındaki alan 1'dir. Bunun kuş popülasyonu yoğunluğuyla ilgisi yoktur; popülasyon yoğunluğunu hesaplamak için birim alan başına bireysel kuş sayısı gerekir.

Minimum kanat açıklığının dağılımını tahmin etmek için `geom_density()` kullanın:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![yoğunluk grafiği](../../../../../translated_images/tr/density-plot.675ccf865b76c690.webp)

Eğri, histogramla aynı minimum kanat açıklığı gözlemlerini özetler ancak yüksekliği doğrudan bir sayım çubuğuyla karşılaştırılamaz. Düzgünleştirme yapıyı gizleyebilir veya geçerli ölçüm sınırlarının ötesine uzanabilir. Şimdi gözlemlerden maksimum vücut kütlesinin dağılımını tahmin edin:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![vücut kütlesi yoğunluğu](../../../../../translated_images/tr/bodymass-smooth.d31ce526d82b0a1f.webp)

Bu **bant genişliği** düzgünleştirme düzeyini denetler. Daha küçük bir değer `adjust` yerel değişkenliği daha fazla gösterir; daha büyük bir değer ise daha fazla düzgünleştirme yapar. Seçeneklerden hiçbiri kendiliğinden daha doğru değildir:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![daha az düzgünleştirilmiş vücut kütlesi](../../../../../translated_images/tr/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Bu grafik türü için kullanılabilen parametreleri okuyun ve deneyin!

Vücut kütlesi dağılımlarını biyolojik takımlara göre karşılaştırın. Her grubun eğrisinin altındaki alan 1'dir; dolayısıyla grup büyüklüklerini değil, şekilleri karşılaştırırsınız. Her eğriyi destekleyen veri miktarını göstermek için grafiğin yanında bir sayım tablosu bulundurun:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Yalnızca değişken gözlemleri en az beş olan gruplar için yoğunluk eğrisi çizilir. Bu öğretim amaçlı önlem, tek bir gözleme düzgünleştirilmiş eğri uydurulmasını engeller; istatistiksel bir güvence değildir. Küçük grupları noktalarla inceleyin.
![takımlara göre vücut kütlesi](../../../../../translated_images/tr/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Meydan okuma

Başka bir alanda kullanılan histogram örnekleri bulun. Hangi ölçüm gösteriliyor, her dilimde ne sayılıyor ve dilim genişliği anlatıyı nasıl etkiliyor? Daha karmaşık bir grafik otomatik olarak daha kullanışlı değildir.

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Gözden geçirme ve bireysel çalışma

Sayısal dağılımları karşılaştırmak için `ggplot2` kullandınız. Daha fazla pratik için `geom_density_2d()`iki sayısal değişkenin tahmini yoğunluğuna ait kontur çizgileri çizen grafiği inceleyin. Okuyun: [belgelere](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) ve konturları aynı gözlemlerin dağılım grafiğiyle karşılaştırın.

## Ödev

[Becerilerinizi uygulayın](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->