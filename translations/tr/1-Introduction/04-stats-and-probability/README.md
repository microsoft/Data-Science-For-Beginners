# İstatistiğe Kısa Bir Girişcs and Probability

|![ SSketchnote tarafından [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| İstatistik ve Olasılık - _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

İstatistik ve Olasılık Teorisi, matematiğin birbiriyle yakından ilişkili ve Veri Bilimi açısından son derece önemli iki alanıdır. Matematik hakkında derinlemesine bilgi sahibi olmadan da verilerle çalışmak mümkündür; ancak en azından bazı temel kavramları bilmek yine de daha iyidir. Burada, başlamanıza yardımcı olacak kısa bir giriş sunacağız.

[![Giriş Videosu](../../../../translated_images/tr/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Öğrenme hedefleri ve ön koşullar

Verileri özetlemek için ortalamaları ve grafikleri kullanın, güven aralıklarını ve p-değerlerini dikkatle yorumlayın ve doğrusal korelasyonu nedensellikten ayırın. Okumayı takip edebilmek için 03. derse ve temel aritmetik bilgisine aşina olmak yeterlidir. Python alıştırmaları için kök dizindeki [kurulum kılavuzunu](../../INSTALLATION.md) izleyin ve bu dizindeki ana not defterini çalıştırın (referans ödevini `solution`).

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Olasılık ve Rastgele Değişkenler

**Olasılık** bir olayın ne kadar olası olduğunu ifade eden, 0 ile 1 arasında bir sayıdır. Bir **olayın** gerçekleşmesine yol açan olumlu sonuçların sayısının (toplam sonuç sayısına)bölünmesiyle tanımlanır; bu tanım tüm sonuçların eşit olasılıklı olduğunu varsayar. Örneğin, zar attığımızda çift sayı gelme olasılığı 3/6 = 0.5.

Olaylardan söz ederken **rastgele değişkenler**. kullanırız. Örneğin, zar atıldığında gelen sayıyı temsil eden rastgele değişken 1 ile 6 arasında değerler alır. 1 ile 6 arasındaki sayılar kümesine **örnek uzay**. denir. Bir rastgele değişkenin belirli bir değeri alma olasılığından da söz edebiliriz; örneğin P(X=3)=1/6.

Önceki örnekteki rastgele değişkene **kesikli**, denir; çünkü örnek uzayı sayılabilirdir, yani ayrı değerler tek tek sıralanabilir. Bazı durumlarda örnek uzayı bir gerçek sayılar aralığı ya da gerçek sayıların tamamıdır. Bu tür değişkenlere **sürekli**. değişkenler denir. Otobüsün varış zamanı buna iyi bir örnektir.

## Olasılık Dağılımı

Kesikli rastgele değişkenlerde her olayın olasılığını P işleviyle açıklamak kolaydır(X). Her değer için *s* örnek uzayından *S* bir sayı verir; böylece P değerlerinin toplamı(X=s) tüm olaylar için 1 olur.

En bilinen kesikli dağılım **eşit dağılımdır**, ; bu dağılımda N elemanlı bir örnek uzayındaki her elemanın olasılığı eşittir ve her biri için olasılık 1/N'dir. 

Sürekli bir değişkenin olasılık dağılımını açıklamak daha zordur; değişkenin değerleri bir aralıktan [a,b]ya da gerçek sayıların tamamından &Ropf;alınabilir. Otobüsün varış zamanı örneğini ele alalım. Aslında otobüsün tam olarak belirli bir varış zamanında gelme olasılığı *t*, sıfırdır!

> Artık olasılığı 0 olan olayların gerçekleşebildiğini biliyorsunuz; bu durum oldukça sık görülür! en azından otobüsün her gelişinde!

Yalnızca bir değişkenin belirli bir değer aralığına düşme olasılığından söz edebiliriz; ör. P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Bu durumda olasılık dağılımı, bir **olasılık yoğunluk fonksiyonu** p(x)ile tanımlanır ve şu koşulu sağlar:

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/tr/probability-density.a8aad29f17a14afb.webp)
  
Eşit dağılımın sürekli karşılığına **sürekli eşit dağılım**, denir ve bu dağılım sonlu bir aralık üzerinde tanımlanır. X değerinin uzunluğu l olan bir aralığa düşme olasılığı l ile orantılıdır ve bu olasılık, aralık genişledikçe 1'e kadar artar.

Bir diğer önemli dağılım **normal dağılımdır**, ve aşağıda bunu daha ayrıntılı ele alacağız.

## Ortalama, Varyans ve Standart Sapma

Bir X rastgele değişkeninin n değerini gözlemlediğimizi varsayalım: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Bu değerlerin **ortalaması** (ya da **aritmetik ortalaması**) şöyledir: (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Anakütle ortalamasına **beklenen değer**, de denir ve **E**(X)ile gösterilir. Uygun örnekleme varsayımları altında, örneklem büyüdükçe örneklem ortalaması bu beklenen değere yaklaşır; büyük sayılar yasasında bu varsayımlara geri döneceğiz.

> Herhangi bir kesikli dağılımda, değerler {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} ve bunlara karşılık gelen olasılıklar p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>ise beklenen değerin E değerine eşit olduğu gösterilebilir(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Değerlerin ne kadar yayıldığını belirlemek için varyansı hesaplayabiliriz &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n; burada &mu; dizinin ortalamasıdır. Bu değer &sigma; olarak adlandırılır **standart sapma**, ve &sigma;<sup>2</sup> ise **varyans**.

Bu formül, gözlemlenen değerlerin varyansını tanımlar (NumPy'nin varsayılanı). Anakütle varyansını bir örneklemden tahmin ederken, paydası `n - 1`olan örneklem varyansını kullanın; pandas `var()` ve `std()` bu kuralı varsayılan olarak kullanır. Varyansın birimi kareli birimdir; standart sapmanın birimi ise özgün birimdir.

## Mod, Medyan ve Çeyrekler

Bazen ortalama, “tipik” bir değeri yeterince iyi temsil etmez: birkaç uç gözlem ortalamayı önemli ölçüde değiştirebilir. **Medyan** sıralanmış değerlerin ortadaki değeridir; gözlem sayısı çiftse genellikle ortadaki iki değerin ortalaması alınır. Eşit değerler de hesaba katıldığında, gözlemlerin en az yarısı medyana eşit ya da ondan küçük, en az yarısı da medyana eşit ya da ondan büyüktür.

Veri dağılımını anlamamıza yardımcı olması için **çeyreklerden**:

* söz etmek yararlıdır. Birinci çeyrek ya da Q1, verilerin %25'inin altında kaldığı değerdir
* Üçüncü çeyrek ya da Q3, verilerin %75'inin altında kaldığı değerdir

Medyan ve çeyrekler arasındaki ilişkiyi görsel olarak **kutu grafiği**:

<img src="../../../../translated_images/tr/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

adı verilen bir diyagramla gösterebiliriz. Burada ayrıca **çeyrekler arası açıklığı** IQR=Q3-Q1 olarak hesaplar ve sözde **aykırı değerleri** — sınırların dışında kalan değerleri — belirleriz. [Q1-1.5*IQR,Q3+1.5*IQR].

Mod **en sık gözlemlenen değerdir ve en sevilen renk gibi kategorik veriler için kullanışlıdır. Kırmızı 1, mavi 2 olarak kodlanmışsa bu kodların ortalaması, anlamlı bir favori rengi ifade etmez; kodlar gelişigüzel etiketlerdir. Mod, en popüler renktir. En yüksek sayıda gözlem iki ya da daha fazla renkte eşitse birden fazla mod vardır.** Mod, en sık gözlemlenen değerdir ve en sevilen renk gibi kategorik veriler için kullanışlıdır. Kırmızı 1, mavi 2 olarak kodlanmışsa bu kodların ortalaması, anlamlı bir favori rengi ifade etmez; kodlar gelişigüzel etiketlerdir. Mod, en popüler renktir. En yüksek sayıda gözlem iki ya da daha fazla renkte eşitse birden fazla mod vardır.

## Gerçek Dünya Verileri

Gerçek yaşamdan verileri incelerken, çoğu zaman bunlar tam anlamıyla rastgele değişkenler değildir; çünkü sonucu bilinmeyen deneyler yapmıyoruz. Örneğin, bir beyzbol oyuncuları takımını ve boy, kilo ve yaş gibi vücut özelliklerini ele alalım. Bu sayılar tam olarak rastgele değildir; yine de aynı matematiksel kavramları uygulayabiliriz. Örneğin, kişilerin kilolarından oluşan bir dizi, bir rastgele değişkenden çekilmiş değerler dizisi olarak düşünülebilir. Aşağıda, gerçek beyzbol oyuncularının kilolarından oluşan dizi yer alıyor; veriler [Major League Baseball](http://mlb.mlb.com/index.jsp)kurumundan alınmış ve [bu veri kümesinden](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (alınmıştır. Kolaylık olması için yalnızca ilk 20 değer gösterilmiştir):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Not**: Bu veri kümesiyle çalışma örneğini görmek için [ilgili not defterine](notebook.ipynb)göz atın. Bu ders boyunca çeşitli alıştırmalar da bulunuyor; not defterine kod ekleyerek bunları tamamlayabilirsiniz. Verilerle nasıl çalışacağınızdan emin değilseniz endişelenmeyin; daha sonra Python kullanarak verilerle çalışmaya geri döneceğiz. Jupyter Notebook'ta kodu nasıl çalıştıracağınızı bilmiyorsanız [bu makaleye](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

göz atın. Verilerimiz için ortalamayı, medyanı ve çeyrekleri gösteren kutu grafiği şöyle:

![Kilo Kutu Grafiği](../../../../translated_images/tr/weight-boxplot.1dbab1c03af26f8a.webp)

Verilerimiz oyuncuların farklı **pozisyonları**, hakkında bilgi içerdiğinden, pozisyona göre de kutu grafiği çizebiliriz. Bu, parametre değerlerinin pozisyonlar arasında nasıl farklılaştığını anlamamıza yardımcı olur. Bu kez boyu ele alacağız:

![Pozisyona göre kutu grafiği](../../../../translated_images/tr/boxplot_byrole.036b27a1c3f52d42.webp)

Bu diyagram, bu örneklemdeki birinci kale oyuncularının ortalama olarak ikinci kale oyuncularından daha uzun olduğunu düşündürüyor. Daha sonra, bu karşılaştırmanın varsayımlarını ve sınırlarını belirterek farkı daha biçimsel bir şekilde sınayacağız.

> Olasılık modeli, gözlemler hakkında akıl yürütmemize yardımcı olabilir; ancak verilerin nasıl toplandığını da dikkate almalıyız. Kayıtlar birbirine bağımlı olabilir ya da temsili olmayabilir. İstatistiksel bir yöntem uygulamak, tek başına, bir tahmini güvenilir kılmaz.

Verilerimizin dağılımını görmek için **histogram**. adlı bir grafik çizebiliriz. X ekseninde farklı kilo aralıkları (olarak adlandırılan **aralıklar**)yer alır; dikey eksen ise rastgele değişken örneklemimizin belirli bir aralıkta kaç kez bulunduğunu gösterir. 

![Gerçek dünya verilerinin histogramı](../../../../translated_images/tr/weight-histogram.bfd00caf7fc30b14.webp)

Bu histogramdan, tüm değerlerin belirli bir ortalama kilo etrafında toplandığını ve bu kilodan uzaklaştıkça o değere sahip kilolarla daha az karşılaşıldığını görebilirsiniz. Yani bir beyzbol oyuncusunun kilosunun ortalama kilodan çok farklı olması oldukça düşük olasılıklıdır. Kiloların varyansı, kiloların ortalamadan ne ölçüde farklılaşabileceğini gösterir.

> Üniversite öğrencileri gibi farklı bir anakütlenin ortalaması, varyansı **ve dağılım biçimi**. farklı olabilir. Beyzbol oyuncuları üzerinde eğitilmiş bir model, bu anakütle için kendiliğinden uygun hâle gelmez. Bir veri kümesinde kimlerin temsil edildiğini incelemek için nedenlerden biri budur.
>
## Normal Dağılım

Yukarıda gördüğümüz kilo dağılımı oldukça tipiktir. Gerçek dünyadaki birçok ölçüm, ortalama ve varyansları farklı olsa da benzer bir dağılım türünü izler. Bu dağılıma **normal dağılım**, denir ve istatistikte çok önemli bir rol oynar.

Normal dağılım, bazı ölçümler için yararlı bir yaklaşımdır; tüm ölçümlerin bu dağılıma uyduğu anlamına gelmez. Bu yaklaşımın uygunluğunu kontrol ettikten sonra, gözlemlenen ortalama ve standart sapmayı kullanarak kiloları simüle edebiliriz:

```python
samples = np.random.normal(mean,std,1000)
``` 

Oluşturulan örneklemlerin histogramını çizersek, yukarıda gösterilene çok benzeyen bir şekil görürüz. Örneklem sayısını ve aralık sayısını artırırsak, ideale daha yakın bir normal dağılım şekli elde edebiliriz:

![Ortalama=0 ve std.sapma=1 olan Normal Dağılım](../../../../translated_images/tr/normal-histogram.dfae0d67c202137d.webp)

*Ortalama=0 ve std.sapma=1 olan Normal Dağılım*

## Güven Aralıkları

Beyzbol oyuncularının kilolarından söz ederken, tüm beyzbol oyuncularının kilolarının ideal olasılık dağılımına karşılık gelen belirli bir **W rastgele değişkeninin** bulunduğunu varsayıyoruz (; bu dağılıma **anakütle**)denir. Kilo dizimiz, tüm beyzbol oyuncularının bir alt kümesine karşılık gelir; buna **örneklem**. diyoruz. İlginç bir soru şu: W dağılımının parametrelerini, yani anakütlenin ortalamasını ve varyansını bilebilir miyiz?

En kolay yanıt, örneklemimizin ortalamasını ve varyansını hesaplamak olurdu. Ancak rastgele örneklemimizin anakütlenin tamamını doğru biçimde temsil etmemesi mümkündür. Bu nedenle **güven aralığından**.

> söz etmek anlamlıdır. Bir **%95 güven aralığı** varsayımları altında, tekrarlanan bağımsız örneklemlerin yaklaşık %95'inde sabit anakütle ortalamasını içerecek bir yöntemle oluşturulur. Bu, oyuncuların %95'inin aralıkta bulunduğu ya da hesaplanmış bir aralığın ortalamayı içerme olasılığının %95 olduğu anlamına gelmez.

Tekrarlanan örneklemlerde örneklem ortalaması ve aralık uç noktaları değişir; anakütle ortalaması &mu; değişmez. Temsili bir örnekleme sürecine ve uygun bağımsızlık varsayımlarına ihtiyacımız vardır. Dar bir aralık, yanlı örneklemeyi düzeltemez.

Not defterinde bir **Student t aralığı**. kullanılır. Bağımsız ve normal dağılımlı gözlemler için, tahmin edilen standart sapma kullanılarak standartlaştırılmış örneklem ortalaması Student t dağılımını izler. Diğer anakütleler için bu yalnızca bir yaklaşım olabilir; örneklem büyüklüğünü, çarpıklığı ve bağımlılığı inceleyin.

> **İlginç bilgi**: Student dağılımı, makalesini “Student” takma adıyla yayımlayan matematikçi William Sealy Gosset'in adını taşır. Guinness bira fabrikasında çalışıyordu ve anlatılanlardan birine göre işvereni, ham maddelerin kalitesini belirlemek için istatistiksel testler kullandıklarının genel kamuoyu tarafından bilinmesini istemiyordu.

Güven düzeyi p için pozitif `(1+p)/2` Student t dağılımının A kantilini, `n-1` serbestlik derecesiyle alın. Aralık X&pm;A*D/&radic;√n şeklindedir; burada X örneklem ortalaması, D ise örneklem standart sapmasıdır.

> **Not**: Ayrıca önemli bir kavram olan [serbestlik derecesinin](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics))açıklamasını da atlıyoruz; bu kavram Student dağılımıyla ilişkilidir. Bu kavramı daha ayrıntılı anlamak için istatistik üzerine daha kapsamlı kitaplara başvurabilirsiniz.

Ağırlıklar ve boylar için güven aralığı hesaplama örneği [ilgili not defterlerinde](notebook.ipynb).

| p | Ortalama ağırlık |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Ağırlıklar pound, boylar ise inç cinsindendir. Birlikte sunulan TSV dosyasında **önce boy, sonra ağırlık**. Önceki oyuncunun değerinden bir ağırlık uydurmak yerine, eksik olan tek ağırlık değerini dışarıda bırakıyoruz; bu aralıklara 1.033 gözlemlenmiş ağırlık katkıda bulunuyor.

Güven olasılığı yükseldikçe güven aralığının genişlediğine dikkat edin. 

## Hipotez Testi 

Beyzbol oyuncuları veri kümemizde farklı oyuncu rolleri vardır; bunlar aşağıda özetlenmiştir (bu [tabloyu nasıl hesaplayacağınızı görmek için](notebook.ipynb) ilgili not defterine göz atın):

| Rol | Boy | Ağırlık | Sayı |
|------|--------|--------|-------|
| Yakalama oyuncusu | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Dış saha oyuncusu | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Kısa durdurucu | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Birinci kalecilerin ortalama boyunun ikinci kalecilerinkinden daha fazla olduğunu görebiliriz. Bu nedenle şu sonuca varmak isteyebiliriz: **birinci kaleciler ikinci kalecilerden daha uzundur**.

> Bu ifadeye **hipotez**, denir; çünkü bunun gerçekten doğru olup olmadığını bilmiyoruz.

Ancak bu sonuca varıp varamayacağımız her zaman açık değildir. Yukarıdaki tartışmadan, her ortalamayla ilişkili bir güven aralığı bulunduğunu ve dolayısıyla bu farkın yalnızca istatistiksel bir hatadan kaynaklanabileceğini biliyoruz. Hipotezimizi sınamak için daha biçimsel bir yönteme ihtiyacımız var.

Birinci ve ikinci kalecilerin boyları için güven aralıklarını ayrı ayrı hesaplayalım:

| Güven düzeyi | Birinci kaleciler | İkinci kaleciler |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Gösterilen aralıklar örtüşmüyor; bu da bir fark olabileceğine işaret ediyor. Ayrı aralıkları karşılaştırmak, farkı sınamakla aynı şey değildir ve iki yaklaşım da her oyuncu ya da her anakütle hakkında bir iddiayı kanıtlamaz.

Daha biçimsel olarak çözmeye çalıştığımız problem, **iki olasılık dağılımının aynı olup olmadığını**, ya da en azından parametrelerinin aynı olup olmadığını belirlemektir. Dağılıma bağlı olarak bunun için farklı testler kullanmamız gerekir. Dağılımlarımızın normal olduğunu biliyorsak **[Student t-testini](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

kullanabiliriz. Burada **Welch'in iki örneklemli t-testini**, kullanıyoruz; bu test, anakütle varyanslarının eşit olduğunu varsaymaz. Sıfır hipotezi, iki anakütlenin ortalama boylarının eşit olduğudur. t-istatistiği, gözlemlenen ortalama farkını tahmin edilen standart hatasına göre ifade eder.

SciPy'nin `ttest_ind(..., equal_var=False)` fonksiyonu bir t-istatistiği ve iki taraflı p-değeri döndürür. p-değeri, **sıfır hipotezinin ve test varsayımlarının geçerli olduğunu varsayarsak,**, gözlemlenenden en az onun kadar uç bir sonuç elde etme olasılığıdır. Sıfır hipotezinin doğru olma olasılığı değildir. Test etmeden önce bir anlamlılık düzeyi belirleyin ve p-değerinin yanı sıra farkı inç cinsinden de bildirin.

Örneğin, birinci ve ikinci kalecilerin boylarını karşılaştırdığımızda şu sonuçları elde ederiz: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Küçük p-değeri, test varsayımları altında ortalama boyların eşit olduğu hipotezine karşı kanıt oluşturur. Bu örneklemde birinci kalecilerin ortalama boyu yaklaşık 2,64 inç daha fazladır. Bu gözlemsel karşılaştırma, bir pozisyonda oynamanın boy farkına neden olduğunu göstermez.

Sınamak isteyebileceğimiz başka hipotez türleri de vardır; örneğin:

* Gözlemlenen verilerin belirtilen bir dağılımla uyumlu olup olmadığını değerlendirmek; hipotezi reddedememek, o dağılımı kanıtlamaz.
* Bir anakütle ortalamasını belirtilen bir değerle karşılaştırmak
* Birden çok örneklemin ortalamalarını karşılaştırmak (ör. farklı yaş gruplarındaki mutluluk düzeyleri arasındaki fark nedir)

## Büyük Sayılar Yasası ve Merkezi Limit Teoremi

Merkezi **limit teoremi** ortalamalar için normal yaklaşımların neden ortaya çıktığını açıklar. Sonlu ortalamaya &mu; ve sonlu, pozitif varyansa &sigma;<sup>2</sup>sahip bağımsız ve özdeş dağılımlı gözlemler için standartlaştırılmış örneklem ortalaması, N büyüdükçe normal dağılıma yaklaşır. N yeterince büyük olduğunda örneklem ortalaması `(X₁ + ... + Xₙ)/N` ortalaması μ olan yaklaşık bir normal dağılıma &mu; ve varyansı &sigma;<sup>2</sup>/N olan

> Bu teorem, tekrarlanan örneklem ortalamalarının dağılımıyla ilgilidir; ilk gözlemlerin dağılımıyla değil. Ek koşullar olmadan keyfî bağımlı gözlemlere veya sonsuz varyanslı dağılımlara uygulanamaz.

Büyük **sayılar yasası** ise farklı bir sonuçtur: uygun varsayımlar altında örneklem ortalaması, örneklem boyutu arttıkça &mu; değerine istediğimiz kadar yaklaşır. Sonlu bir örneklemde tam eşitlik vaat etmez.

## Kovaryans ve Korelasyon

Veri biliminin yaptığı işlerden biri veriler arasındaki ilişkileri bulmaktır. İki dizi, **ilişkili** olduklarında, aynı anda benzer davranış sergilerler; yani ya yükselip/eşzamanlı olarak düşerler ya da biri yükselirken diğeri düşer ve bunun tersi de olur. Başka bir deyişle, iki dizi arasında bir ilişki varmış gibi görünür.

> Korelasyon tek başına nedensel bir ilişkiyi kanıtlamaz. Karıştırıcı değişkenler, seçim etkileri ve rastlantı bir ilişki ortaya çıkarabilir. Bir korelasyonu yorumlamadan önce verileri görselleştirin ve nasıl toplandıklarını inceleyin.

 Matematiksel olarak, iki rassal değişken arasındaki ilişkiyi gösteren temel kavram **kovaryanstır**, ve şu şekilde hesaplanır: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Her iki değişkenin de ortalama değerlerinden sapmasını hesaplar, ardından bu sapmaları çarparız. Her iki değişken de birlikte sapıyorsa çarpım her zaman pozitif olur ve pozitif kovaryansa katkıda bulunur. Değişkenlerin sapmaları uyumsuz olduğunda, (yani biri ortalamanın altına düşerken diğeri ortalamanın üzerine çıktığında,)her zaman negatif sayılar elde ederiz; bunlar da negatif kovaryansa katkıda bulunur. Sapmalar birbirine bağlı değilse toplamları yaklaşık sıfır olur.

Kovaryans ölçü birimlerine bağlıdır. Her iki standart sapmaya bölündüğünde **Pearson korelasyonu**, elde edilir. Her iki değişkenin varyansı sıfırdan farklıysa korelasyon -1 ile 1 arasındadır. 1 ve -1 değerleri sırasıyla mükemmel pozitif ve negatif doğrusal ilişkileri, 0 ise doğrusal bir ilişki olmadığını gösterir; **bağımsızlığı değil.**. Örneğin, X'in simetrik dağılıma sahip olduğu durumlarda X ile X²'nin korelasyonu sıfır olabilir; yine de bu değişkenler bağımlıdır.

**Örnek**: Yukarıda bahsedilen veri kümesindeki beyzbol oyuncularının ağırlıkları ile boyları arasındaki korelasyonu hesaplayabiliriz:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Sonuç olarak **şu tür bir korelasyon matrisi** elde ederiz:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Bir korelasyon matrisi C'de C<sub>ij</sub> değişkenler S<sub>i</sub> ve S<sub>j</sub>arasındaki korelasyondur. Değişkenin varyansı sıfırdan farklıysa ve yeterli sayıda geçerli gözlem varsa köşegen değerleri 1 olur. Sabit sütunlar veya gözlem sayısı yetersiz sütunlar tanımsız (`NaN`) değerler de üretebilir.

Bizim durumumuzda 0,53 değeri, kişinin ağırlığı ile boyu arasında bir miktar korelasyon olduğunu gösteriyor. İlişkiyi görsel olarak incelemek için bir değeri diğerine karşı gösteren bir saçılım grafiği de oluşturabiliriz:

![Ağırlık ve boy arasındaki ilişki](../../../../translated_images/tr/weight-height-relationship.3f06bde4ca2aba99.webp)

> Korelasyon ve kovaryansla ilgili daha fazla örneği [ilgili not defterinde](notebook.ipynb).

## Sonuç

Bu bölümde şunları öğrendik:

* ortalama, varyans, mod ve çeyrekler gibi verilerin temel istatistiksel özelliklerini
* normal dağılım da dahil olmak üzere rassal değişkenlerin farklı dağılımlarını
* farklı özellikler arasındaki korelasyonun nasıl bulunacağını
* kanıt iddiasında bulunmadan, hipotezlere ilişkin kanıtları değerlendirmek için istatistiksel testlerin nasıl kullanılacağını,
* bir veri örneklemi verildiğinde rassal değişken için güven aralıklarının nasıl hesaplanacağını

Bu, olasılık ve istatistik alanındaki konuların kesinlikle kapsamlı bir listesi olmasa da bu derse iyi bir başlangıç yapmanız için yeterli olmalıdır.

## 🚀 Meydan Okuma

Not defterindeki örnek kodu kullanarak şu hipotezleri de sınayın: 

1. Birinci kaleciler ikinci kalecilerden daha yaşlıdır
2. Birinci kaleciler üçüncü kalecilerden daha uzundur
3. Kısa durdurucular ikinci kalecilerden daha uzundur

## [Ders sonu sınavı](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Gözden Geçirme ve Bireysel Çalışma

Olasılık ve istatistik, başlı başına bir dersi hak edecek kadar geniş bir konudur. Kuramı daha derinlemesine incelemek isterseniz aşağıdaki kitaplardan bazılarını okumaya devam edebilirsiniz:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) New York Üniversitesi'nden, harika ders notlarına sahiptir [Veri Bilimi için Olasılık ve İstatistik](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (çevrimiçi olarak erişilebilir)
1. [Peter ve Andrew Bruce. Veri Bilimcileri için Pratik İstatistik.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[R'da örnek kod](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Veri Bilimi için İstatistik](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[R'da örnek kod](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Ödev

[Küçük Diyabet Çalışması](assignment.md)

## Katkıda Bulunanlar

Bu ders ♥️ ile hazırlanmıştır: [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->