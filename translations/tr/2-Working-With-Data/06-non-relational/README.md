# Verilerle Çalışma: İlişkisel Olmayanl Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tr/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|NoSQL Verileriyle Çalışma - _Çizim notu: [@nitya](https://twitter.com/nitya)_ |

## [Ders Öncesi Sınav](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Veriler yalnızca ilişkisel veritabanlarıyla sınırlı değildir. Bu derste ilişkisel olmayan veriler ele alınacak ve elektronik tablolar ile NoSQL'in temelleri işlenecektir.

## Öğrenme hedefleri ve ön koşullar

Tablo biçimindeki çalışma kitaplarını JSON belgeleriyle karşılaştırmak, hücre başvurularını kullanarak kârı hesaplamak ve belge alanlarını filtrelemek için 05. derste öğrendiklerinizi temel alın. Elektronik tablo alıştırması için Excel veya LibreOffice Calc gerekir. İsteğe bağlı yerel Cosmos DB alıştırmasının platforma özgü gereksinimleri aşağıda verilmiştir ve Azure aboneliği gerektirmez.

## Elektronik Tablolar

Elektronik tablolar, önceden bir veritabanı kurmadan verileri depolamanın ve incelemenin tanıdık bir yoludur. Bu derste temel bileşenlerini, formüllerini ve işlevlerini öğreneceksiniz. Örneklerde Microsoft Excel kullanılıyor; diğer elektronik tablo uygulamaları da genellikle farklı adlar altında benzer özellikler sunar.

![İki çalışma sayfası bulunan boş bir Microsoft Excel çalışma kitabı](../../../../translated_images/tr/parts-of-spreadsheet.120711c82aa18a45.webp)

Elektronik tablo bir dosyadır ve bir bilgisayarın, cihazın veya bulut tabanlı dosya sisteminin dosya sisteminde bulunur. Yazılım tarayıcı tabanlı olabilir ya da bilgisayara yüklenmesi veya uygulama olarak indirilmesi gerekebilir. Excel'de bu dosyalar aynı zamanda **çalışma kitapları** olarak adlandırılır ve bu dersin geri kalanında bu terim kullanılacaktır.

Bir çalışma kitabında bir veya daha fazla **çalışma sayfası**, bulunur; her biri bir sekmeyle tanımlanır. Bir çalışma sayfası, **hücrelerden**, oluşur; hücreler değerleri veya formülleri içerir. Hücre, bir satır ile bir sütunun kesişimidir: sütunlar harflerle, satırlar sayılarla etiketlenir. Örneğin, `B3` B3 hücresi, B sütunu ile 3. satırın kesişimindedir. Başlık hücreleri, bir satır veya sütundaki değerlerin ne anlama geldiğini açıklar.

