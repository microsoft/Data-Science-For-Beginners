# Oranları Görselleştirme

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/tr/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Oranları Görselleştirme - _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

Bu derste **oranları**: kategori sayılarının toplam gözlem sayısına bölünmesiyle elde edilen değerleri görselleştireceksiniz. Agaricus/Lepiota mantar veri kümesi, 23 sütunlu 8.124 varsayımsal örnek içerir. Satır sayısı, farklı türlerin sayısını veya doğadaki bolluklarına ilişkin bir tahmini göstermez.

Bu örnekler veri analizini öğrenmek içindir; gerçek bir mantarın yenmesinin güvenli olup olmadığına karar vermek için değildir. Bir bütünün parçalarını göstermenin üç yolunu karşılaştıracaksınız:

- Pasta grafikler 🥧
- Halka grafikler 🍩
- Kareli grafikler 🧇

> 💡 Mantar veri kümesini incelemek için bu dersteki ggplot2 örneklerini kullanın. Microsoft'un [Charticulator deposu](https://github.com/microsoft/charticulator) arşivlenmiştir; depodaki tarihî öğreticiler zorunlu veya güncel bir öğrenme yolu değildir.

## [Ders öncesi sınav](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Mantarlarınızı tanıyın 🍄

Bu dersin dizininde R'ı şu komutla başlatın: `ggplot2` ve `dplyr` önceden yüklenmiş olmalıdır; bkz. [R kurulum ve doğrulama kılavuzu](../README.md). Bu varsayımsal mantar örnekleri, güvenli tanımlamayı veya yenilebilirliği değil, analizi öğretir. Haydi içe aktaralım:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Analiz için harika veriler içeren bir tablo yazdırılır:


| sınıf     | şapka-şekli | şapka-yüzeyi | şapka-rengi | ezilme | koku    | lamel-bağlantısı | lamel-aralığı | lamel-boyutu | lamel-rengi | sap-şekli | sap-kökü | halka-üstü-sap-yüzeyi | halka-altı-sap-yüzeyi | halka-üstü-sap-rengi | halka-altı-sap-rengi | örtü-türü | örtü-rengi | halka-sayısı | halka-türü | spor-baskısı-rengi | popülasyon | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Zehirli | Dışbükey    | Düzgün      | Kahverengi     | Ezilmiş | Keskin | Serbest            | Sık        | Dar    | Siyah      | Genişleyen   | Eşit      | Düzgün                   | Düzgün                   | Beyaz                  | Beyaz                  | Kısmi   | Beyaz      | Bir         | Sarkık   | Siyah             | Dağınık  | Kentsel   |
| Yenilebilir    | Dışbükey    | Düzgün      | Sarı    | Ezilmiş | Badem  | Serbest            | Sık        | Geniş     | Siyah      | Genişleyen   | Topuz biçimli       | Düzgün                   | Düzgün                   | Beyaz                  | Beyaz                  | Kısmi   | Beyaz      | Bir         | Sarkık   | Kahverengi             | Çok sayıda   | Otlar |
| Yenilebilir    | Çan biçimli      | Düzgün      | Beyaz     | Ezilmiş | Anason   | Serbest            | Sık        | Geniş     | Kahverengi      | Genişleyen   | Topuz biçimli       | Düzgün                   | Düzgün                   | Beyaz                  | Beyaz                  | Kısmi   | Beyaz      | Bir         | Sarkık   | Kahverengi             | Çok sayıda   | Çayırlar |
| Zehirli | Dışbükey | Pullu | Beyaz | Ezilmiş | Keskin | Serbest | Sık | Dar | Kahverengi | Genişleyen | Eşit | Düzgün | Düzgün | Beyaz | Beyaz | Kısmi | Beyaz | Bir | Sarkık | Siyah | Dağınık | Kentsel |
| Yenilebilir | Dışbükey | Düzgün | Yeşil | Ezilmemiş | Yok | Serbest | Sıkışık | Geniş | Siyah | Daralan | Eşit | Düzgün | Düzgün | Beyaz | Beyaz | Kısmi | Beyaz | Bir | Geçici | Kahverengi | Bol | Otlar |
| Yenilebilir | Dışbükey | Pullu | Sarı | Ezilmiş | Badem | Serbest | Sık | Geniş | Kahverengi | Genişleyen | Topuz biçimli | Düzgün | Düzgün | Beyaz | Beyaz | Kısmi | Beyaz | Bir | Sarkık | Siyah | Çok sayıda | Otlar |
      
Sütunlar, kategorileri metin kullanarak tanımlar. Oranları çizmek için her kategorideki satırları sayın; kategori adlarına gelişigüzel sayılar atamanız gerekmez. `names()` sütun adlarını listeler, veri türlerini değil. Varsayılan olarak, `read.csv()` sütun adlarındaki tireleri noktalarla değiştirir; bu nedenle kodda `cap.color` yerine `cap-color`:

