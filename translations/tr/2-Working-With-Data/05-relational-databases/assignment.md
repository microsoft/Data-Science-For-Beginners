# Havaalanı verilerini görüntüleme

Size bir [veritabanı](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) şu altyapıyla oluşturulmuş: [SQLite](https://sqlite.org/index.html) havaalanları hakkında bilgiler içerir. Şema aşağıda gösterilmiştir. Farklı şehirlerdeki havaalanlarına ilişkin bilgileri görüntülemek için [SQLite uzantısını](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) Visual Studio Code'da [kullanarak](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) şehirlerin havaalanları hakkındaki bilgileri görüntüleyeceksiniz.

## Yönergeler

Ödeve başlamak için birkaç adımı tamamlamanız gerekir. Bazı araçları yüklemeniz ve örnek veritabanını indirmeniz gerekecek.

### Sisteminizi kurun

Veritabanıyla etkileşim kurmak için Visual Studio Code'u ve SQLite uzantısını kullanabilirsiniz.

1. Şuraya gidin: [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) ve Visual Studio Code'u yüklemek için yönergeleri izleyin
1. Şunu yükleyin: [SQLite uzantısı](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) Marketplace sayfasındaki yönergeleri izleyerek

### Veritabanını indirin ve açın

Sonra veritabanını indirip açacaksınız.

1. Şunu indirin: [GitHub'daki veritabanı dosyasını](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) ve bir dizine kaydedin
1. Visual Studio Code'u açın
1. SQLite uzantısında veritabanını açmak için şunu seçin: **Ctl-Shift-P** (veya **Cmd-Shift-P** Mac'te) ve şunu yazın: `SQLite: Open database`
1. Şunu seçin: **Dosyadan veritabanı seç** ve daha önce indirdiğiniz **airports.db** dosyasını açın
1. Veritabanını açtıktan (sonra ekranda bir değişiklik görmezsiniz), şunu seçerek yeni bir sorgu penceresi oluşturun: **Ctl-Shift-P** (veya **Cmd-Shift-P** Mac'te) ve şunu yazın: `SQLite: New query`

Açıldıktan sonra yeni sorgu penceresini kullanarak veritabanında SQL ifadeleri çalıştırabilirsiniz. Veritabanında sorgu çalıştırmak için şu komutu kullanabilirsiniz: **Ctl-Shift-Q** (veya **Cmd-Shift-Q** Mac'te) .

> [!NOTE] 
> SQLite uzantısı hakkında daha fazla bilgi için [belgelere](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Veritabanı şeması

Veritabanı şeması, tablolarının tasarımı ve yapısıdır. Veritabanında **airports** adlı iki tablo vardır: `cities`, Birleşik Krallık ve İrlanda'daki şehirlerin listesini içeren `airports`ve tüm havaalanlarının listesini içeren. Bazı şehirlerde birden fazla havaalanı bulunabileceğinden, bilgileri depolamak için iki tablo oluşturulmuştur. Bu alıştırmada farklı şehirlere ilişkin bilgileri görüntülemek için birleştirmeler kullanacaksınız.

| Şehirler           |
| ---------------- |
| id (PK, tamsayı) |
| city (metin)      |
| country (metin)   |

| Havaalanları                         |
| -------------------------------- |
| id (PK, tamsayı)                 |
| name (metin)                      |
| code (metin)                      |
| city_id (şuradaki id'ye FK: **Cities**) |

## Ödev

Aşağıdaki bilgileri döndüren sorgular oluşturun:

1. şu tablodaki tüm şehir adları: `Cities` tablo
1. şu tablodaki İrlanda şehirlerinin tümü: `Cities` tablo
1. şehir ve ülke bilgileriyle birlikte tüm havaalanı adları
1. Birleşik Krallık'ın Londra kentindeki tüm havaalanları

## Değerlendirme ölçütleri

| Üstün | Yeterli | Geliştirilmeli |
| --------- | -------- | ----------------- |
| İstenen sütunları ve doğru satırları döndüren, çalıştırılabilir ve salt okunur dört sorgu; eşleşmeyen havaalanlarını açıklar | En az üç sorgu çalışıyor, ancak birleştirmelerin veya yorumun açıklığa kavuşturulması gerekiyor | Üçten az doğru sorgu veya eşleşen anahtar olmadan yapılan bir birleştirme |

## Örnek sorgular ve kontroller

Depoda zaten `airports.db`bulunur; depoyu klonladıktan sonra indirme gerekmez. SQLite destekli bir düzenleyici veya Python'un standart kitaplığındaki `sqlite3` yerel olarak sorgulama yapabilir. Sayıların eşleşmesi için veritabanını düzenlemeyin.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

Birlikte gelen sürüm için beklenen değerler: **170**, **16**, **180** ve **6** satırdır. 181 havaalanı vardır, ancak bunlardan birinin eşleşen şehri yoktur; iç birleştirme bunu hariç tutar. Bunu bir `LEFT JOIN` ve `WHERE cities.id IS NULL`kullanarak bulun. Anahtarlar benzersiz olmadığında birleştirme satır sayısını da artırabilir; bu nedenle tabloların boyutlarının eşit olduğunu varsaymak yerine anahtarları daima inceleyin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->