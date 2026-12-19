# Veri ile Çalışmak: Python ve Pandas Kütüphanesi

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                  Python ile Çalışmak - _Sketchnote by [@nitya](https://twitter.com/nitya)_                  |

[![Giriş Videosu](../../../../translated_images/tr/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Veritabanları verileri depolamak ve sorgulama dilleri kullanarak bunlara sorgular yapmak için çok verimli yollar sunarken, veriyi işlemek için en esnek yol kendi programınızı yazarak veriyi manipüle etmektir. Birçok durumda, veritabanı sorgusu yapmak daha etkili bir yol olabilir. Ancak, daha karmaşık veri işleme gerektiğinde, bu SQL kullanılarak kolayca yapılamaz.
Veri işleme herhangi bir programlama dilinde programlanabilir, ancak veriyle çalışmak açısından daha üst düzey bazı diller vardır. Veri bilimciler tipik olarak aşağıdaki dillerden birini tercih ederler:

* **[Python](https://www.python.org/)**, genel amaçlı bir programlama dilidir ve basitliği sayesinde genellikle yeni başlayanlar için en iyi seçeneklerden biri olarak görülür. Python, ZIP arşivinden veri çıkarma veya görselleri gri tonlamaya dönüştürme gibi pek çok pratik sorunu çözmenize yardımcı olabilecek çok sayıda ek kütüphane sunar. Veri biliminin yanı sıra Python, web geliştirme için de sıkça kullanılır. 
* **[R](https://www.r-project.org/)** istatistiksel hesaplama ve grafikler için tasarlanmış bir programlama dili ve ortamıdır. CRAN paket deposu, analiz için birçok araç sunar.
* **[Julia](https://julialang.org/)** yüksek performanslı sayısal hesaplama için tasarlanmış genel amaçlı bir dildir. Performans yalnızca dile değil, uygulamaya ve iş yüküne bağlıdır.

Bu derste, basit veri işleme için Python üzerine odaklanacağız. Dil hakkında temel bir tanıdıklık varsayacağız. Daha derin bir Python turu isterseniz, aşağıdaki kaynaklardan birine başvurabilirsiniz:

* [Kuru Baskı, Sürüngen Grafikler ve Fraktaller ile Eğlenceli Python Öğrenimi](https://github.com/shwars/pycourse) - GitHub tabanlı hızlı Python programlama tanıtım kursu
* [Python ile İlk Adımlarınızı Atın](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Microsoft Learn’daki Öğrenme Yolu

Veriler birçok biçimde olabilir. Bu derste, üç veri biçimini ele alacağız - **tablo verisi**, **metin** ve **resimler**.

İlgili tüm kütüphanelerin tam bir genel bakışını vermek yerine, birkaç veri işleme örneğine odaklanacağız. Bu size mümkün olanların ana fikrini verecek ve gerektiğinde problemlerinize çözüm bulmanız için nerelere bakacağınızı anlamanızı sağlayacaktır.

> **En yararlı tavsiye**. Veride gerçekleştirmek istediğiniz ancak nasıl yapacağınızı bilmediğiniz bir işlem olduğunda, internetten arama yapmayı deneyin. [Stackoverflow](https://stackoverflow.com/) genellikle birçok tipik görev için Python’da çok sayıda faydalı kod örneği içerir.



## [Derse Hazırlık Quiz'i](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Öğrenme hedefleri ve ön koşullar

Series'leri indekse göre hizalayacak, DataFrame'leri filtreleyip gruplandıracak, zaman indeksli sayımları ele alacak ve basit terim birlikteliklerini çıkaracaksınız. Temel Python bilgisi ve root requirements önkoşuldur. Notebook'ları bu ders dizininden çalıştırın; isteğe bağlı harici verileri denemeden önce yerel tarihsel/sentetik girdileri kullanın.

## Tablo Verileri ve Dataframe'ler

İlişkisel veritabanlarından bahsederken tablo verileriyle zaten tanışmıştık. Çok fazla veriniz varsa ve bunlar birçok farklı bağlı tabloda yer alıyorsa, SQL kullanmak kesinlikle mantıklıdır. Ancak birçok durumda elimizde bir tablo veri vardır ve bu veri hakkında dağılım, değerler arasındaki korelasyon gibi **anlama** veya **içgörü** elde etmemiz gerekir. Veri biliminde, orijinal verinin bazı dönüşümlerinin yapılması ve sonrasında görselleştirilmesi gereken çok durum vardır. Bu adımların ikisi de Python kullanılarak kolayca yapılabilir.

Python’da tablo verisiyle çalışmanıza yardımcı olan iki çok kullanışlı kütüphane vardır:

* **[Pandas](https://pandas.pydata.org/)**, ilişkisel tablolara benzer şekilde adlandırılmış sütunları olan ve satır, sütun ve dataframe üzerinde farklı işlemler yapmanızı sağlayan **Dataframe** adı verilen veri yapılarını manipüle etmenizi sağlar.
* **[Numpy](https://numpy.org/)**, yani çok boyutlu **diziler** üzerinde çalışmak için kullanılan bir kütüphanedir. Dizi aynı türdeki değerlere sahiptir ve dataframe’den daha basittir, ancak daha fazla matematiksel işlem sunar ve daha az yük getirir.

Ayrıca bilmeniz gereken birkaç başka kütüphane vardır:

* **[Matplotlib](https://matplotlib.org/)**, veri görselleştirme ve grafik çizimi için kullanılan bir kütüphanedir
* **[SciPy](https://www.scipy.org/)** ilave bazı bilimsel fonksiyonların bulunduğu bir kütüphanedir. Olasılık ve istatistik hakkında konuşurken bu kütüphaneyle daha önce karşılaşmıştık.

İşte bu kütüphaneleri Python programınızın başında tipik olarak içe aktarmak için kullanacağınız bir kod parçası:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas birkaç temel kavram etrafında yoğunlaşır.

### Series 

**Series**, bir liste veya numpy dizisine benzeyen bir değer dizisidir. Ana fark, serinin ayrıca bir **indeksi** olmasıdır ve seriler üzerinde işlem yaparken (örneğin, toplama) indeks dikkate alınır. İndeks basit bir tam sayı satır numarası olabilir (liste veya diziden seri oluşturulduğunda varsayılan olarak kullanılan indeks budur) veya tarih aralığı gibi karmaşık bir yapıya sahip olabilir.

> **Not**: Eşlik eden defterde [`notebook.ipynb`](notebook.ipynb) bazı giriş düzeyinde Pandas kodları bulunmaktadır. Burada sadece bazı örnekleri ele alıyoruz ve tam defteri kesinlikle incelemeniz önerilir.

Örnek olarak düşünelim: dondurma dükkanımızın satışlarını analiz etmek istiyoruz. Bazı zaman aralıkları için satış sayıları dizisi (her gün satılan ürün sayısı) oluşturalım:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Zaman Serisi Grafiği](../../../../translated_images/tr/timeseries-1.80de678ab1cf727e.webp)

Şimdi diyelim ki her hafta arkadaşlar için bir parti düzenliyoruz ve parti için ekstra 10 paket dondurma alıyoruz. Bunu göstermek için hafta bazında indekslenmiş başka bir seri oluşturabiliriz:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

İki seriyi topladığımızda toplam sayıyı elde ederiz:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Zaman Serisi Grafiği](../../../../translated_images/tr/timeseries-2.aae51d575c55181c.webp)

> **Dikkat** edin ki `items_sold + additional_items` oluştururdu `NaN` (*Sayı Değil*) içinde bulunmayan tarihlerde `additional_items`. pandas iki Series'i tarih etiketlerine göre hizalar. Burada `fill_value=0` uygundur, çünkü haftalık bir kaydın olmaması, bilinmeyen sayıda satış değil, sıfır ekstra paket anlamına gelir.

Zaman serileri ile, farklı zaman aralıklarında seriyi **yeni örneklem** ile yeniden oluşturabiliriz. Örneğin, aylık ortalama satış hacmini hesaplamak isteyelim. Aşağıdaki kodu kullanabiliriz:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Aylık Zaman Serisi Ortalamaları](../../../../translated_images/tr/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

Bir DataFrame temelde aynı indekse sahip bir seri koleksiyonudur. Birkaç seriyi birleştirip bir DataFrame oluşturabiliriz:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Bu yatay bir tablo oluşturacaktır:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Serileri sütun olarak da kullanabilir ve sözlük kullanarak sütun isimlerini belirtebiliriz:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Bu şu şekilde bir tablo oluşturur:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Not** önceki tabloyu transpoze ederek (satır ve sütunları değiştirerek) bu tablo düzenini de alabilirsiniz, örneğin:

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Burada `.T` DataFrame’in transpoze işlemini, yani satırlar ile sütunların yer değiştirmesini temsil eder ve `rename` işlemi sütun isimlerini önceki örnekle eşleştirir.

DataFrame üzerinde yapabileceğimiz birkaç önemli işlem şunlardır:

**Sütun seçimi**. `df['A']` yazarak bireysel sütun seçebiliriz - bu işlem bir Seri döndürür. `df[['B','A']]` yazarak birkaç sütunun alt kümesini başka bir DataFrame olarak seçebiliriz.

**Sadece belirli satırların filtrelenmesi** kriterlere göre yapılabilir. Örneğin, `A` sütunu 5'ten büyük olan satırları bırakmak için `df[df['A']>5]` yazabiliriz.

> **Not**: Filtreleme şu şekilde çalışır. `df['A']<5` ifadesi, orijinal seri `df['A']`nin her elemanı için ifadenin `True` ya da `False` olduğunu gösteren bir boolean serisi döndürür. Boolean serisi indeks olarak kullanıldığında, DataFrame'de satırların bir alt kümesini döndürür. Bu yüzden `df[df['A']>5 and df['A']<7]` gibi rastgele Python boolean ifadeleri kullanmak yanlış olur. Bunun yerine boolean seriler üzerinde özel `&` işlemini kullanmalısınız, örneğin `df[(df['A']>5) & (df['A']<7)]` (*parantezler burada önemlidir*).

**Yeni hesaplanabilir sütunlar oluşturma**. Bu ifade gibi sezgisel ifadeler kullanarak DataFrame için kolayca yeni hesaplanabilir sütunlar oluşturabiliriz:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Bu örnek, A'nın ortalama değerinden sapmasını hesaplar. Aslında burada yaptığımız bir seri hesaplamak ve sonra bu seriyi sol tarafa atayarak başka bir sütun oluşturmaktır. Bu nedenle seri ile uyumlu olmayan işlemleri kullanamayız, örneğin aşağıdaki kod yanlıştır:

```python
# Yanlış kod -> df['ADescr'] = "Low" if df['A'] < 5 else "Hi"
df['LenB'] = len(df['B']) # <- Yanlış sonuç
``` 

Sonraki örnek, sözdizimi açısından doğru olmasına rağmen yanlış sonuç verir çünkü bunu yapmak yerine `B` serisinin uzunluğunu tüm sütun değerlerine atar, istediğimiz gibi her bireysel elemanın uzunluğunu değil.

Eğer böyle karmaşık ifadeler hesaplamamız gerekirse, `apply` fonksiyonunu kullanabiliriz. Son örnek şu şekilde yazılabilir:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# veya
df['LenB'] = df['B'].apply(len)
```

Yukarıdaki işlemlerden sonra aşağıdaki DataFrame'e sahip oluruz:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Sayıya göre satır seçimi**, `iloc` yapısı kullanılarak yapılabilir. Örneğin, DataFrame’den ilk 5 satırı seçmek için:

```python
df.iloc[:5]
```

**Gruplama** genellikle Excel’deki *pivot tablolar* benzeri sonuç almak için kullanılır. Diyelim ki her bir `LenB` değeri için `A` sütununun ortalama değerini hesaplamak istiyoruz. O zaman DataFrame’imizi `LenB` ile gruplayıp `mean` fonksiyonunu çağırabiliriz:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Eğer grup içinde ortalama ve eleman sayısını hesaplamamız gerekiyorsa, daha karmaşık `aggregate` fonksiyonunu kullanabiliriz:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Bize şu tabloyu verir:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Veri Alma

Python nesnelerinden Series ve DataFrame'lerin nasıl oluşturulacağını gördük. Veriler bir CSV dosyasından da gelebilir. Bu ders dizininden çalıştırarak, birlikte verilen bal veri kümesini şu şekilde yükleyin:

```python
df = pd.read_csv('../../data/honey.csv')
```

Veri yükleme ile ilgili daha fazla örneği, dış web sitelerinden veri almayı da içeren "Challenge" bölümünde göreceğiz


### Yazdırma ve Grafik Çizme

Bir Veri Bilimcisi genellikle veriyi keşfetmek zorundadır, bu yüzden veriyi görselleştirebilmek önemlidir. DataFrame büyük olduğunda, çoğu zaman her şeyi doğru yaptığımızdan emin olmak için sadece ilk birkaç sırasını yazdırmak isteriz. Bu, `df.head()` çağrılarak yapılabilir. Jupyter Notebook'tan çalıştırıyorsanız, bu DataFrame'i güzel bir tablo biçiminde yazdıracaktır.

Bazı sütunları görselleştirmek için `plot` fonksiyonunun kullanımını da gördük. `plot` birçok görev için çok yararlıdır ve `kind=` parametresi aracılığıyla birçok farklı grafik türünü destekler, ancak her zaman daha karmaşık bir şeyi çizmek için ham `matplotlib` kütüphanesini kullanabilirsiniz. Veri görselleştirmeyi ayrı kurs derslerinde detaylı olarak ele alacağız.

Bu genel bakış Pandas'ın en önemli kavramlarını kapsamaktadır, ancak kütüphane çok zengindir ve onunla yapabileceklerinizin sınırı yoktur! Şimdi bu bilgiyi belirli bir problemi çözmek için uygulayalım.

## 🚀 Challenge 1: COVID Yayılımını Analiz Etme

İlk olarak, **geçmişte bildirilen COVID-19 vakalarını**, kapsayan paketlenmiş Johns Hopkins CSSE anlık görüntüsünü kullanarak inceleyin **22 Ocak–15 Haziran 2020 dönemini**. Bu [kaynak depo](https://github.com/CSSEGISandData/COVID-19) 10 Mart 2023'te günlük güncellemeleri durdurdu. Bunlar bildirilen sayılardır; tüm enfeksiyonları veya güncel sürveyansı yansıtmaz. Not defteri tarih aralığını yazdırır ve yerel nüfus arama tablosunu okur; böylece varsayılan analiz çevrimdışı çalışır.

Verilerle nasıl çalışılacağını göstermek istediğimiz için, [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) dosyasını açmanızı ve baştan sona okumanızı öneririz. Hücreleri çalıştırabilir ve sonunda sizin için bıraktığımız bazı zorlukları yapabilirsiniz.

![COVID Yayılımı](../../../../translated_images/tr/covidspread.f3d131c4f1d260ab.webp)

> Jupyter Notebook'ta nasıl kod çalıştıracağınızı bilmiyorsanız, [bu makaleye](https://soshnikov.com/education/how-to-execute-notebooks-from-github/) göz atabilirsiniz.

## Yapılandırılmamış Veri ile Çalışmak

Veriler çok kez tabular biçimde gelir, ancak bazı durumlarda metin veya görüntü gibi daha az yapılandırılmış verilerle çalışmamız gerekir. Bu durumda, yukarıda gördüğümüz veri işleme tekniklerini uygulayabilmek için yapılandırılmış veriyi bir şekilde **çıkar**mamız gerekir. İşte birkaç örnek:

* Metinden anahtar kelimeleri çıkarma ve bu kelimelerin ne sıklıkta geçtiğini görme
* Resimdeki nesneler hakkında bilgi çıkarmak için sinir ağlarını kullanma
* İzinleri ve belirsizliği kontrol ederken görüntü boyutlarını veya nesne etiketlerini çıkarma

## 🚀 Challenge 2: COVID Makalelerini Analiz Etme

Metin işlemeyi sekiz **uydurma özet kullanarak** not defterine gömülü biçimde deneyin. Bu küçük, depo lisanslı örnek veri, büyük bir indirme gerektirmeden varsayılan alıştırmanın tekrarlanabilir olmasını sağlar. Gerçek bir biyomedikal derlem değildir ve tedavi önerilerini destekleyemez.

İsteğe bağlı gerçek veri yolu, tarihsel [CORD-19 veri kümesini kullanır](https://github.com/allenai/cord19). Son sürümü **2 Haziran 2022**, tarihinde yayımlandı ve bakımcılarına göre dizine eklenmiş bir milyondan fazla makale içeriyordu. Edinin `metadata.csv` resmî sürüm talimatlarından veya Kaggle'dan (kayıt gerekebilir), veri kümesini ve her bir makalenin lisansını inceleyin ve `CORD19_METADATA` değerini yerel bir CSV dosya yolu olarak ayarlayın. Kaynak URL'sini, sürüm tarihini, bayt cinsinden boyutu ve SHA-256 özetini kaydedin. Son eksiksiz arşiv şu boyutta listelenmiştir: **18,7 GB**; üst verileri almak için tam metinleri indirmekten kaçının. Harici indirme otomatik olarak yapılmaz.

Her iki yol da `abstract` ve `publish_time` sütunlarını gerektirir. Özeti olmayan kayıtlar boş metne dönüştürülür; ayrıştırılamayan tarihler bildirilir ve tüm terim sayımlarından değil, tarihli analizlerden çıkarılır. Not defteri tam sözcük eşleşmelerini sayar ve **11 × 7 boyutlarında, negatif olmayan bir birlikte görülme matrisi**. Birlikte anılma, bir ilacın bir hastalığı tedavi ettiğinin kanıtı değildir; olumsuzlama, yayın yanlılığı ve yayın hacimlerindeki değişimler önemlidir. Grafikleri daha düzgün göstermek için ocak ayı sayımları silinmez.

[`notebook-papers.ipynb`](notebook-papers.ipynb) dosyasını açın ve baştan sona okuyun. Hücreleri çalıştırabilir ve sonunda sizin için bıraktığımız bazı zorlukları yapabilirsiniz.

![COVID Tıbbi Tedavi](../../../../translated_images/tr/covidtreat.b2ba59f57ca45fbc.webp)

## Görüntü Verisini İşleme

Son zamanlarda, görüntüleri anlamamızı sağlayan çok güçlü Yapay Zeka modelleri geliştirildi. Önceden eğitilmiş sinir ağları veya bulut servisleri kullanılarak çözülebilecek birçok görev vardır. Bazı örnekler şunlardır:

* **Görüntü sınıflandırma** görüntüyü önceden tanımlanmış bir kategoriye atar.
* **Nesne algılama** nesnelerin yerini belirler ve kategorilerini tahmin eder.
* **Yüz algılama** yüzlerin yerini belirler; bir kişiyi tanımlamaktan farklıdır ve kişinin duygusunu, toplumsal cinsiyet kimliğini veya yaşını belirlemez.

Bunlar, bulut hizmeti sağlamak için bir gereklilik değil, isteğe bağlı kavramlardır. [Yeni Başlayanlar için Yapay Zekâ bilgisayarlı görü dersleri](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) tamamlayıcı bir kavramsal öğrenme yolu sunar. Bu kurs, sonraki bulut alıştırmaları için klasik veri bilimi ve Azure Machine Learning'i korur.

**Hizmet notu (Aralık 2026'da gözden geçirildi):** Face API'nin [öznitelik belgeleri](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) duygu ve cinsiyet özelliklerinin kullanımdan kaldırıldığını ve yaşla ilgili özelliklerin sınırlı olduğunu belirtir. Sınırsız çıkarım vaat eden eski atölyeleri takip etmeyin. ... gözden geçirin [güncel genel bakışı](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) ve [sınırlı erişim politikasını](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) bir biyometrik hizmeti değerlendirmeden önce. Tanıma özellikleri için uygunluk ve onay gereklilikleri vardır. Uygun onayı alın, verileri saklama süresini en aza indirin ve insanların iç dünyalarına ilişkin çıkarımları görünümlerinden hareketle yapmaktan kaçının.

## Sonuç

Yapılandırılmış veya yapılandırılmamış veriniz olsun, Python kullanarak veri işleme ve anlama ile ilgili tüm adımları gerçekleştirebilirsiniz. Muhtemelen veri işleme için en esnek yoldur ve bu nedenle veri bilimcilerin çoğunluğu Python'u birincil araç olarak kullanır. Veri bilim yolculuğunuzda ciddiseniz, Python'u derinlemesine öğrenmek iyi bir fikir olabilir!

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Tekrar ve Kendi Kendine Çalışma

**Kitaplar**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Çevrimiçi Kaynaklar**

* Resmî [10 dakikada Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) öğreticisi
* [Pandas Görselleştirme Belgeleri](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Yeni Başlayanlar için Makine Öğrenimi: regresyon için veri hazırlama](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) bu tabloları ve grafikleri klasik tahminle ilişkilendirir; bu dersin yerine geçmez, onu tamamlayıcı niteliktedir.

### Kurulum ve referans sonuçları

Kök [kurulum kılavuzunu](../../INSTALLATION.md) ve gereksinimleri kullanın, ardından Python not defterlerini bu ders dizininden çalıştırın. Hiçbir not defteri paket yüklemez. Temel gruplama örneği sayısal `A` ve `DivA` sütunları açıkça seçer; grup sayımlarının toplamı dokuzdur. `ME` ay sonu yeniden örnekleme sıklığıdır. COVID ve sentetik makale dosya yolları ağ bağlantısı gerektirmez.

İsteğe bağlı [R not defteri](R/notebook.ipynb) bir R çekirdeği ve şu `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, ve `repr` paketlerini kullanır. Şu dizinden çalıştırın `R`; üretilmiş verileri kullanır ve bir Python çalıştırmasıyla doğrulanmamıştır. R bağımlılıklarını, R ortamınızın talimatlarını izleyerek not defterinin dışında yükleyin.

ile `Rscript` ve bu altı paket zaten mevcutken, depo kökünden kurulum gerektirmeyen doğrulama denetimini çalıştırın:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Her R kod hücresini değiştirmeden çıkarmak için yalnızca Python'un standart kitaplığını kullanan çalıştırıcı, ardından `Rscript --vanilla` bu not defterinin `R` dizinini çalışma dizini olarak kullanarak çalıştırır. Artık yıl tarihlerini, 52 pazar eklemesini, eksik değerlerin işlenmesini, aylık ortalamaları, grup ortalamalarını/sayımlarını ve tek sayfalık beş PDF grafiğini denetler. Görünür ggplot ifadeleri, not defterinin görüntüleme davranışıyla eşleşecek şekilde açıkça yazdırılır. Alıştırmaları hiçbir zaman tamamlamaz, paket yüklemez veya not defterini düzenlemez.

Yapıtlar, altında `2-Working-With-Data/tests/artifacts`; farklı bir yapıt kökü seçmek için `--output-dir <directory>` R veya paketler eksikse şu durum bildirilir **ENGELLENDİ** sıfırdan farklı bir çıkış durumuyla; başarılı sayılmaz. Çalıştırma 180 saniyelik zaman aşımına sahiptir. Yapısal testler R olmadan şu araç kullanılarak çalıştırılabilir: `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`ancak yine de bunlar **kanıtlamaz** R örneklerinin çalıştığını.

**Python Öğrenme**

* [Eğlenceli Bir Yolla Python Öğrenin: Turtle Grafik ve Fraktallerle](https://github.com/shwars/pycourse)
* [Python ile İlk Adımlarınız](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Microsoft Learn'de Öğrenme Yolu [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Ödev

[Yukarıdaki zorluklar için daha detaylı veri incelemesi yapın](assignment.md)

## Teşekkür

Bu ders ❤️ ile [Dmitry Soshnikov](http://soshnikov.com) tarafından hazırlanmıştır

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->