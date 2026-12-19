# Verilerle Çalışma: İlişkisel Databases

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Verilerle Çalışma: İlişkisel Veritabanları - _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

Geçmişte bilgileri depolamak için muhtemelen bir elektronik tablo kullandınız. Satır ve sütunlardan oluşan bir kümeniz vardı; satırlar bilgileri (veya verileri)içerirken sütunlar bilgileri (bazen meta veri olarak adlandırılır)tanımlıyordu. İlişkisel veritabanı, tablolar içindeki sütunlar ve satırlar temel ilkesi üzerine kuruludur ve bilgileri birden fazla tabloya dağıtmanıza olanak tanır. Böylece daha karmaşık verilerle çalışabilir, yinelenen verilerden kaçınabilir ve verileri keşfetme biçiminizde esnek olabilirsiniz. İlişkisel veritabanı kavramlarını inceleyelim.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Her şey tablolarla başlar

İlişkisel veritabanlarının temelinde tablolar bulunur. Elektronik tablolarda olduğu gibi tablo da sütun ve satırlardan oluşur. Satır, bir şehrin adı veya yağış miktarı gibi üzerinde çalışmak istediğimiz verileri ya da bilgileri içerir. Sütunlar, depoladıkları verileri tanımlar.

Şehirlerle ilgili bilgileri depolayacak bir tablo oluşturarak incelememize başlayalım. Şehirlerin adları ve ülkeleriyle başlayabiliriz. Bunları bir tabloda şöyle depolayabilirsiniz:

| Şehir     | Ülke       |
| -------- | ------------- |
| Tokyo    | Japonya         |
| Atlanta  | Amerika Birleşik Devletleri |
| Auckland | Yeni Zelanda   |

Sütun adlarının **Şehir** ve **Ülke** depolanan verileri tanımladığına ve her satırın bir şehirle ilgili bilgiler içerdiğine dikkat edin.

## Tek tablo yaklaşımının eksiklikleri

Yukarıdaki tablo size muhtemelen oldukça tanıdık gelmiştir. Gelişmekte olan veritabanımıza ek veriler, yıllık yağış miktarını (milimetre cinsinden)ekleyelim. 2018, 2019 ve 2020 yıllarına odaklanacağız. Tokyo için bu verileri ekleseydik şöyle görünürdü:

| Şehir  | Ülke | Yıl | Miktar |
| ----- | ------- | ---- | ------ |
| Tokyo | Japonya   | 2020 | 1690   |
| Tokyo | Japonya   | 2019 | 1874   |
| Tokyo | Japonya   | 2018 | 1445   |

Tablomuzda ne fark ettiniz? Şehrin adını ve ülkesini tekrar tekrar yazdığımızı fark etmiş olabilirsiniz. Bu, oldukça fazla depolama alanı kaplayabilir ve aynı bilgilerin birden fazla kopyasına sahip olmak çoğunlukla gereksizdir. Sonuçta ilgilendiğimiz Tokyo adından yalnızca bir tane var.

Peki, başka bir şey deneyelim. Her yıl için yeni sütunlar ekleyelim:

| Şehir     | Ülke       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Japonya         | 1445 | 1874 | 1690 |
| Atlanta  | Amerika Birleşik Devletleri | 1779 | 1111 | 1683 |
| Auckland | Yeni Zelanda   | 1386 | 942  | 1176 |

Bu yöntem satırların yinelenmesini önlese de birkaç yeni sorun doğurur. Yeni bir yıl geldiğinde tablomuzun yapısını değiştirmemiz gerekir. Ayrıca verilerimiz büyüdükçe yılları sütunlarda tutmak değerleri almayı ve hesaplamayı zorlaştırır.

Bu nedenle birden fazla tabloya ve aralarındaki ilişkilere ihtiyacımız var. Verilerimizi ayırarak yinelemeleri önleyebilir ve verilerimizle çalışma biçimimizde daha fazla esneklik elde edebiliriz.

## İlişki kavramları

