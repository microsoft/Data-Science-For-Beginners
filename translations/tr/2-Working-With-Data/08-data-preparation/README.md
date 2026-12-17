# Verilerle Çalışma&#58; Veri Hazırlığıion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Veri Hazırlama &#45; _Görsel not&#58; [@nitya](https://twitter.com/nitya)_ |

## [Ders Öncesi Kısa Sınav](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Kaynağına bağlı olarak ham veriler, analiz ve modellemede zorluklara yol açabilecek tutarsızlıklar içerebilir&#46; Başka bir deyişle bu veriler “kirli” olarak sınıflandırılabilir ve temizlenmeleri gerekir&#46; Bu derste eksik, hatalı veya tamamlanmamış verilerle ilgili zorlukları ele almak üzere verileri temizleme ve dönüştürme tekniklerine odaklanacağız&#46; Bu derste ele alınan konularda Python ve Pandas kütüphanesi kullanılacak ve işlemler [bu dizindeki not defterinde gösterilecek](notebook.ipynb) &#46;

Python gereksinimlerinin kök dizindeki tanımlarını kullanın ve bu dersin dizininden çalıştırın&#46; Not defteri, toplama işlemi sırasında bilerek bir `TypeError` içeren bir diziyi toplarken ortaya çıkar `None`; açıklamayı okuyun, ardından sonraki hücreyle devam edin&#46; Bu tek hücre `raises-exception` sınırları belirlenmiş doğrulama için etiketlenmiştir&#46; Yalnızca yorum içeren alıştırma hücreleri ve son TODO, tamamlanmış çözümler değil, öğrencinin çalışmasıdır&#46;

Doldurulmuş sütunları açıkça atayın; örneğin `df['age'] = df['age'].fillna(df['age'].median())`&#46; Şunu kullanmayın `df['age'].fillna(..., inplace=True)`&#58; seçilmiş bir Series&#39;i değiştirmek, özellikle pandas Copy&#45;on&#45;Write kullanırken, üst öğesini güvenilir biçimde güncellemez&#46; İleriye doğru ve/geriye doğru doldurma, `.ffill()` kullanır ve `.bfill()`; bunları yalnızca satır sıralaması anlamlı bir ilişki taşıyorsa kullanın&#46;

Birbirine çok benzeyen kayıtlar için, `.str.strip()` yalnızca uçlardaki boşlukları temizler; `.str.replace(r'\s+', ' ', regex=True).str.strip()` ise iç boşlukları da birleştirir&#46; Eşleşen adlar incelenmesi gereken adaylardır, **benzersiz kişi kimlikleri değildir**. Not defteri, adayları işaretler ve kişileri sessizce silmek yerine farklı kimlikleri ve satın alma kayıtlarını korur&#46;

## Öğrenme hedefleri ve ön koşullar

07&#46; dersten sonra eksik değerleri inceleyebilecek, bir temizleme stratejisi seçip gerekçelendirebilecek ve yinelenen bir kayıtla olası bir ortak adı birbirinden ayırt edebileceksiniz&#46; Kök Python ortamı gerekli kütüphaneleri sağlar; hizmet hesabı gerekmez&#46; Özgün değerleri koruyun ve kararlarınızı başka birinin inceleyebilmesi için her dönüşümü açıklayın&#46;

## Veri temizliğinin önemi

- **Kullanım ve yeniden kullanım kolaylığı**: Veriler düzgün biçimde düzenlenip normalleştirildiğinde aranması, kullanılması ve başkalarıyla paylaşılması kolaylaşır&#46;

- **Tutarlılık**: Veri bilimi çoğu zaman birden fazla veri kümesiyle çalışmayı gerektirir; farklı kaynaklardan gelen veri kümelerinin birleştirilmesi gerekir&#46; Her veri kümesinde ortak bir standartlaştırma olduğundan emin olmak, tümü tek bir veri kümesinde birleştirildiğinde verilerin kullanılabilir kalmasını sağlar&#46;

