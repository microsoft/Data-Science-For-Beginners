# Nicelikleri Görselleştirme

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Nicelikleri Görselleştirme - _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

Bu derste, Minnesota kuş türlerinden oluşan bir veri kümesindeki ölçümleri karşılaştırmak ve kategorileri saymak için Python kullanacaksınız. 443 satırın her biri tek bir kuşu veya popülasyon araştırmasını değil, bir türü tanımlar. Ayrıca, hazırlanmış bir veri kümesinin hatasız olduğunu varsaymak yerine şüpheli ölçümleri inceleyeceksiniz.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Matplotlib ile kanat açıklığını inceleyin

Çeşitli türlerde hem basit hem de gelişmiş grafikler oluşturmak için mükemmel bir kütüphane [Matplotlib](https://matplotlib.org/stable/index.html)genel olarak, bu kütüphaneleri kullanarak verileri çizme süreci; veri çerçevenizde hedeflemek istediğiniz bölümleri belirlemeyi, bu veriler üzerinde gerekli dönüşümleri yapmayı, x ve y ekseni değerlerini atamayı, gösterilecek grafik türüne karar vermeyi ve ardından grafiği görüntülemeyi içerir. Matplotlib çok çeşitli görselleştirmeler sunar, ancak bu derste niceliği görselleştirmek için en uygun olanlara odaklanalım: çizgi grafikleri, dağılım grafikleri ve çubuk grafikleri.

> ✅ Verinizin yapısına ve anlatmak istediğiniz hikâyeye en uygun grafiği kullanın. 
>
> - Zaman içindeki eğilimleri incelemek için: çizgi grafiği
> - Kategori değerlerini karşılaştırmak için: çubuk veya sütun grafiği
> - Parçaların bütünle ilişkisini göstermek için: pasta grafiği
> - Sayısal dağılımı göstermek için: histogram veya kutu grafiği
> - İki ölçüm arasındaki ilişkileri göstermek için: dağılım grafiği

Bir veri kümeniz varsa ve belirli bir öğeden ne kadar bulunduğunu öğrenmek istiyorsanız, yapmanız gereken ilk işlerden biri değerlerini incelemektir. 

✅ Matplotlib için çok iyi “kopya kâğıtları” [burada](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Kuşların kanat açıklığı değerleri hakkında bir çizgi grafiği oluşturun

Bu ders klasörünün kök dizinindeki `notebook.ipynb` dosyayı açın ve bir hücre ekleyin.

> Not: Veriler bu deponun kök dizinindeki `/data` klasöründe saklanıyor.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Bu veriler metin ve sayıların karışımından oluşuyor:


|      | Ad                         | BilimselAdı         | Kategori              | Takım        | Familya   | Cins       | KorumaDurumu | MinUzunluk | MaksUzunluk | MinVücutKütlesi | MaksVücutKütlesi | MinKanatAçıklığı | MaksKanatAçıklığı |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Kara karınlı ıslıkçı ördek | Dendrocygna autumnalis | Ördekler/Kazlar/Su kuşları | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Sarımsı ıslıkçı ördek       | Dendrocygna bicolor    | Ördekler/Kazlar/Su kuşları | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Kar kazı                   | Anser caerulescens     | Ördekler/Kazlar/Su kuşları | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross kazı                 | Anser rossii           | Ördekler/Kazlar/Su kuşları | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Büyük ak alınlı kaz  | Anser albifrons        | Ördekler/Kazlar/Su kuşları | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

En büyük kanat açıklığı değerlerini çizelim. Bu ilk çizgi, satırları veri kümesindeki sıralarına göre birleştiriyor; zaman sırasına göre değil. Birleştirme çizgileri, grafik çizimini göstermek içindir; bir eğilimin kanıtı değildir. Uzunluklar ve kanat açıklıkları santimetre (cm)olarak, vücut kütlesi ise gram (g)olarak ele alınıyor; şüpheli değerler aşağıda incelenecek.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Maks. Kanat Açıklığı](../../../../translated_images/tr/max-wingspan-02.e79fd847b2640b89.webp)

İlk dikkatinizi çeken ne? En az bir aykırı değer var gibi görünüyor; kanat açıklığı gerçekten de oldukça fazla! 2300 santimetrelik kanat açıklığı 23 metreye eşittir. Minnesota’da Pterodaktiller mi dolaşıyor? Gelin inceleyelim.

Bu sıra dışı değerleri bulmak için ölçümleri Excel’de sıralayabilirsiniz. Burada, grafikte doğrudan incelemeye devam edin; kaynağı ve birimleri kontrol etmeden değerleri düzeltmeyin.

Söz konusu kuş türlerini göstermek için x eksenine etiketler ekleyin:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![etiketli kanat açıklığı](../../../../translated_images/tr/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Etiketler 45 derece döndürülse bile okunamayacak kadar çoklar. Farklı bir yöntem deneyelim: yalnızca aykırı değerleri etiketleyin ve etiketleri grafiğin içine yerleştirin. Etiketlere daha fazla yer açmak için dağılım grafiği kullanabilirsiniz:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Burada neler oluyor? `tick_params` alt etiketleri gizlemek için kullandınız ve ardından kuş veri kümeniz üzerinde bir döngü oluşturdunuz. Grafiği küçük, yuvarlak mavi noktalar kullanarak çizip `bo`ile 500’den büyük maksimum kanat açıklığına sahip kuşları kontrol ettiniz ve varsa etiketlerini noktalarının yanına gösterdiniz. Etiketleri y ekseninde biraz kaydırdınız (`y * (1 - 0.05)`) ve etiket olarak kuşun adını kullandınız.

Ne keşfettiniz?

![aykırı değerler](../../../../translated_images/tr/labeled-wingspan-02.6110e2d2401cd523.webp)

## Verilerinizi filtreleyin

Kel kartalın ve kır şahininin kayıtlı kanat açıklıkları alışılmadık derecede büyük. Bir **aykırı değer** diğer değerlerin çoğundan uzak olan bir değerdir; birim uyuşmazlığını, kayıt hatasını veya gerçek bir gözlemi yansıtıyor olabilir. Grafik tek başına hangisi olduğunu söyleyemez. Karşılaştırma için, bu iki türü geçici olarak hariç tutan bir grafik çizin:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Bu grafik şüpheli iki kanat açıklığı değerini geçici olarak hariç tutar; `birds`değiştirmez. Ölçümleri düzeltmeden önce birimleri kaynağa göre doğrulayın. Sayımlar ve uzunluklar bu kanat açıklıklarına bağlı olmadığından, tüm kuşları dahil edin.

![kanat açıklıklarının dağılım grafiği](../../../../translated_images/tr/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Geriye kalan kanat açıklıklarını karşılaştırmak artık daha kolay. Diğer soruları yanıtlamak için tüm veri kümesine geri dönün.

Çizgi ve dağılım grafikleri veri değerleri ve dağılımları hakkındaki bilgileri gösterebilse de, bu veri kümesinde bulunan değerler üzerine düşünmek istiyoruz. Nicelikle ilgili aşağıdaki soruları yanıtlamak için görselleştirmeler oluşturabilirsiniz:

> - Listelenen türlerin kaçı her bir kuş kategorisine ait?
> - Listelenen türlerin kaçında kayıtlı koruma durumu aynıdır?
> - Listelenen türlerin kaçı her bir cins veya takıma ait? (biyolojik sınıflandırma grupları)?

## Çubuk grafiklerini keşfedin

Veri gruplarını göstermeniz gerektiğinde çubuk grafikleri kullanışlıdır. Bu veri kümesindeki kuş kategorilerini inceleyerek sayıca en yaygın olanı bulalım.

Not defteri dosyasında basit bir çubuk grafik oluşturun.

✅ Kategori sayımları için 443 tür kaydının tamamını kullanın. Şüpheli bir kanat açıklığı, bir türün kategorisini geçersiz kılmaz.

Tek ve açık birimi olan bir nicelik seçin. Anlamlı biçimde toplanamayacak uzunlukları ve kütleleri üst üste yığmak yerine, her kategorideki türleri sayın:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Kategori adları yatay eksende üst üste geliyor. Sayımları değiştirmeden etiketlerin daha kolay okunması için çubukları yatay çevirin.

✅ Verileri yönetmek için Pandas’ı, grafikleri oluşturmak içinse Matplotlib’i kullandığınıza dikkat edin.

Çok sayıda kategori olduğundan, etiketlerini dikey eksene yerleştirin ve yatay çubuklar kullanın:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategori ve uzunluk](../../../../translated_images/tr/category-counts-02.0b9a0a4de42275ae.webp)

Ördekler/Kazlar/Su kuşları kategorisinde listelenen en fazla tür bulunuyor: 45. Bu, Minnesota’da en fazla tekil kuşun bu kategoride olduğu anlamına gelmez; veri kümesi kuşların bolluğunu ölçmüyor. Okuyucuların görsele bağlı kalmadan kesin değerleri bulabilmesi için kategori sayılarını grafiğin yanında bir tablo olarak da verin.

✅ Bu veri kümesinde başka sayımlar da deneyin. Sizi şaşırtan bir şey var mı?

## Verileri karşılaştırma

Yeni eksenler oluşturarak gruplandırılmış veriler arasında farklı karşılaştırmalar deneyebilirsiniz. Bir kuşun MaxLength değerini kategorisine göre karşılaştırmayı deneyin:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![verileri karşılaştırma](../../../../translated_images/tr/category-length-02.7304bf519375c980.webp)

Değerleri bu kuşlar hakkındaki beklentilerinizle karşılaştırın, ancak sonucu kabul etmeden önce tabloyu kontrol edin. İlk bakışta makul görünen bir grafik, temel ölçümlerin doğru olduğunun kanıtı değildir.

Verileri üst üste bindirerek çubuk grafiklerle daha ilginç görselleştirmeler oluşturabilirsiniz. Belirli bir kuş kategorisinde Minimum ve Maksimum Uzunluk değerlerini üst üste gösterelim:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Her kategoride en büyük maksimum uzunluk ve en küçük minimum uzunluk için birer çubuk bulunur. Bu uç değerler farklı türlerden gelebileceğinden, aradaki fark tek bir kuşun büyüme aralığı değildir. Tarihî görseller önceki sürümleri gösterir; güncel kodda açıkça belirtilen toplulaştırmayı ve göstergeyi kullanın.

![üst üste bindirilmiş değerler](../../../../translated_images/tr/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Meydan okuma

Bu kuş veri kümesi, belirli bir ekosistemdeki farklı kuş türleri hakkında çok sayıda bilgi sunuyor. İnternette başka kuş odaklı veri kümeleri arayın. Fark etmediğiniz gerçekleri keşfetmek için bu kuşlarla ilgili grafikler ve çizelgeler oluşturma alıştırmaları yapın.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Gözden Geçirme ve Bireysel Çalışma

Bu ilk derste, nicelikleri görselleştirmek için Matplotlib’in nasıl kullanılacağı hakkında bilgi edindiniz. Görselleştirme amacıyla veri kümeleriyle çalışmanın başka yolları üzerine araştırma yapın. [Plotly](https://github.com/plotly/plotly.py) bu derslerde ele almayacağımız bir kütüphane; neler sunabileceğine bir göz atın.

## Ödev

[Çizgiler, Dağılım Grafikleri ve Çubuklar](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->