Verilerimize dönelim ve onları nasıl ayırmak istediğimize karar verelim. Şehirlerimizin adlarını ve ülkelerini depolamak istediğimizi biliyoruz; bu nedenle bunları tek bir tabloda tutmak en uygunu olacaktır.

| Şehir     | Ülke       |
| -------- | ------------- |
| Tokyo    | Japonya         |
| Atlanta  | Amerika Birleşik Devletleri |
| Auckland | Yeni Zelanda   |

Ancak sonraki tabloyu oluşturmadan önce her şehre nasıl başvuracağımızı belirlememiz gerekiyor. Bir tür tanımlayıcıya, kimliğe (ID) ya da (teknik veritabanı terimiyle) bir birincil anahtara ihtiyacımız var. Birincil anahtar, tablodaki belirli bir satırı tanımlamak için kullanılan bir değerdir. Bu değer doğrudan bir değere dayandırılabilse de (örneğin şehir adını kullanabiliriz)neredeyse her zaman bir sayı veya başka bir tanımlayıcı olmalıdır. Kimliğin hiçbir zaman değişmesini istemeyiz; aksi takdirde ilişki bozulur. Çoğu durumda birincil anahtarın veya kimliğin otomatik olarak oluşturulan bir sayı olduğunu göreceksiniz.

> ✅ Birincil anahtar genellikle PK olarak kısaltılır

### şehirler

| city_id | Şehir     | Ülke       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Japonya         |
| 2       | Atlanta  | Amerika Birleşik Devletleri |
| 3       | Auckland | Yeni Zelanda   |

> ✅ Bu tablolarda her bir `city_id` bir birincil anahtardır: benzersiz ve boş olmayan bir değer olmalıdır. Daha sonra tanıtılacak olan pandas DataFrame dizini otomatik olarak birincil anahtar değildir; yinelenen dizin etiketlerini denetlemediğiniz veya kısıtlamadığınız sürece pandas bunlara izin verir.

Şehirler tablomuz hazır olduğuna göre yağış miktarlarını depolayalım. Her şehrin tüm açıklamasını tekrarlamak yerine şehrin kimliğine başvurabiliriz. Burada her yağış kaydına bir `rainfall_id` birincil anahtar veriyoruz. Birincil anahtar birkaç sütundan da oluşabilir: şehir başına yılda bir ölçüm olduğunda, `(city_id, year)` benzersiz bir birleşim oluşturabilir.

### yağış

| rainfall_id | city_id | Yıl | Miktar |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Yeni oluşturduğumuz **city_id** sütununa **yağış** tablosundaki dikkat edin. Bu sütun, **şehirler** tablosundaki kimliklere başvuran değerleri içerir. Teknik ilişkisel veri terimleriyle buna **yabancı anahtar**; denir; başka bir tablodaki birincil anahtardır. Bunu bir başvuru veya işaretçi olarak düşünebilirsiniz. **city_id** 1, Tokyo'ya başvurur.

> [!NOTE] 
> Yabancı anahtar genellikle FK olarak kısaltılır

## Verileri alma

Verilerimiz iki tabloya ayrıldığına göre bunları nasıl alacağımızı merak ediyor olabilirsiniz. MySQL, SQL Server veya Oracle gibi ilişkisel bir veritabanı kullanıyorsak, Yapılandırılmış Sorgu Dili veya SQL adı verilen bir dil kullanabiliriz. SQL (bazen “sequel” diye telaffuz edilir) ilişkisel veritabanındaki verileri almak ve değiştirmek için kullanılan standart bir dildir.

