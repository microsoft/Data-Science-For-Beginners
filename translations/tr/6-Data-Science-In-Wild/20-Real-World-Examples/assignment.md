# Planetary Computer veri kümesini keşfedin

## Talimatlar

Herkese açık [Kataloğu](https://planetarycomputer.microsoft.com/catalog) ve
[Explorer'ı](https://planetarycomputer.microsoft.com/explore) tek bir
küçük, tekrarlanabilir sürdürülebilirlik örneğini incelemek için kullanın. Bu temel etkinlik için Azure aboneliği, hesap
uygulaması veya yönetilen Hub gerekmez.

1. Okuyun: [Explorer kılavuzunu](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   ve bir koleksiyonun açıklamasını, lisansını, sağlayıcılarını, birimlerini ve çözünürlüğünü.
2. Seçin: [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   veya belgelenmiş başka bir koleksiyon. Sınırları belirli bir örnek için Seattle
   bölgesini (boylam -122.4 ile -122.2; enlem 47.5 ile 47.7) ve Temmuz 2023'ü kullanın.
3. Sorguyu genişletmeden önce tek bir sahneyi görüntüleyin. Koleksiyonun/öğe kimliğini,
   sınırlayıcı kutuyu, tarihleri, seçilen bantları/renk ölçeğini ve erişim tarihini kaydedin. Koleksiyonun tamamını
   indirmeyin.
4. Ekran görüntüsü ve aynı görünür kanıtların metin açıklamasını ekleyin.
   Gözlemlerinizi daha fazla veri gerektiren hipotezlerden ayırın.

### Herkese açık meta veri alternatifi

Aşağıdaki standart kitaplık Python örneği, en fazla bir öğe içeren tek bir
sayfayı okur. İnternet bağlantısı gerekir, ancak oturum açmak veya ücretli işlem gücü gerekmez. Örnekte uydu rasterları indirilmez
ve Explorer'ın bunları görüntülediği kanıtlanmaz.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

Bu sorgu şu öğeyi döndürdü: `LC08_L2SP_046027_20230731_02_T1` 11 Aralık 2026 tarihli
inceleme sırasında. Katalog sıralaması veya içeriği değişebilir; bu nedenle o kimliği zorlamak yerine
aldığınız gerçek öğeyi kaydedin. Bir sahnenin kapladığı alan, istenen sınırlayıcı kutunun dışına taşabilir.
Meta veriler bir gözlemi tanımlar, çevresel bir
sonucu değil.

Tam çözünürlüklü raster bantlarını indirmeden tek sahneyi görüntülemek için döndürülen HTTPS önizleme bağlantısını açın.
Örnekteki 1.24 MB PNG, inceleme sırasında alınıp
görsel olarak incelendi: suyu, yapılaşmış alanları, bitki örtüsünü,
dağları ve dağınık parlak bulutları/ve karı gösteriyor. Bu gözlemler, arazi kullanımındaki bir değişikliği
ya da iklim eğilimini kanıtlamaz. Döndürülen bağlantıda seçilen kırmızı/yeşil/mavi bantları ve
renk ayarlarını kaydedin; etkileşimli Explorer'daki kabul durumu ayrıca
kontrol edilmelidir.

### Çevrimdışı yedek seçenek

Hizmet, tarayıcı veya ağ kullanılamıyorsa, çevrimdışı değerlendirme için birlikte sunulan tarihî
Explorer görselini kullanın. Bunu **yeni bir sorgu değil, tarihî bir görsel**.
olarak etiketleyin. Yalnızca görünenleri açıklayın; bilinmeyen koleksiyon,/tarih/ve bant ayrıntılarını bilinmiyor olarak işaretleyin
ve neleri doğrulamanız gerektiğini açıklayın. Aynı beş soruyu yanıtlayabilirsiniz, ancak yeni bir çevresel ölçüm yaptığınızı veya mevcut kullanıcı arayüzünü
doğruladığınızı iddia etmemelisiniz.
56

![Çevrimdışı değerlendirmede kullanılan tarihî Planetary Computer Explorer arayüzü](../../../../translated_images/tr/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Göreviniz

Beş sorunun tümünü yanıtlayın:

1. Veri kümesi hangi özellikleri, birimleri ve mekânsal/ve zamansal kapsamı içeriyor?
2. Görselleştirme hangi gözlemleri destekliyor, neler hipotez olarak kalıyor?
3. Bu gözlemler bir sürdürülebilirlik sorusunu nasıl aydınlatabilir?
4. Çözünürlük, bulutlar, örnekleme, tarih aralığı veya görüntüleme hangi sınırlamaları doğuruyor?
5. Hangi alternatif görselleştirme yardımcı olur ve bunun için hangi ek veriler gerekir?

## İsteğe bağlı genişletme

Koleksiyonun belgelenmiş örnek not defterini **yerel makinenizde** kullanarak
küçük bir alt kümeyi inceleyin ve alternatif görselleştirmeyi oluşturun. Önce
bağımlılık, indirme boyutu ve lisans gereksinimlerini okuyun. İmzalı varlık URL'leri
süresi dolabilir; şu yöntemi kullanın, bunun yerine
yayınlama belirteçlerini. Bulut işleme gerekli değildir ve yetki verilmesi
bu ödev kapsamında söz konusu değildir.

## Değerlendirme Ölçütleri

| Üstün | Yeterli | Geliştirilmesi Gerekiyor |
| --- | --- | --- |
| Beş sorunun tümünü yanıtlar; yeniden üretilebilir sorgu/ve görüntüleme tercihlerini kaydeder ya da çevrimdışı yedek seçeneğini açıkça belirtir; lisans/sağlayıcısını belirtir; gözlemleri, belirsizliği ve sürdürülebilirlik hipotezlerini birbirinden ayırır; metin alternatifi sunar. | Beş sorunun tümünü bir kaynakla yanıtlar ve bazı sınırlamaları belirtir; ancak yeniden üretilebilirlik veya yorumlama konusunda daha fazla ayrıntı gerekir. | Soruları veya kaynak gösterimini atlar, tarihsel görüntüyü yeni kanıt gibi sunar ya da görselleştirmenin desteklemediği sonuçlara varır. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->