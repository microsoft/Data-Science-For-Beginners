# Bulutta Veri Bilimi: Az Kodlu/Kodsuz yaklaşım

## Giriş

Verileri yakalama, analiz etme ve iletme pratiği yaptınız. Şimdi bu
aynı kararları **Azure Machine Learning Studio** kullanarak klasik bir
tablosal AutoML deneyi yapılandırın. AutoML algoritmaları ve ayarları dener; siz yine de
verilerin, hedefin ve değerlendirmenin uygun olup olmadığına karar verirsiniz.

Yerel hazırlık, Azure hesabı olmadan tamamlanabilir. Eğitim ve
isteğe bağlı dağıtım ücretli kaynakları kullanır ve açık yetkilendirme gerektirir.
Veri oluşturma, sınırlandırılmış eğitim, sonuçları inceleme ve model kaydı
tam bir tarayıcıda kontrol edildi. İsteğe bağlı sunum, SDK ve HTTPS kontrollerini geçti;
ancak tarayıcının Test paneli bir ağ hatası bildirdi. Dağıtım ve
doğrulama kaydı aşağıda bu sınırı açıklar. Arayüz etiketleri değişebilir; tahminde bulunup ücretli
bir işlemi gerçekleştirmek yerine bağlantılı resmî kılavuzları izleyin ve farklılıkları
kaydedin.

