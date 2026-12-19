# Oranları Görselleştirme

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Oranları Görselleştirme - _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

Bu derste, **oranları**: kategori sayılarının toplam gözlem sayısına bölünmesiyle elde edilen değerleri görselleştireceksiniz. Agaricus/Lepiota mantar veri kümesi, 23 sütunda 8.124 varsayımsal örnek içerir. Satır sayısı, farklı türlerin sayısını veya doğadaki bolluklarına ilişkin bir tahmini göstermez.

Bu örnekler veri analizini öğrenmek içindir; gerçek bir mantarın yenmesinin güvenli olup olmadığına karar vermek için değildir. Bütünün parçalarını göstermenin üç yolunu karşılaştıracaksınız:

- Pasta grafikleri 🥧
- Halka grafikleri 🍩
- Waffle grafikleri 🧇

> 💡 Mantar veri kümesini incelemek için bu dersteki Matplotlib ve PyWaffle örneklerini kullanın. Microsoft'un [Charticulator deposu](https://github.com/microsoft/charticulator) arşivlenmiştir; buradaki eski eğitimler zorunlu veya sürdürülen bir öğrenme yolu değildir.

## [Ders öncesi sınav](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Mantarlarınızı tanıyın 🍄

Mantarlar oldukça ilginçtir. İncelemek için bir veri kümesi içe aktaralım:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Analiz için harika veriler içeren bir tablo yazdırılır:


| sınıf     | şapka şekli | şapka yüzeyi | şapka rengi | ezilme | koku    | lamel bağlantısı | lamel aralığı | lamel boyutu | lamel rengi | sap şekli | sap kökü | halka üzerinin sap yüzeyi | halka altının sap yüzeyi | halka üzerinin sap rengi | halka altının sap rengi | örtü türü | örtü rengi | halka sayısı | halka türü | spor baskısı rengi | popülasyon | yaşam alanı |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Zehirli | Dışbükey    | Pürüzsüz      | Kahverengi     | Ezilme | Keskin | Serbest            | Yakın        | Dar    | Siyah      | Genişleyen   | Eşit      | Pürüzsüz                   | Pürüzsüz                   | Beyaz                  | Beyaz                  | Kısmi   | Beyaz      | Bir         | Sarkık   | Siyah             | Dağınık  | Kentsel   |
| Yenilebilir    | Dışbükey    | Pürüzsüz      | Sarı    | Ezilme | Badem  | Serbest            | Yakın        | Geniş     | Siyah      | Genişleyen   | Topuz       | Pürüzsüz                   | Pürüzsüz                   | Beyaz                  | Beyaz                  | Kısmi   | Beyaz      | Bir         | Sarkık   | Kahverengi             | Çok sayıda   | Otlar |
| Yenilebilir    | Çan      | Pürüzsüz      | Beyaz     | Ezilme | Anason   | Serbest            | Yakın        | Geniş     | Kahverengi      | Genişleyen   | Topuz       | Pürüzsüz                   | Pürüzsüz                   | Beyaz                  | Beyaz                  | Kısmi   | Beyaz      | Bir         | Sarkık   | Kahverengi             | Çok sayıda   | Çayırlar |
| Zehirli | Dışbükey    | Pullu       | Beyaz     | Ezilme | Keskin | Serbest            | Yakın        | Dar    | Kahverengi      | Genişleyen   | Eşit      | Pürüzsüz                   | Pürüzsüz                   | Beyaz                  | Beyaz                  | Kısmi   | Beyaz      | Bir         | Sarkık   | Siyah             | Dağınık  | Kentsel   |

Sütunlarda kategoriler metin kullanılarak açıklanır. Oranları çizmek için her kategorideki satırları sayın; kategori adlarına gelişigüzel sayılar atamanız gerekmez. Dersin pandas 2.3 öğretim profilinde bu metin sütunları şu `object` dtype (veri türünü):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Çıktı şöyledir:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Daha yeni pandas sürümleri bunun yerine özel bir string dtype çıkarımı yapabilir; dolayısıyla yukarıdaki liste farklılık gösterebilir. Aşağıdaki isteğe bağlı dönüştürme, algılanan metin sütunlarını pandas'ın `category` dtype değerine dönüştürür; sayım adımları metin sütunlarıyla da kategorik sütunlarla da çalışır.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` yenilebilir gruba göre gruplanmış yeni bir özet/zehirli sınıfıdır; içindeki özgün satırlar `mushrooms` kullanılabilir durumda kalır. `count()` her sütundaki eksik olmayan girdileri sayar. Burada bu sayımlar eşittir; çünkü bu grafiklerde kullanılan sütunlarda eksik değer yoktur.


| Sınıf | Örnek sayısı | 8.124 örneğin oranı |
| --- | ---: | ---: |
| Yenilebilir | 4,208 | 51.8% |
| Zehirli | 3,916 | 48.2% |

Bu kısa tablo, aşağıda kullanılan sayımları özetler. Kaynak `population` sütununda “Scattered” gibi kategori etiketleri bulunur; `edibleclass['population']` ise eksik olmayan girdilerin **sayısını**, ölçülmüş bir mantar popülasyonunu değil, verir.

