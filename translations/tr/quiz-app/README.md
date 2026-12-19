# Quizler

Bu quizler, veri bilimi müfredatındaki dersler öncesi ve sonrası quizlerdir: https://aka.ms/datascience-beginners

## Çevrilmiş bir quiz seti ekleme

Eşleşen test yapılarını oluşturup test çevirisi ekleyin: `src/assets/translations` klasörlerinde. Asıl testler şu konumda bulunur: `src/assets/translations/en`. Testler birkaç gruba ayrılmıştır. Numaralandırmanın doğru test bölümüyle eşleştiğinden emin olun. Bu müfredatta toplam 40 test vardır ve sayım 0'dan başlar.

Çevirileri düzenledikten sonra, tüm dosyaları şu kurallara uyarak içe aktarmak için çeviri klasöründeki index.js dosyasını düzenleyin: `en`.

Düzenleyin `index.js` adlı dosyayı `src/assets/translations` içinde yeni çevrilmiş dosyaları içe aktarmak için.

Ardından, dilinizi eklemek için bu uygulamadaki `App.vue` açılır menüyü düzenleyin. Yerelleştirilmiş kısaltmayı dilinizin klasör adıyla eşleştirin.

Son olarak, çevrilmiş derslerdeki tüm quiz bağlantıları varsa, bunlara sorgu parametresi olarak bu yerel ayarı ekleyin: `?loc=fr` örneğin.



## Proje kurulumu

Node.js 22.22.2+ kullanın (22.x), 24.15.0+ (24.x), veya 26+ ve npm.
Paylaşılan teslimat kontrolleri Node.js 22.24.0 ile çalıştırıldı.
Bu komutları şuradan çalıştırın `quiz-app`:

```sh
npm ci
```

### Geliştirme için derler ve sıcak yeniden yükleme yapar

```sh
npm run serve
```

Vite'ın gösterdiği adresi açın, genellikle `http://localhost:5173`.

### Üretim için derler ve küçültür

```sh
npm run build
```

### Dosyalardaki lint denetimlerini yapar

```sh
npm run lint
```

Otomatik düzeltmeler için şunu çalıştırın: `npm run lint -- --fix`.

### Regresyon testlerini çalıştırır

```sh
npm test
npm audit
```

Testler, 40 İngilizce sınav kimliğinin ve cevap anahtarının tümünü, her sorunun
yanlış yanıt,/yeniden deneme ve/tamamlanma davranışını, geçersiz kimlik kurtarmayı, yerel ayar seçimini,
yönlendirme yeniden kullanımını ve dağıtım tabanlarını doğrular. Sorular, sabit kodlanmış bir soru sayısına göre değil, her sınavın
verilerine göre ilerler. Tamamlandığında yanıt düğmeleri gizlenir.

### Yapılandırmayı özelleştirme

Uygulama Vue 3, Vue Router 4, vue-i18n 11 ve Vite kullanır. Şuraya bakın:
[Vite yapılandırma referansı](https://vite.dev/config/). Vue CLI ve Babel artık
gerekli değildir. Quiz verileri `src/assets/translations`içinde kalır; bu veriler
vue-i18n ileti şablonları olarak derlenmek yerine düz metin olarak görüntülenir.

Varsayılan genel URL tabanı `/`. Alt yol dağıtımı için
`npm run build -- --base=/quizzes/` (veya `npm run serve -- --base=/quizzes/`
yerel geliştirme için). Yönlendirici geçmişi ve varlık URL'leri aynı tabanı kullanır.
Ana makineyi şu şekilde hizmet verecek biçimde yapılandırın: `index.html` gibi geçmiş rotaları için `/quiz/0`;
Alt yol dağıtımı için bu geri dönüşü de alt yolla sınırlandırın.
`public/staticwebapp.config.json` kök dağıtımın Azure Static
Web Apps geçmiş geri dönüşünü sağlar; varlıklar kapsam dışında tutulur, bu nedenle eksik dosyalar 404 döndürür.
Alt yol dağıtımı için ana makine geri dönüşünü şu şekilde değiştirin: `/quizzes/index.html`.
Kullanımdan kaldırılmış `routes.json` yapılandırması kullanılmaz.
Dağıtın `dist`, kaynak klasörünü değil. İzlenen `dist` dosyalar yeniden oluşturulur,
şu komut kullanılarak `npm run build`; bağımlılık veya kaynak değişikliklerinden sonra yeniden derleyin.

`?loc=en`, `?loc=es`, ve mevcut kısmi `?loc=fr` çevirisi
desteklenmeye devam eder. Bilinmeyen veya yinelenen yerel ayar parametreleri İngilizceye döner.
Ana sayfa ve sınav bağlantıları seçilen yerel ayarı korur.
Geçersiz sınav kimlikleri, boş bir sınav kartı yerine kurtarma bağlantısı gösterir.

Depo kökünden, `npm run test:browser` yalıtılmış üretim kopyaları oluşturur
şunlar için `/` ve `/quizzes/`, Chromium'da doğrudan yüklemeleri ve yeniden yüklemeleri test eder, ardından
Docsify kenar çubuğunu ve yerel görselleri denetler. Derleme kopyalarını siler ve
başarısızlık durumunda bile yerel sunucusunu durdurur; izlenen `dist` dosyaların.
Docsify bölümü, sabitlenmiş CDN varlıklarına erişim gerektirir `index.html`.

Teşekkür: Bu quiz uygulamasının özgün sürümü için teşekkürler: https://github.com/arpan45/simple-quiz-vue

## Azure'a dağıtım

Azure dağıtımı isteğe bağlıdır; müfredat ve yerel sınavlar herhangi bir
ücretli bulut kaynağı gerektirmez. Önce seçilen planı, izinleri ve maliyetleri gözden geçirin.

Güncel [Azure Static Web Apps hızlı başlangıç kılavuzunu](https://learn.microsoft.com/azure/static-web-apps/getting-started)
kontrol ettiğiniz bir depoyu bağlamak için izleyin. Bu uygulama için şu derleme ayarlarını kullanın:

| Ayar | Değer |
| --- | --- |
| Uygulama konumu | `quiz-app` |
| API konumu | Boş bırakın; bu quiz uygulamasının API'si yok |
| Çıktı konumu | `dist` |
| Derleme komutu | `npm run build` |

Dağıtımınız için oluşturulan iş akışını, eski bir
iş akışı şablonunu kopyalamak yerine gözden geçirin. Dağıtım kimlik bilgilerini GitHub Actions secrets'ta tutun, asla
kaynak dosyalarda veya not defteri çıktılarında. Yukarıda açıklanan desteklenen Node.js sürümünü kullanın
ve bağımlılıkları şu komutla yükleyin `npm ci`.

Derleme kopyalar `public/staticwebapp.config.json` içine `dist`. Güncel
[yapılandırma referansına](https://learn.microsoft.com/azure/static-web-apps/configuration)
gezinme geri dönüşü ve alt yol dağıtımları için başvurun. Dağıtımdan sonra, ... açın ve
doğrudan bir quiz URL'sini, örneğin `/quiz/0?loc=en`; eksik varlık URL'lerinin
HTML giriş noktası yerine 404 döndürdüğünü doğrulayın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->