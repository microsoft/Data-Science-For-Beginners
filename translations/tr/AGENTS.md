# AGENTS.md

## Projeye Genel Bakış

Data Science for Beginners, Microsoft Azure Cloud Advocates tarafından oluşturulmuş, 10 haftalık ve 20 dersten oluşan kapsamlı bir müfredattır. Depo; Jupyter not defterleri, etkileşimli sınavlar ve uygulamalı ödevler içeren proje tabanlı derslerle temel veri bilimi kavramlarını öğreten bir öğrenme kaynağıdır.

Öğrenen yolculuğu için [study_guide.md](study_guide.md) belgesini, desteklenen ortamlar için
[INSTALLATION.md](INSTALLATION.md) belgesini, kabul denetimleri için
[VALIDATION.md](VALIDATION.md) belgesini ve İngilizce yenileme geçmişi için
[CHANGELOG.md](CHANGELOG.md) belgesini kullanın.

**Temel Teknolojiler:**

- **Jupyter Notebooks**: Python 3 kullanan başlıca öğrenme ortamı
- **Python Kütüphaneleri**: Veri analizi ve görselleştirme için pandas, numpy, matplotlib
- **Vue.js 3 ve Vite**: Sınav uygulaması (quiz-app klasörü)
- **Docsify**: Yerel dokümantasyon barındırma; CDN varlıkları için yine de ağ erişimi gerekir
- **Node.js/npm**: JavaScript bileşenleri için paket yönetimi
- **Markdown**: Tüm ders içeriği ve dokümantasyon
- **R ve SQL**: Ayrı R örnekleri ve yerel ilişkisel veri alıştırmaları
- **Azure Machine Learning SDK v2**: Klasik tablo verisi makine öğrenimi; ayrı bir Python ortamı ve canlı hizmet doğrulaması gerekir

**Mimari:**

- Kapsamlı çevirilere sahip çok dilli eğitim deposu
- Ders modülleri halinde yapılandırılmıştır (1-Introduction'dan 6-Data-Science-In-Wild'e kadar)
- Her derste README, not defterleri, ödevler ve sınavlar bulunur
- Ders öncesi değerlendirmeler için bağımsız Vue.js sınav uygulaması/ders sonrası değerlendirmeler
- Belgelenen kurulumdan sonra GitHub Codespaces kullanılabilir; depoda Dev Container yapılandırması yoktur

## Kapsam ve Güvenlik

İngilizce müfredat üzerinde çalışırken, oluşturulmuş çevirileri değil kaynak içerikleri değiştirin
çevirileri. `scripts/english-manifest.json` kaynak envanterini tanımlar.
İstisna olarak `quiz-app/src/assets/translations/en` şunu içerir:
çeviri dizini hariç tutma kuralına.

- Diğer tüm çeviri ağaçlarını, yerelleştirilmiş not defterlerini ve oluşturulmuş
  kök belgelerdeki CO-OP TRANSLATOR bloklarını koruyun.
- 20 dersin sırasını, sınav tanımlayıcılarını ve bilerek bırakılmış öğrenci TODO'larını koruyun.
  Testi yeşil yapmak için bir alıştırmayı tamamlanmış çözüme dönüştürmeyin.
- 18-19. derslerde klasik Azure Machine Learning'i kullanmaya devam edin. İlgili Foundry veya
  üretken yapay zekâ müfredatları, alternatif platformlar değil isteğe bağlı eklerdir.
- Kimlik bilgilerini, hesaba özgü kurulumu, test tarafından oluşturulan veri kümelerini,
  model indirmelerini ve çalıştırılmış not defteri çıktılarını commit'lere eklemeyin.
- Yalnızca açıkça izin verilmiş Azure kaynaklarını kullanın. Canlı testten önce hesabı,
  aboneliği, bölgeyi ve kaynak sahipliğini seçin; testi geçirmek için
  kimlik doğrulamayı, ilkeleri veya paylaşılan kaynak ayarlarını gevşetmeyin.

## Kurulum Komutları

### Depo Kurulumu

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Python Ortamı Kurulumu