- **Model kalitesi**: Uygun temizleme model kalitesini artırabilir; gerekçesiz atama veya silme de yanlılığa yol açabilir&#46; Öğrenilen ön işlem adımlarını yalnızca eğitim verilerine uygulayın ve her temizleme adımının yararlı olduğunu varsaymak yerine etkisini değerlendirin&#46;

## Yaygın temizleme hedefleri ve stratejileri

- **Bir veri kümesini inceleme**: Veri keşfi, [daha sonraki bir derste](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) ele alınır ve temizlenmesi gereken verileri keşfetmenize yardımcı olabilir&#46; Bir veri kümesindeki değerleri görsel olarak gözlemlemek, geri kalanının nasıl görüneceğine dair beklentiler oluşturabilir veya çözülebilecek sorunlar hakkında fikir verebilir&#46; Keşif; temel sorgulama, görselleştirme ve örneklemeyi içerebilir&#46;

-  **Biçimlendirme**: Kaynağına bağlı olarak verilerin sunuluş biçiminde tutarsızlıklar olabilir&#46; Bu durum, değerin aranması ve gösterilmesi sırasında sorunlara yol açabilir; değer veri kümesinde bulunmasına rağmen görselleştirmelerde veya sorgu sonuçlarında düzgün biçimde gösterilmeyebilir&#46; Yaygın biçimlendirme sorunları arasında boşlukların, tarihlerin ve veri türlerinin ele alınması yer alır&#46; Biçimlendirme sorunlarını çözmek genellikle verileri kullanan kişilere bağlıdır&#46; Örneğin tarih ve sayıların nasıl gösterileceğine ilişkin standartlar ülkeden ülkeye değişebilir&#46; 

- **Yinelenen kayıtlar**: Yinelenen satırlar, yanlışlıkla yinelenen bir içe aktarma işleminden, meşru bir yinelenen olaydan veya bire&#45;çok bir birleştirmeden kaynaklanabilir&#46; Herhangi bir şeyi kaldırmadan önce tek bir kaydın neyi temsil ettiğini tanımlayın&#46; Yinelenen kayıtları tekrarlanan değerlerden ayırt etmek için tanımlayıcıları ve toplamları kontrol edin&#46;

- **Eksik Veriler**: Eksik veriler hatalara, ayrıca zayıf veya yanlı sonuçlara yol açabilir&#46; Bazen bu sorunlar verileri yeniden “yükleyerek”, Python gibi hesaplama ve kodlarla eksik değerleri doldurarak ya da değeri ve onunla ilişkili verileri kaldırarak çözülebilir&#46; Verilerin eksik olmasının pek çok nedeni vardır ve bu eksik değerleri gidermek için yapılacaklar, ilk olarak nasıl ve neden eksik olduklarına bağlı olabilir&#46; 

## DataFrame bilgilerini inceleme
>
> **Öğrenme hedefi:** Bu alt bölümün sonunda pandas DataFrame&#39;lerinde saklanan veriler hakkında genel bilgileri bulma konusunda rahat olmalısınız&#46;

Verilerinizi pandas&#39;a yüklediğinizde, büyük olasılıkla bir DataFrame içinde yer alacaktır(önceki [derse](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) ayrıntılı bir genel bakış için başvurun)&#46; Ancak DataFrame&#39;inizdeki veri kümesi 60&#46;000 satır ve 400 sütundan oluşuyorsa, üzerinde çalıştığınız verileri anlamaya nereden başlayabilirsiniz? Neyse ki, [pandas](https://pandas.pydata.org/) bir DataFrame&#39;in genel bilgilerine ve ilk birkaç ile son birkaç satırına hızla göz atmak için kullanışlı araçlar sunar&#46;

