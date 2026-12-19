# Görselleştirmeler

![lavanta çiçeğinin üzerindeki bir arı](../../../translated_images/tr/bee.0aa1d91132b12e3a.webp)
> Fotoğraf: <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> tarafından <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Verileri görselleştirmek, bir veri bilimcisinin en önemli görevlerinden biridir. Görseller bin sözcüğe bedeldir ve bir görselleştirme; verilerinizin anlatmaya çalıştığı hikâyeyi anlamanıza yardımcı olabilecek ani artışlar, aykırı değerler, gruplar, eğilimler ve daha fazlası gibi verilerinizin ilginç yönlerini belirlemenizi sağlayabilir.

Bu beş derste doğadan alınan verileri inceleyecek ve çeşitli teknikler kullanarak ilgi çekici ve güzel görselleştirmeler oluşturacaksınız.

Şunu hazırlayın: [paylaşılan Python ortamını](../INSTALLATION.md) notebook'ları açmadan önce (pandas, NumPy, Matplotlib, Seaborn ve PyWaffle). Her notebook'u kendi dizinini çalışma dizini olarak kullanarak çalıştırın: ders README örnekleri `../../data`kullanırken, referans notebook'ları `solution` şunu kullanır: `../../../data`. Yalnızca başlıklardan oluşan başlangıç notebook'larında analiz bilerek size bırakılmıştır. R paketleri, çalışma dizinleri ve çalıştırma denetimleri için [R kurulum kılavuzunu](R/README.md).

Odaklanmış Python denetimlerini depo kök dizininden şu komutla çalıştırın: `python -m unittest discover -s 3-Data-Visualization/tests -v`. Bu komutlar dört referans notebook'unu, korelasyon notebook'unu ve İngilizce Python derslerindeki kod bloklarını çalıştırır; oluşturulan grafikleri yok sayılan `artifacts`dizininin altına kaydeder ve sayısal sonuçları denetler. Klasik tahmin yöntemleriyle daha fazla alıştırma yapmak için Microsoft'un [Yeni Başlayanlar İçin Makine Öğrenimi](https://github.com/microsoft/ML-For-Beginners) kaynağı bu veri keşfi becerilerini geliştirmenize yardımcı olur.

| Konu numarası | Konu | Bağlantılı ders | Yazar |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Miktarları görselleştirme | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Dağılımı görselleştirme | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Oranları görselleştirme | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | İlişkileri görselleştirme | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Anlamlı Görselleştirmeler Oluşturma | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Teşekkür

Bu görselleştirme dersleri 🌸 şu kişiler tarafından yazıldı: [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) ve [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 ABD Bal Üretimi verileri, Jessica Li'nin şu konudaki projesinden alınmıştır: [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). [Veriler](https://usda.library.cornell.edu/concern/publications/rn301137d) şuradan elde edilmiştir: [Amerika Birleşik Devletleri Tarım Bakanlığı](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Agaricus/Lepiota mantar verileri şu kaynaktan alınmıştır: [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), Hatteras Dunton tarafından gözden geçirilmiştir. Veriler, temel alınan 23 tür solungaçlı mantara karşılık gelen varsayımsal örnekleri tanımlar: *Kuzey Amerika Mantarları için Audubon Derneği Saha Rehberi* (1981). Özgün veri kümesi 1987'de UCI Makine Öğrenimi Deposu'na bağışlanmıştır. Bu, yenilebilir mantarları tanımlama kılavuzu değil, bir analiz alıştırmasıdır.

🦆 Minnesota Kuşları verileri şu kaynaktan alınmıştır: [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) şuradan derlenmiştir: [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) ve Hannah Collins tarafından hazırlanmıştır.

Bu veri kümelerinin tümü şu lisansla yayımlanmıştır: [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->