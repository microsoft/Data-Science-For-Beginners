# Tehlikeli İlişkiler veri görselleştirme projesi

Depo genelindeki profilin [INSTALLATION.md](../../../INSTALLATION.md)dosyasında belirtilen, bu uygulamanın motor gereksinimini de karşılayan desteklenen bir Node.js sürümünü kullanın. npm, Node.js ile birlikte gelir. Aşağıdaki komutları bu `solution` dizinden çalıştırın.

## Proje kurulumu

```shell
npm ci
```

### Geliştirme için derleme ve sıcak yeniden yükleme

```shell
npm run serve
```

### Üretim için derleme ve küçültme

```shell
npm run build
```

### ESLint ile kodu denetleme

```shell
npm run lint
```

### Yapılandırmayı özelleştirme

[Vite yapılandırma başvurusuna](https://vite.dev/config/) bakın.
Geliştirme sunucusu yalnızca localhost üzerinde dinler. Üretim dosyaları `dist` konumuna yazılır.
Vue'nun uyumluluk derlemesi, dersin `vue-d3-network` bileşeninin çalışmasını sağlar
eski Vue CLI bağımlılık zincirini korumadan.

### Grafiği doğrula

Çalıştırın `npm test` her iki veri kümesinde kimlik denetimleri için burada (176 harf ve 15 karakter, 1. harf dâhil) ve bilinmeyen adların reddedilmesi. Başlangıç sürümünün `createLinks()` bir alıştırma olarak kalır. D3 adaptörü, düğümleri ve bağlantıları reaktif olmayan simülasyon durumuna kopyalar; böylece D3'ün koordinat güncellemeleri Vue'nun girdi izleyicilerini tekrar tekrar tetiklemez. Tick geri çağrısı oluşturulan grafiği yeniler ve bileşen kaldırıldığında simülasyonu durdurur.

Tarayıcı denetimleri için Playwright Chromium'u, onaylı tarayıcı yükleme sürecinizi kullanarak hazırlayın. Yönlendirebilirsiniz `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` değerini, indirmek yerine mevcut bir Chromium yürütülebilir dosyasına. Depo kök dizininden her iki uygulamayı da kaynak çıktı dizinlerinin dışında derleyin, ardından şunu çalıştırın:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Test, yalnızca loopback üzerinde çalışan bir sunucu başlatır, harici tarayıcı isteklerini engeller ve düğümleri/bağlantıları, animasyonu, yeniden boyutlandırmayı ve temizlemeyi kontrol eder, ekran görüntülerini ... altında kaydeder `3-Data-Visualization/artifacts`, ardından tarayıcıyı ve sunucuyu kapatır. Derlemeden önce her iki uygulama dizinine de bağımlılıkları yükleyin; Playwright yalnızca çözümün geliştirme bağımlılığıdır.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->