Yerel eğitim profili Python 3.12 ve 3.13'ü destekler. CI ayrıca
tam CPython 3.13.5 temel sürümünü denetler; bu, eski bir tekrarlanabilirlik hedefidir, daha yeni güvenlik yamalarından
kaçınma önerisi değildir. Yerel ve Azure ML bağımlılık profillerini
birbirine karıştırmayın.

PowerShell'de etkinleştirme ilkesini değiştirmeden bir ortam kullanılabilir:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Diğer kabuklarda etkinleştirme yönergelerini izleyin. `INSTALLATION.md`.
Aşağıdaki komutlar amaçlanan ortamın etkin olduğunu varsayar; aksi takdirde ortamın
tam yorumlayıcı yolunu kullanın. Şunu `requirements.in` doğrudan bağımlılık belirtimi,
şunu ise `requirements.txt` çözümlenmiş profil olarak değerlendirin. Bağımlılık
değişikliklerini test edin; sabitlenmiş sürümleri sınırlandırılmamış `latest` kurulumlarla değiştirmeyin.

### Sınav Uygulamasını Kurma

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

Projenin `engines` alanındaki koşulu karşılayan bir Node.js sürümü kullanın. Vite
geliştirme URL'si genellikle `http://localhost:5173`olur; bağlantı noktası kullanımda ise sunucunun yazdırdığı adresi
kullanın.

### Docsify Dokümantasyon Sunucusu

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Görselleştirme Projeleri Kurulumu

Anlamlı görselleştirmeler gibi projeler için (13. ders):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

13. derste mevcut grafik bileşeni için bilerek Vue'nun uyumluluk derlemesi kullanılır.
Şunları `vue` ve `@vue/compat` sürümlerini eşleştirin ve bağımlılık ya da bileşen değişikliklerinden sonra grafik davranışı
testlerini çalıştırın.

## Geliştirme İş Akışı

### Jupyter Notebooks ile Çalışma

1. Depo kök dizininde Jupyter'ı başlatın: `jupyter notebook`
2. İstediğiniz ders klasörüne gidin
3. Alıştırmalar üzerinde çalışmak için `.ipynb` dosyalarını açın
4. Not defterinde belirtilen çalışma dizinini ve destekleyici veri yollarını izleyin
5. Çoğu not defteri pandas, numpy ve matplotlib kullanır; bunların yüklü olduğundan emin olun

### Ders Yapısı

Her derste genellikle şunlar bulunur:

- `README.md` - Kuram ve örnekleri içeren ana ders içeriği
- `notebook.ipynb` - Uygulamalı Jupyter not defteri alıştırmaları
- `assignment.ipynb` veya `assignment.md` - Alıştırma ödevleri
- `solution/` klasörü - Çözüm not defterleri ve kod
- `images/` klasörü - Destekleyici görsel materyaller

### Sınav Uygulaması Geliştirme

- Geliştirme sırasında Vite'ın anlık yeniden yükleme özelliğini kullanan Vue.js 3 uygulaması
- Sınavlar şurada saklanır: `quiz-app/src/assets/translations/`
- Her dilin kendi çeviri klasörü vardır (en, fr, es vb.)
- Sınav numaralandırması 0'dan başlar ve 39'a kadar gider (Toplam 40 sınav)

### Çeviri Ekleme

- Çeviriler, depo kökündeki `translations/` klasörüne konur
- Her dilde İngilizceyle aynı yapıya sahip eksiksiz bir ders yapısı bulunur
- Depoda bulunan Co-op Translator yapılandırması şuradadır:
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, etkin bir iş akışı değildir.
  İçeriği yeniden oluşturmadan önce bakımcıların çeviri sürecini doğrulayın.
- Çeviri değişiklikleri ayrı bir iştir: ilgili dilin `AGENTS.md`
  dosyasını okuyun ve oluşturulmuş yapıyı koruyun. Bunları yalnızca İngilizceyi
  yenileme çalışmasına dahil etmeyin.

## Test Talimatları

### Sınav Uygulaması Testi

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### Not Defteri Testi

