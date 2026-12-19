# Sorun Giderme Kılavuzu

Bu kılavuz, Başlangıç Seviyesindekiler için Veri Bilimi müfredatıyla çalışırken karşılaşabileceğiniz yaygın sorunlara yönelik çözümler sunar.

## İçindekiler

- [Python ve Jupyter Sorunları](#python-and-jupyter-issues)
- [Paket ve Bağımlılık Sorunları](#package-and-dependency-issues)
- [Jupyter Notebook Sorunları](#jupyter-notebook-issues)
- [Quiz Uygulaması Sorunları](#quiz-application-issues)
- [Git ve GitHub Sorunları](#git-and-github-issues)
- [Docsify Belgeleriyle İlgili Sorunlar](#docsify-documentation-issues)
- [Veri ve Dosya Sorunları](#data-and-file-issues)
- [Performans Sorunları](#performance-issues)
- [Ek Yardım Alma](#getting-additional-help)

## Python ve Jupyter Sorunları

### Python Bulunamadı veya Yanlış Sürüm

**Sorun:** `python: command not found` veya yanlış Python sürümü

**Çözüm:**

```bash
# Check Python version
python --version
python3 --version

# If Python 3 is installed as 'python3', create an alias
# On macOS/Linux, add to ~/.bashrc or ~/.zshrc:
alias python=python3
alias pip=pip3

# Or use python3 explicitly
python3 -m pip install jupyter
```

**Windows Çözümü:**

1. Python'ı şu adresten yeniden yükleyin: [python.org](https://www.python.org/)
2. Yükleme sırasında "Add Python to PATH" seçeneğini işaretleyin
3. Terminalinizi yeniden başlatın/komut istemi

### Sanal Ortamı Etkinleştirme Sorunları

**Sorun:** Sanal ortam etkinleştirilemiyor

**Çözüm:**

**Windows:**

```powershell
# Activate if your organization's policy permits it
.\venv\Scripts\Activate.ps1

# Otherwise invoke the environment directly; no policy change is needed
.\venv\Scripts\python.exe -m pip check
```

**macOS/Linux:**

```bash
# Source the activation file; it does not need executable permission
source venv/bin/activate
```

**Etkinleştirmeyi doğrulayın:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter Çekirdeği Sorunları

**Sorun:** "Kernel bulunamadı" veya "Kernel sürekli çöküyor"

**Çözüm:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Sorun:** Jupyter'da yanlış Python sürümü

**Çözüm:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Paket ve Bağımlılık Sorunları

### İçe Aktarma Hataları

**Sorun:** `ModuleNotFoundError: No module named 'pandas'` (veya diğer paketler)

**Çözüm:**

```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install missing package
pip install pandas

# Install all common packages
python -m pip install -r requirements.txt

# Verify installation
python -c "import pandas; print(pandas.__version__)"
```

### Pip Yükleme Hataları

**Sorun:** `pip install` izin hatalarıyla başarısız oluyor

**Çözüm:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Sorun:** `pip install` SSL sertifikası hatalarıyla başarısız oluyor

**Çözüm:**

Sistem saatini, proxy ayarlarını ve sertifika zincirini kontrol edin. Yönetilen bir ağ kullanıyorsanız, onaylı paket yapılandırmasını ve CA sertifikasını yöneticinizden isteyin. Sertifika doğrulamasını etkin tutun; başarısız bir güven denetimini atlamak için `--trusted-host` kullanmayın. Özel paket deposu adreslerini veya kimlik bilgilerini kurs dosyalarına kopyalamayın.

### Paket Sürümü Çakışmaları

**Sorun:** Uyumsuz paket sürümleri

**Çözüm:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook Sorunları

### Jupyter Başlamıyor

**Sorun:** `jupyter lab` komut bulunamadı

**Çözüm:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook Yüklenmiyor veya Kaydedilmiyor

**Sorun:** "Notebook yüklenemedi" veya kaydetme hataları

**Çözüm:**

1. Dosya izinlerini kontrol edin

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Dosyanın bozulup bozulmadığını kontrol edin

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Çalışmanızın bir kopyasını kaydettikten sonra JupyterLab'ı kapatıp yeniden açın. Dosyanın kendisi geçersiz JSON ise tarayıcı önbelleğini temizlemek sorunu çözmez; kaydedilmemiş çalışmanızın üzerine yazmadan dosyayı orijinal depo sürümüyle karşılaştırın.

### Hücre Çalıştırılamıyor

**Sorun:** Hücre şu durumda takılı kaldı: "In [*]" veya çalışması çok uzun sürüyor

**Çözüm:**

1. **Çekirdeği kesin**: "Interrupt" düğmesine tıklayın veya şu tuşa basın: `I, I`
2. **Çekirdeği yeniden başlatın**: Kernel menüsü → Restart
3. **Sonsuz döngüleri kontrol edin** kodunuzda
4. **Çıktıyı temizleyin**: Cell → All Output → Clear

### Grafikler Görüntülenmiyor

**Sorun:** `matplotlib` grafikler notebook'ta görünmüyor

**Çözüm:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**İsteğe bağlı etkileşimli grafikler:** Uyumlu olanı yükleyin: `ipympl` Aşağıdaki yalnızca notebook'larda kullanılan sihirli komutu kullanmadan önce ortamınızdaki arka uç. Standart kurs kontrollerinde statik grafikler kullanılır ve buna gerek yoktur.

```python
%matplotlib widget
```

## Quiz Uygulaması Sorunları

### npm ci Başarısız Oluyor

**Sorun:** Şu işlem sırasında hatalar: `npm ci`

**Çözüm:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Depoda bulunan kilit dosyasını koruyun. Bağımlılık çakışmasını gizlemek için dosyayı silmeyin veya `--legacy-peer-deps` kullanmayın. Hata kimlik doğrulama veya ağla ilgiliyse kuruluşunuzun onaylı paket kurulumunu kullanın. Destek isteğinize tam hata mesajını ve çalışma zamanı sürümlerini ekleyin; ancak belirteçleri ve özel ana bilgisayar bilgilerini çıkarın.

### Quiz Uygulaması Başlamıyor

**Sorun:** `npm run serve` başarısız oluyor

**Çözüm:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Bağlantı Noktası Zaten Kullanımda

**Sorun:** Quiz uygulamasının varsayılan bağlantı noktası olan 5173 zaten kullanımda.

**Çözüm:** Vite tarafından yazdırılan adresi kullanın; farklı bir bağlantı noktası seçilmiş olabilir. Alternatif olarak kullanılmayan bir bağlantı noktasını açıkça seçin. Bir bağlantı noktasını boşaltmak için ilgisiz bir uygulamayı sonlandırmayın.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Quiz Yüklenmiyor veya Sayfa Boş

**Sorun:** Quiz uygulaması yükleniyor ancak sayfa boş görünüyor

**Çözüm:**

1. Tarayıcı konsolunda hata olup olmadığını kontrol edin (F12)
2. Tarayıcı önbelleğini ve çerezleri temizleyin
3. Farklı bir tarayıcı deneyin
4. JavaScript'in etkin olduğundan emin olun
5. Reklam engelleyicilerin girişimi olup olmadığını kontrol edin

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git ve GitHub Sorunları

### Git Tanınmıyor

**Sorun:** `git: command not found`

**Çözüm:**

**Windows:**

- Git'i şu adresten yükleyin: [git-scm.com](https://git-scm.com/)
- Yüklemeden sonra terminali yeniden başlatın

**macOS:**

> **Not:** Homebrew yüklü değilse, önce yüklemek için şu adresteki talimatları izleyin: [https://brew.sh/](https://brew.sh/) yüklemek için.

```bash
# Install via Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**Linux:**

```bash
sudo apt-get install git  # Debian/Ubuntu
sudo dnf install git      # Fedora
```

### Klonlama Başarısız Oluyor

**Sorun:** `git clone` kimlik doğrulama hatalarıyla başarısız oluyor

**Çözüm:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### İzin Reddedildi (publickey)

**Sorun:** SSH anahtarıyla kimlik doğrulama başarısız oluyor

**Çözüm:**

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add key to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub
# Copy key: cat ~/.ssh/id_ed25519.pub
# Add at: https://github.com/settings/keys
```

## Docsify Belgeleriyle İlgili Sorunlar

### Docsify Komutu Bulunamadı

**Sorun:** `docsify: command not found`

**Çözüm:**

```bash
# Install globally
npm install -g docsify-cli

# If permission error on macOS/Linux
sudo npm install -g docsify-cli

# Verify installation
docsify --version

# If still not found, add npm global path
# Find npm global path
npm config get prefix

# Add to PATH (add to ~/.bashrc or ~/.zshrc)
export PATH="$PATH:/usr/local/bin"
```

### Belgeler Yüklenmiyor

**Sorun:** Docsify çalışıyor ancak içerik yüklenmiyor

**Çözüm:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Resimler Görüntülenmiyor

**Sorun:** Resimlerin bozuk bağlantı simgesi görünüyor

**Çözüm:**

1. Resim yollarının göreli olduğundan emin olun
2. Resim dosyalarının depoda bulunduğundan emin olun
3. Tarayıcı önbelleğini temizleyin
4. Dosya uzantılarının eşleştiğini doğrulayın (bazı sistemlerde büyük/küçük harfe duyarlıdır)

## Veri ve Dosya Sorunları

### Dosya Bulunamadı Hataları

**Sorun:** `FileNotFoundError` veri yüklenirken

**Çözüm:**

```python
import os

# Check current working directory
print(os.getcwd())

# Use absolute path
data_path = os.path.join(os.getcwd(), 'data', 'filename.csv')
df = pd.read_csv(data_path)

# Or use relative path from notebook location
df = pd.read_csv('../data/filename.csv')

# Verify file exists
print(os.path.exists('data/filename.csv'))
```

### CSV Okuma Hataları

**Sorun:** CSV dosyalarını okurken hatalar oluşuyor

**Çözüm:**

```python
import pandas as pd

# Try different encodings
df = pd.read_csv('file.csv', encoding='utf-8')
# or
df = pd.read_csv('file.csv', encoding='latin-1')
# or
df = pd.read_csv('file.csv', encoding='ISO-8859-1')

# Handle missing values
df = pd.read_csv('file.csv', na_values=['NA', 'N/A', ''])

# Specify delimiter if not comma
df = pd.read_csv('file.csv', delimiter=';')
```

### Büyük Veri Kümelerinde Bellek Hataları

**Sorun:** `MemoryError` büyük dosyalar yüklenirken

**Çözüm:**

```python
# Aggregate each chunk without keeping the whole file in memory
chunk_size = 10000
row_count = 0
value_total = 0.0
for chunk in pd.read_csv('large_file.csv', usecols=['value'], chunksize=chunk_size):
    row_count += len(chunk)
    value_total += chunk['value'].sum()
print(f"Rows: {row_count}; total value: {value_total}")

# Or read specific columns only
df = pd.read_csv('file.csv', usecols=['col1', 'col2'])

# Use more efficient data types
df = pd.read_csv('file.csv', dtype={'column_name': 'int32'})
```

## Performans Sorunları

### Notebook Performansı Yavaş

**Sorun:** Notebook'lar çok yavaş çalışıyor

**Çözüm:**

1. **Çekirdeği yeniden başlatın ve çıktıyı temizleyin**
   - Kernel → Restart & Clear Output

2. **Kullanılmayan notebook'ları kapatın**

3. **Kodu optimize edin:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Büyük veri kümelerinden örneklem alın:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Tarayıcı Çöküyor

**Sorun:** Tarayıcı çöküyor veya yanıt vermiyor

**Çözüm:**

1. Kullanılmayan sekmeleri kapatın
2. Tarayıcı önbelleğini temizleyin
3. Tarayıcı belleğini artırın (Chrome: `chrome://settings/system`)
4. Bunun yerine JupyterLab kullanın:

```bash
pip install jupyterlab
jupyter lab
```

## Ek Yardım Alma

### Yardım İstemeden Önce

1. Bu sorun giderme kılavuzunu inceleyin
2. Şurada arama yapın: [GitHub Sorunları](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Şunları inceleyin: [INSTALLATION.md](INSTALLATION.md) ve [USAGE.md](USAGE.md)
4. Hata mesajını internette aramayı deneyin

### Nasıl Yardım İstenir

Bir sorun bildirirken veya yardım isterken aşağıdaki bilgileri ekleyin:

1. **İşletim Sistemi**: Windows, macOS veya Linux (hangi dağıtım)
2. **Python Sürümü**: Şunu çalıştırın: `python --version`
3. **Hata Mesajı**: Hata mesajının tamamını kopyalayın
4. **Yeniden Oluşturma Adımları**: Hata oluşmadan önce ne yaptığınız
5. **Denediğiniz Çözümler**: Daha önce denediğiniz çözümler

**Örnek:**

```markdown
**Operating System:** Paste your operating system name and version
**Python Version:** Paste the output of `python --version`
**Error Message:** ModuleNotFoundError: No module named 'pandas'
**Steps to Reproduce:**
1. Activated virtual environment
2. Started Jupyter notebook
3. Tried to import pandas

**What I've Tried:**
- Installed the course requirements in the active environment
- Restarted Jupyter
```

### Topluluk Kaynakları

- **GitHub Sorunları**: [Yeniden oluşturulabilir bir ders veya örnek hatasını bildirin](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Kurs veya kurulum sorularını ilgili kanalda sorun](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Soru-Cevap Forumları](https://docs.microsoft.com/answers/)

### İlgili Belgeler

- [INSTALLATION.md](INSTALLATION.md) - Kurulum talimatları
- [USAGE.md](USAGE.md) - Müfredatın nasıl kullanılacağı
- [CONTRIBUTING.md](CONTRIBUTING.md) - Katkıda bulunma yönergeleri
- [README.md](README.md) - Projeye genel bakış

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->