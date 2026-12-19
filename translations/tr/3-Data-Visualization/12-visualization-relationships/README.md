# İlişkileri Görselleştirme: Tüm About Honey 🍯

|![ Sketchnnotu: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|İlişkileri Görselleştirme - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

Doğa odaklı örneklerimize devam ederek, [Amerika Birleşik Devletleri Tarım Bakanlığı](https://www.nass.usda.gov/About_NASS/index.php)verilerinden türetilen bir veri kümesini kullanarak bal üretimi, koloni sayıları, verim ve fiyat arasındaki ilişkileri inceleyin. Satırlar bal çeşitlerini değil, eyaletleri ve yılları tanımlar.

Bu tarihsel veri kümesi, 1998–2012 arasında 44 ABD eyaletinden 626 gözlem içerir; her satır, raporlama yapan bir eyalet-yılını temsil eder. Kapsam yıllara göre değişir. Fiyatlar, enflasyona göre düzeltilmemiş nominal USD/lb değerleridir/Fiyatlar nominal USD/lb cinsindendir (enflasyona göre düzeltilmemiştir); üretim pound, koloni başına verim ise koloni başına pound cinsinden ölçülür. Bu gözlemler ilişkileri ortaya çıkarabilir ancak arı sağlığındaki değişimlere neyin neden olduğunu belirleyemez veya günümüz koşullarını açıklayamaz.

Bir eyalette üretim ve fiyatın nasıl değiştiğini inceleyebilir ya da eyaletler arasındaki koloni başına verimi karşılaştırabilirsiniz. Bu dönem, [koloni çöküş bozukluğu](https://npic.orst.edu/envir/ccd.html)hakkındaki raporlarla örtüşür; ancak bu veri kümesi söz konusu bozukluğa, hastalığa veya tek tek arıların sağlığına ilişkin doğrudan ölçümler içermez.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Bu derste, değişkenler arasındaki ilişkileri görselleştirmek için daha önce kullandığınız Seaborn kütüphanesinden yararlanabilirsiniz. Özellikle Seaborn'un, dağılım grafikleri ve çizgi grafiklerini kullanarak “ `relplot` değişkenler arasındaki[istatistiksel ilişkileri](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)hızlıca görselleştirmeye olanak tanıyan işlevi ilgi çekicidir; bu grafikler veri bilimcilerin değişkenlerin birbiriyle nasıl ilişkili olduğunu daha iyi anlamasına yardımcı olur.

## Dağılım grafikleri

Bal fiyatının eyalet başına yıldan yıla nasıl değiştiğini göstermek için bir dağılım grafiği kullanın. Seaborn, `relplot`kullanarak eyalet verilerini gruplandırır ve hem kategorik hem de sayısal veriler için veri noktalarını gösterir. 

Önce verileri ve Seaborn'u içe aktaralım:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Bal verilerinde yıl ve pound başına fiyat gibi ilgi çekici birkaç sütun olduğunu görebilirsiniz. Bu verileri ABD eyaletlerine göre gruplandırarak inceleyelim:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Balın pound başına fiyatı ile ABD'deki menşe eyaleti arasındaki ilişkiyi göstermek için temel bir dağılım grafiği oluşturun. Tüm eyaletleri gösterecek kadar uzun bir `y` eksen oluşturun:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![dağılım grafiği 1](../../../../translated_images/tr/scatter1.5e1aa5fd6706c5d1.webp)

Şimdi aynı verileri, fiyatın yıllar içindeki değişimini göstermek için bal renk paletiyle gösterin. Yıldan yıla değişimi göstermek üzere bir 'hue' parametresi ekleyebilirsiniz:

> ✅ Yıl gibi sıralı değerler için, açıktan koyuya belirgin bir geçiş içeren sıralı bir palet seçin. Bkz. [Seaborn'un renk paleti kılavuzu](https://seaborn.pydata.org/tutorial/color_palettes.html). Bir açıklama ve tablo biçiminde alternatif sunun; renk, her okuyucu için tek başına erişilebilir değildir.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![dağılım grafiği 2](../../../../translated_images/tr/scatter2.c0041a58621ca702.webp)

Yalnızca renklere güvenmek yerine bir eyaletin gerçek değerlerini inceleyin. Arizona'da nominal fiyat, dönemin sonunda başına göre daha yüksektir; ancak her yıl artmamıştır:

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


Yılı kodlamanın bir başka yolu da renk yerine nokta boyutunu kullanmaktır. Daha büyük noktalar daha yüksek fiyatları değil, daha sonraki yılları temsil eder; yatay konum ise fiyatı gösterir. Boyut açıklaması, okuyucuların bu iki kodlamayı birbirinden ayırt etmesine yardımcı olur:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Noktaların boyutlarının giderek arttığını görebilirsiniz.

![dağılım grafiği 3](../../../../translated_images/tr/scatter3.3c160a3d1dcb36b3.webp)

Üretimdeki değişimler fiyat örüntülerini açıklamaya yardımcı olabilir mi? Bu, araştırılması gereken bir sorudur; bir sonuç değildir. Bu kayıtlar tek başına arzı, talebi, enflasyonu, raporlama değişikliklerini veya çevresel etkileri birbirinden ayıramaz. Önce yıllık özetleri karşılaştırın.

## Çizgi grafikleri

Soru: Balın pound başına fiyatı yıldan yıla belirgin biçimde artıyor mu? Bunu en kolay tek bir çizgi grafiği oluşturarak görebilirsiniz:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Eyalet fiyatı ortalaması, her yıl artmasa da tüm dönem boyunca genel olarak yükselir. Örneğin, 2002'de yaklaşık $1.37/lb düzeyinden 2003'te $1.49/lb düzeyine yükselir, ardından 2004'te $1.28/lb düzeyine düşer. Raporlama yapan eyalet sayısı da 2004'te 44'ten 41'e değişir.

![çizgi grafiği 1](../../../../translated_images/tr/line1.f36eb465229a3b1f.webp)

✅ Grafik oluşturmadan önce verileri açıkça toplulaştırıyoruz: `mean_price` raporlama yapan eyaletlerin ağırlıksız fiyat ortalamasıdır; üretime göre ağırlıklandırılmış ulusal fiyat değildir. `totalprod` ve `numcol` raporlama yapan eyaletlerin toplamlarıdır. `yieldpercol` toplam üretimin toplam koloni sayısına bölünmesidir (koloni sayısına göre ağırlıklandırılmış bir verimdir). `estimator=None, errorbar=None` ikinci bir toplulaştırmayı veya bootstrap güven bandını önler. Eyalet ortalamasının çevresindeki bir aralık, ulusal toplamla ilgili belirsizliği ifade etmez. Bkz. [Seaborn'un ilişkisel veriler eğitimi](https://seaborn.pydata.org/tutorial/relational.html).

Raporlama yapan eyaletlerde bal üretimi 2002'den 2003'e arttı mı, azaldı mı? Yıllık toplamları karşılaştırın:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![çizgi grafiği 2](../../../../translated_images/tr/line2.a5b3493dc01058af.webp)

Üretim, 2002'de 171.265.000 lb iken 2003'te 181.372.000 lb'ye yükselir; her iki yılda da 44 eyalet raporlama yapmıştır. Bu dönemde hem üretim hem de eyaletlerin ortalama fiyatı yükselmiştir; “daha az üretim daha yüksek fiyat demektir” şeklindeki basit bir açıklama bu karşılaştırmayı açıklamaz.

Bu karşılaştırma, fiyat değişiminin nedenini ortaya koymaz. Ardından, yıllık toplamların gizlediği örüntüleri görmek için eyalet düzeyindeki gözlemleri inceleyin.

## Yüzey ızgaraları

Bir **yüzey ızgarası** gözlem grupları için aynı grafiği ayrı panellerde tekrarlar. Burada her panel, aynı eksen değişkenlerini ve ölçeklerini kullanarak bir yılı gösterir; bu da karşılaştırmayı kolaylaştırır. On beş yıllık panel bile oldukça fazladır: okuyucuların sonucu hâlâ takip edebileceğinden emin değilseniz hem eyalete hem de yıla göre ayırmaktan kaçının.

Kullanmaya devam ederek bir yüzey ızgarası oluşturun: `relplot` önerildiği gibi [Seaborn belgeleri](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Her nokta, bir eyalet/yıl gözlemidir. Farklı eyaletleri bir çizgiyle birleştirmeyin: bu eksen boyunca doğal bir sıralamaları yoktur. Her yıldaki verim ve koloni sayısını, her satırda üç yüzey olacak şekilde karşılaştırın:

![yüzey ızgarası](../../../../translated_images/tr/facet.6a34851dcd540050.webp)

Olağan dışı derecede yüksek koloni sayısı veya verime sahip eyaletleri arayın ve ilgilendiğiniz noktaları tablodaki değerlerle doğrulayın. Panellerin birbirine benzemesi, koşulların değişmediğini kanıtlamaz.

## Çift çizgili grafikler

Bir **çift eksenli çizgi grafiği** tek bir yatay ekseni paylaşır, ancak her seriye ayrı bir dikey ölçek verir. Matplotlib'in [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) özelliği, farklı birimlere sahip toplam koloni sayısını koloni başına verimle karşılaştırmanızı sağlar. Her çizgiyi, kendi etiketli eksenine göre okuyun:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![üst üste bindirilmiş grafikler](../../../../translated_images/tr/dual-line.a4c28ce659603fab.webp)

Çift eksenlerin ölçekleri birbirinden bağımsız seçilir: çizgilerin kesişmesi, değerlerin eşit olduğu veya nedensellik bulunduğu anlamına gelmez. Daha az belirsiz bir alternatif olarak dikey hizalı ayrı grafikler deneyin. Yukarıdaki tarihsel görseller önceki sürümleri örneklemektedir; çalıştırılabilir örnekler artık raporlama yapan eyaletlerin toplamlarını, ağırlıklı verimi ve dağılım grafiklerini gösteren yüzeyleri açıkça sunmaktadır. Yalnızca 1998–2012 dönemine ilişkin yorum yapın ve `annual['states']` kapsamdaki değişiklikleri kontrol edin.

Haydi arılar, haydi!!

🐝❤️

## 🚀 Meydan okuma

Bu derste, yüzey ızgaraları da dâhil olmak üzere dağılım grafiklerinin ve çizgi ızgaralarının diğer kullanımlarını biraz daha öğrendiniz. Farklı bir veri kümesiyle, belki bu derslerden önce kullandığınız bir veri kümesiyle, bir yüzey ızgarası oluşturmayı deneyin. Oluşturmanın ne kadar sürdüğüne ve bu teknikleri kullanırken kaç ızgara çizeceğiniz konusunda neden dikkatli olmanız gerektiğine bakın.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Gözden geçirme ve bireysel çalışma

Çizgi grafikleri basit veya oldukça karmaşık olabilir. Çizgi grafikleri oluşturmanın çeşitli yolları hakkında biraz [Seaborn belgelerini](https://seaborn.pydata.org/generated/seaborn.lineplot.html) okuyun. Bu derste oluşturduğunuz çizgi grafiklerini belgelerde listelenen diğer yöntemlerle geliştirmeyi deneyin.

## Ödev

[Arı kovanına dalın](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->