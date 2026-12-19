# Nicelikleri Görselleştirme

|![Nicelikleri görselleştirme yöntemlerini özetleyen sketchnote](../../../../../translated_images/tr/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Nicelikleri Görselleştirme - _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

Bu derste, Minnesota kuş türlerine ait bir veri kümesindeki ölçümleri karşılaştırmak ve kategorileri saymak için R kullanacaksınız. 443 satırın her biri tek bir kuşu veya popülasyon araştırmasını değil, bir türü tanımlar. Ayrıca, hazırlanmış bir veri kümesinin hatasız olduğunu varsaymak yerine şüpheli ölçümleri inceleyeceksiniz.

## [Ders öncesi sınav](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## ggplot2 ile kanat açıklığını inceleme

Çeşitli türlerde basit ve gelişmiş çizimler ile grafikler oluşturmak için mükemmel bir kütüphane [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html)kütüphanesidir. Genel olarak, bu kütüphaneleri kullanarak veri çizme süreci; hedeflemek istediğiniz veri çerçevesi bölümlerini belirlemeyi, veriye gerekli dönüşümleri uygulamayı, x ve y ekseni değerlerini atamayı, gösterilecek grafik türüne karar vermeyi ve ardından grafiği göstermeyi içerir.

`ggplot2` şunu izler: [Grafiklerin Dilbilgisi](https://en.wikipedia.org/wiki/Ggplot2): Bir grafiği veri, görsel eşlemeler ve katmanlar olarak tanımlama yöntemi. Bir **estetik eşleme** bir sütunu yatay konum veya renk gibi görsel bir özelliğe bağlar. Bir **geometri** noktalar, çizgiler veya çubuklar gibi çizilecek işaretleri belirtir.

> ✅ Grafik = Veri + Estetikler + Geometri
>
> - Veri, veri kümesini ifade eder
> - Estetikler, incelenecek değişkenleri belirtir (x ve y değişkenleri)
> - Geometri, grafik türünü ifade eder (çizgi grafik, çubuk grafik vb.)

En uygun geometriyi (grafik türünü) verinize ve grafik aracılığıyla anlatmak istediğiniz öyküye göre seçin. 

> - Zaman içindeki eğilimleri incelemek için: çizgi
> - Kategori değerlerini karşılaştırmak için: çubuk veya sütun
> - Parçaların bütünle ilişkisini göstermek için: pasta
> - Sayısal dağılımı göstermek için: histogram veya kutu grafiği
> - İki ölçüm arasındaki ilişkileri göstermek için: dağılım grafiği

✅ Ayrıca şu açıklamalı [başvuru sayfasına](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) ggplot2 için göz atabilirsiniz.

## Kuşların kanat açıklığı değerlerini gösteren bir çizgi grafiği oluşturun

Bu dersin bulunduğu dizini çalışma dizininiz olarak ayarlayıp R konsolunu açın ve veri kümesini içe aktarın. Başlamadan önce R'yi şu komutla hazırlayın: `ggplot2` ve `dplyr` kurumunuzun onayladığı paket kaynağını kullanarak. Örneklerde paket kurulumu yapılmaz; bkz. [R doğrulama talimatları](../README.md).
> Not: Veri kümesi bu deponun kök dizinindeki `/data` klasöründe saklanır.

Veri kümesini içe aktarıp ilk satırlarını inceleyelim. R'nin `head()` işlevi varsayılan olarak altı satır gösterir; aşağıdaki tablo beş satırlık bir alıntıdır.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Verilerin başında hem metin hem de sayılar bulunuyor:

|      | Ad                         | BilimselAd         | Kategori              | Takım        | Familya   | Cins       | KorumaDurumu | EnKısaUzunluk | EnUzunUzunluk | EnDüşükVücutKütlesi | EnYüksekVücutKütlesi | EnKısaKanatAçıklığı | EnUzunKanatAçıklığı |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Siyah karınlı ıslıkçı ördek | Dendrocygna autumnalis | Ördekler/Kazlar/Su kuşları | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Sarı ıslıkçı ördek       | Dendrocygna bicolor    | Ördekler/Kazlar/Su kuşları | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Kar kazı                   | Anser caerulescens     | Ördekler/Kazlar/Su kuşları | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross kazı                 | Anser rossii           | Ördekler/Kazlar/Su kuşları | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Büyük ak alınlı kaz  | Anser albifrons        | Ördekler/Kazlar/Su kuşları | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

En yüksek kanat açıklığı değerlerini çizelim. Uzunluklar ve kanat açıklıkları santimetre (cm)cinsinden, vücut kütlesi ise gram (g)cinsinden ele alınır; şüpheli değerler aşağıda incelenecektir.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Burada, önceden yüklenmiş olan `ggplot2` paketini `library("ggplot2")`. `ggplot()` veri kümesini ve eksen değişkenlerini belirtir; `geom_line()` bir çizgi ekler. Kuş adları bir zaman serisi olmadığından, bu ilk çizgi bir eğilim kanıtı değil, değerleri keşfetmeye yönelik bir görselleştirmedir.

![MaxWingspan-lineplot](../../../../../translated_images/tr/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

İlk olarak ne dikkatinizi çekiyor? En az bir aykırı değer var gibi görünüyor; bu oldukça geniş bir kanat açıklığı.! 2000 santimetreden fazla kanat açıklığı 20 metreden uzundur. Minnesota'da pterodaktiller mi dolaşıyor? Araştıralım.

Bu sıra dışı değerleri bulmak için ölçümleri Excel'de sıralayabilirsiniz. Burada, bunları doğrudan grafikte incelemeye devam edin; kaynağı ve birimleri kontrol etmeden değerleri düzeltmeyin.

Söz konusu kuş türlerini göstermek için x eksenine etiketler ekleyin:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Açıyı `theme` içinde belirtiyor, x ve y ekseni etiketlerini ise sırasıyla `xlab()` ve `ylab()` içinde belirtiyoruz. Şu komut `ggtitle()` grafiğe bir ad/verir.

![MaxWingspan-lineplot-improved](../../../../../translated_images/tr/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Etiketlerin dönüş açısı 45 dereceye ayarlansa bile okunamayacak kadar çok etiket var. Farklı bir yöntem deneyelim: yalnızca aykırı değerleri etiketleyip etiketleri grafiğin içine yerleştirelim. Etiketler için daha fazla yer açmak üzere dağılım grafiği kullanabilirsiniz:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Burada neler oluyor? Dağılım noktalarını çizmek için `geom_point()` işlevini kullandınız. Böylece, `MaxWingspan > 500` değerine sahip kuşlar için etiketler eklediniz ve grafiği sadeleştirmek için x eksenindeki etiketleri de gizlediniz. 

Ne fark ettiniz?

![MaxWingspan-scatterplot](../../../../../translated_images/tr/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Verilerinizi filtreleyin

Kel kartal ile kır şahininin kaydedilen kanat açıklıkları olağan dışı derecede büyük. Bir **aykırı değer** diğer değerlerin çoğundan uzak bir değerdir; birim uyuşmazlığını, kayıt hatasını veya gerçek bir gözlemi yansıtıyor olabilir. Grafik tek başına hangisi olduğunu söyleyemez. Kalan değerleri karşılaştırmak için kanat açıklığı 500 cm'nin altında olan ayrı bir veri çerçevesi oluşturun:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Bu kanat açıklığı görselleştirmesi için ayrı bir veri çerçevesi `birds_filtered` oluşturduk. Sayımlar ve diğer ölçümler için özgün `birds` verileri koruyun: şüpheli bir kanat açıklığı, kuşun kategorisini veya kütlesini geçersiz kılmaz. Bir gözlemi düzeltmeden ya da çıkarmadan önce birimleri kaynağa göre inceleyin.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/tr/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Kalan kanat açıklıklarını karşılaştırmak artık daha kolay. Diğer soruları incelemek için tam veri kümesine geri dönün.

Çizgi ve dağılım grafikleri veri değerleri ile dağılımlarını gösterebilse de bu veri kümesinde yer alan değerleri düşünmek istiyoruz. Niceliklerle ilgili şu soruları yanıtlamak için görselleştirmeler oluşturabilirsiniz:

> - Listelenen türlerin kaçı her bir kuş kategorisine ait?
> - Listelenen türlerin kaçı, kaydedilmiş her bir koruma durumuna sahip?
> - Listelenen türlerin kaçı her bir cinse veya takıma ait? (biyolojik sınıflandırma grupları)?

## Çubuk grafikleri inceleyin

Veri gruplarını göstermeniz gerektiğinde çubuk grafikler kullanışlıdır. Bu veri kümesindeki kuş kategorilerini inceleyerek sayıca en yaygın olanı bulalım.
Özgün veri kümesindeki türleri sayalım. Uzunlukları, kütleleri ve kanat açıklıklarını bir arada toplamayın: farklı birimleri anlamlı bir şekilde toplamak mümkün değildir.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Şu [dplyr `count()` işlevi](https://dplyr.tidyverse.org/reference/count.html) her kategori için bir satır döndürür. `geom_col()` bu sayımları çubuk yükseklikleri olarak kullanır. Toplamları 443 türdür.

Kategori adları yatay eksende üst üste geliyor. Sayımları değiştirmeden okunmalarını kolaylaştırabiliriz.

Çok sayıda kategori olduğundan etiketleri dikey eksene yerleştirip yatay çubuklar kullanalım:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` her kategorideki satırları sayar, `sort = TRUE` sayımları büyükten küçüğe sıralar. Faktör düzeylerini ayarlamak, grafikte bu kategori sırasını korur. `coord_flip()` yatay çubuklar oluşturmak için eksenleri değiştirir.

![category-length](../../../../../translated_images/tr/category-length.7e34c296690e85d6.webp)

Ördekler/Kazlar/Su kuşları kategorisi, listelenen en fazla türe sahiptir: 45. Bu, Minnesota'da bu kategorideki bireysel kuşların sayıca en fazla olduğu anlamına gelmez; veri kümesi bolluğu ölçmez. Okuyucuların kesin değerleri görsele güvenmeden öğrenebilmesi için grafiğin yanında bir tablo olarak `birds_count` da ekleyin.

✅ Bu veri kümesinde başka sayımlar da deneyin. Sizi şaşırtan bir şey var mı?

## Verileri karşılaştırma

Yeni eksenler oluşturarak gruplandırılmış veriler arasında farklı karşılaştırmalar deneyebilirsiniz. Bir kuşun kategorisine göre MaxLength değerini karşılaştırmayı deneyin:

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

Özgün `birds` verileri `Category`şu şekilde özetliyoruz: her kategorideki en yüksek maksimum ve en düşük minimum uzunluk, santimetre cinsinden. Bu iki uç değer farklı türlere ait olabilir; tek bir kuşun uzunluk aralığı değildir.

![verileri karşılaştırma](../../../../../translated_images/tr/comparingdata.f486a450d61c7ca5.webp)

Değerleri bu kuşlar hakkındaki beklentilerinizle karşılaştırın, ancak sonucu kabul etmeden önce tabloyu kontrol edin. Makul görünen bir grafik, temel ölçümlerin doğru olduğunun kanıtı değildir.

Verileri üst üste bindirerek çubuk grafiklerle daha ilginç görselleştirmeler oluşturabilirsiniz. Belirli bir kuş kategorisi için Minimum ve Maksimum Uzunluk değerlerini üst üste bindirelim:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![üst üste bindirilmiş değerler](../../../../../translated_images/tr/superimposed-values.5363f0705a1da416.webp)

Mavi çubuk, kategoride kaydedilen en yüksek maksimum uzunluğu; turuncu çubuk ise kaydedilen en düşük minimum uzunluğu gösterir. Bunlar üst üste bindirilmiştir, toplanmamıştır. Okuyucuların iki çubuğun ne anlama geldiğini tahmin etmesine gerek kalmaması için bu değerleri bir tabloda verin ve renkleri açıklayın.

## 🚀 Meydan okuma

Bu kuş veri kümesi, belirli bir ekosistemdeki farklı kuş türleri hakkında zengin bilgiler sunuyor. İnternette başka kuş odaklı veri kümeleri arayın. Bilmediğiniz gerçekleri keşfetmek için bu kuşlar hakkında çizelge ve grafikler oluşturma alıştırması yapın.

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Gözden geçirme ve bireysel çalışma

Nicelikleri görselleştirmek için `ggplot2` kullandınız. İsteğe bağlı alıştırma olarak, [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) veya [Plotly](https://github.com/plotly/plotly.R#readme)gibi başka bir görselleştirme kütüphanesini inceleyin ve aynı verileri nasıl sunduklarını karşılaştırın.

## Ödev

[Çizgiler, Dağılım Grafikleri ve Çubuklar](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->