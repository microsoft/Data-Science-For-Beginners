# Çalışma kılavuzu: verilerle güven kazanın

Hoş geldiniz! Başlamadan önce veri bilimi alanının tamamını anlamanız
gerekmez. Önemsediğiniz bir soruyla başlayın, küçük bir örneği adım adım inceleyin
ve öğrendiklerinizi daha iyi bir soru sormak için kullanın.

Bu kılavuz, [20 derslik müfredatta](README.md#lessons).
yolunuzu bulmanıza yardımcı olur. Derslerin açıklamalarının,
veri kümelerinin, sınavların veya ödevlerin yerine geçmez; ilerledikçe kendi notlarınızı tutun.

## Giriş

Veri bilimi, soruları araştırmak için gözlemlerden yararlanır. Örneğin günlük
sıcaklıklardan oluşan bir liste, bir haftayı tanımlamanıza yardımcı olabilir; ancak havanın
değişmesinin her nedenini açıklayamaz. Verilerin neyi gösterdiğiyle neyi
kanıtlayamayacağını ayırt etmeyi öğrenmek, kod yazmayı öğrenmek kadar önemlidir.

Sorulardan ve sorumlu veri kullanımından başlayıp verileri hazırlamaya, grafikler
oluşturmaya ve iletişim kurmaya ilerleyeceksiniz. İlerleyen derslerde bulut hizmetleri ve
bir programın örneklerden örüntüler öğrendiği makine öğrenmesi tanıtılır. Önce yerel
etkinlikleri yapın; başlamak için Azure hesabına ihtiyacınız yok.

## Öğrenme hedefleri

Amaç, yalnızca bir çıktıyı yeniden üretmek değil, seçimlerinizi açıklamaktır. Yararlı bir
sonuç; soruyu, kullanılan verileri, izlediğiniz adımları ve vardığınız sonucun sınırlarını
içerir.

İlerlemenizi kontrol etmek için aşağıdaki hedefleri kullanın. Bir hedef hâlâ yabancı geliyorsa,
ilerlemeden önce ilgili derse dönün ve daha küçük bir örnek deneyin.

- **Yararlı bir soru sorun**: Ne öğrenmek istediğinizi ve mevcut
  gözlemlerin bunu yanıtlamaya yardımcı olup olamayacağını belirleyin.
- **Verileri sorumlu biçimde kullanın**: İzinleri, gizliliği ve olası yanlılıkları kontrol edin;
  yanlılık, verilerde veya verileri yorumlama biçiminizde sistematik bir çarpıklık olmasıdır.
- **Gözlemleri hazırlayın ve inceleyin**: Eksik değerleri bulun, grupları karşılaştırın ve
  soruya uygun hesaplamaları seçin.
- **Bir sonucu açıkça açıklayın**: Uygun bir grafik seçin, birimlerini belirtin
  ve bir ilişkinin neden-sonuç ilişkisini kanıtladığını iddia etmekten kaçının.
- **Çalışmanızı yeniden üretilebilir kılın**: Başka bir kişinin aynı veriler ve yazılımlarla
  adımlarınızı tekrarlayabilmesi için yeterli bilgiyi kaydedin.

## Temel bilgiler

Önce [kurulum kılavuzunu](INSTALLATION.md), ardından şu
[başlangıç örneklerinden birini](examples/README.md)çalıştırın. Bu küçük programlar size
daha uzun bir not defterini açmadan önce kurulumunuzu kontrol etme fırsatı verir.

Bir not defteri, açıklamaları çalıştırılabilir kod hücreleriyle bir araya getirir. Not defterinin *çekirdeği* hücreler arasındaki değerleri hatırlayan ve
kodu çalıştıran süreçtir. Çekirdeği yeniden başlatıp hücreleri sırayla çalıştırmak, yanlışlıkla
önceki bir deneye bağlı olan adımları ortaya çıkarmaya
yardımcı olur.

- **Python temelleri**: Değerleri saklama, öğelerden oluşan bir liste kullanma ve
  girdi alıp sonuç döndürebilen, adlandırılmış bir işlem olan
  işlevi çağırma alıştırmaları yapın. 07. ders bu fikirleri temel alır; Python'ın tamamını öğretmez.
- **Ayrı bir ortam**: Ders için belgelenmiş Python ortamını kullanın; bu,
  diğer projelerinizden ayrı tutulan bir paket koleksiyonudur. Kullanılabilir olan herhangi bir sürümü
  kurmak yerine kurulum kılavuzundaki desteklenen sürümlere ve güvenlik
  notuna uyun.
- **Çalışmalarınız için bir yer**: Notlarınızı ve alıştırma kopyalarınızı başvuru çözümlerinden ayrı
  tutun. Bir çatallanmış depoyu paylaşırken kimlik bilgilerini, özel kayıtları veya oluşturulan
  çıktıları depoya eklemeyin.

## Rotanızı planlayın

Kurs, haftada iki ders olacak şekilde on hafta sürmesini önerir. Bunu bir
son tarih değil, planlama yardımı olarak değerlendirin: istatistikler veya yeni bir programlama aracı
ek bir çalışma oturumu gerektirebilir.

Tablo, her aşamada hedefleyebileceğiniz küçük bir sonuç sunar. Dersin
kendi etkinliklerini de tamamlayın; bu kısa kontrol noktaları dersin
ödevinin veya notlandırma yönergelerinin yerini tutmaz.

| Hafta | Dersler | Yararlı bir kontrol noktası |
| --- | --- | --- |
| 1 | [01: Veri biliminin tanımı](1-Introduction/01-defining-data-science/README.md) ve [02: Etik](1-Introduction/02-ethics/README.md) | Bir soru yazın ve verilerin kullanılmasından kimlerin etkilenebileceğini belirleyin. |
| 2 | [03: Verinin tanımı](1-Introduction/03-defining-data/README.md) ve [04: İstatistik ve olasılık](1-Introduction/04-stats-and-probability/README.md) | Bir veri kümesindeki değer türlerini açıklayın ve neden-sonuç iddiasında bulunmadan bir özeti açıklayın. |
| 3 | [05: İlişkisel veriler](2-Working-With-Data/05-relational-databases/README.md) ve [06: İlişkisel olmayan veriler](2-Working-With-Data/06-non-relational/README.md) | İlişkili tabloların veya belge biçimindeki kayıtların bir soruya ne zaman uygun olduğunu açıklayın. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) ve [08: Hazırlama](2-Working-With-Data/08-data-preparation/README.md) | Bir tabloyu yükleyin, eksik değerleri inceleyin ve bir temizleme kararını açıklayın. |
| 5 | [09: Miktarlar](3-Data-Visualization/09-visualization-quantities/README.md) ve [10: Dağılımlar](3-Data-Visualization/10-visualization-distributions/README.md) | Grupları karşılaştırın ve ölçümlerin nasıl dağıldığını gösterin. |
| 6 | [11: Oranlar](3-Data-Visualization/11-visualization-proportions/README.md) ve [12: İlişkiler](3-Data-Visualization/12-visualization-relationships/README.md) | Bütünün parçaları arasındaki karşılaştırmayı etiketleyin ve korelasyonun neden nedenselliğin kanıtı olmadığını açıklayın. |
| 7 | [13: Anlamlı görselleştirmeler](3-Data-Visualization/13-meaningful-visualizations/README.md) ve [14: Veri bilimi yaşam döngüsü](4-Data-Science-Lifecycle/14-Introduction/README.md) | Bir kitleye uygun grafik seçin ve verilerin kaynağını kaydedin. |
| 8 | [15: Analiz](4-Data-Science-Lifecycle/15-analyzing/README.md) ve [16: İletişim](4-Data-Science-Lifecycle/16-communication/README.md) | Bir bulguyu, onu destekleyen kanıtlarla ve sınırlamalarıyla birlikte sunun. |
| 9 | [17: Bulut kavramları](5-Data-Science-In-Cloud/17-Introduction/README.md) ve [18: Az kodlu makine öğrenmesi](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Bulut kaynaklarının ne zaman yararlı olduğunu açıklayın ve izinlerini, maliyetlerini ve temizleme gereksinimlerini belirleyin. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) ve [20: Gerçek dünya örnekleri](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Eğitimde (örüntüler öğrenmeyi,) çıkarımda ise (tahmin yapmak için eğitilmiş bir model kullanmayı)ayırt edin ve gerçek dünyaya ilişkin bir iddiayı değerlendirin. |

Alternatif bir grafik dili için
[R görselleştirme rotası](3-Data-Visualization/R/README.md) 09-12. dersleri kapsar.
Kendi kurulum yönergelerini kullanın; çalışan bir Python ortamı R'yi yüklemez.

## Bir ders rutini oluşturun

Artık kursta izleyeceğiniz bir rotanız var. Tekrarlanabilir bir rutin, bir zorluğun
yeni bir fikirden mi, verilerden mi yoksa kurulumunuzdan mı kaynaklandığını anlamanızı kolaylaştırır.

Her ders için aynı adımları izlemeyi deneyin. Sınavları, fark etme fırsatları olarak kullanın
yeniden gözden geçirilmesi gereken bir şeydir; acele etmek ya da kendi hızınızı
başkasınınkiyle karşılaştırmak için bir neden değildir.

1. **Ders öncesi kısa sınavı çözün** ve bilmediğiniz terimleri not edin.
2. **Dersi küçük bölümler hâlinde okuyun**, her yeni fikri kendi
   sözlerinizle açıklamadan önce kodunu kopyalamayın.
3. **Örneği belgelenen ortamında ve çalışma dizininde çalıştırın**.
   Çalışma dizini, göreli dosya yollarının çözümlendiği klasördür.
4. **Bir girdiyi değiştirin ve sonucu tahmin edin**. Tahmininizi
   gerçekte olanla karşılaştırın, ardından çözümünü açmadan önce ödevi deneyin.
5. **Ders sonrası kısa sınavı çözün ve kısa bir değerlendirme yazın**: neyin işe yaradığını,
   sizi neyin şaşırttığını ve neyi yeniden ele almak istediğinizi belirtin.

Tamamlanmamış bir alıştırma hücresi bazen bilerek öyle bırakılmıştır. Dersin
yönergelerini ve [doğrulama kılavuzunu](VALIDATION.md) öğrenciye yönelik bir
TODO ile değişiklik yapmadan çalışması gereken bir başvuru örneğini birbirinden ayırmak için kullanın.

## Küçük bir hesaplama alıştırması yapın

Daha büyük bir veri kümesiyle çalışmadan önce elle kontrol edebileceğiniz bir hesaplama deneyin.
Aşağıdaki üç kuş kütlesi, **gram cinsinden uydurma alıştırma değerleridir;**, bunlar
dersteki kuş veri kümesinden alınmış gözlemler veya gerçek bir popülasyondan alınmış bir örneklem değildir.

Her örneği kendi Python hücresinde çalıştırın. Her blok, ihtiyaç duyduğu girdileri
içerir; bu nedenle her birini bağımsız olarak da çalıştırabilirsiniz. Önce gözlemleri sayacak,
ardından ortalamalarını hesaplayacak ve son olarak hesaplamayı yeniden kullanılabilir hâle getireceğiz.

### 1. adım: gözlemleri sayın

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Köşeli parantezler bir *liste*, oluşturur; liste, değerlerin sıralı bir koleksiyonudur.
`len` öğelerini sayar ve `print` sonucu görüntüler: `3`. Bunu, özetlemeden önce kayıt sayfasındaki ölçümlerin kaç tane olduğunu
kontrol etmek gibi düşünebilirsiniz.

### 2. adım: ortalamayı hesaplayın

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Aritmetik *ortalama,* ölçümlerin toplamının sayımına bölünmesidir.
Burada, `20 + 35 + 45` şudur: `100`ve `100 / 3` yaklaşık `33.3` gramdır.
Toplam kütleyi üç gözlem arasında eşit olarak paylaştırdığınızı da düşünebilirsiniz.

Program `Mean mass: 33.3 g`yazdırır. Tırnak işaretlerinden önceki `f` ifadesi,
süslü parantezlerin içindeki bir değerin metinde görünmesini sağlar; `:.1f` bir ondalık
basamağı görüntüler. Görüntüleme sırasında yapılan yuvarlama, saklanan hesaplamayı değiştirmez.

### 3. adım: hesaplamayı yeniden kullanın

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` bir işlev tanımlar ve `masses` çağrıldığında kendisine verilen listenin adını belirtir.
çağrılır. `return` hesaplanan ortalamayı çağırana geri gönderir. Sonuç
hâlâ `Mean mass: 33.3 g`değeridir; ancak artık aynı işlemi gram cinsinden başka bir
sayısal ölçüm listesiyle yeniden kullanabilirsiniz.

`if not masses` listenin boş olup olmadığını kontrol eder. Bu durumda,
`raise ValueError(...)` sıfıra bölmek yerine anlaşılır bir iletiyle işlemi durdurur.
Boş bir liste, ortalamanın sıfır olduğu anlamına gelmez; verilen gözlemlerden
bir ortalama hesaplanamayacağı anlamına gelir.

## Hepsini bir araya getirelim

Bu küçük örnek, daha büyük bir analizle aynı yolu izler: bir
soru sorun, gözlemleri inceleyin, uygun bir hesaplama yapın ve
sonucun ne anlama geldiğini açıklayın. Bir grafik veya eğitilmiş model bu sürece araçlar ekler;
ancak değerlendirme yapma gereğini ortadan kaldırmaz.

Ders bölümlerini birbirine bağlamak için bu döngüyü kullanın. İzin, gizlilik ve olası
yanlılık bu sürecin her aşamasında önemlidir; beklenmedik bir sonuç sizi
ilk sorunuzu yeniden ele almaya yöneltebilir.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Diyagram, GitHub tarafından desteklenen metin tabanlı bir diyagram biçimi olan Mermaid'i kullanır.
Okuyucunuz çizim yerine kaynak metni gösteriyorsa adımları şöyle okuyun:
soru, veri, hazırlık, analiz, iletişim ve ardından yeni bir soru.

## Yönlendirmeli alıştırma

Gözlemleri saydınız ve bir ortalama hesapladınız. Şimdi girdileri değiştirerek
sonucun hangi bölümlerinin verilere, hangilerinin verilerin
sırasına bağlı olduğunu görün.

Her değişiklikten önce bir tahminde bulunun, ardından üçüncü örneği yeniden çalıştırın.
Sonuçları karşılaştırabilmek ve onları hatırlamaya çalışmamak için
ilk değerleri notlarınızda saklayın.

1. Alıştırma listesine `100` ekleyin. Ortalamanın artacağını mı azalacağını mı tahmin edin.
2. İlk değerleri geri yükleyin ve bunları `[45, 20, 35]`şeklinde yeniden sıralayın. Yeniden sıralamanın
   ortalamayı değiştirip değiştirmediğini tahmin edin.
3. İşlevi tanımladıktan sonra `mean_mass([])` deneyin. Hata iletisini okuyun
   ve sıfır döndürmenin neden yanıltıcı olacağını açıklayın.
4. İki cümle yazın: biri hesaplanan ortalamayı betimlesin, diğeri
   bu uydurma gözlemlerin neden tüm kuşları temsil edemeyeceğini açıklasın.

Gerçek ders verileriyle atılacak sonraki adım olarak
[verileri yükleme ve analiz örneklerini](examples/README.md)deneyin. Bir değeri yorumlamadan önce veri kaynağını,
sütun açıklamalarını ve birimleri kontrol edin.

## Çözümün adım adım açıklaması

Alıştırmayı denedikten sonra akıl yürütmenizi bu açıklamalarla karşılaştırın.
Beklenmedik bir sonuç yararlı bir kanıttır: daha karmaşık bir yönteme ihtiyacınız olduğunu
varsaymadan önce girdi değerlerini ve işlemi kontrol edin.

Listeyi girdi olarak kabul ettiğinden, aynı işlev ilk iki değişikliği de işler.
Üçüncü değişiklik, boş girdi kontrolünü özellikle sınar; bu
hata beklenen bir durumdur, kurulumunuzun bozuk olduğu anlamına gelmez.

- **Daha büyük bir gözlem ekleme**: Toplam `200` olur ve sayım
  olur; dolayısıyla ortalama `4`olur. Daha büyük bir değer, ortalamayı `50.0 g`yaklaşık
  önemli ölçüde değiştirebilir; dağılımı da incelemenin nedenlerinden biri budur.
- **Sırayı değiştirme**: Toplam ve sayım sırasıyla `100` ve `3`olarak kalır; dolayısıyla
  görüntülenen ortalama `33.3 g`.
- **olarak kalır.**: Tüm gözlemleri kaldırma `ValueError` işlevi,
  `Provide at least one mass in grams.` hatasını yükseltir.
  Ortalama hesaplamadan önce geçerli gözlemler toplayın veya sağlayın.
- **Sınırlamayı açıklama**: Şöyle yazabilirsiniz: "Bu üç alıştırma
  değerinin ortalaması yaklaşık 33,3 g'dır. Bu değerler alıştırma için uydurulmuştur; dolayısıyla herhangi bir kuş popülasyonunun ortalama kütlesini
  belirlemezler."

## Bilgi kontrolü

Koda bakmadan bu fikirleri açıklamaya çalışın. Sade bir dille açıklayabilmek,
hesaplamanın sizin için anlamlı olup olmadığını kontrol etmenin
yararlı bir yoludur.

Bir yanıt net değilse daha fazla araç eklemek yerine küçük örneğe geri dönün.
Akıl yürütmenizi aşağıdaki önerilen yanıtlarla karşılaştırabilirsiniz.

1. Boş bir liste neden sıfır ortalama vermemelidir?
2. İki ölçüm birlikte artma eğilimindeyse, bu birinin diğerinin
   değişmesine neden olduğunu kanıtlar mı?

<details>
<summary>Akıl yürütmenizi karşılaştırın</summary>

Boş bir listede hiçbir gözlem bulunmaz. Sıfır, ölçülmüş olası bir sonuçtur,
eksik kanıtın yerine geçmez.

Hayır. Bir ilişki, başka etkenleri, gözlemlerin nasıl
seçildiğini veya tesadüfü yansıtabilir. Nedenselliği ortaya koymak ek kanıt ve
uygun bir çalışma tasarımı gerektirir.

</details>

## İlerlemeni kutla ve sonraki adımını seç

Bir öğrenme rotan, tekrar edilebilir bir ders rutinin ve açıklayıp uyarlayabileceğin küçük bir hesaplama
var. Veri kümeleri büyüdüğünde de bu alışkanlıkları sürdür:
girdiyi incele, işlemi kontrol et ve sonucun sınırlarını belirt.

Başka bir platform eklemeden önce müfredattaki bir sonraki derse devam et.
Bulut etkinlikleri kendi izinlerini ve temizleme işlemlerini gerektirir; başarılı bir
yerel veya otomatik kontrol, barındırılan her hizmetin
hesabında kullanılabilir olduğunu göstermez.

- **Klasik makine öğrenimini derinleştir**: Şununla devam et:
  [Yeni Başlayanlar İçin Makine Öğrenimi](https://github.com/microsoft/ML-For-Beginners)
  modelleri seçme ve değerlendirme konusunda daha fazla alıştırma yapmak istediğinde.
- **Daha geniş yapay zekâ kavramlarını keşfet**: Şunu kullan:
  [Yeni Başlayanlar İçin Yapay Zekâ](https://github.com/microsoft/AI-For-Beginners) şunları incelemek için:
  bu veri bilimi kursunun ötesindeki yaklaşımlar.
- **Üretken yapay zekâyı ayrıca keşfet**: Şunu kullan:
  [Yeni Başlayanlar İçin Üretken Yapay Zekâ](https://github.com/microsoft/generative-ai-for-beginners)
  içerik üreten sistemleri öğrenmek için. Bu isteğe bağlı ek çalışma,
  kursun klasik Azure Machine Learning programının yerini almaz.

Bir adım işe yaramazsa şu kaynaklara başvur: [sorun giderme](TROUBLESHOOTING.md) ve
[destek](SUPPORT.md), ya da şu kanalda soru sor:
[özel Discord kanalı](https://aka.ms/foundry/discord).
Yardım isterken dersin adını, komutu,
yazılım sürümlerini ve hata mesajını ekle; ancak kimlik bilgilerini ve kişisel verileri çıkar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->