Sınıf kategorisi etiketlerinizi bu tablodaki sıraya göre oluşturursanız bir pasta grafiği hazırlayabilirsiniz:

## Pasta!

Bir **pasta grafiği** bir daireyi, sayılarla orantılı dilimlere ayırır. Birbirini dışlayan ve birlikte belirtilen bütünün tamamını oluşturan kategoriler kullanın. Okuyucuların dilim açılarına bakarak değer tahmini yapmak zorunda kalmaması için grafiğin yanında bir sayım tablosu bulundurun.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

İşte bu iki mantar sınıfına göre verilerin oranlarını gösteren bir pasta grafiği. Etiketlerin sırasını doğru belirlemek özellikle burada oldukça önemlidir; bu nedenle etiket dizisinin oluşturulma sırasını doğruladığınızdan emin olun!

![pasta grafiği](../../../../translated_images/tr/pie1-wb.e201f2fcc3354131.webp)

## Halka grafikleri!

Görsel açıdan biraz daha ilgi çekici bir pasta grafiği, ortasında boşluk bulunan halka grafiğidir. Verilerimize bu yöntemle bakalım.

Mantarların yetiştiği çeşitli yaşam alanlarına göz atın:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Burada verilerinizi yaşam alanına göre gruplandırıyorsunuz. Listede 7 yaşam alanı var; halka grafiğiniz için bunları etiket olarak kullanın:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![halka grafiği](../../../../translated_images/tr/donut-wb.be3c12a22712302b.webp)

Bu kod, pastanın ortasına beyaz bir daire ekler. Değiştirerek `0.40` temel oranları değil, deliğin yarıçapını ayarlayabilirsiniz. Yedi kategori için etiketli yatay çubuk grafik, dilimleri karşılaştırmaktan çoğu zaman daha kolaydır.

Etiketleri değiştirmek için halka grafiklerini çeşitli şekillerde düzenleyebilirsiniz. Özellikle okunabilirliği artırmak için etiketler vurgulanabilir. Daha fazla bilgi için [belgelere](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Artık verilerinizi nasıl gruplayacağınızı ve pasta ya da halka grafiğiyle nasıl göstereceğinizi bildiğinize göre başka grafik türlerini de inceleyebilirsiniz. Miktarları incelemenin farklı bir yolu olan waffle grafiğini deneyin.

## Waffle grafikleri!

“Waffle” grafiği, oranları karelerden oluşan bir ızgara şeklinde gösterir. Kullanmak için [PyWaffle'ı](https://pywaffle.readthedocs.io/) şu ortamdan [ortak ders ortamı](../../INSTALLATION.md)kullanın; analiz hücrelerinin içine paket kurmak yerine not defterini açmadan önce hazırlayın.

Gruplamak için verilerinizden bir bölüm seçin:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Etiketler oluşturup verilerinizi gruplayarak bir waffle grafiği oluşturun:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

1.000 karonun her biri gözlemlerin yaklaşık %0,1'ini temsil eder. Kesin kotaları aşağı yuvarlayıp kalan karoları en büyük kesirli kalanlara atamak, toplamın tam olarak 1.000 olmasını sağlar; her kategori kesin payından bir karodan daha az farklıdır. Etiketler ve renkler aynı kategori dizinini izlediğinden aralarında fark edilmeden uyumsuzluk oluşamaz. Bu varsayımsal örnekler analiz içindir; mantarların yenilebilirliği hakkında asla yol göstermez.

![waffle grafiği](../../../../translated_images/tr/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle, paketlenmiş Font Awesome kaynaklarındaki simgeleri de destekler; kullanılabilir simgeler yüklenen sürüme bağlıdır. Simge kullanmayı denerseniz boyutlarını tutarlı tutun ve yalnızca renklere güvenmek yerine sayıları veya yüzdeleri metin olarak da belirtin.

Bir bütünün parçalarını göstermenin üç yolunu denediniz. Bunlardan birini seçmeden önce kategorilerin çakışmadığını ve sayılarının belirtilen toplamı verdiğini kontrol edin. Kesin sayıları erişilebilir tutun; bütünün parçaları görünümünden çok kesin karşılaştırmalar önemliyse çubuk grafik kullanın.

## 🚀 Meydan okuma

Aynı kategori sayılarını pasta grafiği ve çubuk grafikle karşılaştırmak için Matplotlib kullanın. Kategori etiketlerini ve renkleri tutarlı tutun; küçük farkları karşılaştırmayı hangi grafiğin kolaylaştırdığını açıklayın.

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Tekrar ve bireysel çalışma

Bazen pasta, halka veya waffle grafiğinin ne zaman kullanılacağı açık olmayabilir. Bu konuyla ilgili okuyabileceğiniz bazı makaleler şunlardır:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Bu zor seçim hakkında daha fazla bilgi edinmek için araştırma yapın.

## Ödev

[Excel'de deneyin](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->