# İngilizce kursunu doğrulama

Kurs; çalıştırılabilir referans örnekleri, bilerek tamamlanmamış öğrenci
alıştırmaları ve tarayıcı, elektronik tablo, R veya Azure hesabı gerektiren etkinlikler içerir.
Bunlar farklı kontroller gerektirir. Python içe aktarmasının veya JavaScript derlemesinin başarılı olması,
her dersin çalıştığını kanıtlamaz.

Önce [INSTALLATION.md](INSTALLATION.md) dosyasındaki adımları izleyin. Yalıtılmış bir Python ortamı
ve depoda bulunan bağımlılık profilini kullanın. Yerel profil,
[Azure Machine Learning SDK profilinden](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
ayrıdır. Bulut parkuru, başka bir yapay zekâ platformuna geçiş değil; Azure ML Studio ve SDK v2'de klasik tablo tabanlı makine öğrenimi olarak kalır.
Bulut parkuru, başka bir yapay zekâ platformuna geçiş değil; Azure ML Studio ve SDK v2'de klasik tablo tabanlı makine öğrenimi olarak kalır.

## Yalnızca İngilizce kapsamı

`scripts/english-manifest.json` İngilizce ders ve sunum
kaynaklarını belirler. `scripts/python-assets.json` not defterlerini rollerine ve çalıştırma
gereksinimlerine göre sınıflandırır. Hazırlanmış İngilizce sınav kataloğunu
`quiz-app/src/assets/translations/en`altına ekleyin; İngilizce olmayan katalogların tümünü,
kök dizindeki/iç içe yerelleştirme ağaçlarını ve `translated_images`.
oluşturulan `artifacts` dizinleri hariç tutun; böylece yerel doğrulama çıktısı
müfredat kaynağı olarak sayılmaz.

Başarılı bir çalıştırma elde etmek için öğrenci TODO'larını doldurmayın. Hazırlık ödevindeki
bilerek hatalı HTML formunu referans çözüm gibi düzeltmeyin. Kök dosyalardaki
oluşturulmuş çeviri bölümlerini değiştirmeyin.
İngilizce bir varlık eklerken envanterini ve kabul kontrollerini güncelleyin.

## Yerel Python örnekleri

Depo kök dizininden:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Örnek testler betikleri depo kök dizininden, kendi dizinlerinden
ve ilgisiz bir dizinden başlatır; anlamlı sonuçları ve gerçekten oluşturulmuş altı PNG
dosyasını denetler. Ayrıca Windows'a yönlendirilmiş çıktıyı ve kuş iş akışının
etkileşimli/ve etkileşimsiz modlarını da kapsar. Oluşturulan dosyalar geçici bir dizinde tutulur.

Sabitlenmiş profil, Windows üzerinde/Python 3.13 için çözümlenmiştir; yalnızca Windows'ta kullanılabilen bağımlılıklar
uygun şekilde işaretlenmiştir. CI, bu profili tam CPython 3.13.5 öğretim temel sürümü ve güncel 3.12
ve/3.13 bakım
sürümleri için yeni Linux ve Windows ortamlarına kurar. Daha eski temel sürüm, güvenlik güncellemeleri önerisi değildir; bkz.
[INSTALLATION.md](INSTALLATION.md)dosyası. Farklı bir yerel çalıştırmadan uyumluluk sonucu çıkarmak yerine,
her işin gerçek yorumlayıcı sürümünü ve sonucunu kaydedin.
`requirements.in` doğrudan bağımlılık aralıklarını belgeler; bakım sorumluları, tüm ortamın sabitlemesini kaldırıp
tek bir paketi düzeltmek yerine değişiklikleri dikkatlice çözümlemeli
ve test etmelidir. Bu öğretim profili pandas 2.3'ü sabitler. Ayrı bir Linux/CPython 3.13.5
uyumluluk işi yalnızca pandas'ı güncel 3.x sürümüne yükseltir ve öğretim kilit dosyasını değiştirmeden
aynı kontrolleri çalıştırır. Bu işin gerçek pandas sürümünü ve sonucunu
ayrı olarak bildirin.

## Yeni çekirdekli not defterleri

Önce yapıyı doğrulayın ve her varlığın rolünü bildirin:

```console
python scripts/validate_notebooks.py
```

Gözden geçirilmiş yerel Python referans not defterlerini çalıştırın:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Odaklı bir yeniden çalıştırma için `--only <path-fragment>` kullanın. Çalıştırıcı, rastgele bir kullanıcı tarafından yüklenmiş Jupyter çekirdeği yerine bu yorumlayıcının
çekirdeğini kullanır. Destekleyici varlıkları geçici bir dizine kopyalar, her not defterini bildirilmiş konumundan çalıştırır,
hücre çalışma süresini sınırlar ve çalıştırılmış not defterlerini ayrıca
dışarıya yazar. Çalıştırma çıktılarını ders kaynaklarına asla yazmaz. `notebook-results.json`
dışarıya yazar. Çalıştırma çıktılarını ders kaynaklarına asla yazmaz.

Beklenmeyen hatalar çalıştırmayı başarısız kılar. Veri hazırlama dersindeki bilerek oluşturulmuş
öğretim istisnası, hücre ve istisna türüyle tanımlanır; bu, tüm hatalara
izin verildiği anlamına gelmez. Yerel çalıştırma yolunda/kurulum kabuğu hücreleri reddedilir.
Analizi çalıştırmadan önce bağımlılıkları kurun.

Başarılı **başarılı**, **başarısız**, **engellendi**, **bilerek eklenmiş alıştırma**, veya
**yapısal kontrol başarılı** durumlarını doğru şekilde bildirin. Yapısal kontrolün başarılı olması, çalıştırıldığına dair kanıt değildir.
Ayrı kontroller tamamlanana kadar bulut ve R not defteri girdileri Python çalıştırıcısında
engellenmiş durumda kalır. `--require-all` bir referans
girdisi hâlâ engellenmiş durumdaysa başarısızlık döndürür; olağan yerel komut yalnızca
bildirilmiş yerel kapsamı sınar.

## Grafikler, R, veritabanları ve ödevler

Bir grafik not defterini çalıştırdıktan sonra çıkış durumunun yanı sıra grafiklerini de inceleyin:
birimler, etiketler, toplulaştırma, açıklama kutuları, seyrek grup uyarıları ve sonuçlar
verilerle uyumlu olmalıdır. Bir görüntünün boş olmaması, grafiğin doğru olduğunu göstermez.

Gerçek bir R [ortamında](3-Data-Visualization/R/README.md) İngilizce R kılavuzunu
izleyin. Python sonuçları ve eski görseller, R kodunu doğrulamaz. Kurulum gerektirmeyen örnekleri
ile çalıştırın `Rscript --vanilla`ve ardından oluşturulan grafikleri inceleyin.

SQL örneklerini yeni yerel test verileri ve sağlanan havalimanı
veritabanıyla, beklenen birleştirme sayıları da dahil olmak üzere doğrulayın. Elektronik tablo alıştırmaları gerçek bir
elektronik tablo uygulaması veya uyumlu hesaplama altyapısı gerektirir; ZIP bütünlüğü
formüllerin veya grafiklerin doğru olduğunu göstermez. Bir formül dersini incelemek için
çalışma kitabı makrolarını etkinleştirmeyin. Açık uçlu analizlerde, tüm öğrencilerin
sonuçlarının aynı olmasını beklemek yerine her ödevin değerlendirme ölçütlerini izleyin.

### Elektronik tabloları yeniden hesaplama ve görüntüleme

Tekrarlanabilir elektronik tablo kontrolü, yüklü LibreOffice Calc ve
Poppler araçlarını (`pdftotext` ve `pdftoppm`)gerektirir. Ders 6'daki finans çalışma kitabının ve ders 16'daki iletişim çalışma kitabının
geçici kopyalarını kullanır:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Çalıştırıcı önbelleğe alınmış formül yanıtlarını siler, Calc'ten yeniden hesaplama yapmasını ister ve
brüt kâr ile ortalama hesaplamalarını denetler. Formüllerin ve grafik serilerinin güncellendiğini doğrulamak için
ayrı kopyalardaki girdi değerlerini değiştirir. Ayrıca iletişim grafiklerini
PDF ve PNG'ye dönüştürür ve beklenen grafik etiketlerini denetler.
Raporlar ve geçici çalışma kitapları
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`altına yazılır; kaynak çalışma kitabı
karma değerleri değişmemiş kalmalıdır.

Hesaplama altyapısı yoksa çıkış kodu 2 döndürülür ve durum **engellendi**, olarak bildirilir; başarılı değil. Başsız
Calc kontrolünün başarılı olması, uyumlu hesaplama ve görüntüleme yapıldığını gösterir; Microsoft
Excel kullanıcı arayüzü davranışını göstermez. Formül girme, grafik verilerini
değiştirme ve ortaya çıkan değerlerle etiketleri gözlemleme için ayrı bir Excel incelemesi kaydedin.

### NoSQL için Cosmos DB

İsteğe bağlı Cosmos profili, yerel Python ortamından ayrıdır:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Bu birim testleri hizmete bağlanmadan test verilerini, uç nokta kısıtlamalarını, temizleme sorumluluğunu ve
hata işlemeyi denetler. Bir Emulator'ın veya Azure hesabının çalıştığını
kanıtlamazlar.

Mevcut bir yerel Emulator için `COSMOS_KEY` değerini özel olarak ayarlayın ve gerekirse sertifikasına
üzerinden güvenin. TLS doğrulamasını `COSMOS_CA_BUNDLE` devre dışı bırakmayın. Varsayılan uç nokta
şeklindedir. `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Canlı Azure testleri ayrıca açıkça yetkilendirilmiş özel bir hesap, bir
`dsbeg-validate-*` veritabanı ve `dsbeg-validation-*` ile `Persons` bölümlendirme anahtarı
`Tweets` olan kapsayıcılar gerektirir. Bunları yönetim API'leriyle `/id`oluşturun; en düşük kapsamlı veri düzlemi izinlerini kullanın ve
değerini özel olarak bu hesabın HTTPS uç noktasına ayarlayın. Aşağıdaki yer tutucuları `COSMOS_ENDPOINT`
doğrulanmış test aboneliği ve veritabanıyla değiştirin:
doğrulanmış test aboneliği ve veritabanıyla değiştirin:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Çalıştırıcı altı kişiyi, 40 yaşın altındaki dört kişiyi, on tweet'i ve büyük/küçük harfe duyarlı altı Microsoft eşleşmesini denetler.
Yinelenen bir öğe için HTTP 409 ve hatalı biçimlendirilmiş bir sorgu için HTTP 400
gerektirir ve test verisi dosyalarının değişmediğini doğrular. Raporlarda kimlik bilgileri ve sağlayıcının ham hata metni yer almaz.
Raporlarda kimlik bilgileri ve sağlayıcının ham hata metni yer almaz.

Bulut yardımcı aracı, hazırlanmış hesabın/veritabanını oluşturmaz veya silmez:
yetkili kaynak grubu sahibi, başarısızlık durumunda bile bu test kaynaklarını kaldırmalı
ve temizlendiğini doğrulamalıdır. Yerel Emulator yolu yalnızca kendisine ait geçici
veritabanını kaldırır. Eksik bağımlılıklar veya isteğe bağlı çalıştırma bayraklarının olmaması **engellendi**, olarak bildirilir;
başarılı değil. Canlı NoSQL SDK kanıtı, Emulator arayüzü kanıtı değildir.

## İngilizce sınavlar, web sitesi ve PDF

Kök dizin ve sınav bağımlılıklarını kendi kilit dosyalarından kurun:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Kökte listelenen İngilizce doğrulama komutlarını kullanın `package.json` dosyasında
katalog, yerel bağlantı ve tarayıcı kontrolleri için. Ders 13'ün lint/derleme ve grafik
davranış kontrollerini başlangıç ve/çözüm dizinlerinde çalıştırın. Alıştırma tamamlanmadan önce hiçbir kenarı olmayan bir başlangıç grafiği
bilerek böyledir; referans çözümde yanlış karaktere kenar atanması ise değildir.
bilerek böyledir; referans çözümde yanlış karaktere kenar atanması ise değildir.

Markdown değişiklikleri için şunu çalıştırın:

```console
npm run test:markdown
npm run validate:markdown
```

Kalite kontrolü İngilizce envanteri kullanır ve ayrıca kök dizindeki
`AGENTS.md`dosyayı da kapsar. Başlık yapısını, etiketlenmiş ve kapatılmış kod çitlerini,
tablo sütunlarını, okunabilir bloklar için gereken boşlukları, boş bağlantıları ve yerel
hedefleri/denetler. Oluşturulan çeviri blokları, bildirilen kaynak satırı numaralarını kaydırmadan hariç tutulur.
Açıklamanın anlamı, erişilebilir bir grafik açıklaması veya bilimsel bir
iddia için yine de insan incelemesi gerekir; bir lint aracı olgusal doğruluğu
kanıtlayamaz.

Giriş Python test paketi, gözden geçirilmiş üç örneği ayrıca
bağımsız olarak `study_guide.md` çalıştırır ve hesaplamalarını ve boş girdi
davranışlarını denetler. Markdown'dan kopyalanmış rastgele kabuk komutlarını çalıştırmaz.

Tarayıcı kabul testleri ilk ve son İngilizce sınavları, geçersiz kimlikleri,
puanlamayı,/tamamlanmayı, doğrudan yeniden yüklemeyi ve belgelenmiş dağıtım taban yolunu kapsar. Web sitesi
kontrolleri gezinmeyi ve temsili yerel görselleri de kapsar. İngilizce olmayan
içeriği değiştirmeden davranışını koruyun.

PDF kabul testlerinde yalnızca bir
imzayı değil, 20 bölümün tamamını, temsili metin ve görselleri, ayrıca bağlantı hedeflerini denetleyin. `%PDF-` dağıtılan
PDF'deki bağlantılar, geliştiricinin yerel depo yolunu açığa çıkarmamalıdır. Oluşturulan PDF'ler ve yalıtılmış
test derlemeleri kaynak değişikliği değildir; bunları kaydetmeyin. İzlenen mevcut
`quiz-app/dist` dosya bilerek istisna tutulmuştur: son kaynaktan
ile `npm --prefix quiz-app run build`yeniden oluşturun; başka bir daldan alınmış bir paketi asla kopyalamayın.

## Azure Machine Learning canlı kontrolü

Bulut işi istemeden önce [ders 19 çevrimdışı testlerini](5-Data-Science-In-Cloud/19-Azure/README.md)
çalıştırın. Bunlar ağ erişimi olmadan gerçek SDK varlıkları oluşturur ve kaynak şemasını, deterministik bölmeyi ve puanlama yükünü doğrular.
Bunlar ağ erişimi olmadan gerçek SDK varlıkları oluşturur ve kaynak şemasını, deterministik bölmeyi ve puanlama yükünü doğrular.
Ancak **Azure izinlerini, eğitimi, model kaydını veya çıkarımı** kanıtlamazlar.

Canlı kabul için aboneliği, çalışma alanını/kaynak
grubunu ve bölgeyi açıkça seçin; ardından izinleri, kotayı, SKU kullanılabilirliğini ve bütçeyi doğrulayın.
Benzersiz, etiketli bir test çalıştırması kullanın; eğitim düğümlerinin en azı sıfır, en çoğu bir olsun;
AutoML denemelerini ve çalışma süresini sınırlayın; isteğe bağlı olarak kısa ömürlü, kimliği doğrulanmış HTTPS çıkarımı kullanın.
Bir testi başarılı kılmak için asla başkasının uç noktasını yeniden kullanmayın veya kuruluş ilkelerini
gevşetmeyin.

Kaynak ve türetilmiş karma değerlerini, verilerin/modelin/ortam sürümlerini, üst/alt
iş kimliklerini, sonlu değerlendirme ölçümlerini, puanlama yanıtı biçimini ve hatalı
girdi davranışını kaydedin. Tahminler, etiket veya klinik öneri garantisi değildir. Mevcut Studio akışını
SDK düzenlemesinden ayrı olarak test edin.

Dersin puanlama bağdaştırıcısı yerel SDK ortamında değil, gözden geçirilmiş ve sürümlenmiş bir uzak ortamda çalışır.
Gerçek dağıtılmış bağdaştırıcıya karşı hem geçerli tahminleri hem de hatalı
bir isteği doğrulayın. Beklenen ret, HTTP 400 veya model hata üstbilgisinde 400/422,
ya da 422'yi belirten HTTP 424'tür. Kimlik doğrulama/hatası, SDK ayrıştırma istisnası veya kaynaklar kaldırıldıktan sonra alınan HTTP 404,
girdi sözleşmesinin çalıştığına kanıt değildir. Temizlemeden önce yanıtı alın ve
daha sonra yapılan yerel bir düzeltmenin canlı testin başarılı olduğu sanılmaması için
puanlama kaynağının tam karma değerini kaydedin.

Tamamlanmamış işleri iptal edin, yalnızca yetkilendirilmiş test kaynaklarını kaldırın
ve temizlendiğini doğrulayın. İşlem gücü durduktan sonra da depolama, görüntüler ve günlükler
ücretlendirmeye devam edebilir. Tüm kaynak grubunu yalnızca bu çalıştırmaya özel olduğu
açıkça belirtilmişse ve silinmesi onaylanmışsa silin. Harcama hedefi, Azure için
uygulanan bir faturalandırma üst sınırı değildir.

## Çekme isteği otomasyonu

İngilizce müfredat iş akışı; İngilizce derslerde, destekleyici
verilerde, örneklerde, sunum kodunda ve kendi kontrollerinde yapılan değişikliklerde çalışır. Çevrilen içerik yolları
hariç tutulur; hazırlanmış İngilizce sınav kataloğu açıkça kapsama alınır.

İş akışı Markdown ve yerel bağlantıları, sınavları, tarayıcı davranışını, grafik
etkileşimlerini, PDF sunumunu, Python örneklerini ve yeni çekirdekli not defterlerini denetler. Ayrı
işler R'yi ve çevrimdışı Azure SDK sözleşmelerini sınar. SDK işi ayrı ML ve
Cosmos profillerini kurup denetler ve kimlik doğrulaması olmadan Cosmos test verisi ile
yalıtım testlerini çalıştırır. Kilitlenmiş tek bir Linux/Python 3.13
işi gerçek elektronik tablo altyapısını kurar ve başarısız çalıştırmalara ait raporlar da dahil olmak üzere yeniden hesaplama
ve görüntüleme kanıtlarını korur.

İş akışı sözleşme testleri ve sağlama toplamı sabitlenmiş actionlint, otomasyonun
kendini denetler. Eylemler değişmez sürümler kullanır, checkout kimlik bilgilerini kalıcı olarak saklamaz
ve çekme isteği izinleri salt okunurdur. Olağan çekme isteği çalıştırmaları Azure
kimlik bilgileri almaz veya ücretli bulut kaynakları oluşturmaz. Canlı Azure testleri ve kimliği doğrulanmış
portal incelemeleri ayrı ve yetkilendirilmiş kabul kontrolleri olarak kalır.

## Tamamlanma kanıtı

Yorumlayıcı/Node/R/tarayıcı/SDK sürümlerini, tam komutları, sonuçları, anlamlı
doğrulamaları ve kalan engelleri çekme isteğine veya doğrulama raporuna kaydedin.
Kimlik bilgilerini, özel paket URL'lerini, aboneliğe özgü kurulum bilgilerini,
çalıştırılmış not defteri kalıntılarını veya oluşturulan veri kümelerini/ve modelleri kaydetmeyin.

20 dersin tamamında gözden geçirilmiş bir uygulama sonucu ve açık doğrulama durumu bulunmalıdır.
Kullanılamayan R, elektronik tablo, Studio veya canlı bulut kontrolleri görünür
engeller olarak kalmalıdır; yerel CI başarılı olsa bile kursun tamamının “tamamen çalıştığı” iddiası yapılamaz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->