Bu işlevselliği incelemek için Python scikit&#45;learn kütüphanesini içe aktaracak ve ikonik bir veri kümesi kullanacağız&#58; **Iris veri kümesi**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |çanak yaprağı uzunluğu (cm)|çanak yaprağı genişliği (cm)|taç yaprağı uzunluğu (cm)|taç yaprağı genişliği (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Öncelikle, `info()` yöntemi, bir `DataFrame`içeriğinin özetini yazdırmak için kullanılır&#46; Neler olduğuna bakmak için bu veri kümesini inceleyelim&#58;

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Bundan, *Iris* veri kümesinin dört sütunda 150 kayıt içerdiğini ve boş değer bulunmadığını biliyoruz&#46; Tüm veriler 64 bit kayan noktalı sayılar olarak saklanır&#46;

- **DataFrame.head()**: Ardından, `DataFrame`içeriğini kontrol etmek için `head()` yöntemini kullanırız&#46; Şimdi `iris_df` ilk birkaç satırının nasıl göründüğüne bakalım&#58;

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Buna karşılık, `DataFrame`son birkaç satırını kontrol etmek için `tail()` yöntemini kullanırız&#58;

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Önemli nokta:** Bir DataFrame&#39;deki bilgilere ilişkin meta verilere ya da ilk ve son birkaç değere göz atmak bile üzerinde çalıştığınız verilerin boyutu, şekli ve içeriği hakkında hemen fikir edinmenizi sağlayabilir&#46;

## Eksik Verilerle Çalışma
>
> **Öğrenme hedefi:** Bu alt bölümün sonunda DataFrame&#39;lerdeki boş değerleri nasıl değiştireceğinizi veya kaldıracağınızı bilmelisiniz&#46;

Birçok veri kümesi eksik değerler içerir&#46; Bunları nasıl ele aldığınız hem analizinizi hem de analize dayanarak alınan kararları etkileyebilir&#46;

Daha önce gördüğünüz işaretleyicilerden biri `NaN`veya Sayı Değil&#39;dir&#46; Bu, pandas&#39;ın eksik bir sayısal gözlemi temsil etmek için yaygın olarak kullandığı özel bir kayan noktalı değeridir&#46;

Eksik değer işaretleyicisi veri türüne bağlıdır&#58; kayan noktalı sütunlarda genellikle `NaN`, tarih&#45;saat sütunlarında `NaT`ve nullable pandas türlerinde ise `pd.NA`kullanılır&#46; Python&#39;daki `None` de object sütunlarında bulunabilir veya sütunun eksik değer işaretleyicisine dönüştürülebilir&#46; Bu işaretleyicilerle değerleri doğrudan karşılaştırmak yerine `isna()`/`notna()` kullanın ve bir işlem seçmeden önce veri türünü inceleyin&#46;

İnceleyin `NaN` ve `None` bu dersin [not defterindeki](notebook.ipynb)&#46; Bilerek eklenen `TypeError` her pandas indirgeme işleminin davranışını değil, bir NumPy object dizisini gösterir&#46;

- **Boş değerleri algılama**: &#39;da `pandas`ve `isnull()` yöntemleri, boş verileri algılamak için başlıca yöntemlerinizdir&#46; Her ikisi de verileriniz üzerinde Boolean maskeler döndürür&#46; Şunun için `notnull()` kullanacağız&#58; `numpy` değerler&#58; `NaN` değerleri&#58;

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Çıktıya dikkatlice bakın&#46; Sıfır geçerli bir sayıdır, eksik değer değildir&#46; Buradaki boş dize `''` de mevcut bir değer olarak ele alınır&#46; Kaynağınız bilinmeyen değerleri belirtmek için boş dize kullanıyorsa, bu kuralı kaydedin ve analizden önce açıkça bir eksik değer işaretleyicisine dönüştürün&#46;

Şimdi bunu tersine çevirelim ve bu yöntemleri pratikte kullanacağınız biçime daha yakın şekilde kullanalım&#46; Boolean maskeleri doğrudan bir ``Series`` veya ``DataFrame`` indeksi olarak kullanabilirsiniz; bu, belirli eksik (veya mevcut) değerlerle çalışırken işe yarayabilir&#46;