Bu kavramları uygulamak için, başlangıçta şu kaynak üzerinden dağıtılan envanter örneğini kullanacağız: [Microsoft Templates](https://templates.office.com/).

### Envanteri Yönetme 

"InventoryExample" adlı elektronik tablo dosyası, bir envanterdeki öğeleri içeren ve biçimlendirilmiş bir elektronik tablodur. "Inventory List", "Inventory Pick List" ve "Bin Lookup" sekmeleriyle üç çalışma sayfası içerir. Inventory List çalışma sayfasının 4. satırı başlıktır ve başlık sütunundaki her hücrenin değerini açıklar.

Bir kopyasını açın `InventoryExample.xltm` Excel'de, **makrolar devre dışı bırakılmış olarak**. Formülleri okuma alıştırması VBA gerektirmez. LibreOffice Calc'ta formülleri inceleyin; ancak bazı biçimlendirme farklılıkları olmasını bekleyin. Dosyayı yüklemek veya önbelleğe alınmış bir değeri görüntülemek, yeniden hesaplama yapıldığını doğrulamaz.

![Microsoft Excel'de örnek bir envanter listesinden vurgulanmış bir formül](../../../../translated_images/tr/formula-excel.ad1068c220892f5e.webp)

Bir hücrenin değerini oluşturmak için diğer hücrelerin değerlerine bağlı olduğu durumlar vardır. Inventory List elektronik tablosu envanterindeki her öğenin maliyetini takip eder; peki envanterdeki her şeyin değerini bilmemiz gerekirse ne yaparız? [**Formüller**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) hücre verileri üzerinde işlem yapar ve bu örnekte envanterin maliyetini hesaplamak için kullanılır. Bu elektronik tablo, her öğenin değerini hesaplamak için Inventory Value sütununda bir formül kullanmıştır; formül, QTY başlığının altındaki miktarı COST başlığının altındaki hücrelerdeki maliyetlerle çarpar. Bir hücreye çift tıklamak veya hücreyi vurgulamak formülü gösterir. Formüllerin eşittir işaretiyle başlayıp ardından hesaplama veya işlem geldiğini fark edeceksiniz. 

![Microsoft Excel'de örnek bir envanter listesinden vurgulanmış bir işlev](../../../../translated_images/tr/function-excel.be2ae4feddc10ca0.webp)

Inventory Value sütununun toplamını hesaplamak için Excel'in [**SUM işlevini**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89)kullanın. İşlev, adlandırılmış bir hesaplamadır; işlevin **bağımsız değişkenleri** kullandığı değerler veya hücre aralıklarıdır. Örneğin, `=SUM(D5:D10)` D5 ile D10 arasındaki hücrelerde bulunan değerleri toplar. Envanter örneğinde, toplamına hangi envanter değeri hücrelerinin katkıda bulunduğunu görmek için `B3` içindeki formülü inceleyin.

## NoSQL

NoSQL, ilişkisel olmayan verileri depolamanın farklı yollarını kapsayan genel bir terimdir ve "SQL olmayan", "ilişkisel olmayan" veya "yalnızca SQL değil" şeklinde yorumlanabilir. Bu tür veritabanı sistemleri 4 türe ayrılabilir.

![4 farklı sayısal anahtarın çeşitli değerlerle ilişkilendirildiği bir anahtar-değer veri deposunun şematik gösterimi](../../../../translated_images/tr/kv-db.e8f2b75686bbdfcb.webp)
> Kaynak: [Michał Białecki Blog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Anahtar-değer](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) veritabanları, bir değerle ilişkili benzersiz tanımlayıcılar olan benzersiz anahtarları eşleştirir. Bu çiftler, uygun bir karma işleviyle birlikte bir [karma tablosu](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) kullanılarak depolanır.


![Kişiler, ilgi alanları ve konumlar arasındaki ilişkileri gösteren bir grafik veri deposunun şematik gösterimi](../../../../translated_images/tr/graph-db.d13629152f79a9da.webp)
> Kaynak: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Grafik](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) veritabanları, verilerdeki ilişkileri tanımlar ve düğümler ile kenarlardan oluşan bir koleksiyon olarak gösterilir. Düğüm, öğrenci veya banka ekstresi gibi gerçek dünyada var olan bir varlığı temsil eder. Kenarlar iki varlık arasındaki ilişkiyi temsil eder. Her düğümün ve kenarın, düğümler ve kenarlar hakkında ek bilgi sağlayan özellikleri vardır.

![Identity ve Contact Info adlı iki sütun ailesi içeren bir müşteri veritabanını gösteren sütun tabanlı veri deposunun şematik gösterimi](../../../../translated_images/tr/columnar-db.ffcfe73c3e9063a8.webp)

[Sütun tabanlı](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) veri depoları, ilişkisel veri yapısındaki gibi verileri sütunlar ve satırlar halinde düzenler; ancak her sütun, sütundaki tüm verilerin birbiriyle ilişkili olduğu ve tek bir birim halinde alınabildiği ve değiştirilebildiği sütun ailesi adı verilen gruplara ayrılır. 


### Azure Cosmos DB ile Belge Veri Depoları 

[Belge](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) veri depoları, anahtar-değer veri deposu kavramını temel alır ve bir dizi alan ile nesneden oluşur. Bu bölümde Cosmos DB emülatörünü kullanarak belge veritabanları incelenecektir. 

Azure Cosmos DB for NoSQL, JSON belgelerini depolar ve SQL benzeri bir sorgu dilini destekler. `SELECT` ve `WHERE` önceki dersten tanıdık gelecektir [önceki ders](../05-relational-databases/README.md), ancak bu aynı SQL lehçesi veya ilişkisel model değildir. Örneğin, Cosmos DB birleştirmeleri, ilişkisel birleştirmelerin tablolar arasında yaptığı gibi kapsayıcılar arasında değil, bir öğe içinde çalışır. Belge içe aktarma ve sorgulama alıştırmaları için yerel Cosmos DB Emulator'ı kullanacağız.

Belge, alanlardan ve nesne değerlerinden oluşan bir koleksiyondur; alanlar, nesne değerinin neyi temsil ettiğini açıklar. Aşağıda bir belge örneği verilmiştir.

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

Bu belgede ilgilenilen alanlar şunlardır: `firstname`, `id`ve `age`. Alt çizgi içeren diğer alanlar Cosmos DB tarafından oluşturulmuştur.

#### Cosmos DB Öykünücüsü ile Verileri İnceleme

Yerel olarak **Azure Cosmos DB for NoSQL** öykünücüsünü, ücretli bir Azure hesabı yerine kullanın. [resmî kurulum kılavuzu](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) Windows yükleyicisi sağlar (64 bit Windows 10/11 veya Windows Server 2019, yönetici olarak yükleme ve en az 2 GB RAM ile 10 GB disk alanı). Öykünücüyü başlatmak ve yerel Veri Gezgini'ni açmak için bu kılavuzu izleyin. Öykünücüyü yalnızca sertifikaları ve güvenlik duvarı kurallarını değiştirme izniniz olan bir makineye yükleyin.

Linux// macOS kullanıcıları, Windows adımlarının değişmeden çalışacağını varsaymak yerine [öykünücü çeşitlerini ve sınırlamalarını](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) ve [Linux öykünücüsü belgelerini](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux)incelemelidir. Çeşitler, platform ve özellik desteği bakımından farklılık gösterir. Sertifika içe aktarma yönergelerini izleyin; TLS doğrulamasını devre dışı bırakmayın. Bu kaynak talimatları Aralık 2026'da gözden geçirilmiştir; bu yenileme sırasında öykünücü kullanıcı arayüzü denenmemiştir.

Öykünücü bir tarayıcı penceresi açar; buradaki Explorer görünümü belgeleri incelemenizi sağlar.

![Cosmos DB Öykünücüsü'nün Explorer görünümü](../../../../translated_images/tr/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Adı `SampleDB` ve adı `Persons` bölüm anahtarı `/id`. Bir kapsayıcı belgeleri barındırır. Sonuçların tekrarlanabilir olması için `PersonsData.json`, **yerine** sürüme bağlı bir “Start with Sample” veri kümesini değil, şu kaynaktaki altı kaydı kullanın: **New Item**, ile her seferinde bir nesne yapıştırın ve benzersiz bir dize `id` (`"person-1"` aracılığıyla `"person-6"`)ekleyip kaydedin. Dış JSON dizisini tek bir öğe olarak kopyalamayın. Toplu yükleme arayüzü kullanıyorsanız, altı ayrı belge içe aktardığını ve benzersiz dize kimlikleri oluşturduğunu veya mevcut kimlikleri koruduğunu doğrulayın.

![Cosmos DB Öykünücüsü'nde örnek verileri inceleme](../../../../translated_images/tr/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Cosmos DB Öykünücüsü ile Belge Verilerini Sorgulama

Yeni SQL Sorgusu düğmesine tıklayarak örnek verileri de sorgulayabiliriz (soldan ikinci düğme).

`SELECT * FROM c` kapsayıcıdaki tüm belgeleri döndürür. Bir where koşulu ekleyip 40 yaşından küçük herkesi bulalım.

`SELECT * FROM c where c.age < 40`

 ![Yaş alanı değeri 40'tan küçük olan belgeleri bulmak için Cosmos DB Öykünücüsü'nde örnek veriler üzerinde SELECT sorgusu çalıştırma](../../../../translated_images/tr/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Paketteki altı kişiyle sorgu **dört** belge döndürür: Christophe, Prema, Arthur ve Zoe. Eski ekran görüntüsünde farklı bir örnek yer alıyor; sonuçlarınız paketteki kayıtlarla eşleşmelidir.

#### JSON ve Belgeler

JSON; nesneleri, dizileri ve ilkel değerleri temsil eder. Yukarıda kullanılan altı nesne `PersonsData.json` dosyasında yer alır. İçe aktarmadan önce benzersiz dize kimliklerini ve bölüm anahtarını doğrulayın; bir JSON yanıtı otomatik olarak geçerli bir veritabanı öğesi olmaz.

Bir API'nin JSON yanıtının veritabanı öğesine dönüştürülmeden önce hazırlanması gerekebilir: biçimini, tanımlayıcısını, bölüm anahtarını ve ayrılmış alanlarını kontrol edin. Aşağıdaki geçmiş örnek, Microsoft Twitter hesabından alınmış ve belge olarak depolanmış bir tweet'i temsil eder.

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

Bu belgedeki ilgilenilen alanlar şunlardır: `created_at`, `id`ve `text`.

Bu, **2021'den kalma tarihî bir Twitter anlık görüntüsüdür**, bugünkü X/Twitter API'sini çağırma talimatı değildir. API hesabı gerekmez. Sağlanan tweet nesnelerini içe aktarırken dize türündeki `id`, `text` ve `created_at`alanlarını koruyun; Cosmos tarafından oluşturulan `_rid`, `_self`, `_etag`, `_attachments` ve `_ts` alanlarını dahil etmeyin. Öykünücü kendi meta verilerini oluşturur.

## 🚀 Meydan Okuma


Şu dosyadaki geçmişe ait on kaydı kullanın: `TwitterData.json` ayrı bir kapsayıcıda:

1. JSON dosyasının ayrı bir çalışma kopyasını oluşturun. Her nesnede `id`, `text` ve `created_at`alanlarını koruyun; yukarıda listelenen Cosmos tarafından oluşturulan alanları kaldırın.
1. Seçin: **New Container**, mevcut `SampleDB` veritabanını seçin ve kapsayıcıyı adlandırın: `Tweets`.
1. Bölüm anahtarını şu şekilde ayarlayın: `/id`. **yerel öykünücüyü**, faturalandırılabilir bir Azure hesabını değil, kullandığınızı doğrulayın.
1. Açın: `Tweets` ve **Upload Item** ile temizlenmiş kopyanızı içe aktarın. Öykünücü çeşidiniz toplu yüklemeyi desteklemiyorsa, **New Item** seçeneğini her nesne için kullanın.
1. Çalıştırın: `SELECT * FROM c` ve şunları doğrulayın: **birbirinden ayrı on öğe**, ve her birinde özgün, benzersiz dize `id`. Dış diziyi tek bir öğe olarak kaydetmeyin.

Microsoft sözcüğünü metin alanında içeren belgeleri bulmak için birkaç select sorgusu çalıştırmayı deneyin. İpucu: [LIKE anahtar sözcüğünü](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

kullanmayı deneyin. Başvuru sorgusu: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Burada gösterilen büyük/küçük harf kullanımını eşleştirin: sağlanan on tweet nesnesinden altısı `Microsoft`içerir. Öykünücü kullanılamıyorsa JSON'u inceleyip eşdeğer bir Python filtresi uygulayarak verileri yine de anlayabilirsiniz; ancak bu işlem (`'Microsoft' in item['text']`) Cosmos sorgusunun yürütülmesini **doğrulamaz** .

### İsteğe bağlı çalışma zamanı doğrulaması

Bakımcı yardımcı aracı [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) bu içe aktarma ve sorguları hâlihazırda çalışan bir **NoSQL** uç noktasına karşı gerçekleştirir. Öykünücü modunda, benzersiz bir doğrulama veritabanı oluşturur, `/id` bölüm anahtarlarını ve belge gidiş dönüşlerini denetler, ardından yalnızca bu veritabanını siler. Ayrıca yinelenen bir öğenin HTTP 409, hatalı biçimlendirilmiş bir sorgunun ise HTTP 400 ile reddedildiğini denetler. Öykünücü yüklemez, Azure hesabı sağlamaz veya Veri Gezgini kullanıcı arayüzünü doğrulamaz.

Depo kök dizininden, isteğe bağlı bağımlılıkları yalıtılmış bir ortama yükleyin:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Çalıştırmadan önce `COSMOS_KEY` ortamınız üzerinden gizlice sağlayın ve `COSMOS_ENDPOINT` emülatörünüzün HTTPS uç noktasına (varsayılanı `https://localhost:8081/`). Resmî sertifika içe aktarma talimatlarını izleyin; `COSMOS_CA_BUNDLE` güvenilen bir PEM sertifika paketini gösterebilir. TLS doğrulamasını asla devre dışı bırakmayın veya anahtarları depoya eklemeyin. Beklenen sayılar şunlardır: **6 kişi, 40 yaşın altında 4 kişi, 10 tweet ve büyük/küçük harfe duyarlı 6 Microsoft eşleşmesi**. Eksik bağımlılıklar veya yapılandırma, başarılı değil engellenmiş bir denetim bildirir.

Bulut testleri, ayrı ve açıkça yetkilendirilmiş bir bakım sorumlusu iş akışıdır ve **anahtarsız Microsoft Entra kimlik doğrulaması**, değil `COSMOS_KEY`. Yetkili bir bakım sorumlusu önce özel bir `dsbeg-validate-*` NoSQL hesabı, bir `dsbeg-validation-*` veritabanı ve boş `Persons`/`Tweets` bölüm anahtarı `/id` Azure yönetim API'leri aracılığıyla. Entra veri düzlemi izinleri, veritabanı ve kapsayıcı oluşturmak için gereken yönetim izinlerinin yerini tutmaz. Yerleşik Data Contributor rolünü yalnızca bu özel veritabanıyla sınırlandırarak [yerel Cosmos DB veri düzlemi rolü yönergelerini](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control)kullanın.

Oturum açmış CLI kimliğini ve aboneliği doğruladıktan sonra uç noktayı özel olarak sağlayın ve şu komutu çalıştırın:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

Bu modda yardımcı yalnızca veri içe aktarır ve sorgular; hazırlanmış veritabanını oluşturmaz veya silmez. Kaynak sahibi, doğrulama başarısız olsa bile özel hesabı/bir temizleme sürecinde `finally` silmek ve kaynağın artık mevcut olmadığını bağımsız olarak doğrulamak zorundadır. Başarılı bir API raporu, temizlemenin gerçekleştiğini kanıtlamaz. Bu kontrol için hiçbir zaman abonelik genelinde izinler vermeyin.

Bulut testleri ücrete tabi olabilir ve sonucu yerel emülatörün veya kullanıcı arayüzünün çalıştığını kanıtlamaz. Olağan çekme istekleri bulut kaynakları sağlamamalı veya Azure kimlik bilgileri almamalıdır. Bu istekler, standart kitaplık fikstürünü ve yalıtım testlerini şu komutla çalıştırabilir: `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Gözden Geçirme ve Bireysel Çalışma

- Bu elektronik tabloya bu derste ele alınmayan bazı ek biçimlendirmeler ve özellikler eklenmiştir. Microsoft'un [geniş bir belge ve video kütüphanesi](https://support.microsoft.com/excel) bulunuyor; daha fazlasını öğrenmek isterseniz Excel kaynaklarına göz atabilirsiniz.

- Bu mimari belgeler, ilişkisel olmayan farklı veri türlerinin özelliklerini ayrıntılarıyla açıklar: [İlişkisel Olmayan Veriler ve NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB, bu derste bahsedilen farklı NoSQL türlerini de depolayabilen, bulut tabanlı ilişkisel olmayan bir veritabanıdır. Bu türler hakkında daha fazla bilgiyi şu kaynakta bulabilirsiniz: [Cosmos DB Microsoft Learn Modülü](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Ödev

[Soda Kârları](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->