- Depo kök dizininden `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` komutunu çalıştırın; çıktı dizini checkout'un dışında olmalıdır
- İngilizce varlık envanterini `scripts/python-assets.json` güncel tutun
- Bilerek bırakılmış öğrenci TODO'larını ve dar kapsamlı, açıkça belirtilmiş eğitim istisnalarını koruyun
- Veri dosyalarına erişilebildiğini ve çıktıların doğru oluşturulduğunu doğrulayın
- Görselleştirmelerin düzgün görüntülendiğini denetleyin
- Giriş düzeyindeki örnekler ve çalıştırıcı korumaları için `python -m unittest discover -s scripts -p "test_*.py"` komutunu çalıştırın
- R, elektronik tablo, tarayıcı ve canlı Azure yollarını ayrı ayrı doğrulayın; bkz. `VALIDATION.md`
- Yerel not defteri çalıştırıcısı, ayrı profil varlıklarını çalıştırmak yerine engellenmiş olarak bildirir.
  Olağan yerel kapsamda başarılı olması, dersin tamamının geçtiği anlamına
  gelmez. Şunu yalnızca `--require-all` gerekli tüm profiller
  kullanılabilir olduğunda kullanın.

### Elektronik Tablo ve Veritabanı Testi

Yerel veritabanı ve elektronik tablo yardımcı regresyon testlerini depo
kök dizininden çalıştırın:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

İkinci komut LibreOffice Calc ve Poppler gerektirir. Geçici çalışma kitabı kopyalarını yeniden hesaplar
ve grafikleri oluşturur; eksik motorlar başarılı değil, engellenmiş olarak değerlendirilir.
İngilizce iş akışı bu denetimi tek bir Linux profilinde çalıştırır ve
kanıtlarını saklar. Excel kullanıcı arayüzü üzerinden inceleme ayrı bir denetimdir.

Cosmos doğrulaması isteğe bağlıdır ve yerel Python profilinden ayrıdır. Yardımcı
Azure hesabı sağlamaz. Önce seçilen kimliği ve
özel test hedefini doğrulayın, en az kapsamlı erişimi kullanın ve
açık bir temizleme sorumlusu belirleyin. Olağan çekme isteği işlerinde ücretli bulut testleri veya portalda oturum açma akışları
çalıştırmayın.

Çevrimdışı SDK işi hem ML hem de Cosmos profillerini yükleyip denetler, ardından
kimlik doğrulaması olmadan sözleşme ve yalıtım testlerini çalıştırır. Canlı ML sunumu
dersin puanlama bağdaştırıcısını, gözden geçirilmiş ve sürümlendirilmiş bir uzak ortamda kullanır;
yerel SDK profili bu sunum çalışma zamanı değildir. Gerçek geçerli ve
hatalı HTTP yanıtlarını, yalnızca istemci tarafı istisnalarını değil, temizleme öncesinde kaydedin.

### Dokümantasyon Testi

Depo kök dizininden:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Bu denetimler İngilizce envanterini kullanır, oluşturulmuş çeviri bloklarını korur
ve yerel hedeflerle bağlantı işaretçilerini denetler. Markdown denetimleri kök
`AGENTS.md`öğesini de kapsar. Her harici URL'nin veya barındırılan hizmetin kullanılabilir
olduğunu kanıtlamazlar. Büyük düzen veya içerik değişikliklerinden sonra
öğrenenin göreceği belgeyi işlenmiş biçimde inceleyin.

