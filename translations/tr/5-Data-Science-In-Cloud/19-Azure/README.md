# Bulutta Veri Bilimi&#58; Azure Machine Learning SDK v2

## Giriş

18&#46; derste, bir eğitim
deneyini tanımlamak için Azure Machine Learning Studio&#39;yu kullandınız&#46; Burada aynı klasik tablo sınıflandırma görevini
Python&#39;da tanımlıyorsunuz&#46; Platform hâlâ **Azure Machine Learning**, farklı bir yapay zekâ
hizmeti değil&#46;

Yerelden başlayın&#58; oturum açmadan veya para harcamadan verileri doğrulayabilir ve SDK nesneleri oluşturabilirsiniz&#46; Eğitim ve isteğe bağlı dağıtım, ayrı ve açıkça
yetkilendirilmiş adımlardır&#46;
Çevrimdışı kontroller, bulut işinin veya uç noktanın **çalıştığını
kanıtlamaz&#46;.**

[Ders öncesi sınav](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Öğrenme Hedefleri

Yaşam döngüsünün yakalama, analiz ve bakım aşamalarını
sürümlenmiş Azure ML varlıklarıyla ilişkilendireceksiniz&#46; Sürüm, hangi girdilerin bir sonuç ürettiğini belirlemeyi mümkün kılan
adlandırılmış bir anlık görüntüdür&#46;

Dersin sonunda, veri sızıntısını önleyen bir bölme hazırlayabilir, sınırlandırılmış bir AutoML
işini, veri/işi/ortamı/ve model kökenini izleyebilir; isteğe bağlı, kimlik doğrulaması gerektiren yönetilen bir uç noktayı nasıl test edip
kaldıracağınızı açıklayabilirsiniz&#46;

## Kavramların Temeli

Hedef değişken `DEATH_EVENT` şu anlama gelir&#58; **kalp yetmezliği olan hastalarda takip süresi boyunca ölüm
durumu**. Kalp krizi veya kalp yetmezliğinin başlangıcı anlamına gelmez&#46; Bu
küçük, geçmişe dönük veri kümesi eğitim amaçlıdır; tanı, triyaj veya tedavi için değildir&#46;
Değişken takip süreleri ve seçilmiş popülasyon, genellenebilirliği sınırlar&#46;

Tahmin değişkenlerinden `time` (takip süresini) çıkarıyoruz; çünkü önerilen başlangıç tahmin zamanında bu süre bilinmiyor&#46;
Bunu çıkarmak, bu alıştırmayı doğrulanmış bir klinik modele dönüştürmez&#46;
Özelliklerin anlamları, kaynak atıfları ve eşleşen Studio ayarları için [18&#46; derse](../18-Low-Code/README.md) bakın
&#46;

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1&#46; Yerel ortamınızı hazırlayın

Not defterleri için dersin Python ortamını kullanın&#46; Ek
[bulut profilini](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) üretim uygulamasını çalıştıran ortam yerine yalıtılmış bir ortama
yükleyin&#46; Python 3&#46;10–3&#46;13 bu istemci paketi gereksinimlerini karşılar; uzaktan yönetilen AutoML eğitim ortamı
farklı bir ortamdır&#46;
11 Aralık 2026&#39;da

kontrol edilen kararlı genel sürümler **şunlardır&#58;** ve
`azure-ai-ml==1.35.2` SDK v2, API neslidir; `azure-identity==1.27.1`&#34;SDK v2&#34; API neslidir; paketin
sürümünün `1.x` SDK v1 olduğu **anlamına** gelmez&#46; Kullanımdan kaldırılmış
`azureml.core`/`azureml-sdk` yol kullanılmıyor&#46; Eski `AutoMLConfig`,
`AciWebservice` veya `Model.deploy` örneklerini bu not defterine kopyalamayın&#46;

Şuradan `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Bu testler, ağ bağlantısı engellenmişken gerçek SDK varlıklarını oluşturup serileştirir&#46;
Ayrıca hatalı puanlama girdilerini reddeder&#46; Kimlik doğrulaması yapmaz, işler göndermez
veya hizmet izinlerini doğrulamaz&#46;

### Verileri edinin ve hazırlayın

UCI Heart Failure Clinical Records ZIP dosyasını [indirin](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
ve ayıklayın `heart_failure_clinical_records_dataset.csv` içine `artifacts/source`.
Alternatif olarak aynı baytları [dersin Kaggle yansısından](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
edinin&#46; Kişisel hasta verilerini yüklemeyin&#46; Kaynak baytları şu SHA&#45;256 özetiyle karşılaştırılarak doğrulandı&#58;

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Hazırlama betiği [bu sağlama toplamını, kaynak dosyadaki 13](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) sütunu, sonlu sayısal değerleri, 299 satırı ve hedef sınıf sayılarını
&#40;203 sıfır, 96 bir&#41; (kontrol eder&#46;).
Farklı bir indirme sessizce sürüm 1 olarak kabul edilmemeli, araştırılmalıdır&#46;

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Betik, eğitim için 239 ve elde tutulan test için 60 satır yazar; her CSV&#39;nin yanına bir `MLTable` dosyası
`request.json` ve `data-manifest.json`oluşturur&#46; MLTable, bir tablonun nasıl okunacağını açıklar&#46;
Her dosyada açıkça `DEATH_EVENT` tam sayıya dönüştürülür&#58; CSV metni sütun türlerini
bildirmez ve Studio, sınıflandırma için çıkarımla belirlenen ondalık hedefleri reddeder&#46;
Bu okuma yönergesi CSV değerlerini yeniden yazmaz&#46;
SDK, klasörü yalnızca verileri açıkça kaydettiğinizde yükler&#46;

Bölme, her hedef sınıf içinde 42 tohumunu kullanır; test kümesinde 19 pozitif örnek bulunur&#46;
Bu test kümesini model seçiminin dışında tutun&#46; Hazırlanan CSV&#39;ler, hedef değişkene ek olarak 11 temel
tahmin değişkeni içerir; hiçbiri `time`.

### Not defterlerini açın

Bu derse ait dizinden [yönlendirmeli not defterini](notebook.ipynb) çalıştırın&#46; İstek biçimini sınamak için yalnızca sentetik girdilerle başlar; klinik
kanıtları taklit etme amacı taşımaz&#46; Şunu çalıştırın&#58;
başvuru not defterini [de](solution/notebook.ipynb) dizininden çalıştırın; `solution`;
üst dizindeki yardımcı dosyayı ve yapıtları açıkça bulur&#46;

Tüm başvuru bulut anahtarları varsayılan olarak `False`değerindedir&#46; Aşağıdaki
koşul karşılanana kadar devre dışı bırakın&#46; Bulut işlemlerini etkinleştirdikten sonra &#34;Tümünü çalıştır&#34; seçeneğini kullanmayın&#46;

## 2&#46; Küçük ölçekli bir eğitim çalıştırmasını yetkilendirin

Mevcut ve açıkça onaylanmış bir Azure ML çalışma alanı kullanın&#46; Oturum açmadan önce aboneliğini,
kaynak grubunu, bölgesini, yönetici tarafından onaylanmış izinleri, CPU kotasını ve
parasal bütçeyi kararlaştırın&#46; Not defteri çalışma alanı oluşturmaz veya
rol atamaz&#46; Yöneticiden yalnızca gerekli çalışma alanı verileri/işi,
işlem ve (gerekirse) uç nokta işlemleri için izin isteyin; abonelik genelinde Sahip erişimi istemeyin&#46;

Yetkilendirme sonrasında, makinenizde Azure CLI ile kimlik doğrulaması yapın ve
onaylanmış aboneliği seçin&#46; Başvuru örneği `AzureCliCredential` kullanır; böylece
ilgisiz kimlik bilgilerini denemek yerine, bilinçli olarak yaptığınız oturum açma işlemini kullanır&#46; Yerel kabuğunuzda
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` ve
`AZUREML_TRAINING_SKU` değerlerini ayarlayın&#46; Bu tanımlayıcılar yapılandırma değerleridir,
gizli bilgi değildir; not defterine asla belirteç veya kimlik bilgisi koymayın&#46;

SKU, bölgesel kullanılabilirlik, bellek, fiyat ve kota kontrol edildikten sonra bilinçli olarak seçilmelidir&#46;
Örneğin, `Standard_DS3_v2` gibi bir CPU boyutu
kapasite veya sabit fiyat garantisi değildir&#46;

| Ayar | Ders varsayılanı | Nedeni |
| --- | --- | --- |
| Eğitim düğümleri | En az 0, en fazla 1 | Boştaki eğitim işlem kaynaklarını küçültür&#46; |
| Boşta küçültme | 120 saniye | Sürekli açık en az bir düğüm bulundurmayı önler&#46; |
| Deneme eşzamanlılığı | 1 | Eşzamanlı eğitimi sınırlar&#46; |
| AutoML zaman aşımı / deneme zaman aşımı | 20 / 5 dakika | Aramayı sınırlar; işe yarar bir model garanti edilmez&#46; |
| Deneme sayısı / doğrulama katı | 3 / 3 | Yalnızca eğitim verileri üzerinde çapraz doğrulama kullanan küçük bir arama&#46; |
| Topluluk / açıklanabilirlik işleri | Başlangıçta devre dışı | Ana zaman aşımının dışında ek iş yapılmasını önler&#46; |
| Not defteri işlem örneği | Gerekli değil | Başka bir VM kiralamak yerine yerel olarak düzenleyin&#46; |
| Çevrimiçi dağıtım | Kapalı | Sağlanan çıkarım hizmeti, boşta olsa bile ücretlendirmeye neden olabilir&#46; |

Zaman aşımları parasal bir üst sınır değildir&#58; kuyrukta bekleme,/sağlama, depolama ve temizleme işlemleri geçen süreyi uzatabilir&#46;
Başvuru örneği ayrıca tamamlanmamış bir eğitim işini 30 dakikalık yerel izleme süresinden sonra iptal eder&#46;
Maliyet Yönetimi&#39;nde ve Studio&#39;da işi izleyin; not defterinin bağlantısını kesmek
uzak işi **iptal** etmez&#46;

## 3&#46; İşi oluşturun, inceleyin ve izini sürün

Yardımcı işlev, Azure&#39;a hiçbir şey göndermeden bir iş oluşturur&#46; Küçük bir nesneyle başlayın&#58;

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Başvuru örneği, hazırlanan klasörü açıkça sürümlenmiş bir MLTable olarak kaydeder,
ardından döndürülen varlık kimliğini bu işleve iletir&#46; Sınıflandırma kullanır;
`AUC_weighted` üç katlı çapraz doğrulama uygular&#46; AUC, eşikler genelinde sıralama başarımını ölçer;
kalibre edilmiş bireysel bir olasılık veya klinik onay değildir&#46;
Sınıfa özgü geri çağırmayı, karışıklık matrisini ve popülasyon kısıtlamalarını da inceleyin&#46;

Bir **Tamamlandı** durumundaki üst işten sonra, Studio&#39;daki **Models + child jobs** bölümünü kullanarak
seçilen denemeyi inceleyin&#46; Tam çocuk işinin adını ve 0 ile 1 arasında sonlu bir birincil ölçüt değerini kaydedin&#46;
Seçiminizi elde tutulan test sonuçlarına bakarak yapmayın&#46;
Başvuru örneği, ikinci bir yerel AutoML
MLflow çalışma zamanı eklemek yerine,/söz konusu çocuk işi incelemenizi özellikle ister&#46;

bölümündeki **Çıktılar &#43; günlükler**, kısmında `outputs/mlflow-model` klasöründe şunların bulunduğunu doğrulayın&#58;
`MLmodel`, model imzası ve `conda.yaml`dosyası&#46; Not defteri,
tahminî bir pickle dosyası yerine bu klasörü açık bir model adı ve sürümü kullanarak kaydeder&#46;
Ardından, kayıtlı modeli model varlığı API&#39;si aracılığıyla indirir ve
modeli açmadan özellik imzasını, bağımlılık dosyasının konumunu ve dosya özetlerini denetler&#46;
Bu yaklaşım ayrıca, bazı AutoML çalıştırmaları için desteklenmeyen çocuk işi alma işlemini kendi içinde çağıran `jobs.download()`kullanımından kaçınır&#46;
Seçilen işin, bu üst iş altında listelenen tamamlanmış bir çocuk işi olduğunu doğrular&#46;
Bazı AutoML çocuk işleri SDK aracılığıyla listelenebilir, ancak
ile alınamaz&#46;
`jobs.get(child_name)`Başvuru örneği, desteklenmeyen bu alma işlemini değil, listelemeyi kullanır&#46; Listelemede ortam bilgisi yoksa seçilen işin Studio&#39;da çözümlenmiş sürümlü
Ortam
başvurusunu **içine kopyalayın&#46;** Tahminî bir sürüm veya `REVIEWED_ENVIRONMENT_ID`.
etiketi kullanmayın&#46; `latest` Başvuru örneği, iyi biçimlendirilmiş ancak var olmayan bir kimliğin yeterli olmadığını dikkate alarak,

ortamın tam sürümünü kayıt defterinde veya geçerli çalışma alanında arar&#46;
Çözümlenmiş ortam kimliğini ve kökenini; veri, üst iş, çocuk işi ve model kimlikleriyle birlikte
dosyasına kaydeder&#46;
Ortam tanımını, oluşturulan eğitim kodunu ve model bağımlılık dosyalarını `lineage.json`çalıştırma kanıtlarınızla birlikte saklayın&#46;
İncelemeyle belirlenen ortam başvurusunun SDK&#39;dan otomatik olarak çıkarıldığı iddia edilmez&#46;
Başvuru örneği, mevcut bir
dosyasının üzerine yazmayı reddeder&#46; Başka bir çalıştırma başlatmadan önce temizleme işlemini tamamlayıp doğrulayın; ardından makbuzu, kanıt dizininizde kendi çalıştırma kimliği altında saklayın&#46; Başarısız bir not defteri oturumundan sonra kaynakları bulmanın yolu bu olduğundan, bu kontrolü atlamak için tamamlanmamış bir makbuzu asla silmeyin&#46;

AutoML, yönetilen eğitim ortamını seçer; yerel olarak sabitlenen bir SDK uzak çalışma zamanını sabitlemez&#46; `lineage.json`Bu nedenle onu uydurma bir &#34;latest&#34; imajıyla geçersiz kılmayın&#46;
Kesin yeniden eğitim tekrarlanabilirliği için ayrı bir komut işi oluşturmadan önce dışa aktarılan eğitim kodunu ve çözümlenmiş ortamı inceleyin&#46;
4&#46; İsteğe bağlı yönetilen HTTPS çıkarımı ve temizleme
Başvuru örneği, kayıtlı bir MLflow modelini

açık bir puanlama bağdaştırıcısıyla
ve çözümlenmiş eğitim ortamıyla eşleştirir&#46;
Bu AutoML örneğinde eşleşen, Microsoft tarafından derlenen ortamı kullanın ve dışa aktarılan modeli ve çıkarım sunucusunu desteklediğini doğrulayın&#46;
Bir imaj etiketi uydurmayın veya paketleri incelenmemiş bir kapsayıcı derlemesine yüklemeyin&#46;

## Bu, otomatik kodsuz ortam oluşturma değil, belgelenmiş özel puanlama yoludur&#46;

Bağdaştırıcı, doğrulanmış modeli bir kez yükler, özellik adlarını model imzasından okur, istekleri doğrular ve sayısal sınıf etiketleri döndürür&#46; `python_function` Paket yüklemez&#46; Yalnızca eğitim ortamı sağlamak, otomatik olarak oluşturulan bir çıkarım kapsayıcısının başlayacağını kanıtlamaz&#46;
[Çekirdek sayısını değil,](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) yönetilen uç nokta kota rezervasyonunu
kontrol edin&#46; %20 örnek rezervasyonuna tabi SKU&#39;larda,
yukarı yuvarlama sonrasında tek bir örnek için iki örneklik kota gerekir&#46; Dört çekirdekli bir
örnek bu nedenle doğrulamada altı değil, kullanılabilir sekiz aile çekirdeği gerektiriyordu&#46;
Hem çalışma zamanı bellek gereksinimlerini hem de gerçek kotayı karşılayan onaylı bir SKU seçin;

bu kontrolü atlamayın veya daha küçük bir örneğin her zaman çalışacağını varsaymayın&#46;
Yardımcı işlev, dağıtımdan önce indirilen yapıtların özetlerini yeniden denetler&#46;
Hazırlanmış
JSON&#39;u göndermeden önce model imzasını kontrol edin&#46;
Oluşturulan puanlama betiğinin

zarfı, [farklı bir](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
sözleşmedir&#46;
Ayrı olarak onaylanmış sunum kotası DS3_v2
ve bütçe varsa,
değerini ayarlayın
ve

dağıtımı etkinleştirin&#46; Yönetilen uç noktada Microsoft Entra kimlik doğrulaması,
tek örnek ve HTTPS kullanılır&#46; Çağıran kimliğin ayrıca uygun uç nokta puanlama izni `input_data` olmalıdır&#46; TLS doğrulamasını devre dışı bırakmayın veya taşıyıcı belirteçleri yazdırmayın&#46;
Not defteri, HTTPS puanlama URI&#39;sini doğrular, belirtilen dağıtımı çağırır ve her girdi için bir 0 `Inputs` veya 1 sonucu olup olmadığını denetler&#46; **Belirli etiketleri** garanti etmez&#46; Eksik sütun içeren istekler doğrulamadan geçmemelidir; Azure

doğrudan HTTP 400/veya 422 döndürebilir ya da model hatasını belirten bir üstbilgiyle HTTP 424 döndürebilir; bu durumda hata kodu `AZUREML_SERVING_SKU` 422&#39;dir&#46; Kimlik doğrulama hataları, hatalı girdi testlerinin başarılı olduğu anlamına gelmez&#46;
Dağıtım başarısız olduğunda yardımcı işlev, temizleme öncesinde tanılama günlüklerini yerel olarak kaydetmeye çalışır&#46;
(`aad_token`)Bu dosyaları gizli tutun&#46; Kapsayıcı başlatma hatası, kota kaynaklı olduğunu varsaymayı veya kimlik doğrulamayı zayıflatmayı değil, çalışma zamanı tanılamasını gerektirir&#46;
Elde tutulan etiketleri bir kez kullanarak doğruluğu ve sınıfa özgü geri çağırmayı; çoğunluk sınıfı temel değerini ve test kümesinin küçük boyutunu da belirterek raporlayın&#46;
Bu test kümesine tekrar tekrar göre ayar yapmak, onu başka bir doğrulama kümesine dönüştürür&#46;
İsteğe bağlı model açıklamaları ek iş gerektirir ve nedenselliği değil, uydurulmuş modeli açıklar&#46;/Başvuru örneğinin açıkça onaylanmış temizleme işlemini, hatalar sonrasında bile çalıştırın&#46;
Yalnızca bu çalıştırmanın benzersiz adlarına ve sahiplik etiketlerine sahip uç noktayı ve eğitim kümesini siler&#46;
Uç noktanın silinmesi, dağıtımlarını da kaldırır&#46;/Silme işlemini onaylayın ve çalışan işler, düğümler ve ayrıca oluşturulmuş olabilecek işlem örnekleri için Studio&#39;yu inceleyin&#46;
400/Model ve
veri varlıkları, yüklenen blob&#39;lar, kayıt defteri imajları ve günlükler kalabilir ve ücret doğurabilir&#46;
Bir varlığı arşivlemek, depolanan baytlarını silmez&#46;
Bir kaynak grubunun tamamını yalnızca ayrıca onaylanmış, özel bir kaynak temizleme süreciyle silin; bu not defterini kullanmayın&#46;

Azure ML
çalışma alanının geçici silinmesi,
meta verileri tutabilir ve silinen çalışma alanının adını 14 gün boyunca ayırabilir&#46;
Kaynak grubunu kaldırmak, adın hemen yeniden kullanılabileceği anlamına gelmez&#46;

Ayrıca yetkilendirilmiş, geçici bir çalışma alanı için
kaynak grubunu kaldırmadan önce kalıcı silme işlemini inceleyin;
mevcut bir
paylaşılan çalışma alanını, ad
çakışmasını/atlatmak amacıyla asla
kalıcı olarak silmeyin&#46;
Onaylanmış kaynak temizleme sürecini izleyin&#46;
Bu not defterini kullanmayın&#46;

Azure ML [çalışma alanının geçici olarak silinmesi](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
meta verileri tutabilir ve silinmiş bir çalışma alanının adını 14 gün boyunca ayırabilir&#46; Kaynak grubunu kaldırmak, adın hemen yeniden kullanılabileceği anlamına gelmez&#46;
Ayrıca
yetkilendirilmiş, geçici bir çalışma alanı için kalıcı silme işlemini inceleyin; **kaynak grubunu** kaldırmadan önce
mevcut bir/paylaşılan çalışma alanını ad
çakışmasını atlatmak için asla silmeyin&#46;

## Hepsini Bir Araya Getirmek

Artık iki farklı türde kanıtınız var: yerel şema/API kontrolleri ve
yalnızca yetkili yürütmeden sonra elde edilen canlı hizmet sonuçları. Bunları ayrı ayrı kaydedin.
Kaynak karma değerini, türetilmiş bölme karma değerlerini, tam varlık/ortam/iş kimliklerini,
metriği, model imzasını, yanıt biçimini ve temizleme makbuzunu bir arada tutun.

11 Aralık 2026'da yalıtılmış klasik Azure ML kontrolleri, veri kaydını,
sınırlandırılmış üç AutoML denemesinin tümünü, model kaydını ve indirilen beş
model dosyasının doğrulanmasını tamamladı. Açıkça tanımlanmış puanlama bağdaştırıcısı bir DS2_v2
örneğine, çözümlenmiş Microsoft tarafından sağlanan ortamla dağıtıldı ve kimliği doğrulanmış bir HTTPS uç noktası üzerinden 60
sayısal tahmin döndürdü.

Ayrılmış test kümesindeki doğruluk **70%**, iken, karşılaştırılan **68.3%** çoğunluk sınıfı
temel değeri idi. Ölüm sınıfının duyarlılığı yalnızca **36.8%**; iken ölüm dışı sınıfın duyarlılığı
**85.4%**. Eğitimde çapraz doğrulama AUC değeri olan **0.7738** farklı satırlarda hesaplanan
farklı bir metriktir. Bu küçük kohorttan elde edilen sonuçlar klinik doğrulama niteliğinde değildir.

İlk hatalı istek kontrolü, SDK'da bir hata ayrıştırma hatasını ortaya çıkardı; çünkü
bağdaştırıcı, kod ve mesaj içeren bir nesne yerine bir hata dizesi
döndürüyordu. Bu düzeltmeden sonra, sınırlandırılmış bir canlı takip kontrolü hem SDK
çağrısını hem de doğrudan kimliği doğrulanmış HTTPS erişimini doğruladı. Her ikisi de geçerli girdi için aynı 60 tahmini
döndürdü. Eksik sütun ve aşırı büyük tamsayı içeren isteklerin her biri
model durumu 400 ve yapılandırılmış bir hata ile HTTP 424 `InvalidRequest` döndürdü. Burada
424, modelin girdiyi reddettiğini bildirir; bunlar başarılı tahminler veya kimlik doğrulama hataları değil,
beklenen ret kontrolleridir.

Takip kontrolünde doğrulanmış model ve tam olarak aynı önceden oluşturulmuş ortam
yeniden eğitime gerek kalmadan kullanıldı ve puanlama kaynağının karma değeri yayımlanan bağdaştırıcıyla eşleşti.
Uç nokta ve özel çalışma alanı kaldırıldı; kaynak grubunun artık bulunmadığı
bağımsız olarak doğrulandı. Daha önce yaşanan kapsayıcı başlatma ve sunum kotası hataları
beklenen negatif testler değil, geçmişte gerçekten yaşanmış hatalardır.

Daha sonra tarayıcı üzerinden yapılan ayrı ve kapsamlı bir uygulamada sürümlenmiş eğitim
varlığı oluşturuldu, Studio üzerinden gönderilen sınırlandırılmış bir iş tamamlandı ve işin metrikleri,
karışıklık matrisi, beş MLflow dosyası ve çalışma zamanı meta verileri incelendi. Kazanan
VotingEnsemble Studio üzerinden kaydedildi. Çapraz doğrulama AUC değeri
**0.7644**; idi; bu çalıştırmayı yukarıda değerlendirilen SDK ile eğitilmiş modelle karıştırmayın.
Bkz. [18. dersin adım adım anlatımı](../18-Low-Code/README.md#putting-it-together)
arayüz yapılandırması ve yorumlama için.

Gelişmiş uç nokta sihirbazı Entra kimlik doğrulamasını ve özel puanlamayı sunuyordu,
ancak hazır ortam seçicisinde modelin çözümlenmiş sürümü listelenmiyordu.
Sürümlenmiş kayıt defteri sayfasına erişim devam ediyordu. Onaylanmış bir SDK yedek yöntemi
tam olarak bu ortamı ve değiştirilmemiş bağdaştırıcıyı
Studio'da kaydedilen modelle dağıttı. SDK çağrısı ve kimliği doğrulanmış HTTPS yine
birbirleriyle eşleşen 60 tahmin döndürdü ve hatalı girdili iki durumun her biri
model durumu 400 ve şu hata ile HTTP 424 döndürdü: `InvalidRequest`.

Studio ile eğitilen bu model için ayrılmış test kümesindeki doğruluk **71.67%** iken, karşılaştırılan
aynı temel değer **68.33%** idi. Ölüm sınıfının duyarlılığı **26.32%** ve ölüm dışı sınıfın
duyarlılığı **92.68%**. idi. Daha yüksek doğruluk, ölüm sınıfının daha iyi tanındığı anlamına
gelmiyordu. Bu sonuçlar önceki SDK ile eğitilmiş RandomForest modeline değil,
ayrı VotingEnsemble çalıştırmasına aittir. Toplanan sınıf etiketlerinden
ayrılmış test kümesi için AUC hesaplanmadı.

Yerleşik Studio **Test** sekmesi dağıtım tamamlandığında göründü.
Kullanıcının tetiklediği tek satırlık istekte **Model test edilemedi: Ağ Hatası**,
görüntülendi; oysa aynı istek kimliği doğrulanmış HTTPS üzerinden başarılı oldu. Bu nedenle
tarayıcı üzerinden çıkarım doğrulanmış değildir; hizmetin başarısı arayüzdeki
hatayı ortadan kaldırmaz. Bildirmeden çalışma zamanlarını değiştirmeyin, kimlik doğrulamayı devre dışı bırakmayın veya
tarayıcı korumalarını zayıflatmayın. Her çalıştırma için kapsamı belirli temizleme makbuzlarını saklayın; nihai
bulut faturalandırması henüz doğrulanmamıştır.

## Uygulama Zamanı

Şu [ödevi](assignment.md)tamamlayın. Azure erişiminiz yoksa yerel
kontrolleri ve gözden geçirilmiş bir iş belirtimini gönderin; canlı adımların engellendiğini açıkça belirtin.
Bu, yararlı bir kanıttır; modelin dağıtıldığı iddiası değildir.

Sınıflandırma ve değerlendirme açıklamanızı Microsoft'un şu kaynağıyla karşılaştırın:
[Yeni Başlayanlar için ML sınıflandırma dersleri](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Bu tamamlayıcı klasik ML materyali Azure ML platformunun yerini almaz.

Daha sonra üretken yapay zekâ uygulamaları geliştirmek isterseniz, Microsoft'un
[Yeni Başlayanlar için Üretken Yapay Zekâ](https://github.com/microsoft/generative-ai-for-beginners)
kaynağı isteğe bağlı, ayrı bir öğrenme yoludur. Buradaki modeller ve uygulama iş akışları,
bu dersteki klasik Azure ML SDK v2 denemesinin yerini tutmaz.

## Çözümün Adım Adım İncelenmesi

Şu [referans not defteri](solution/notebook.ipynb) hazırlama, eğitim,
seçim/kayıt, dağıtım ve temizleme aşamalarını birbirinden ayırır. Her aşamayı etkinleştirmeden önce açıklama hücresini
okuyun. Yardımcı, rehberli not defteriyle paylaşılır; bu nedenle
bunların yük şeması ve güvenli iş ayarları birbirinden bağımsız olarak farklılaşamaz.

Beklenen yerel sonuçlar: 239/60 eğitim/test satırı, hedef/takip sütunlarının
isteklerde bulunmaması ve çevrimdışı testlerin geçmesi. Canlı çalıştırmaların kazananları, metrikleri ve tahmin
etiketleri çalıştırmaya bağlıdır; hatalar ve kullanılamayan kotalar bildirilmelidir.

## Bilgi Kontrolü

1. Neden `time` öğesinin dışlanması, klinik geçerliliği kanıtlamadan tahmin zamanındaki veri sızıntısını azaltır?
2. Minimum düğüm sayısı sıfır olan bir eğitim kümesi boşta kaldıktan sonra hangi maliyetler devam edebilir?

## Bölüm Özeti

Bir veri sözleşmesini sınırlandırılmış, sürümlenmiş bir AutoML iş akışına bağladınız ve
yerel kanıtların sınırını öğrendiniz. Sırada, 20. derste gerçek dünya uygulamalarındaki kanıtların
nasıl sorgulanacağı ele alınıyor.

[Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Kaynaklar ve sürüm incelemesi

11 Aralık 2026'da incelendi:

- [Azure ML sürüm geçmişi](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) ve [Azure Identity sürüm geçmişi](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): yukarıda sabitlenmiş güncel kararlı istemci sürümleri; henüz yayımlanmamış sürümler kurulum hedefi değildir.
- [PyYAML sürümleri](https://github.com/yaml/pyyaml/releases): sabitlenmiş ayrıştırıcı, dışa aktarılan model meta verilerini şununla okur: `safe_load`; profil, tüm geçişli bağımlılıkları kapsayan bir kilit dosyası değildir.
- [SDK v2 ile AutoML yapılandırma](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, sınıflandırma ve sınırlar.
- [Resmî tablo verileriyle AutoML örneği](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): alt işler ve oluşturulan yapıtlar; veri kümesi bizimkinden farklıdır.
- [MLflow yönetilen uç nokta kılavuzu](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): kayıtlı modeller, kodsuz ve açıkça tanımlanmış özel puanlama ve `input_data`.
- [Uç nokta kimlik doğrulaması](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) ve [çalışma alanı izinleri](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [SDK v1 destek bildirimi](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): destek 30 Haziran 2026'da sona erdi; bu, mevcut tüm v1 işlerinin çalışmayı durdurduğu anlamına gelmez.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->