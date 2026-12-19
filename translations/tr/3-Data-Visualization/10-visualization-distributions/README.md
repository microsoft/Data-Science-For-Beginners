# Dağılımları Görselleştirme

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Dağılımları Görselleştirme - _Görsel not: [@nitya](https://twitter.com/nitya)_ |

Önceki derste şüpheli kanat açıklığı değerlerini incelediniz ve kuş kategorilerini uzunluklarına göre karşılaştırdınız. Burada, listelenen türlerin ölçümlerinin nasıl dağıldığını keşfedeceksiniz. Şüpheli bir değer araştırılmayı hak eder; aykırı değer otomatik olarak hata anlamına gelmez.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Kuş veri kümesini keşfedin

Verileri incelemenin bir başka yolu da dağılımlarına, yani verilerin bir eksen boyunca nasıl düzenlendiğine bakmaktır. Örneğin, bu veri kümesinde Minnesota kuşlarının maksimum kanat açıklığı veya maksimum vücut kütlesinin genel dağılımını öğrenmek isteyebilirsiniz. 

Bu veri kümesindeki verilerin dağılımları hakkında bazı gerçekleri keşfedelim. Bu ders klasörünün kök dizinindeki _notebook.ipynb_ dosyasında Pandas, Matplotlib ve verilerinizi içe aktarın:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Ad                         | BilimselAdı         | Kategori              | Takım        | Familya   | Cins       | KorumaDurumu | MinUzunluk | MaksUzunluk | MinVücutKütlesi | MaksVücutKütlesi | MinKanatAçıklığı | MaksKanatAçıklığı |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Kara karınlı ıslıkçı ördek | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Kar kazı                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross kazı                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Büyük ak alınlı kaz  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Genel olarak, önceki derste yaptığımız gibi bir dağılım grafiği kullanarak verilerin dağılımını hızlıca görebilirsiniz:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![takıma göre maksimum uzunluk](../../../../translated_images/tr/scatter-wb.9d98b0ed7f0388af.webp)

Her nokta, biyolojik takıma göre gruplandırılmış bir türün santimetre cinsinden maksimum uzunluğunu gösterir. Bir ölçüm aralığına kaç türün düştüğünü görmek için histogram kullanın.

## Histogramlarla çalışma

Bir **histogram** sayısal değerleri, adı verilen aralıklara böler **kutular**, ve ardından her aralıktaki gözlem sayısını hesaplar. Adlandırılmış kategorilerden oluşan bir çubuk grafiğin aksine, yatay ekseni sayısal bir ölçeği izler. Burada, `kind='hist'` maksimum vücut kütlesinin histogramını çizer; her satır bir kuşu değil, bir türü sayar.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![tüm veri kümesindeki dağılım](../../../../translated_images/tr/dist1-wb.0d0cac82e2974fbb.webp)

Listelenen türlerin çoğunun maksimum vücut kütlesi 2.000 g'ın altındadır. Daha ayrıntılı görünüm için 10 yerine 30 kutu deneyin. Kutu seçimleri görünümü değiştirir, temel gözlemleri değil:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![daha büyük kutu parametresiyle tüm veri kümesindeki dağılım](../../../../translated_images/tr/dist2-wb.2c0a7a3499b2fbf5.webp)

Dağılımın tamamı **sağa çarpıktır**: gözlemlerin çoğu düşük değerlerde toplanır ve daha yüksek kütlelere doğru uzanan uzun bir kuyruk vardır. Daha küçük türleri incelemek için bir alt küme seçin; ancak filtreyi açıkça belirtin, çünkü yeni grafik artık tüm türleri temsil etmez.

Maksimum vücut kütlesi 1 g'dan büyük ve 60 g'dan küçük olan türleri seçin ve 40 kutu kullanın:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtrelenmiş histogram](../../../../translated_images/tr/dist3-wb.64b88db7f9780200.webp)

✅ Tam dağılıma dönmek için şunun yerine `birds['MaxBodyMass']` kullanın `filteredBirds['MaxBodyMass']`. Sütun seçmek ve satırları filtrelemek farklı işlemlerdir.

Histogramı renk ve etiketlerle güzelleştirmek için bazı hoş seçenekler de var:

Bir **2B histogram** iki sayısal ekseni dikdörtgen kutulara böler. Her dikdörtgenin rengi, ilgili aralık çiftine düşen gözlem sayısını gösterir. Maksimum vücut kütlesini gram cinsinden, maksimum uzunlukla santimetre cinsinden karşılaştırın:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Renk çubuğu korelasyonun gücünü değil, tür sayısını gösterir. Gözlemlerin nerede kümelendiğini inceleyin, ardından görünen ilişkinin farklı kutu seçimlerinde de devam edip etmediğini kontrol edin.

![2B grafik](../../../../translated_images/tr/2D-wb.ae22fdd33936507a.webp)

Histogramlar sayısal veriler için varsayılan olarak iyi çalışır. Metin verilerine göre dağılımları görmek isterseniz ne yapmalısınız? 

## Metin verilerini kullanarak veri kümesindeki dağılımları keşfedin 

Bu veri kümesinde kuş kategorisi, cinsi, türü ve familyasının yanı sıra koruma durumuyla ilgili de iyi bilgiler bulunuyor. Bu koruma bilgilerini inceleyelim. Kuşların koruma durumlarına göre dağılımı nasıl?