> **Önemli nokta**: Hem `isnull()` hem de `notnull()` yöntemleri, bunları bir `DataFrame`Series içinde kullandığınızda benzer sonuçlar üretir&#58; sonuçları ve bu sonuçların indeksini gösterirler; bu da verilerinizle uğraşırken size çok yardımcı olur&#46;

- **Boş değerleri kaldırma**: pandas, bir `Series` içindeki eksik girdileri veya bir `DataFrame`içindeki satırları ve sütunları kaldırabilir&#46; Veri kümesinin boyutu tek başına silme işlemini haklı çıkarmaz&#58; önce değerlerin neden eksik olduğunu ve kaldırmanın sonuçlarınızı yanlı hâle getirip getirmeyeceğini değerlendirin&#46; İşlemi görmek için şuraya dönün&#58; `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Sonucu geri atamadan önce, `example1.dropna()` ile aynı değerleri seçer `example1[example1.notnull()]`&#46; Sonucu atamak, değişkenimizi filtrelenmiş Series ile değiştirir; kalan indeks etiketleri 0 ve 2 olarak kalır&#46;

Çünkü `DataFrame`iki boyutludur; bu da verileri kaldırmak için daha fazla seçenek sunar&#46;

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Sütunlardan ikisinin `NaN`değerlerine yer açmak için kayan noktalı sayılara dönüştürüldüğünü fark ettiniz mi?)

Bir `DataFrame`içindeki tek bir değeri kaldıramazsınız; bu nedenle satırların veya sütunların tamamını kaldırmanız gerekir&#46; Ne yaptığınıza bağlı olarak bunlardan birini tercih edebilirsiniz; bu yüzden pandas her ikisi için de seçenekler sunar&#46; Veri biliminde sütunlar genellikle değişkenleri, satırlar ise gözlemleri temsil ettiğinden, veri satırlarını kaldırma olasılığınız daha yüksektir; `dropna()` için varsayılan ayar, herhangi bir boş değer içeren tüm satırları kaldırmaktır&#58;

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Gerekirse sütunlardaki NA değerlerini kaldırabilirsiniz&#46; Bunu yapmak için `axis=1` kullanın&#58;

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Bunun, özellikle daha küçük veri kümelerinde, saklamak isteyebileceğiniz çok miktarda veriyi kaldırabileceğine dikkat edin&#46; Ya yalnızca birkaç, hatta tüm boş değerleri içeren satırları veya sütunları kaldırmak istiyorsanız? Bu ayarları `dropna` içinde `how` ve `thresh` parametreleriyle belirtirsiniz&#46;

Varsayılan olarak, `how='any'`&#46; Kullanılabilir seçenekleri incelemek için `help(example2.dropna)` kullanın&#46; Ayarı `how='all'` kullanmak, yalnızca tüm değerleri eksik olan satırları veya sütunları kaldırır&#46; Örneğimize tamamen boş bir sütun ekleyelim&#58;

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

parametresi daha ayrıntılı denetim sağlar&#58; tutulabilmesi için bir satır veya sütunun sahip olması gereken `thresh` sayısını belirlersiniz&#58; *boş olmayan* değer&#58;

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Burada, yalnızca iki boş olmayan değer içerdiği için ilk ve son satır kaldırılmıştır&#46;