```r
names(mushrooms)
```

Çıktı şöyledir:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Satırları `class` sütununa göre gruplayın, ardından her gruptaki örnekleri saymak için `n()` kullanın:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Yeni özeti yazdırın `grouped`; özgün satırlar `mushrooms` içinde kullanılabilir durumda kalır:

```r
print(grouped)
```


| sınıf | sayı |
| --------- | --------- |
| Yenilebilir | 4208 |
| Zehirli| 3916 |



Bu tabloda sunulan sırayı izleyerek sınıf kategorisi etiketlerinizi oluşturursanız pasta grafik hazırlayabilirsiniz. 

## Pasta grafik!

Bir **pasta grafik** bir daireyi, sayılarla orantılı dilimlere ayırır. İki sınıf, toplam 8.124 örneğin tamamını oluşturur: %51,8'i yenilebilir, %48,2'si zehirlidir. Okuyucuların değerleri dilim açılarına bakarak tahmin etmesine gerek kalmaması için tabloyu grafiğin yanında tutun.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

İşte bu! Bu iki mantar sınıfına göre verilerin oranlarını gösteren bir pasta grafik. Etiket sırasını doğru belirlemek özellikle burada oldukça önemlidir; bu nedenle etiket dizisinin hangi sırayla oluşturulduğunu doğrulamayı unutmayın!

![pasta grafik](../../../../../translated_images/tr/pie1-wb.685df063673751f4.webp)

## Halka grafikler!

Görsel açıdan biraz daha ilgi çekici bir pasta grafik türü olan halka grafiğin ortasında bir boşluk bulunur. Verilerimize bu yöntemle bakalım.

Mantarların yetiştiği farklı habitatlara göz atın:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Çıktı şöyledir:

| habitat| sayı |
| --------- | --------- |
| Otlar    | 2148 |
| Yapraklar| 832 |
| Çayırlar    | 292 |
| Yollar| 1144 |
| Kentsel    | 368 |
| Atık| 192 |
| Orman| 3148 |


Burada verilerinizi habitata göre grupluyorsunuz. Listelenen 7 habitat var; bunları halka grafiğinizin etiketleri olarak kullanın:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![halka grafik](../../../../../translated_images/tr/donut-wb.34e6fb275da9d834.webp)

Bu kod yalnızca ggplot2 kullanır: yığılmış bir sütun, polar koordinatlarda halkaya dönüşür. Etiketler de sayılarla aynı habitat sütunundan alınır.

Yedi kategori için etiketli yatay çubuk grafik, dilimlerden daha kolay karşılaştırma yapmanızı sağlar. Değerlerin renklere bakarak tahmin edilmesine gerek kalmaması için habitat sayı tablosunu her iki grafiğin yanında tutun.

Verilerinizi gruplandırıp pasta veya halka grafik olarak göstermeyi öğrendiğinize göre artık başka grafik türlerini de inceleyebilirsiniz. Miktarları incelemenin farklı bir yolu olan kareli grafiği deneyin.

## Kareli grafikler!

Kareli grafik, oranları karelerden oluşan bir ızgarayla gösterir. Analiz sırasında başka bir paket yüklemeden, önceden yüklenmiş ggplot2 ile oluşturabiliriz.

Gruplamak için verilerinizden bir bölüm seçin:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Etiketler oluşturup verilerinizi gruplayarak kareli grafik hazırlayın:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

En büyük kalan yöntemi, önce tam kareleri oluşturur, ardından kalan kareleri kesirleri en büyük olan kategorilere dağıtır. 1.000 karenin toplamı %100'dür; her kategori, tam payından bir karenin altında bir miktar farklılık gösterir. Renk adları, varsayılan bir sıralamaya değil kategorilere bağlıdır.

![kareli grafik](../../../../../translated_images/tr/waffle.aaa75c5337735a6e.webp)

Bir bütünün parçalarını göstermenin üç yolunu denediniz. Birini seçmeden önce kategorilerin örtüşmediğini ve sayılarının belirtilen toplama eşit olduğunu kontrol edin. Kesin sayıları erişilebilir tutun; parça-bütün görünümünden çok hassas karşılaştırmalar önemliyse çubuk grafik kullanın.

## 🚀 Meydan okuma

Aynı kategori sayılarını pasta grafik ve çubuk grafikle karşılaştırmak için ggplot2 kullanın. Kategori etiketlerini ve renklerini tutarlı kullanın; küçük farkları karşılaştırmayı hangi grafiğin kolaylaştırdığını açıklayın.

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Gözden Geçirme ve Bireysel Çalışma

Pasta, halka veya kareli grafiğin ne zaman kullanılacağı her zaman açık olmayabilir. Bu konuyla ilgili okuyabileceğiniz bazı makaleler:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Bu zor karar hakkında daha fazla bilgi edinmek için araştırma yapın.

## Ödev

[Excel'de deneyin](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->