> ✅ Veri kümesinde koruma durumunu açıklamak için çeşitli kısaltmalar kullanılır. Bu kısaltmalar, türlerin durumlarını kataloglayan bir kuruluş olan [IUCN Kırmızı Liste Kategorileri](https://www.iucnredlist.org/)tarafından kullanılır.
> 
> - CR: Kritik tehlikede
> - EN: Tehlikede
> - EX: Tükenmiş
> - LC: Asgari endişe
> - NT: Tehdide yakın
> - VU: Hassas

Sayısal minimum kanat açıklıklarını koruma durumuna göre gruplandırın. Sayımların karşılaştırılabilir olması için her grupta aynı kutu sınırlarını kullanın. Burada sayımları **üst üste yığıyoruz** : toplam yükseklik, o kutudaki tüm türleri sayar. Buna karşılık, **üst üste bindirme**, çubukları yüksekliklerini toplamadan, şeffaf biçimde üst üste çizer. y ekseni bir sayımdır; kanat açıklığı ya da kütle değildir.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![kanat açıklığı ve koruma durumunun birleştirilmiş görünümü](../../../../translated_images/tr/histogram-conservation-wb.3c40450eb072c14d.webp)

Filtrelenmiş örneklemde 179 LC, 10 NT, 3 VU ve 1 EN türü vardır; EX ve CR için gözlem yoktur. Bu nedenle ham sayımlar çoğunlukla LC grubunu yansıtır; kanat açıklığının koruma durumunu öngördüğüne dair kanıt oluşturmaz. Bir iddiada bulunmadan önce oranları veya başka filtreleri karşılaştırın. Yukarıdaki tarihî görsel, ortak kutular ve yığılmış sürümden öncesine aittir; mevcut grafiğinizde kodda belirtilen etiketler ve sayımlar bulunmalıdır.

## Yoğunluk grafikleri

Bir **çekirdek yoğunluk tahmini (KDE)** sayısal bir dağılımın yumuşak bir tahminini çizer. Dikey eksen sayım değil, olasılık yoğunluğudur: normalize edilmiş eğrinin altındaki alan 1'dir. Bunun kuş popülasyonu yoğunluğuyla ilgisi yoktur; popülasyon yoğunluğunu hesaplamak için birim alan başına tek tek kuşların sayılması gerekir.

Yoğunluk grafikleriyle çalışmak için yeni bir çizim kitaplığına, [Seaborn'a](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

aşina olun. Seaborn'u yükleyip basit bir yoğunluk grafiği deneyin:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Yoğunluk grafiği](../../../../translated_images/tr/density1.8801043bd4af2567.webp)

Eğri, histogramla aynı minimum kanat açıklığı değerlerini özetler; ancak yüksekliği bir sayım çubuğunun yüksekliğiyle doğrudan karşılaştırılamaz. Şu kaynakta açıklandığı gibi, [Seaborn belgeleri](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) yumuşatma yapıyı gizleyebilir veya geçerli sınırların dışına taşabilir. Olağandışı gözlemler, verileri otomatik olarak çıkarmak için değil, araştırmak için bir nedendir.

Şimdi maksimum vücut kütlesinin dağılımını tahmin edin. Bu, mevcut histogramın yüksekliklerini yumuşatmaz; özgün gözlemlerden yoğunluğu tahmin eder:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![daha yumuşak vücut kütlesi eğrisi](../../../../translated_images/tr/density2.8e7647257060ff54.webp)

Bant genişliği **yumuşatma düzeyini** belirler. Daha küçük bir değer `bw_adjust` daha yerel değişimleri ortaya çıkarır; daha büyük bir değer ise daha fazla yumuşatma uygular. Seçeneklerden hiçbiri kendiliğinden daha doğru değildir:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![daha az yumuşatılmış vücut kütlesi eğrisi](../../../../translated_images/tr/density3.84ae27da82f31e6b.webp)

✅ Bu grafik türünde kullanılabilen parametreleri okuyun ve denemeler yapın!

Vücut kütlesi dağılımlarını biyolojik takıma göre karşılaştırın. Şu seçenekle `common_norm=False`, her grubun eğrisinin alanı 1 olur; böylece grup büyüklüklerini değil, şekilleri karşılaştırırsınız. Her eğriyi destekleyen veri miktarını göstermek için grafiğin yanında bir sayım tablosu bulundurun:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![takıma göre vücut kütlesi](../../../../translated_images/tr/density4.e9d6c033f15c500f.webp)

İki değişkeni de karşılaştırabilirsiniz. Çekirdek yoğunluk tahmini (KDE) yeterli sayıda değişken gözlem gerektirir. Tüm türleri nokta olarak tutun; ancak yoğunluğu yalnızca en az beş gözlemi ve tekil olmayan kovaryansı olan gruplar için tahmin edin (her iki yönde de değişkenlik). Bu eğitim amaçlı kontrol, istatistiksel güvenilirliği garanti etmez.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![üst üste bindirilmiş çoklu yoğunluklar](../../../../translated_images/tr/multi.56548caa9eae8d0f.webp)

Hassas durumundaki üç gözlem ve Tehlikede durumundaki tek gözlem, güvenilir olmayan yoğunluk konturları yerine nokta olarak görünmeye devam eder. Görünen gruplamayı yorumlamadan önce, daha büyük bir örneklemin bunu destekleyip desteklemeyeceğini araştırın.

## 🚀 Meydan okuma

Başka bir alanda kullanılan histogram örnekleri bulun. Hangi ölçüm gösteriliyor, her kutu neyi sayıyor ve kutu genişliği anlatıyı nasıl etkiliyor? Daha karmaşık bir grafik kendiliğinden daha kullanışlı değildir.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Gözden geçirme ve bireysel çalışma

Bu derste, Matplotlib'i kullandınız ve daha gelişmiş grafikler göstermek için Seaborn ile çalışmaya başladınız. Seaborn'da `kdeplot` "bir veya daha fazla boyutta sürekli olasılık yoğunluğu eğrisi" olan [belgeleri](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) inceleyerek nasıl çalıştığını anlayın.

## Ödev

[Becerilerinizi uygulayın](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->