- **Eksik değerleri doldurma**: Veri kümenize bağlı olarak, bazen eksik değerleri silmek yerine geçerli değerlerle doldurmak daha mantıklı olabilir. Bunu yapmak için `isnull` kullanabilirsiniz; ancak bu, özellikle doldurmanız gereken çok sayıda değer varsa zahmetli olabilir. Veri biliminde bu kadar yaygın bir işlem olduğundan pandas, `fillna`fonksiyonunu sunar. Bu fonksiyon, `Series` ya da `DataFrame` nesnesinin bir kopyasını döndürür ve eksik değerleri sizin seçtiğiniz bir değerle değiştirir. Bunun pratikte nasıl çalıştığını görmek için başka bir örnek `Series` oluşturalım.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Tüm eksik değerleri tek bir değerle doldurabilirsiniz; örneğin `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Ayrıca **ileri doldurma** yöntemini kullanarak eksik değerleri doldurabilirsiniz; bu yöntemde eksik bir değer, kendisinden önceki son geçerli değerle doldurulur:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Eksik bir değeri doldurmak için sonraki geçerli değeri geriye doğru yaymak üzere **geri doldurma** yöntemini de kullanabilirsiniz:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

Bir `DataFrame`için, eksik değerlerin doldurulacağı `axis` ekseni belirtebilirsiniz. Yine `example2` kullanarak:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

İleri doldurma için önceki bir değer bulunmadığında, eksik değerin eksik olarak kaldığına dikkat edin.

Bu, mekanik bir gösterimdir; ilgisiz sütunlardaki değerleri kopyalamanızı önermez. Eksik bir sıcaklık değerini komşu nüfus sütunundaki bir değerle doldurmak anlamsız olur. İleri doldurmayı yalnızca gözlemlerin sıralaması ve anlamı bunu haklı çıkarıyorsa kullanın.

> **Önemli nokta:** Veri kümelerinizdeki eksik değerlerle başa çıkmanın birden fazla yolu vardır. Kullanacağınız belirli stratejiyi (bunları silmek, değiştirmek ya da nasıl değiştireceğiniz) verinin özelliklerine göre belirlemelisiniz. Veri kümeleriyle ne kadar çok çalışır ve etkileşimde bulunursanız, eksik değerlerle nasıl başa çıkacağınızı o kadar iyi anlarsınız.

## Yinelenen verileri kaldırma

> **Öğrenme hedefi:** Bu alt bölümün sonunda, DataFrame'lerdeki yinelenen değerleri belirleme ve kaldırma konusunda kendinizi rahat hissetmelisiniz.

Eksik verilere ek olarak, gerçek dünyadaki veri kümelerinde sıklıkla yinelenen verilerle de karşılaşırsınız. Neyse ki `pandas` yinelenen girdileri algılamak ve kaldırmak için kolay bir yöntem sunar.

- **Yinelenenleri belirleme: `duplicated`**: pandas'taki `duplicated` yöntemini kullanarak yinelenen değerleri kolayca bulabilirsiniz. Bu yöntem, bir girdinin `DataFrame` içindeki daha önceki bir girdinin yineleneni olup olmadığını belirten bir Boolean maskesi döndürür. Bunu uygulamada görmek için başka bir örnek `DataFrame` oluşturalım.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |harfler|sayılar|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Yinelenenleri kaldırma: `drop_duplicates`:** tüm `duplicated` değerlerinin yinelenen olduğu verilerin bir kopyasını döndürür. `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Her ikisi de `duplicated` ve `drop_duplicates` varsayılan olarak tüm sütunları dikkate alır; ancak `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **içinde yalnızca bir sütun alt kümesini incelemelerini belirtebilirsiniz.:** Yinelenen kayıtları kaldırmadan önce inceleyin. Yinelenen işlemler, ölçümler veya ortak adlar meşru olabilir. Kaydın anahtarını tanımlayın ve toplamlar üzerindeki etkisini kontrol edin; kaldırılan satırları belgeleyin.


## 🚀 Meydan okuma

Ele alınan materyallerin tümü bir [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb)olarak sunulmuştur. Ayrıca her bölümün ardından alıştırmalar yer alıyor; deneyin!!

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Gözden geçirme ve bireysel çalışma

Verilerinizi analiz ve modelleme için keşfetmenin ve hazırlamanın birçok yolu vardır; verileri temizlemek, uygulamalı deneyim gerektiren önemli bir adımdır. Bu derste ele alınmayan teknikleri keşfetmek için Kaggle'daki şu meydan okumaları deneyin.

- [Veri Temizleme Meydan Okuması: Tarihleri Ayrıştırma](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Veri Temizleme Meydan Okuması: Ölçeklendirme ve Normalleştirme](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Ödev

[Bir Formdan Gelen Verileri Değerlendirme](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->