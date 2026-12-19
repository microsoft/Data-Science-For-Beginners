# Tehlikeli İlişkiler veri görselleştirme projesi

Depo genelindeki profilde belirtilen desteklenen bir Node.js sürümünü kullanın [INSTALLATION.md](../../../INSTALLATION.md), bu sürüm aynı zamanda bu uygulamanın motor gereksinimini de karşılar. npm, Node.js ile birlikte gelir. Aşağıdaki komutları bu `starter` dizinden çalıştırın.

## Proje kurulumu

```shell
npm ci
```

### Geliştirme için derler ve sıcak yeniden yükleme yapar

```shell
npm run serve
```

### Üretim için derler ve küçültür

```shell
npm run build
```

### ESLint ile kodu denetler

```shell
npm run lint
```

### Yapılandırmayı özelleştirme

[Vite yapılandırma başvurusuna](https://vite.dev/config/) bakın.
Geliştirme sunucusu yalnızca localhost adresini dinler. Üretim dosyaları `dist` konumuna yazılır.
Vue uyumluluk derlemesi, eski Vue CLI bağımlılık zincirini tutmadan dersin `vue-d3-network` bileşeninin çalışmasını sağlar
.

`createLinks()` in `src/components/Nodes.vue` bilerek tamamlanmamıştır: başlangıç sürümü, siz uygulayana kadar 15 yalıtılmış karakter düğümü görüntüler. Şu adımları izleyin: [dersin kimlik güvenli algoritması](../README.md); başvuru çözümünde 176 bağlantı vardır. Her iki uygulamada da kullanılan veri kümesi ve tarayıcı kontrolleri için [çözüm doğrulama talimatlarına](../solution/README.md#validate-the-graph) bakın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->