Verileri almak için şu komutu kullanırsınız: `SELECT`. Temelinde, **seçersiniz** görmek istediğiniz sütunları **tablodan** içerdikleri. Yalnızca şehir adlarını görüntülemek isteseydiniz şu komutu kullanabilirdiniz:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` sütunları listelediğiniz yerdir ve `FROM` tabloları listelediğiniz yerdir.

> [!NOTE] 
> SQL söz dizimi büyük/küçük harfe duyarlı değildir; yani `select` ve `SELECT` aynı anlama gelir. Ancak kullandığınız veritabanının türüne bağlı olarak sütunlar ve tablolar büyük/küçük harfe duyarlı olabilir. Bu nedenle programlamada her şeye büyük/küçük harfe duyarlıymış gibi yaklaşmak en iyi uygulamadır. SQL sorguları yazarken anahtar sözcükleri tamamen büyük harfle yazmak yaygın bir kuraldır.

Yukarıdaki sorgu tüm şehirleri görüntüler. Yalnızca Yeni Zelanda'daki şehirleri görüntülemek istediğimizi varsayalım. Bir tür filtreye ihtiyacımız var. Bunun için kullanılan SQL anahtar sözcüğü `WHERE`şudur: “where” veya “bir şeyin doğru olduğu durumlarda”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Öğrenme hedefleri ve ön koşullar

Yukarıda tanıtılan tabloları kullanarak sütunları seçecek, satırları filtreleyecek ve kayıtları anahtarlarla birleştireceksiniz. Bu okuma için hesap veya veritabanı sunucusu gerekmez. Ödev için birlikte verilen SQLite dosyasını ve yerel bir SQLite istemcisini kullanın; başvuru sorguları beklenen sayıları ve eşleşmeyen satırları açıklar.

## Verileri birleştirme

Şimdiye kadar tek bir tablodan veri aldık. Şimdi verileri hem **şehirler** hem de **yağış**. tablolarından bir araya getirmek istiyoruz. Bu işlem, *birleştirme* yoluyla yapılır. İki tablo arasında etkili bir şekilde bir bağlantı oluşturur ve her tablodaki bir sütunun değerlerini eşleştirirsiniz.

Örneğimizde, **city_id** sütununu **yağış** tablosundaki **city_id** sütunuyla **şehirler**. tablosundaki eşleştireceğiz. Böylece yağış değeri ilgili şehirle eşleşir. Gerçekleştireceğimiz birleştirme türüne *iç* birleştirme denir; yani diğer tablodaki herhangi bir satırla eşleşmeyen satırlar görüntülenmez. Örneğimizde her şehir için yağış verisi bulunduğundan tüm veriler görüntülenir.

Tüm şehirler için 2019 yılının yağış miktarını alalım.

Bunu adım adım yapacağız. İlk adım, bağlantı için kullanılacak sütunları belirterek verileri birleştirmektir: **city_id** daha önce vurgulandığı gibi.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

İstediğimiz iki sütunu ve tabloları şu sütun üzerinden birleştirmek istediğimizi vurguladık: **city_id**. Şimdi yalnızca 2019 yılını filtrelemek için `WHERE` ifadesini ekleyebiliriz.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Özet

İlişkisel veritabanları, bilgileri birden fazla tabloya bölme ve ardından görüntüleme ve analiz için yeniden bir araya getirme yaklaşımını temel alır. Bu, hesaplamalar yapmak ve verileri başka şekillerde işlemek için büyük bir esneklik sağlar. İlişkisel veritabanının temel kavramlarını ve iki tablo arasında birleştirme işleminin nasıl yapıldığını gördünüz.

## 🚀 Meydan okuma

İnternette kullanabileceğiniz çok sayıda ilişkisel veritabanı vardır. Yukarıda öğrendiğiniz becerileri kullanarak verileri inceleyebilirsiniz.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Gözden geçirme ve bireysel çalışma

Şu kaynaklarda çeşitli içerikler bulunmaktadır: [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) SQL ve ilişkisel veritabanı kavramlarını keşfetmeye devam edebilirsiniz

- [İlişkisel veri kavramlarını açıklayın](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Transact-SQL ile sorgulamaya başlayın](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL, SQL'in bir sürümüdür)
- [Microsoft Learn'deki SQL içerikleri](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Ödev

[Havalimanı verilerini görüntüleme](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->