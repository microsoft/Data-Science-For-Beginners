# Anlamlı Görselleştirmeler

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Anlamlı Görselleştirmeler - _Görsel not: [@nitya](https://twitter.com/nitya)_ |

> “Verileri yeterince uzun süre işkenceye tabi tutarsanız, her şeyi itiraf ederler.” -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Bir veri bilimcisinin temel becerilerinden biri, merak ettiğiniz soruları yanıtlamaya yardımcı olan anlamlı bir veri görselleştirmesi oluşturabilmektir. Verilerinizi görselleştirmeden önce, önceki derslerde yaptığınız gibi temizlenip hazırlandığından emin olmanız gerekir. Ardından verileri en iyi nasıl sunacağınıza karar vermeye başlayabilirsiniz.

Bu derste şunları gözden geçireceksiniz:

1. Doğru grafik türünü seçme
2. Yanıltıcı grafiklerden kaçınma
3. Renk kullanımı
4. Grafiklerinizi okunabilir olacak şekilde biçimlendirme
5. Animasyonun veya 3B'nin ne zaman yardımcı olduğunu, ne zaman verileri belirsizleştirdiğini
6. Yaratıcı bir görselleştirme oluşturma

## [Ders Öncesi Sınav](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Doğru grafik türünü seçin

Önceki derslerde, grafik oluşturmak için Matplotlib ve Seaborn kullanarak pek çok ilginç veri görselleştirmesi oluşturmayı denediniz. Genel olarak, sorduğunuz soruya uygun [grafik türünü](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) bu tabloyu kullanarak seçebilirsiniz:

| Yapmanız gereken:               | Kullanmanız gereken:                 |
| -------------------------- | ------------------------------- |
| Zaman içindeki veri eğilimlerini gösterme | Çizgi                            |
| Kategorileri karşılaştırma         | Sıfır taban çizgisine sahip çubuk grafik        |
| Toplamları ve parçaları karşılaştırma   | Çubuk, yığılmış çubuk grafik                |
| İlişkileri gösterme         | Dağılım grafiği; grupları karşılaştırmak için küçük çoklu grafikler kullanın |
| Dağılımları gösterme         | Histogram, kutu grafiği, keman grafiği          |
| Oranları gösterme           | Çubuk grafik; bir bütünün birkaç parçası için pasta, halka veya waffle grafiği |

> ✅ Grafik çizmeden önce sayısal metinleri sayılara dönüştürün ve birimleri ve eksik değerleri kontrol edin. Gözlemleri birbirine bağlamanın anlamlı olduğu durumlarda, örneğin bir zaman dizisinde, çizgiler kullanın; kategori adları kendiliğinden sürekli bir ölçek oluşturmaz.

## Yanıltıcılıktan kaçının

Bir veri bilimcisi doğru veriler için doğru grafiği seçmeye özen gösterse bile, verileri bir noktayı kanıtlayacak şekilde sunmanın, çoğu zaman verinin kendisini çarpıtma pahasına, pek çok yolu vardır. Yanıltıcı grafiklere ve infografiklere dair pek çok örnek bulunur:!

[![Alberto Cairo'nun How Charts Lie kitabı](../../../../translated_images/tr/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Yanıltıcı grafikler hakkındaki konferans konuşmasını izlemek için yukarıdaki görsele tıklayın

Bu grafik, tarihe göre gerçeğin tam tersini göstermek için X eksenini tersine çeviriyor:

![kötü grafik 1](../../../../translated_images/tr/bad-chart-1.93130f495b748bed.webp)

[Bu grafik](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) daha da yanıltıcı; çünkü gözünüz sağa yöneliyor ve zaman içinde çeşitli ilçelerdeki COVID vakalarının azaldığı sonucuna varıyor. Oysa tarihlere dikkatlice bakarsanız, yanıltıcı düşüş eğilimini oluşturmak için tarihlerinin yeniden sıralandığını görürsünüz.

![kötü grafik 2](../../../../translated_images/tr/bad-chart-2.c20e36dd4e6f617c.webp)

Bu örnekte renk ve ters çevrilmiş dikey eksen kullanılmış: daha yüksek ölüm sayıları sayfanın daha alt kısmında görünüyor. Bu da artışın azalış gibi görünmesine yol açabilir. Grafikte bir yasanın yürürlüğe girdiği zamanın gösterilmesi, tek başına yasanın değişikliğe neden olduğunu kanıtlamaz:

![kötü grafik 3](../../../../translated_images/tr/bad-chart-3.6865d0afac4108d7.webp)

Bu tuhaf grafik, oranların ne kadar kolay manipüle edilebileceğini, gülünç bir biçimde gösteriyor:

![kötü grafik 4](../../../../translated_images/tr/bad-chart-4.68cfdf4011b45447.webp)

Bir **sahte korelasyon** anlamlı bir nedensel ilişkiyi kanıtlamayan, görünürdeki istatistiksel ilişkidir. [Sahte Korelasyonlar](https://tylervigen.com/spurious-correlations) bunu boşanma oranları ve margarin tüketimi gibi birbiriyle ilgisiz zaman serileriyle gösteriyor. Bir Reddit grubu da [yanıltıcı veya kafa karıştırıcı grafikleri](https://www.reddit.com/r/dataisugly/top/?t=all).

topluyor. Yanıltıcı grafiklerin gözümüzü ne kadar kolay yanıltabileceğini anlamak önemlidir. Veri bilimcisinin niyeti iyi olsa bile, çok fazla kategori gösteren pasta grafik gibi yanlış bir grafik türünün seçilmesi yanıltıcı olabilir.

## Renk

Yukarıdaki “Florida'da silahlı şiddet” grafiğinde rengin, özellikle de Matplotlib ve Seaborn gibi çeşitli, incelenmiş renk kütüphaneleri ve paletleriyle gelmeyen kütüphaneler kullanılarak tasarlanmamış grafiklere nasıl ek bir anlam katmanı sağlayabildiğini gördünüz. Elle bir grafik hazırlıyorsanız, biraz [renk kuramı](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Yalnızca renge güvenmeyin. Doğrudan etiketler, ayırt edilebilir işaretçi şekilleri veya çizgi stilleri, yeterli kontrast ve bir metin özeti ya da veri tablosu ekleyin. Araç ipuçları, fareyle üzerine gelmeden erişilebilen bilgilerin yerini almamalı, onları tamamlamalıdır.

Renklerin anlamı kültürlere ve bağlamlara göre değişir; kırmızı her zaman tehlike, yeşil de başarı anlamına gelmez. Okuyucuların anlamı çıkarmasını beklemek yerine renk eşlemesini etiketlerle açıklayın.

Sahip olduğunuz değişken türüne uygun bir palet seçin:

| Değişken | Palet | Örnek |
| --- | --- | --- |
| Sıralanmamış kategoriler | Örtük bir sıralama ima etmeyen, birbirinden ayırt edilebilir renkler | Kuş türleri |
| Sıralı sayısal değerler | Sıralı: açıktan koyuya belirgin bir geçiş | Düşükten yükseğe üretim |
| Anlamlı bir orta noktanın çevresindeki değerler | Iraksak: nötr bir merkezden iki yöne doğru | Sıfırın altındaki veya üstündeki değişim |

## Grafiklerinizi okunabilir olacak şekilde biçimlendirme

Okunamayan grafikler anlamlı değildir. Etiketlerin okunaklı kalmasını sağlayacak bir boyut seçin. Bir kategorik değişkenin eyalet adları gibi çok sayıda uzun etiketi varsa yatay çubuklar kullanın veya grafiği daha küçük panellere bölün.

Eksenlerinizi etiketleyin, gerekiyorsa bir gösterge ekleyin ve verilerin daha iyi anlaşılması için araç ipuçları sunun.

Etiketler uzunsa döndürmeden önce satırlara bölmeyi deneyin. [Matplotlib'in 3B araç takımı](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) üç boyutlu verileri çizebilir, ancak perspektif noktaları gizleyebilir ve karşılaştırmaları çarpıtabilir. Üçüncü boyut sorunuza yanıt vermediği sürece iki boyutlu bir görünümü veya küçük panelleri tercih edin.

![3B grafikler](../../../../translated_images/tr/3d.0cec12bcc60f0ce7.webp)

## Animasyon ve 3B grafik gösterimi

Animasyon, okuyucuların bir geçişi takip etmesine yardımcı olabilir; ancak dikkati dağıtabilir veya karşılaştırmaları akılda tutmayı zorlaştırabilir. Animasyonlu bir grafik tasarlarken duraklatma kontrolleri sunun, azaltılmış hareket tercihlerini dikkate alın ve statik bir özet sağlayın.

Tarihî bir örnek, Guardian'ın *Bussed Out*, çalışmasıdır. Bu çalışma, ABD genelinde evsiz kalan kişileri başka yerlere götüren programları incelemek için etkileşimli haritaları ve grafikleri kaydırmalı bir makaleyle birleştiriyor. Bunu güncel bir kütüphane kurulum kılavuzu olarak değil, bir hikâye anlatımı örneği olarak değerlendirin.

![otobüsle taşıma](../../../../translated_images/tr/busing.7b9e3b41cd4b981c.webp)

> “Bussed Out: How America Moves its Homeless” başlıklı yazı, [the Guardian'dan](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Görselleştirmeler: Nadieh Bremer ve Shirley Wu

Bu ders, bu güçlü görselleştirme kütüphanelerini derinlemesine öğretmeye yetmese de, “Dangerous Liaisons” kitabını animasyonlu bir sosyal ağ olarak görselleştirmek için bir kütüphane kullanarak Vue.js uygulamasında D3'ü deneyebilirsiniz.

> *Les Liaisons Dangereuses* (1782)Choderlos de Laclos'un 1782 tarihli eseri, bir **mektup romanıdır**: ; yani mektuplar aracılığıyla anlatılan bir öyküdür. Karakterleri arasında Vicomte de Valmont ve Marquise de Merteuil bulunur. Gönderenleri ve alıcıları haritalandırmak, grafiği öykünün eksiksiz bir anlatımı olarak görmeden kimin kiminle iletişim kurduğunu keşfetmenizi sağlar.

Şunları kullanarak bir web uygulaması tamamlayacaksınız: [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 ve Vue'nun uyumluluk derlemesi. Bir **düğüm** bir karakteri; bir **bağlantı**, veya kenar, bir mektubu temsil eder. Bir kuvvet simülasyonu, okunabilir bir düzen oluşturmak için düğümleri hareket ettirir. Düğümleri sürüklemek, altta yatan yazışma verilerini değil, konumlarını değiştirir. Mesafeler, arkadaşlığın veya önem derecesinin ölçümleri değil, yerleşim tercihleridir.

Eski grafik bileşeni, bu alıştırmada yer alması için korunmuştur; yerel bir Vue 3 uygulaması olarak sunulmamaktadır. Harici bir eğitimdeki sürümlerle değiştirmek yerine projeye dahil edilen bağımlılıkları kullanın. Animasyonlu görünüm, erişilebilir ve eksiksiz bir alternatif sunmaz: Başkaları için uyarlarken gönderen-alıcı tablosu ve metin özeti ekleyin.

![liaisons](../../../../translated_images/tr/liaisons.7b440b28f6d07ea4.webp)

## Proje: D3.js kullanarak bir ağı gösteren grafik oluşturun

> Bu ders klasöründe, tamamlanmış projeyi örnek olarak bulabileceğiniz bir `solution` klasör

1. bulunur. Başlangıç klasörünün kökündeki README.md dosyasındaki talimatları izleyin. Projenizin bağımlılıklarını yüklemeden önce makinenizde NPM ve Node.js'nin çalıştığından emin olun.

2. Açın `starter/src` klasörünü. İçinde, romandaki tüm mektupları numaralandırılmış ve “to” ile “from” açıklamaları eklenmiş biçimde içeren bir .json dosyasının bulunduğu bir `assets` klasör

3. bulacaksınız. Görselleştirmeyi etkinleştirmek için `components/Nodes.vue` içindeki kodu tamamlayın. Şu adlı yöntemi bulun: `createLinks()` ve aşağıdaki kodu ekleyin.

Her karakterin adını düğüm kimliğine eşleyen bir arama tablosu oluşturun, ardından her mektup için bir bağlantı oluşturun. Adlar tam olarak eşleşmelidir: veri kümesinde tutarlı biçimde `Cécile Volanges`kullanılır; 1. mektupta da (kaynak yazımı `Cécile de Volanges`)yer alır. Bir kenar oluşturmadan önce her iki uç noktayı da kontrol edin; bir ad bilinmiyorsa asla sıfır numaralı düğümü kullanmayın veya önceki mektubun uç noktalarını yeniden kullanmayın.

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

`Map.has` bilinmeyen bir adı geçerli kimlikten ayırır `0`ile değiştirmek `this.links` yinelenen kenarları önler. Referans çözüm, bu algoritmayı tarayıcı olmadan da sınanabilmesi için `src/graph.mjs` içine çıkarır. Bu dersin dizininden şunu çalıştırın: `node --test tests/graph.test.mjs`: her iki veri kümesinin de 15 karakter arasında doğru şekilde tanımlanmış 176 bağlantı üretmesi gerekir. Aynı karakterler arasındaki yinelenen mektuplar ayrı kenarlar olarak kalır.

JavaScript dizileri ve tarayıcı olayları hakkında isteğe bağlı ek bilgi için Microsoft'un [Yeni Başlayanlar İçin Web Geliştirme](https://github.com/microsoft/Web-Dev-For-Beginners)kaynağına bakın. Bu kaynak, görselleştirme alıştırmasını tamamlar; onun yerine geçmez.

Başlangıç dizininden `npm run serve` çalıştırın ve grafiği inceleyin. Ağı yorumlamadan önce birkaç bağlantıyı mektup kayıtlarıyla karşılaştırın.

## 🚀 Meydan Okuma

Yanıltıcı görselleştirmeleri keşfetmek için internette dolaşın. Yazar kullanıcıyı nasıl yanıltıyor ve bu kasıtlı mı? Görselleştirmeleri olması gerektiği gibi gösterecek şekilde düzeltmeyi deneyin.

## [Ders Sonu Sınavı](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Gözden Geçirme ve Kendi Kendine Çalışma

Yanıltıcı veri görselleştirmeleri hakkında okuyabileceğiniz bazı makaleler:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Tarihî varlık ve eserlerin şu görselleştirmelerini inceleyin:

https://handbook.pubpub.org/

Animasyonun görselleştirmelerinizi nasıl geliştirebileceğini anlatan şu makaleye göz atın:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Ödev

[Kendi özel görselleştirmenizi oluşturun](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->