[Ders öncesi sınav](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Öğrenme Hedefleri

Bir sınıflandırma problemini açıklayacak, sürümlenmiş bir veri varlığını inceleyecek,
küçük bir AutoML aramasını yapılandıracak ve doğrulama sonuçlarını yorumlayacaksınız. Bu
beceriler, aynı platformda Ders 19'un Python SDK v2 iş akışına da aktarılabilir.

Ayrıca eğitimi isteğe bağlı çıkarımdan ayırmayı ve bir
temizlik kaydı tutmayı öğreneceksiniz. Arayüzde bir işlemin başarıyla tamamlanması, modelin
önerilen topluluk için güvenli ya da yararlı olduğunun kanıtı değildir.

## Kavramsal Temeller

Bir **deney** ilişkili eğitim işlerini gruplandırır. Bir **iş** belirli bir çalıştırmadır,
ve onun **alt işleri** farklı modelleri sınayan denemelerdir. Bir **veri
varlığı** daha sonra girdileri izleyebilmeniz için bir veri kümesini ve sürümünü adlandırır.

Örneğimizde geçmişe dayalı Heart Failure Clinical Records veri kümesi kullanılıyor.
`DEATH_EVENT` takip süresi içinde ölüm anlamına gelir; hastalarda zaten kalp
yetmezliği vardır. Bu, kalp krizi ya da kalp yetmezliğinin başlaması değildir. Bu yalnızca bir öğrenme
alıştırmasıdır; tıbbi tahmin hizmeti değildir. Takip süreleri değişkendir,
kohort küçüktür ve ikili sınıflandırma alıştırması, sağkalım
analizinin veya klinik doğrulamanın yerini tutmaz.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Verileri anlayın ve hazırlayın

Tahmin yapılırken hangi bilgilerin mevcut olacağını belirleyerek başlayın. Bu
alıştırmada başlangıç ölçümlerini kullanıyor ve takip süresini dışarıda bırakıyoruz `time`.
Daha sonra öğrenilebilecek bir ölçümü dahil etmek, **tahmin zamanı
veri sızıntısıdır**: gerçek bir tahmine katkı sağlamadan doğrulama sonuçlarını daha iyi gösterebilir.

Orijinal CSV'de bu 13 sütun bulunur. Sayısal ikili sütunları 0/1;
olarak bırakın; eğitim ve çıkarım arasında keyfî biçimde dizelere veya Boolean JSON değerlerine
dönüştürmeyin.

| Sütun | Anlamı / birimleri |
| --- | --- |
| `age` | Yaş, yıl cinsinden |
| `anaemia` | Kırmızı kan hücrelerinde veya hemoglobinde azalma; 0 olarak kodlanır/1 |
| `creatinine_phosphokinase` | CPK enzim düzeyi, mcg/Kaynak açıklamasında L |
| `diabetes` | Diyabet göstergesi, 0/1 |
| `ejection_fraction` | Her kasılmada kalpten çıkan kanın yüzdesi |
| `high_blood_pressure` | Hipertansiyon göstergesi, 0/1 |
| `platelets` | Trombositler, kilotrombosit/Kaynak açıklamasında mL |
| `serum_creatinine` | Serum kreatinini, mg/dL |
| `serum_sodium` | Serum sodyumu, mEq/L |
| `sex` | Kaynağın ikili cinsiyet kodlaması; kapsamlı bir toplumsal cinsiyet tanımı çıkarsamayın |
| `smoking` | Sigara kullanımı göstergesi, 0/1 |
| `time` | Gün cinsinden takip süresi; başlangıç tahmin değişkenlerinden çıkarın |
| `DEATH_EVENT` | Takip süresi içinde ölüm, 0/1; hedef, hiçbir zaman girdi özelliği değil |

Şu kaynağı kullanın: [UCI veri kümesi](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([ZIP dosyasını indirin](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Şu [Kaggle yansısı](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
yalnızca CSV aşağıdaki sağlama toplamıyla eşleşiyorsa alternatif bir kaynaktır.
Şu atıf bilgisini [CC BY 4.0 atıf bilgisi](https://creativecommons.org/licenses/by/4.0/)
koruyun ve kaynağı belirtin: Chicco ve Jurman (2020), *Makine öğrenmesi,
kalp yetmezliği olan hastaların sağkalımını yalnızca serum kreatinini ve ejeksiyon
fraksiyonundan tahmin edebilir*. Orijinal klinik kohort, bağlantılı
veri kümesi belgelerinde açıklanmıştır. Makalenin başlığı klinik bir onay değildir.

Kontrol edilen kaynakta **299 satır, hedefte 203 sıfır ve 96 bir**. bulunuyor. CSV'nin
SHA-256 değeri:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Şu kaynağı kullanın: [Ders 19'daki yerel hazırlık talimatları](../19-Azure/README.md#acquire-and-prepare-the-data)
tam 239 satırlık eğitim ve/60 satırlık test bölmesini elde etmek için. Bu küçük yerel
yardımcıyı çalıştırmak, bu az kodlu ders için isteğe bağlı bir hazırlıktır; Azure SDK eğitimi değildir.
Tamamen arayüz üzerinden ilerlemeyi tercih eden öğrencilere eğitmen, hazırlanmış klasörleri ve bildirimi
sağlayabilir. Doğrulanmamış bir veri kümesini sessizce
başka bir veri kümesiyle değiştirmeyin.

Yalnızca şu `artifacts/train` klasörü yükleyin. Klasörde `records.csv`bulunur; 11
başlangıç tahmin değişkeni ve `DEATH_EVENT`ile bir `MLTable` dosyası. `MLTable` küçük bir
okuma talimatları metin dosyasıdır: CSV dosyasının adını, ayırıcısını,
kodlamasını, başlıklarını ve şu sütunun tamsayı türünü belirtir: `DEATH_EVENT`. CSV metni sütun türlerini içermez.
Açık bir tamsayı dönüşümü yapılmazsa Studio, her değer 0 veya 1 olsa bile
etiketleri ondalık olarak algılayıp sınıflandırma için reddedebilir.
Studio'nun **Table (mltable)** iş akışı bu dosyanın verilerle birlikte bulunmasını gerektirir;
yalnızca CSV'yi yüklemek yeterli değildir.

Bu klasörde yalnızca bu iki dosyanın bulunduğunu ve `time` dosyasının CSV'den
çıkarıldığını kontrol edin. Şu dosyaları `artifacts/test/records.csv` ve `request.json` yerel
son değerlendirme için saklayın. Test kümesinde 19 pozitif örnek bulunur. Eğitim ve test satırlarını karıştıracak olan tüm
artifacts klasörünü yüklemeyin.

## 2. Studio'da küçük bir deney yapılandırın

Studio'ya girmeden önce mevcut bir çalışma alanı, abonelik,/kaynak
grubu, bölge, yönetici tarafından onaylanmış izinler, CPU kotası, parasal bütçe
ve temizlik sorumlusu üzerinde anlaşın. Bir izin hatasını aşmak için çalışma alanı oluşturmayın veya geniş kapsamlı Sahip rolü
istemeyin. Bir abonelik teklifi ya da kredi, bu deneyin ücretsiz olacağını
garanti etmez.

Oturum açın: [Azure Machine Learning Studio](https://ml.azure.com) yalnızca
onay aldıktan sonra. Şu [resmî kodsuz öğreticide](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
iş oluşturma ekranları açıklanıyor, ancak **farklı bir veri kümesi**. kullanılıyor. Bu sayfadaki dağıtım örneklerinin
bazıları hâlâ ACI'yi açıklıyor:/kimlik doğrulaması devre dışı bırakılmış
sunum; **bu ayarları burada kullanmayın**. İsteğe bağlı dağıtımımız bunun yerine
güncel yönetilen MLflow uç noktası kılavuzunu izliyor.

Etkileşimli oturum açmak için tam özellikli bir tarayıcı kullanın ve Windows Hello,
güvenlik anahtarı veya çok faktörlü kimlik doğrulama istemlerini orada tamamlayın. Şu bölümleri kontrol edin: **Profil** ve **Dizin
Değiştir** Böylece tarayıcıda onaylı hesap, dizin ve abonelik kullanılır.
Azure CLI kimlik doğrulaması ayrıdır: çalışan bir CLI oturumu, Studio'nun
hangi hesabı kullandığını doğrulamaz.

1. Onaylı çalışma alanını seçin. Şuraya gidin: **Yazma → Otomatik ML → Yeni
   Otomatik ML işi**. Kontrol edilen sihirbaz, ayarları şu başlıklar altında gruplandırıyor: **Eğitim
   yöntemi**, **Temel ayarlar**, **Görev türü ve veriler**, **Görev ayarları**,
   **İşlem** ve **Gözden geçir**. Yöntem seçmeniz istenirse otomatik eğitimi seçin.
2. Şu bölümde: **Temel ayarlar**, şu örnekteki gibi bir deney adı girin: `heart-failure-education`
   ve kaydedeceğiniz benzersiz bir iş adı verin.
3. Şu bölümde: **Görev türü ve veriler**, şunu seçin: **Sınıflandırma**. Yeni bir varlık için
   şunu seçin: **Oluştur** ve adını şu şekilde belirleyin: `heart-failure-baseline-studio`. Bu ad
   zaten kullanılıyorsa iş sihirbazını açık bırakın ve başka bir tarayıcı sekmesinde çalışma alanının **Veriler**
   listesini açın. Mevcut varlığı seçip
   **Yeni sürüm** seçeneğini kullanın; aynı adla yinelenen bir varlık oluşturmayın. Her iki iş akışında da tür olarak
   **Table (mltable)** seçin ve ardından **Yerel dosyalardan**.
4. seçeneğini belirleyin. Onaylı veri deposunu seçin, ardından **Klasör yükle** seçeneğini kullanarak yalnızca
   `artifacts/train`dosyasını seçin. Dosyanın `MLTable` şu dosyaya başvurması gerekir: `./records.csv` ; ayrıca virgül
   ayırıcı, UTF-8 kodlaması, ilk satırda başlıklar ve şu sütun için tamsayı dönüşümü kullanılmalıdır:
   `DEATH_EVENT`hazırlık yardımcısı bu ayarları yazar. Her iki
   dosyanın yüklemesinin tamamlandığını ve
   **Varsa üzerine yaz** seçeneğinin işaretli olmadığını doğrulayın. Bu iş akışında ayrı bir CSV biçimi ekranı yerine `MLTable`
   okuma talimatları kullanılır.
5. Varlığı gözden geçirip oluşturun. Yeni bir varlık sürüm `1`ile başlar; bir düzeltme yeni
   bir sürüm oluşturur. Türünü, kimliğini ve sürümünü kaydedin. İş sihirbazına dönün,
   Veriler listesini **Yenile** ve varlığı açıkça yeniden seçin:
   yalnızca yenilemek, önceki seçimin korunmasına neden olabilir. Daha önceki bir sürümün dayandığı dosyaların üzerine yazmayın.
   Farklı ad kullanmak, bu varlığın Ders 19'daki MLTable ile karıştırılmasını önler.
   `heart-failure-baseline-train:1` Kaynak dosyanın 239 satır ve 12 sayısal sütun içerdiğini, iki hedef sınıfının da bulunduğunu ve
   şu sütunun yer almadığını kontrol edin: `time`; ayrıca
   eğitimden önce Studio'nun okuduğu sütunları inceleyin.
6. Hedef olarak `DEATH_EVENT` seçin ve Studio'nun türü tamsayı olarak bildirdiğini,
   şu şekilde değil: **Ondalık**. Birincil ölçüt olarak **AUCWeighted** seçin
   (SDK'deki yazımı: `AUC_weighted`). Şunu seçin: **K katlı çapraz doğrulama** ve şunu ayarlayın:
   **Çapraz doğrulama sayısı** şu değere: **3**. Veri seçimini değiştirmek bu alanı
   sıfırlayabilir; bu yüzden göndermeden önce yeniden kontrol edin. Şunu **Test verileri** olarak
   **Yok**; bırakın; model seçimi için ayrılmış test dosyasını kullanmayın.
7. Şunu açın: **Ek yapılandırma ayarlarını görüntüle**. Seçimini kaldırın: **En iyi modeli açıkla
   model** ve **Ensemble yığınlamayı etkinleştir**. Şunu kapatın: **Desteklenen tüm modelleri kullan
   ardından**, altından şunları seçin: **LogisticRegression** ve **RandomForest** şu bölümde:
   **İzin verilen modeller**. İsteğe bağlı **Pozitif sınıf etiketi** alanını boş bırakıp
   otomatik seçime izin verin. Bu bir model ayarıdır, oturum açma alanı değil: parola yöneticisi önerilerini kapatın ve otomatik doldurulmuş hesap bilgilerini kaldırın.
   Kaydedin. Arayüzünüz bunun yerine bir engelleme listesi sunuyorsa eşdeğer listeyi kaydedin.
   Bu ayarları kaydedin. Arayüzünüz bunun yerine bir engelleme listesi sunuyorsa eşdeğer listeyi kaydedin.
   bu seçeneği sunuyorsa.
8. Şunu genişletin: **Sınırlar**. Şunu ayarlayın: **En fazla deneme** değerini **3**, **Eşzamanlı en fazla deneme**
   değerini **1**, **En fazla düğüm** değerini **1**, **Deney zaman aşımı (dakika)** değerine **20**
   ve **Yineleme zaman aşımı (dakika)** değerine ayarlayın. **15**. Kontrol edilen Studio arayüzü
   15 dakikadan kısa yineleme zaman aşımlarını reddediyor; SDK örneğindeki beş dakikalık sınırı
   bu alana kopyalamayın. Devam etmeden önce satır içi doğrulama iletilerini
   kontrol edin.
9. Onaylı bir CPU **işlem kümesi**, seçin; en az **0**, ve en fazla **1** düğüm sayısını belirleyin;
   ardından **120 saniye** boşta kalma süresiyle ölçeği küçültün. Sürekli çalışan bir işlem örneği veya gözden geçirilmemiş sunucusuz varsayılanlar
   kullanmayın. Gerçek SKU'yu ancak belleği, fiyatı, bölgesel kapasiteyi ve kotayı kontrol ettikten sonra seçin.
   SKU'yu yalnızca bellek, fiyat, bölgesel kapasite ve kotayı kontrol ettikten sonra seçin.
10. Göndermeden önce tüm ayarları gözden geçirin: **Eğitim işini gönder**. Mevcut arayüz
    sınırları ifade edemiyorsa gönderimden önce durun ve sınırsız varsayılanları kabul etmek yerine Ders 19'daki açık SDK v2
    yapılandırmasını kullanın.

Kontrol edilen Studio arayüzünde bir yığınlama anahtarı bulunuyor, ancak ayrı bir oylama
anahtarı yok. Her iki yöntem de eğitilmiş modelleri birleştirir; yalnızca yığınlamayı devre dışı bırakmak,
oylamanın da devre dışı olduğunu kanıtlamaz. Oylama topluluğu işi,
arama denemelerinden sonra ek işlem yapabilir. Ders 19'daki SDK profili her iki yöntemi de açıkça devre dışı bırakır ve
beş dakikalık deneme zaman aşımları kullanır. İki yapılandırmayı aynı kabul etmek yerine onaylı
bütçenize uygun profili seçin.

İşi ve maliyeti izleyin. Duvar saati süresi 30 dakikaya ulaştığında, tamamlanmamış
çalıştırmayı Studio'da iptal edin, iptalin gerçekleştiğini doğrulayın ve ardından kaynakları temizleyin. Arama zaman aşımları kesin bir
harcama sınırı değildir: kaynak sağlama, açıklamalar ve diğer işlemler süreyi
ve maliyeti artırabilir. Küçük bir bütçe, başarılı bir model elde edilemeden tükenebilir.

## 3. Yalnızca sıralama tablosunu değil, sonucu inceleyin

Üst iş **Tamamlandı**, durumuna ulaştıktan sonra şunu açın: **Modeller + alt işler** ve şu öğeyi inceleyin:
seçilen denemenin **Ölçümler**. Üst ve alt iş kimliklerini, eğitim
verisi sürümünü, çözümlenen ortam sürümünü, ölçütü ve doğrulama yöntemini kaydedin.
AUC'nin yanı sıra karışıklık matrisini ve sınıfa özgü duyarlılığı da inceleyin.

“En iyi”, bu ölçüte göre denenenler arasındaki en iyi demektir; mümkün olan en iyi,
tarafsız veya klinik açıdan geçerli olduğu anlamına gelmez. Özellik açıklamaları, eğitilmiş modelin
davranışını tanımlar; nedensel ilişkileri değil. Açıklama oluşturma isteğe bağlıdır ve
ayrı bir bütçe gerektiren iştir.

Seçilen alt işin **Çıktılar + günlükler**, bölümünde MLflow model klasörünü bulun:
şunu içeren: `MLmodel`, imzasını, `conda.yaml`, `python_env.yaml`,
`requirements.txt` ve kaydedilmiş modeli. Özellik adlarının yanı sıra
çalışma zamanı meta verilerini de okuyun; eğitim çalışma zamanı yerel Python
ortamınızdan ayrıdır.

Alt iş araç çubuğunda şunu açın: **Diğer komutlar → Modeli kaydet**. Bu klasörü içeren adlandırılmış
çıktıyı seçin, **MLflow** türünü onaylayın ve model
adıyla sürümünü girin. Şunu seçmeden önce gözden geçirin: **Kaydet**. Başarı bağlantısını izleyin ve
modelin türünün, sürümünün ve **Oluşturan iş** bağlantısının seçilen alt işle eşleştiğini kontrol edin.
Yapıtlarda eksik varsa, başka bir model seçmek yerine işi araştırın.
rastgele pickle&#46; Şununla karşılaştırın
[resmî kayıt kılavuzunu](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4&#46; İsteğe bağlı HTTPS dağıtımı ve temizleme

Web hizmetini çalışır durumda bırakmadan eğitim dersini tamamlayabilirsiniz&#46;
Dağıtım isteğe bağlıdır ve ayrı bir kota/izinleri/bütçe kontrolü vardır&#46;
Yönetilen çevrimiçi örnekler, istek gelmediğinde de ücretlendirilir&#46;

Çıkarımı denemek için **Uç noktalar → Gerçek zamanlı uç noktalar → Oluştur** seçeneğini kullanın ve
kayıtlı MLflow modelini seçin&#46; Hemen **Diğer seçenekler&#39;i** seçin
ve hızlı dağıtım panelini hemen göndermeyin&#58; varsayılan olarak üç örnek işaretliydi&#46;
bölümünde **Uç Nokta**, benzersiz bir ad seçin, **Yönetilen** işlemeyi ve **Microsoft Entra
belirteç tabanlı (Azure AD)** kimlik doğrulamasını (`aad_token`)seçin&#46; Oturum açmış
kimliğin puanlama iznine sahip olduğunu doğrulayın&#46; Dağıtım ve işlem ayarlarını,
göndermeden önce tam olarak bir onaylı sunum örneği bulunduğunu da doğrulayarak inceleyin&#46;

MLflow kod gerektirmeyen dağıtımı, modelden bir puanlama ortamı oluşturabilir&#46;
Derlemeye izin vermeden önce bağımlılıklarını ve kuruluşunuzun onaylı paket kaynaklarını
inceleyin&#46; Bunun yerine Ders 19, çözülmüş ve Microsoft tarafından düzenlenmiş açık bir puanlama bağdaştırıcısına sahip
bir ortam sağlar ve indirilen model yapılarını
doğrular&#46;

Gelişmiş sihirbazın **Kod &#43; ortam** adımında bir **Ortamı özelleştir
ve puanlama betiği** anahtarı bulunur&#46; Bu açık yolu kullanmak için
[Ders 19&#39;un puanlama bağdaştırıcısını](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) ve model için kaydedilmiş tam düzenlenmiş
ortam sürümünü seçin&#46; Seçicideki en yeni sürümü onun yerine kullanmayın&#46; Kontrol edilen arayüzde
şu sürüm `ai-ml-automl:65` listelenmişti, ancak
modelin çözümlenmiş sürümüne göre filtreleme `41` sonuç vermedi&#46; Sürümlü
kayıt defteri sayfası ve SDK başvurusu hâlâ kullanılabiliyordu&#46; Sihirbazda gerekli
sürüm veya kimlik doğrulama ayarları yoksa,
**Dağıt** seçeneğine basmadan önce durun ve onay alarak Ders 19&#39;daki açık SDK yapılandırmasını kullanın;
kimlik doğrulamayı devre dışı bırakmayın veya incelenmemiş bir ortam derlemeyin&#46;

Dağıtımın Studio üzerinden mi yoksa SDK ile mi oluşturulduğunu kaydedin&#46; Ardından
gerçek sunum ortamını ve model imzasını 11 özellikli istekle karşılaştırın&#46; Dağıtımın
durumunun **Başarılı**; olmasını bekleyin&#46; Kontrol edilen arayüzde dağıtım hâlâ oluşturulurken
şu seçenek görünmüyordu&#58; **Test Et** Dağıtımı açın **Test Et&#39;i**,
seçin, hedeflenen dağıtımı açıkça belirtin ve hazırladığınız isteği yapıştırın&#46; `request.json`.
Bu daha kısa örnek, tek satırla aynı yapıyı gösterir&#58;

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

Yukarıdaki satır sentetiktir ve yalnızca biçimi gösterir&#46; Hedefi
veya takip süresini isteğe asla eklemeyin&#46; Bu `input_data` zarf, MLflow
kodsuz sunumuyla ve Ders 19&#39;un bağdaştırıcısıyla eşleşir; diğer özel betikler farklı bir biçim gerektirebilir&#46;
Şunları doğrulayın&#58;
uç nokta URI&#39;si **HTTPS**, ile başlıyor, TLS doğrulaması açık ve asla
kimlik bilgilerini kaydedilmiş bir not defterine yapıştırmıyorsunuz&#46;

Seçin&#58; **Test Et** ve gerçek yanıtı inceleyin&#46; Panel
**Network Error**, bildirirse, bu iletiyi tahmin olarak saymayın ve onu ortadan kaldırmak için
kimlik doğrulamayı, TLS&#39;yi veya tarayıcı korumalarını değiştirmeyin&#46; Tarayıcı hatasını, yetkili SDK
HTTPS kontrollerinden ayrı olarak kaydedin&#46; Doğrulama sırasında/tek satırlık bir istek, ayrılmış test kümesinden alınarak kimliği doğrulanmış
HTTPS üzerinden başarıyla gönderildi, ancak aynı istek Studio&#39;da
Failed to test model&#58; Network Error
**olarak görüntülendi&#46;**.

Her satır için bir sınıf etiketi bekleyin; bir `[true, false]` dizi garanti edilmez&#46; Sıfır
değeri, eğitilmiş modelin “takip sırasında kaydedilmiş ölüm yok” sınıfını seçtiği anlamına gelir;
kişinin güvende olduğunu veya kalp krizi geçirmeyeceğini kanıtlamaz&#46; Doğruluk, duyarlılık ve çoğunluk sınıfı
temel çizgisini raporlamak için ayrılmış gerçek etiketleri bir kez kullanın&#46;
Son test kümesine göre ayarlama yapmak yerine belirsizliği belgeleyin&#46;

Test ettikten sonra veya dağıtım başarısız olursa, yalnızca bu alıştırmaya ait **uç noktayı**
ve dağıtımları silin&#46; Tamamlanmamış işleri iptal edin, özel eğitim kümesini silin
ve durdurun;/ayrıca oluşturulmuş işlem örneklerini de silin&#46; Bu
adların artık bulunmadığını ve çalışan düğüm olmadığını doğrulayın&#46; Temizleme kaydını saklayın&#46; Yüklenen
veriler, model varlıkları, depolama, kayıt defteri görüntüleri ve günlükler ücretlendirilmeye devam edebilir;
varlıkları arşivlemek, verilerini silmek değildir&#46; Tüm kaynak grubunu silmek için
tüm kaynakların bu alıştırmaya ait olduğunun ayrıca onaylanması gerekir&#46;
Azure ML&#39;nin geçici silme saklama süresi, kaldırılan bir çalışma alanı adını ayırabilir; sahibi olduğunuzu doğrulamadığınız bir çalışma alanını kurtarmak veya kalıcı olarak silmek yerine
yeni, geçici bir alıştırma için yeni bir ad kullanın&#46;
doğrulamış olmadığınız bir çalışma alanını&#46;

## Hepsini Bir Araya Getirme

Studio ve SDK v2, veri varlığı
sihirbazları farklı olsa bile aynı ML kararlarını ifade eder&#46; Orijinal veri karmasını, hazırlanmış bölme bildirimini ve tam
varlık kimliklerini,/sürümlerini, iş/ortamını,/model kimliklerini, değerlendirmeyi ve temizlemeyi birlikte tutun&#46;

11 Aralık 2026&#39;da, tarayıcı üzerinden yapılan uçtan uca uygulamada hazırlanmış eğitim
verileri yüklendi, düzeltilmiş bir tamsayı hedefli varlık sürümü oluşturuldu ve sınırlandırılmış tek bir
Studio işi gönderildi&#46; İş yaklaşık 12 dakikada tamamlandı&#46; Liderlik tablosunda iki
RandomForest denemesi ve çapraz doğrulama kullanan, kazanan bir VotingEnsemble
vardı; ağırlıklı AUC değeri **0.7644**. 0&#46;7644&#39;tü&#46; Kazananın ölçümleri, MLflow dosyaları ve çalışma zamanı meta verileri
Studio üzerinden kaydedilmeden önce incelendi&#46;

Ham karmaşıklık matrisi, üç doğrulama katını bir araya getirdi&#46; Satırlar gerçek
etiketleri, sütunlar ise tahmin edilen etiketleri gösterir&#58;

| Gerçek sınıf | Tahmin 0 | Tahmin 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

1&#46; sınıf için **duyarlılık,** gerçek pozitiflerin ne kadarının bulunduğunu gösteren orandır&#58;
`38 / (39 + 38)`; yani **49.35%**. Bu, modeli yalnızca AUC&#39;ye göre
değerlendirmemek için yararlı bir uyarıdır&#46; Bu sayılar, bekletilen 60 satırlık test kümesini değil, eğitim çapraz doğrulama satırlarını tanımlar&#46;
Birleştirilmiş sayılardan hesaplanan oranlar, Studio&#39;nun kat başına ölçüm ortalamalarından da
farklı olabilir&#46;

Uç nokta sihirbazı ayrıca incelendi&#58; Entra kimlik doğrulaması ve özel bir
puanlama betiği kullanılabiliyordu, ancak tam düzenlenmiş çalışma zamanı listelenmiyordu&#46;
Onaylı SDK yedek seçeneği, Studio&#39;da kayıtlı modeli dersin
bağdaştırıcısı ve tam çalışma zamanıyla dağıttı&#46; Hem SDK çağrısı hem de kimliği doğrulanmış HTTPS,
bekletilen 60 test örneği için aynı tahminleri döndürdü&#46; Eksik sütun içeren ve fazla büyük tamsayı içeren istekler
tahmin olarak sayılmadı; HTTP 424 ve model durumu 400 ile reddedildi&#46;

Dokunulmamış bu bekletilmiş kümede doğruluk **71.67%**, %71&#46;67, **68.33%**
çoğunluk sınıfı temel çizgisi ise %68&#46;33&#39;tü&#46; Ölüm sınıfı duyarlılığı **26.32%** (19 vakanın 5&#39;iydi;);
ölüm olmayan sınıfın duyarlılığıysa **92.68%** (41 vakanın 38&#39;iydi)&#46; Bunlar yukarıdaki çapraz doğrulama sonuçlarından farklı satırlar ve
ölçümlerdir&#46; Yalnızca sınıf etiketleri toplandığından, bekletilen küme için AUC hesaplanmadı&#46;
bekletilen küme için AUC hesaplanmadı&#46;

Dağıtımdan sonra yerel Test sekmesi incelendi&#46; Kullanıcının başlattığı bir istek
şu hatayı **görüntüledi&#58;**, bu nedenle başarılı hizmet kontrollerine rağmen tarayıcıdan çıkarım
doğrulanmamış durumda&#46; Bu, yalnızca arayüz üzerinden dağıtım yapıldığı veya uçtan uca arayüz başarısı elde edildiği iddiası değildir&#46; Farklı
SDK ile eğitilmiş modelin sonuçları için Ders 19&#39;a bakın&#46; Kendi kotanızın, izinlerinizin, ortam
uyumluluğunun, dağıtımın, maliyetin ve temizlemenin de doğrulanması gerekir; önceki bir kontrol
garanti veya klinik doğrulama değildir&#46;
garanti veya klinik doğrulama değildir&#46;

## Alıştırma Zamanı

ödevi [tamamlayın&#46; Bulut erişimi yoksa](assignment.md)canlı adımları açıkça engellenmiş olarak işaretleyerek bir veri sözleşmesi ve açıklamalı yapılandırma planı gönderin;
ekran görüntüsü veya ölçüm uydurmayın&#46;
ekran görüntüsü veya ölçüm uydurmayın&#46;

Klasik makine öğrenimi hakkında daha fazla bilgi için Microsoft&#39;un
[Yeni Başlayanlar İçin Makine Öğrenimi sınıflandırma müfredatına](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
bakın&#46; Bu müfredat, bu dersin platformunu değiştirmeden değerlendirme kavramlarını tamamlar&#46;

Ayrı ve isteğe bağlı bir konu olarak Microsoft&#39;un
[Yeni Başlayanlar İçin Üretken Yapay Zekâ](https://github.com/microsoft/generative-ai-for-beginners).
içeriğini inceleyin&#46; Üretken yapay zekâ uygulaması dersleri, bu klasik Azure ML Studio deneyinin yerini almaz
ve ödeve yeni gereksinimler eklemez&#46;

## Çözümün Uygulamalı İncelemesi

Yapılandırmanızı, tablodaki ayarlarla ve sınırlandırılmış iş ayarlarıyla
[Ders 19&#39;da](../19-Azure/README.md)karşılaştırın&#46; Başvuru materyalinde yerel istek kontrolleri
ve isteğe bağlı, korumalı bir Azure iş akışı bulunur&#46; Kazanan algoritmanın veya
tahminin farklı olması tek başına hata değildir&#46;

Bunun yerine hedefin ve/özelliklerin doğru olduğunu, test kümesinin ayrıldığını,
ölçümlerin sonlu olduğunu, veri soyunun kaydedildiğini ve temizlemenin doğrulandığını kontrol edin&#46; Eksik kota
veya başarısız eğitim çalıştırması dürüstçe belgelenmelidir&#46;

## Bilgi Kontrolü

1. Takip ölçümü, temel çizgi tahmininden neden çıkarılmalıdır?
2. Yüksek bir doğrulama AUC&#39;si klinik yararlılığı neden göstermez?

## Bölüm Özeti

Veri kümesine ilişkin kararları Studio&#39;nun AutoML iş akışına bağladınız ve küçük bir eğitim deneyini
operasyonel bir sistemden ayırt etmeyi öğrendiniz&#46; Bir sonraki derste
aynı kararları desteklenen SDK v2&#39;yi kullanarak ifade edeceksiniz&#46;

[Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Gözden Geçirme ve Kendi Kendine Çalışma

11 Aralık 2026&#39;da gözden geçirilen kaynaklar&#58;

- [AutoML&#39;yi yapılandırma](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Yönetilen MLflow uç noktaları ve girdi biçimi](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Çevrimiçi uç noktaların kimliğini doğrulama](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI veri kümesi ve atıf bilgileri](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Depodaki eski ekran görüntüleri tarihsel örneklerdir; güncel arayüz davranışına kanıt oluşturmaz&#46;
Azure Container Instances&#39;ın kullanımdan kaldırıldığı ima edilmemektedir;
bu kursta artık kimliği doğrulanmış yönetilen uç noktalar tercih edilmektedir&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->