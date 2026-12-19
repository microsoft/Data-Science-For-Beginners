# Kurulum Kılavuzu

Bu kılavuz, Data Science for Beginners müfredatıyla çalışabilmeniz için ortamınızı kurmanıza yardımcı olur.

## İçindekiler

- [Ön koşullar](#prerequisites)
- [Hızlı Başlangıç Seçenekleri](#quick-start-options)
- [Yerel Kurulum](#local-installation)
- [Kurulumunuzu Doğrulayın](#verify-your-installation)

## Ön koşullar

Başlamadan önce şunlara sahip olmalısınız:

- Komut satırına/terminaline temel düzeyde aşinalık
- Bir GitHub hesabı (ücretsiz)
- İlk kurulum için kararlı bir internet bağlantısı

## Hızlı Başlangıç Seçenekleri

### Seçenek 1: GitHub Codespaces

GitHub Codespaces, tarayıcınızda bir geliştirme makinesi sağlar. Bu depoda özel bir Dev Container yapılandırması bulunmadığından, Codespace açmak **kursun bağımlılıklarını yüklemeyi** sağlamaz.

1. Şuraya gidin: [depo](https://github.com/microsoft/Data-Science-For-Beginners)
2. Şuna tıklayın: **Code** açılır menüsü
3. Şunu seçin: **Codespaces** sekmesi
4. Şuna tıklayın: **main dalında codespace oluştur**
5. Ortamın başlatılmasını bekleyin, ardından terminalinde aşağıdaki 3-5. adımları izleyin.

Hesabınızın Codespaces kullanım kotasını kontrol edin ve işiniz bitince Codespace'i durdurun. Tarayıcı tabanlı geliştirme kullanışlıdır ancak kotanızı aşan işlem gücü kullanımı ücretlendirmeye neden olabilir.

### Seçenek 2: Yerel Geliştirme

Kendi bilgisayarınızda çalışmak için aşağıdaki ayrıntılı talimatları izleyin.

## Yerel Kurulum

### 1. Adım: Git'i yükleyin

Depoyu klonlamak ve değişikliklerinizi izlemek için Git gerekir.

**Windows:**

- Şu adresten indirin: [git-scm.com](https://git-scm.com/download/win)
- Yükleyiciyi varsayılan ayarlarla çalıştırın

**macOS:**

- Homebrew ile yükleyin: `brew install git`
- Ya da şuradan indirin: [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### 2. Adım: Depoyu klonlayın

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### 3. Adım: Python ve Jupyter'ı yükleyin

Yeniden üretilebilir eğitim temel sürümü **CPython 3.13.5'tir**. Kursun bağımlılık
profili Python 3.12'yi ve Python 3.13'ün güncel bakım sürümlerini de destekler;
CI, bunları Linux ve Windows'ta tam temel sürümle birlikte denetler.

**Güvenlik notu:** 3.13.5, en yeni güvenlik sürümü değil, daha eski bir yama sürümüdür.
Dersleri izlemek için mevcut ve bakımı sürdürülen ortamınızı daha eski bir sürüme düşürmeyin.
Yeni günlük çalışmalar için desteklenen güncel bir 3.13 yama sürümünü tercih edin;
bu tam eğitim temel sürümünü yeniden üretirken yalıtılmış bir 3.13.5 ortamı kullanın.
Resmî yükleyiciler için [3.13.5 sürüm sayfasına](https://www.python.org/downloads/release/python-3135/)
bakın.

Kurs bağımlılıklarını eski bir genel Python ortamıyla birleştirmeyin.
Azure Machine Learning derslerinin ayrı bir ortamı ve izin
kontrol listesi vardır: [19. ders](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Desteklenen bir Python 3.13 yükleyicisini şuradan indirin: [python.org](https://www.python.org/downloads/)ya da yukarıda bağlantısı verilen tam temel sürümü kullanın.
2. Yükleme sırasında "Add Python to PATH" seçeneğini işaretleyin
3. Yüklemeyi doğrulayın:

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

Desteklenen 3.12–/3.13 aralığının dışındaysa, dağıtımınızın talimatlarını veya onaylı bir sürüm yöneticisini kullanarak desteklenen bir yorumlayıcı yükleyin.
Desteklenen bir yorumlayıcıyı dağıtımınızın talimatlarını veya onaylı bir sürüm yöneticisini kullanarak yükleyin.
İşletim sisteminin kendi Python sürümünü değiştirmeyin. macOS veya/Linux'ta, aşağıdaki sanal ortamı oluşturmak için
doğrulanmış yorumlayıcının komutunu (örneğin `python3.13`) şunun yerine `python`
kullanın.

### 4. Adım: Python Ortamını Kurun

Bağımlılıkları yalıtılmış tutmak için sanal ortam kullanmanız önerilir.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Komut İstemi:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Kuruluşunuz PowerShell etkinleştirmesini kısıtlıyorsa ilkeyi değiştirmeyin; `.\venv\Scripts\python.exe` sonraki komutlarda `python` yerine bunu kullanın.

### 5. Adım: Python Paketlerini Yükleyin

Depoda bulunan bağımlılık profilini sanal ortamınıza yükleyin:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` doğrudan bağımlılıkları listeler; `requirements.txt` çözümlenmiş sürümleri kaydeder. Kuruluşunuzun paket yapılandırmasını bu deponun dışında tutun. Belirteçleri veya özel kayıt defteri adreslerini proje dosyalarına kopyalamayın. R dersleri için ayrı bir R yüklemesi ve kendi [kurulum kılavuzlarında](3-Data-Visualization/R/README.md)listelenen paketler gerekir; Python paketlerini yüklemek R'ı yüklemez.

### 6. Adım: Node.js ve npm'i yükleyin (Quiz App için)

npm ile birlikte **Node.js 22.24 veya her uygulamanın `engines` gereksinimini**, karşılayan desteklenen daha yeni bir LTS sürümü kullanın. Node; giriş düzeyindeki Python betikleri için değil, sınav uygulaması, görselleştirme web projesi ve PDF dışa aktarımı için gereklidir.

**Windows/macOS:**

- Şu adresten indirin: [nodejs.org](https://nodejs.org/) (LTS sürümü önerilir)
- Yükleyiciyi çalıştırın

**Linux:**
Dağıtımınız için [resmî Node.js yükleme talimatlarını](https://nodejs.org/en/download)
veya onaylı bir sürüm yöneticisini kullanın. Seçilen sürümün projenin
gereksinimini `engines` karşıladığını kontrol edin; dağıtımın varsayılan
paketi eski olabilir. İncelemediğiniz bir indirmeyi ayrıcalıklı bir kabuğa aktarmayın.

```bash
# Verify installation
node --version
npm --version
```

### 7. Adım: Quiz App Bağımlılıklarını Yükleyin

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### 8. Adım: Docsify'ı yükleyin (İsteğe bağlı)

Belgeleri yerel olarak sunmak için:

```bash
npm install -g docsify-cli
```

Yerel olarak barındırmak çevrimdışı çalışmakla aynı şey değildir: Docsify'ın CDN varlıkları, videoları, harici bağlantıları ve bulut hizmetleri için yine de ağ erişimi gerekir.

## Kurulumunuzu Doğrulayın

### Python ve Jupyter'ı test edin

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Tarayıcınızda Jupyter arayüzü açılmalıdır. Bir dersin `.ipynb` dosyasını açın ve sanal ortamın Python çekirdeğini seçin. Çalıştırmadan önce çekirdeği yeniden başlatın: **Tümünü Çalıştır**. Dersin çalışma diziniyle ilgili talimatlarını izleyin: birçok not defteri verileri kendi dizinine göre yükler.

Depo kök dizininden giriş düzeyindeki örnekleri doğrulayın:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

İngilizce not defteri, R, web ve bulut doğrulamasının kapsamı için [VALIDATION.md](VALIDATION.md) dosyasına bakın. Yerel bir denetimin başarılı olması, ücretli Azure işlemlerini doğrulamaz.

### Sınav Uygulamasını Test Edin

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Vite'ın yazdırdığı adresi açın; bu adres genellikle `http://localhost:5173`olur. Bu bağlantı noktası meşgulse Vite başka bir bağlantı noktası seçebilir.

### Belge Sunucusunu Test Edin

```bash
# From the root directory of the repository
docsify serve
```

Belgeler şu adreste kullanılabilir olmalıdır: `http://localhost:3000`.

## VS Code'u Kullanma

VS Code'un Python ve Jupyter uzantılarını yükleyin, depoyu açın ve `venv`içindeki yorumlayıcıyı seçin. Yukarıdaki yerel kurulumla aynı komutları kullanabilirsiniz.

Depoda bulunan bir `.devcontainer` yapılandırma yoktur. Bir tane oluşturmayı seçerseniz, aynı bağımlılık profilini yükleyin ve sınıfla paylaşmadan önce doğrulayın; yalnızca “Reopen in Container” seçeneğini kullanmak kursun tüm kurulumunu tamamlamaz.

## Sonraki Adımlar

- Müfredata genel bir bakış için [README.md](README.md) dosyasını inceleyin
- Yaygın iş akışları ve örnekler için [USAGE.md](USAGE.md) dosyasını okuyun
- Sorunlarla karşılaşırsanız [TROUBLESHOOTING.md](TROUBLESHOOTING.md) dosyasına bakın
- Katkıda bulunmak istiyorsanız [CONTRIBUTING.md](CONTRIBUTING.md) dosyasını inceleyin

## Yardım Alma

Sorunlarla karşılaşırsanız:

1. Şu [TROUBLESHOOTING.md](TROUBLESHOOTING.md) kılavuzuna bakın
2. Mevcut [GitHub Issues kayıtlarında arama yapın](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Discord [topluluğumuza katılın](https://aka.ms/ds4beginners/discord)
4. Sorununuzla ilgili ayrıntılı bilgiler içeren yeni bir issue oluşturun

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->