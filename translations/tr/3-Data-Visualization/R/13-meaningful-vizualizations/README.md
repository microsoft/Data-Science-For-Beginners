# Anlamlı Görselleştirmeler Oluşturma

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/tr/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Anlamlı Görselleştirmeler - _Sketchnote çizimi: [@nitya](https://twitter.com/nitya)_ |

> “Veriye yeterince uzun süre işkence ederseniz, size her şeyi itiraf eder” -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Bir veri bilimcisinin temel becerilerinden biri, merak ettiğiniz soruları yanıtlamaya yardımcı olan anlamlı bir veri görselleştirmesi oluşturabilmektir. Verilerinizi görselleştirmeden önce, önceki derslerde yaptığınız gibi verilerin temizlenip hazırlandığından emin olmanız gerekir. Ardından verileri en iyi nasıl sunacağınıza karar vermeye başlayabilirsiniz.

Bu derste şunları gözden geçireceksiniz:

1. Doğru grafik türünü seçme
2. Yanıltıcı grafiklerden kaçınma
3. Renklerle çalışma
4. Grafiklerinizi okunaklı olacak şekilde biçimlendirme
5. Animasyon veya 3B'nin ne zaman yararlı, ne zaman verileri belirsizleştirici olduğunu anlama
6. Yaratıcı bir görselleştirme oluşturma

## [Ders Öncesi Kısa Sınav](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Doğru grafik türünü seçin

Önceki derslerde ggplot2 ve temel R kullanarak grafikler oluşturdunuz. Sorduğunuz soruya uygun [grafik türünü](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) şu tabloyu kullanarak seçin:

| Yapmanız gereken:               | Kullanmanız gereken:                 |
| -------------------------- | ------------------------------- |
| Zaman içindeki veri eğilimlerini gösterme | Çizgi grafiği                            |
| Kategorileri karşılaştırma         | Sıfır taban çizgisi olan çubuk grafik        |
| Toplamları ve parçaları karşılaştırma   | Çubuk grafik, yığılmış çubuk grafik                |
| İlişkileri gösterme         | Dağılım grafiği; grupları karşılaştırmak için fasetler kullanın |
| Dağılımları gösterme         | Histogram, kutu grafiği, keman grafiği          |
| Oranları gösterme           | Çubuk grafik; tek bir bütünün birkaç parçası için pasta, halka veya waffle grafiği |

> ✅ Grafiğe dökmeden önce sayısal metinleri sayılara dönüştürün; birimleri ve eksik değerleri kontrol edin. Çizgileri yalnızca gözlemleri birbirine bağlamanın anlamı olduğu durumlarda, örneğin bir zaman dizisinde kullanın; kategori adları kendiliğinden sürekli bir ölçek oluşturmaz.

## Yanıltıcılıktan kaçının

Bir veri bilimcisi doğru veriler için doğru grafiği seçmeye özen gösterse bile, verileri bir noktayı kanıtlayacak şekilde sunmanın ve çoğu zaman verilerin özünü çarpıtmanın pek çok yolu vardır. Yanıltıcı grafik ve infografik örnekleri çoktur!

[![Alberto Cairo'nun Grafikler Nasıl Yalan Söyler kitabı](../../../../../translated_images/tr/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Yanıltıcı grafikler hakkındaki konferans konuşmasını izlemek için yukarıdaki görsele tıklayın

Bu grafik, tarihlere dayanarak gerçeğin tersini göstermek için X eksenini tersine çeviriyor:

![kötü grafik 1](../../../../../translated_images/tr/bad-chart-1.596bc93425a8ac30.webp)

[Bu grafik](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) daha da yanıltıcı; çünkü göz, zaman içinde çeşitli ilçelerdeki COVID vakalarının azaldığı sonucuna varmak üzere sağa yöneliyor. Oysa tarihlere dikkatlice bakarsanız, bu yanıltıcı düşüş eğilimini oluşturmak için tarihlerin yeniden sıralandığını görürsünüz.

![kötü grafik 2](../../../../../translated_images/tr/bad-chart-2.62edf4d2f30f4e51.webp)

Bu örnekte renk ve ters çevrilmiş bir dikey eksen kullanılıyor: ölüm sayıları arttıkça grafikte daha aşağıda görünüyor. Bu, artışın azalış gibi algılanmasına yol açabilir. Grafikte bir yasanın yürürlüğe girdiği zamanın gösterilmesi, tek başına yasanın değişikliğe neden olduğunu kanıtlamaz:

![kötü grafik 3](../../../../../translated_images/tr/bad-chart-3.e201e2e915a230bc.webp)

Bu tuhaf grafik, oranların nasıl manipüle edilebileceğini gülünç bir biçimde gösteriyor:

![kötü grafik 4](../../../../../translated_images/tr/bad-chart-4.8872b2b881ffa96c.webp)

Bir **sahte korelasyon** anlamlı bir nedensel ilişki kurmayan, görünürdeki istatistiksel bir ilişkidir. [Sahte Korelasyonlar](https://tylervigen.com/spurious-correlations) bunu, boşanma oranları ve margarin tüketimi gibi birbiriyle ilgisiz zaman serileriyle gösteriyor. Bir Reddit grubu da [yanıltıcı veya kafa karıştırıcı grafikleri](https://www.reddit.com/r/dataisugly/top/?t=all).

topluyor. Gözün yanıltıcı grafiklerle ne kadar kolay aldatılabileceğini anlamak önemlidir. Veri bilimcisinin niyeti iyi olsa bile, çok fazla kategori gösteren pasta grafik gibi kötü bir grafik türü seçmek yanıltıcı olabilir.

## Renk

Yukarıdaki “Florida'da silahlı şiddet” grafiğinde rengin grafiklere, özellikle de çeşitli denetlenmiş renk kitaplıkları ve paletleriyle gelen ggplot2 ve RColorBrewer gibi kitaplıklar kullanılarak hazırlanmamış olanlara, nasıl ek bir anlam katmanı kazandırabildiğini gördünüz. Elle grafik hazırlıyorsanız, biraz [renk kuramı](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Yalnızca renge güvenmeyin. Doğrudan etiketler, birbirinden ayırt edilebilir işaretçi şekilleri veya çizgi stilleri, yeterli kontrast ve bir metin özeti ya da veri tablosu ekleyin. İpuçları, üzerine gelmeden erişilebilen bilgileri tamamlamalı, onların yerini almamalıdır.

Renklerin anlamı kültürlere ve bağlamlara göre değişir; kırmızı her zaman tehlike, yeşil de başarı anlamına gelmez. Okuyucuların anlamı kendilerinin çıkarmasını beklemek yerine, eşleştirmeyi etiketlerle açıklayın.

Değişken türünüze uygun bir palet seçin:

| Değişken | Palet | Örnek |
| --- | --- | --- |
| Sıralanmamış kategoriler | Örtük bir sıralama anlamı taşımayan, birbirinden ayırt edilebilir renkler | Kuş türleri |
| Sıralı sayısal değerler | Ardışık: açıktan koyuya net bir geçiş | Düşükten yükseğe üretim |
| Anlamlı bir orta noktanın çevresindeki değerler | Ayrışan: nötr bir merkezden iki yöne ayrılma | Sıfırın altındaki veya üzerindeki değişim |

## Grafiklerinizi okunaklı olacak şekilde biçimlendirme

Okunamayan grafikler anlamlı değildir. Etiketlerin okunaklı kalmasını sağlayacak bir boyut seçin. Eyalet adları gibi uzun etiketleri olan kategorik bir değişkeniniz varsa yatay çubuk grafikler kullanın veya grafiği daha küçük panellere bölün.

Eksenlerinizi etiketleyin, gerekiyorsa bir açıklama ekleyin ve verilerin daha iyi anlaşılması için ipuçları sunun.

Etiketler uzunsa, döndürmeden önce satırlara bölmeyi deneyin. İsteğe bağlı [plot3D paketi](https://cran.r-project.org/web/packages/plot3D/index.html) üç boyutlu verileri çizebilir; ancak perspektif noktaları gizleyebilir ve karşılaştırmaları çarpıtabilir. Üçüncü boyut sorunuzu yanıtlamadığı sürece iki boyutlu bir görünümü veya küçük panelleri tercih edin. Bu ders için plot3D'yi yüklemeniz gerekmez.

![3B grafikler](../../../../../translated_images/tr/3d.db1734c151eee87d.webp)

## Animasyon ve 3B grafik gösterimi

Animasyon, okuyucuların bir geçişi izlemesine yardımcı olabilir; ancak dikkatlerini dağıtabilir veya karşılaştırmaları akılda tutmayı zorlaştırabilir. Animasyonlu bir grafik tasarlarken duraklatma denetimleri sunun, hareket azaltma tercihlerini dikkate alın ve statik bir özet sağlayın.

Tarihî bir örnek, The Guardian'ın *Otobüslerle Taşınanlar*, çalışmasıdır. Bu çalışma, ABD genelinde evsizlik yaşayan kişileri başka yerlere taşıyan programları incelemek için etkileşimli haritaları ve grafikleri kaydırmalı bir makaleyle birleştirir. Bunu, güncel bir kitaplık kurulum kılavuzu olarak değil, bir hikâye anlatımı örneği olarak değerlendirin.

![otobüsle taşıma](../../../../../translated_images/tr/busing.8157cf1bc89a3f65.webp)

> “Otobüslerle Taşınanlar: Amerika Evsizleri Nasıl Taşıyor?” başlıklı yazı [The Guardian'dan](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Görselleştirmeler: Nadieh Bremer ve Shirley Wu

Bu ders, bu güçlü görselleştirme kitaplıklarını ayrıntılı olarak öğretmek için yeterli kapsamda olmasa da, bir kitap olan “Dangerous Liaisons”ın animasyonlu bir sosyal ağ görselleştirmesini göstermek üzere bir kitaplık kullanarak Vue.js uygulamasında D3'ü deneyin.

> *Les Liaisons Dangereuses* (1782), Choderlos de Laclos'un yazdığı, bir **mektup romanıdır**: ; mektuplar aracılığıyla anlatılan bir hikâyedir. Karakterleri arasında Vicomte de Valmont ve Marquise de Merteuil bulunur. Gönderenleri ve alıcıları eşleştirmek, grafiği hikâyenin eksiksiz bir anlatımı olarak görmeden kimin kiminle iletişim kurduğunu keşfetmenizi sağlar.

Bir web uygulamasını [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 ve Vue'nun uyumluluk derlemesini kullanarak tamamlayacaksınız. Bir **düğüm** bir karakteri temsil eder; bir **bağlantı**, veya kenar, bir mektubu temsil eder. Kuvvet benzetimli bir düzen, okunaklı bir yerleşim oluşturmak için düğümleri hareket ettirir. Düğümleri sürüklemek, temel yazışma verilerini değil, konumlarını değiştirir. Mesafeler bir yerleşim tercihidir; arkadaşlık veya önem ölçüsü değildir.

Eski grafik bileşeni bu alıştırma için korunmuştur; yerel bir Vue 3 uygulaması olarak sunulmamaktadır. Harici bir eğitimdeki sürümleri kullanmak yerine projeye dahil edilmiş bağımlılıkları kullanın. Animasyonlu görünüm, erişilebilirliğe yönelik eksiksiz bir alternatif sunmaz: Başkaları için uyarlarken gönderen-alıcı tablosu ve metin özeti ekleyin.

![liaisons](../../../../../translated_images/tr/liaisons.90ce7360bcf84765.webp)

## Proje: D3.js kullanarak bir ağı gösteren grafik oluşturma

> Bu R öğrenme yolu, JavaScript öğrenme yoluyla aynı [başlangıç projesini](../../13-meaningful-visualizations/starter/README.md) ve [çözümü](../../13-meaningful-visualizations/solution/README.md) paylaşır; ayrı yerel web uygulamaları yoktur.

1. Yukarıda bağlantısı verilen ortak başlangıç projesi README dosyasındaki talimatları izleyin. Proje bağımlılıklarını yüklemeden önce npm ve desteklenen bir Node.js sürümünün yüklü olduğundan emin olun.

2. Açın `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Klasöründe, 'to' ve 'from' açıklamalarıyla numaralandırılmış mektuplar bulunur. `assets` klasörü

3. Tamamlayın `createLinks()` içindeki `components/Nodes.vue` aşağıdaki eşleştirme tablosunu kullanarak. İsimler tam olarak eşleşmelidir; her iki veri kümesinde de tutarlı biçimde kullanılan `Cécile Volanges` ((ilk mektuptaki özgün yazım da dahil) `Cécile de Volanges`).

Karakter adlarından düğüm kimliklerine bir eşleştirme oluşturun, ardından `links` dizisinde her mektup için bir girdi oluşturun. Tanınmayan adları reddedin; aksi takdirde bir mektup sessizce yanlış karaktere bağlanabilir:

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Üyeliği şu yöntemle kontrol edin: `Map.has`: düğüm kimliği `0` geçerlidir; ancak bilinmeyen bir ad, önceki mektubun uç noktalarını yeniden kullanmak yerine hataya yol açmalıdır. Diziyi yeniden oluşturmak, kenarları çoğaltmak yerine mevcut dizinin yerini alır. Grafiğin regresyon komutunu ve 15 düğüm arasındaki beklenen 176 bağlantıyı görmek için [ortak derse](../../13-meaningful-visualizations/README.md) bakın.

Çalıştırın `npm run serve` ortak başlangıç projesi dizininden ve grafiği inceleyin. Ağı yorumlamadan önce birkaç bağlantıyı mektup kayıtlarıyla karşılaştırın.

## 🚀 Meydan Okuma

Yanıltıcı görselleştirmeleri keşfetmek için internette dolaşın. Yazar kullanıcıyı nasıl yanıltıyor; bunu kasıtlı mı yapıyor? Görselleştirmeleri olması gerektiği gibi göstermek için düzeltmeyi deneyin.

## [Ders Sonrası Kısa Sınav](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Gözden Geçirme ve Bireysel Çalışma

Yanıltıcı veri görselleştirmeleri hakkında okuyabileceğiniz bazı makaleler:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Tarihî varlıkların ve eserlerin bu görselleştirmelerini inceleyin:

https://handbook.pubpub.org/

Animasyonun görselleştirmelerinizi nasıl geliştirebileceğini anlatan bu makaleye göz atın:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Ödev

[Kendi özel görselleştirmenizi oluşturun](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->