Gerçek web sitesi `npm run test:browser` sınav akışı için/yalnızca boş bir
tarayıcı sayfası kullanmayın. 13. dersin ayrı grafik tarayıcı testleri vardır. Uygun olduğunda,
kurulu ve desteklenen bir tarayıcı seçmek için `PUPPETEER_EXECUTABLE_PATH` veya
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` kullanın.
Korumalı alanını etkin bırakın ve yalnızca testin oluşturduğu işlemleri durdurun.

### Çekme İsteği Otomasyonu

`.github/workflows/english-curriculum-validation.yml` birincil
çalışma zamanı çapraz kabul iş akışıdır. `.github/workflows/curriculum-build-validation.yml`
ve `.github/workflows/codeql.yml` tamamlayıcı derleme/güvenlik denetimleri sağlar.
Pahalı denetimleri çoğaltmak yerine mümkün olduğunda mevcut işleri genişletin.

- Olağan çekme isteği denetimlerini tekrarlanabilir, ayrıcalıksız ve
  Azure kimlik bilgileri veya ücretli kaynak sağlama işlemleri olmadan yürütülebilir tutun.
- Üçüncü taraf eylemlerini deponun mevcut uygulamasına uygun biçimde sabitleyin.
  Çekme isteği kodunu ayrıcalıklı bir `pull_request_target`
  belirteçle çalıştırmayın.
- Kimlik bilgileri veya özel kurulum ayrıntıları içermeyen yararlı hata tanılamalarını yükleyin.
  Atlanan ya da engellenen bir çalışma zamanı başarılı sayılmaz.
- Davranış hatalarını düzeltirken doğrudan ilgili regresyon testleri ekleyin. Gerçekte test edilen
  revizyonu, ortamı ve komut sonucunu bildirin.

### Kod Kalitesi Denetimleri

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Kod Biçemi Yönergeleri

### Python (Jupyter Notebooks)

- Python kodu için PEP 8 biçem yönergelerini izleyin
- Analiz edilen veriyi açıklayan anlaşılır değişken adları kullanın
- Kod hücrelerinden önce açıklama içeren Markdown hücreleri ekleyin
- Kod hücrelerini tek bir kavram veya işleme odaklı tutun
- Veri işleme için pandas, görselleştirme için matplotlib kullanın
- Yaygın içe aktarma kalıbı:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Mevcut Vue.js 3 bileşen kalıplarını ve en iyi uygulamalarını izleyin
- ESLint yapılandırması şurada: `quiz-app/eslint.config.js`
- Vue tek dosyalı bileşenlerini kullanın (.vue dosyaları)
- Bileşen tabanlı mimariyi koruyun
- Değişiklikleri commit etmeden önce `npm run lint` komutunu çalıştırın

### Markdown Dokümantasyonu

- Açık bir başlık hiyerarşisi kullanın (# ## ### vb.)
- Dil belirteci içeren kod blokları ekleyin
- Görseller için alternatif metin ekleyin
- İlgili derslere ve kaynaklara bağlantı verin
- Okunabilirlik için satır uzunluklarını makul tutun
- Yeni teknik terimleri tanımlayın, örneğin neden önemli olduğunu açıklayın ve onu
  önceki kavramla ilişkilendirin. Kesin doğruluk veya sonuç vaat etmek yerine açık ve teşvik edici bir dil tercih edin.
  garantili doğruluk veya sonuçlar.
- Yeni öğrenme kılavuzlarında bölümleri listelerden ya da koddan önce tanıtın. Kod
  örneklerini küçük bir temelden başlayıp tek bir yeni fikir ve ardından yeniden kullanılabilir bir
  işlemle genişletin; çıktıyı ve olası hataları açıklayın.
- Yararlı başlık bağlantılarını koruyun. Sözde kodu ve tarihsel materyalleri
  açıkça etiketleyin; tablo satırlarını sütun tanımlarıyla hizalı tutun.
- Şunları güncelleyin: `study_guide.md` ve `CHANGELOG.md` değişiklik öğrenenin
  izlediği yolu veya desteklenen öğrenme deneyimini etkiliyorsa.

### Dosya Organizasyonu

- Ders içeriği numaralı klasörlerde bulunur (01-defining-data-science vb.)
- Çözümler özel `solution/` alt klasörlerde bulunur
- Çeviriler İngilizce yapısını `translations/` klasöründe yansıtır
- Veri dosyalarını `data/` veya derse özgü klasörlerde tutun

## Derleme ve Dağıtım

### Sınav Uygulamasını Dağıtma

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Azure Static Web Apps Dağıtımı

quiz-app, Azure Static Web Apps'e dağıtılabilir:

1. Azure Static Web App kaynağı oluşturun
2. GitHub deposuna bağlayın
3. Derleme ayarlarını yapılandırın:
   - Uygulama konumu: `quiz-app`
   - Çıktı konumu: `dist`
4. Barındırma iş akışını ayrıca yapılandırın ve dağıtılmış bir derin bağlantıyı doğrulayın

Doğrulama iş akışları üretim barındırmasını kendileri yapılandırmaz.
Şunu kullanın: `public/staticwebapp.config.json`; kullanımdan kaldırılmış `routes.json` desteklenen yapılandırma değildir.
Mevcut, izlenen `quiz-app/dist` bilinçli bir istisnadır
oluşturulmuş çıktı kuralına: son kaynak değişikliklerinden yeniden oluşturun; başka bir daldan karma değerli bir paketi asla kopyalamayın.
başka bir daldan karma değerli bir paketi asla kopyalamayın.

### Dokümantasyon Sitesi

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Bu depoda geliştirme kapsayıcısı yapılandırması yoktur
- Mevcut Codespaces ortamında `INSTALLATION.md` yönergelerini izleyin
- GitHub kullanıcı arayüzü aracılığıyla depoyu bir Codespace'te açın
- Sabitlenmiş Python ve JavaScript bağımlılıklarını açıkça yükleyin

## Çekme İsteği Yönergeleri

### Göndermeden Önce

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### PR Başlık Biçimi

- Açık ve açıklayıcı başlıklar kullanın
- Biçim: `[Component] Brief description`
- Örnekler:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Gerekli Denetimler

- Tüm kodların hatasız çalıştığından emin olun
- Başvuru not defterlerinin ve belirtilen alıştırma kurulum hücrelerinin çalıştığını doğrulayın;
  bilerek bırakılmış alıştırmaları ve dar kapsamlı, açıkça belirtilen eğitim istisnalarını koruyun
- Vue.js uygulamalarının başarıyla derlendiğini doğrulayın
- Dokümantasyon bağlantılarının çalıştığını denetleyin
- Değişiklik yapıldıysa sınav uygulamasını test edin
- İlgisiz/oluşturulmuş çevirilerin değişmeden kaldığını doğrulayın
- İlgili R, veritabanı, elektronik tablo, tarayıcı ve bulut denetimlerini ayrı ayrı çalıştırın;
  kullanılamayan denetimleri belgeleyin; başarılı bir yerel çalıştırmanın
  dersin tamamının çalıştığını kanıtladığını iddia etmeyin

### Katkıda Bulunma Yönergeleri

- Mevcut kod biçemini ve kalıplarını izleyin
- Karmaşık mantık için açıklayıcı yorumlar ekleyin
- İlgili dokümantasyonu güncelleyin
- Uygunsa değişiklikleri farklı ders modüllerinde test edin
- CONTRIBUTING.md dosyasını inceleyin

## Ek Notlar

### Kullanılan Yaygın Kütüphaneler

- **pandas**: Veri işleme ve analizi
- **numpy**: Sayısal hesaplama
- **matplotlib**: Veri görselleştirme ve grafik çizimi
- **seaborn**: İstatistiksel veri görselleştirme (bazı dersler)
- **scikit-learn**: Makine öğrenimi (ileri düzey dersler)

### Veri Dosyalarıyla Çalışma

- Şu konumda bulunan veri dosyaları: `data/` klasöründe veya derse özgü dizinlerde
- Çoğu not defteri, veri dosyalarının göreli yollarda bulunmasını bekler
- CSV dosyaları birincil veri biçimidir
- Bazı derslerde ilişkisel olmayan verilere yönelik örneklerde JSON kullanılır

### Çok Dilli Destek

- Depodaki Co-op Translator yönergeleriyle 40'tan fazla dil çevirisi
- Co-op Translator YAML dosyası bir şablondur/şu konumun altındaki referans
  `.github/PULL_REQUEST_TEMPLATE/`; bu dizinden çalıştırılmaz
- Çeviriler `translations/` dil kodlarının bulunduğu klasörde
- Kısa sınav çevirileri `quiz-app/src/assets/translations/`

### Geliştirme Ortamı Seçenekleri

1. **Yerel Geliştirme**: Python, Jupyter ve Node.js'i yerel olarak yükleyin
2. **GitHub Codespaces**: Açıkça belirtilen kurs kurulumuyla tarayıcıda barındırılan geliştirme ortamı
3. **Özel kapsayıcılar**: Katkıda bulunanlar tarafından yönetilen ortamlar; sağlanan bir Dev Container yapılandırması yoktur
4. **Diğer not defteri barındırma hizmetleri**: Kendi bağımlılık ve çalıştırma denetimlerini gerektiren isteğe bağlı ortamlar

### Ders İçeriği Yönergeleri

- Her ders bağımsızdır ancak önceki kavramların üzerine inşa edilir
- Ders öncesi kısa sınavlar önceki bilgileri ölçer
- Ders sonrası kısa sınavlar öğrenilenleri pekiştirir
- Ödevler uygulamalı çalışma olanağı sağlar
- Sketchnote'lar görsel özetler sunar

### Yaygın Sorunları Giderme

**Jupyter Çekirdeği Sorunları:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**npm Yükleme Hataları:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Not Defterlerinde İçe Aktarma Hataları:**

- Gerekli tüm kütüphanelerin yüklü olduğunu doğrulayın
- Yerel kurs profili için Python 3.12 veya 3.13 kullanın; Azure ML'in ayrı bir bağımlılık profili vardır
- Sanal ortamın etkinleştirildiğinden emin olun

**Docsify Yüklenmiyor:**

- Depo kök dizininden sunum yaptığınızı doğrulayın
- Şunun `index.html` mevcut olduğunu kontrol edin
- Uygun ağ erişimi olduğundan emin olun (3000 numaralı bağlantı noktası)

### Performansla İlgili Hususlar

- Büyük veri kümelerinin not defterlerine yüklenmesi zaman alabilir
- Karmaşık grafiklerin görselleştirilmesi yavaş olabilir
- Vue.js geliştirme sunucusu, hızlı yineleme için sıcak yeniden yüklemeyi etkinleştirir
- Üretim derlemeleri iyileştirilmiş ve küçültülmüştür

### Güvenlik Notları

- Hassas veriler veya kimlik bilgileri depoya kaydedilmemelidir
- Belgelenmiş anahtarsız Azure kimlik doğrulama yöntemini tercih edin. Şunları eklemeyin:
  hesap kimlikleri, kimlik bilgileri, özel paket kaynakları veya bağlantı
  dizeleri; örneklere, ekran görüntülerine, not defteri çıktılarına veya herkese açık raporlara.
- Azure ile ilgili dersler Azure hesabı kimlik bilgileri gerektirebilir
- Güvenlik yamaları için bağımlılıkları güncel tutun

## Çevirilere Katkıda Bulunma

- Bakımcıların çeviri sürecini izleyin; yalnızca İngilizce içeriğin yenilenmesi sırasında çeviri otomasyonunu
  etkinleştirmeyin veya değiştirmeyin
- Çeviri doğruluğunu artırmaya yönelik elle yapılan düzeltmeler memnuniyetle karşılanır
- Mevcut çeviri klasörü yapısını izleyin
- Kısa sınav bağlantılarını dil parametresini içerecek şekilde güncelleyin: `?loc=fr`
- Doğru görüntülendiğinden emin olmak için çevrilmiş dersleri test edin

## İlgili Kaynaklar

- Ana müfredat: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Öğrenci Merkezi: https://learn.microsoft.com/training/student-hub/
- Özel Discord kanalı: https://aka.ms/foundry/discord
- Diğer Microsoft müfredatları: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Proje Bakımı

- İçeriği güncel tutmak için düzenli güncellemeler
- Topluluk katkıları memnuniyetle karşılanır
- Sorunlar GitHub'da takip edilir
- PR'lar müfredat bakımcıları tarafından incelenir
- Aylık içerik incelemeleri ve güncellemeleri

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->