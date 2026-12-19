# Kullanım Kılavuzu

Bu kılavuz, Yeni Başlayanlar için Veri Bilimi müfredatını kullanmaya yönelik örnekler ve yaygın iş akışları sunar.

## İçindekiler

- [Bu Müfredatı Kullanma](#how-to-use-this-curriculum)
- [Derslerle Çalışma](#working-with-lessons)
- [Jupyter Notebooks ile Çalışma](#working-with-jupyter-notebooks)
- [Quiz Uygulamasını Kullanma](#using-the-quiz-application)
- [Yaygın İş Akışları](#common-workflows)
- [Kendi Kendine Öğrenenler İçin İpuçları](#tips-for-self-learners)
- [Öğretmenler İçin İpuçları](#tips-for-teachers)

## Bu Müfredatı Kullanma

Bu müfredat esnek olacak şekilde tasarlanmıştır ve çeşitli biçimlerde kullanılabilir:

- **Kendi hızında öğrenme**: Dersleri kendi hızınızda ve bağımsız olarak tamamlayın
- **Sınıf içi öğretim**: Rehberli öğretimle yapılandırılmış bir kurs olarak kullanın
- **Çalışma grupları**: Akranlarınızla iş birliği içinde öğrenin
- **Atölye biçimi**: Kısa süreli yoğun öğrenme oturumları

## Derslerle Çalışma

Öğrenmeyi en üst düzeye çıkarmak için her ders tutarlı bir yapıyı izler:

### Dersin Yapısı

1. **Ders öncesi sınav**: Mevcut bilginizi sınayın
2. **Görsel not** (İsteğe bağlı): Temel kavramların görsel özeti
3. **Video** (İsteğe bağlı): Tamamlayıcı video içeriği
4. **Yazılı ders**: Temel kavramlar ve açıklamalar
5. **Jupyter Notebook**: Uygulamalı kodlama alıştırmaları
6. **Ödev**: Öğrendiklerinizi uygulayın
7. **Ders sonrası sınav**: Anlayışınızı pekiştirin

### Ders İçin Örnek İş Akışı

```bash
# 1. Navigate to the lesson directory
cd 1-Introduction/01-defining-data-science

# 2. Read the README.md
# Open README.md in your browser or editor

# 3. Take the pre-lesson quiz
# Click the quiz link in the README

# 4. Open the Jupyter notebook (if available)
jupyter lab

# 5. Complete the exercises in the notebook

# 6. Work on the assignment

# 7. Take the post-lesson quiz
```

## Jupyter Notebooks ile Çalışma

### Jupyter'ı Başlatma

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Notebook Hücrelerini Çalıştırma

1. **Bir hücreyi çalıştırma**: Basın `Shift + Enter` veya "Run" düğmesine tıklayın
2. **Tüm hücreleri çalıştırma**: JupyterLab'de "Run" → "Run All Cells" seçeneğini belirleyin
3. **Çekirdeği yeniden başlatma**: Sorunla karşılaşırsanız "Kernel" → "Restart" seçeneğini belirleyin

### Örnek: Notebook'ta Verilerle Çalışma

```python
# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Run this example from the repository root.
df = pd.read_csv('data/birds.csv')

# Explore the data
df.head()
df.info()
df.describe()

# Create a visualization
plt.figure(figsize=(10, 6))
df['Category'].value_counts().head(10).sort_values().plot.barh()
plt.title('Ten Most Common Bird Categories in the Dataset')
plt.xlabel('Number of species')
plt.ylabel('Category')
plt.tight_layout()
plt.show()
```

### Çalışmanızı Kaydetme

- Jupyter belirli aralıklarla otomatik kaydeder
- Elle kaydetmek için basın: `Ctrl + S` (veya `Cmd + S` macOS'te)
- İlerlemeniz şu dosyaya kaydedilir: `.ipynb` dosyası

## Quiz Uygulamasını Kullanma

### Quiz Uygulamasını Yerel Olarak Çalıştırma

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Quiz'leri Tamamlama

1. Ders öncesi quiz'lere her dersin başından bağlantı verilir
2. Ders sonrası quiz'lere her dersin sonundan bağlantı verilir
3. Her quiz'de 3 soru bulunur
4. Quiz'ler, bilgiyi kapsamlı biçimde sınamak için değil, öğrenmeyi pekiştirmek için tasarlanmıştır

### Quiz Numaralandırması

- Quiz'ler 0-39 arasında numaralandırılır (Toplam 40 quiz)
- Her derste genellikle ders öncesi ve ders sonrası birer quiz bulunur
- Quiz URL'lerinde quiz numarası bulunur: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Yaygın İş Akışları

### İş Akışı 1: Yeni Başlayanlar İçin Tamamlanma Rotası

```bash
# 1. Set up your environment (see INSTALLATION.md)

# 2. Start with Lesson 1
cd 1-Introduction/01-defining-data-science

# 3. For each lesson:
#    - Take pre-lesson quiz
#    - Read the lesson content
#    - Work through the notebook
#    - Complete the assignment
#    - Take post-lesson quiz

# 4. Progress through all 20 lessons sequentially
```

### İş Akışı 2: Belirli Bir Konuda Öğrenme

Belirli bir konuyla ilgileniyorsanız:

```bash
# Example: Focus on Data Visualization
cd 3-Data-Visualization

# Explore lessons 9-13:
# - Lesson 9: Visualizing Quantities
# - Lesson 10: Visualizing Distributions
# - Lesson 11: Visualizing Proportions
# - Lesson 12: Visualizing Relationships
# - Lesson 13: Meaningful Visualizations
```

### İş Akışı 3: Proje Tabanlı Öğrenme

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### İş Akışı 4: Bulut Tabanlı Veri Bilimi

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Bu öğrenme rotasında Azure ML Studio'da klasik makine öğrenimi ve Azure ML
SDK v2 kullanılır. Üretken yapay zekâ ayrı ve isteğe bağlı bir konudur:
[Yeni Başlayanlar İçin Üretken Yapay Zekâ](https://github.com/microsoft/generative-ai-for-beginners)
üretken yapay zekâ ve Microsoft Foundry'ye giriş için kullanın. Bu, bu dersleri
tamamlamak için ön koşul değildir.

## Kendi Kendine Öğrenenler İçin İpuçları

### Düzenli Olun

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Düzenli Pratik Yapın

- Her gün veya hafta belirli bir zaman ayırın
- Haftada en az bir dersi tamamlayın
- Önceki dersleri düzenli aralıklarla gözden geçirin

### Topluluğa Katılın

- Özel [Discord kanalına katılın](https://aka.ms/foundry/discord)
- İlerlemenizi paylaşın ve sorular sorun

### Kendi Projelerinizi Geliştirin

Dersleri tamamladıktan sonra kavramları kişisel projelerde uygulayın:

```python
# Example: Analyze your own dataset
import pandas as pd

# Load your own data
my_data = pd.read_csv('my-project/data.csv')

# Apply techniques learned
# - Data cleaning (Lesson 8)
# - Exploratory data analysis (Lesson 7)
# - Visualization (Lessons 9-13)
# - Analysis (Lesson 15)
```

## Öğretmenler İçin İpuçları

### Sınıf Kurulumu

1. Ayrıntılı yönergeler için [for-teachers.md](for-teachers.md) dosyasını inceleyin
2. Codespaces gibi paylaşılan bir ortam ve desteklenen bir ödev yönetim aracı seçin. GitHub Classroom Ağustos 2026'da kullanımdan kaldırıldı; ayrıntılar için bkz. [for-teachers.md](for-teachers.md).
3. Bir iletişim kanalı belirleyin (Discord, Slack veya Teams)

### Ders Planlama

**Önerilen 10 Haftalık Program:**

- **1.-2. hafta**: Giriş (1-4. dersler)
- **3.-4. hafta**: Verilerle Çalışma (5-8. dersler)
- **5.-6. hafta**: Veri Görselleştirme (9-13. dersler)
- **7.-8. hafta**: Veri Bilimi Yaşam Döngüsü (14-16. dersler)
- **9. hafta**: Bulut Veri Bilimi (17-19. dersler)
- **10. hafta**: Gerçek Dünya Uygulamaları ve Bitirme Projeleri (20. ders)

### Çevrimdışı Erişim İçin Docsify'ı Çalıştırma

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Ödevleri Notlandırma

- Tamamlanan alıştırmalar için öğrenci notebook'larını inceleyin
- Quiz puanlarıyla kavrayışı kontrol edin
- Bitirme projelerini veri bilimi yaşam döngüsü ilkelerini kullanarak değerlendirin

### Ödev Oluşturma

```python
# Example custom assignment template
"""
Assignment: [Topic]

Objective: [Learning goal]

Dataset: [Provide or have students find one]

Tasks:
1. Load and explore the dataset
2. Clean and prepare the data
3. Create at least 3 visualizations
4. Perform analysis
5. Communicate findings

Deliverables:
- Jupyter notebook with code and explanations
- Written summary of findings
"""
```

## Çevrimdışı Çalışma

### Kaynakları İndirme

Pakette bulunan yerel veri kümeleri ve yüklenmiş Python kitaplıkları ağ bağlantısı olmadan kullanılabilir. Belgeler web sitesi yine de CDN kaynaklarını yükler; uzaktaki notebook'lar, videolar, başka yerlerde barındırılan quiz'ler ve Azure alıştırmaları için ayrıca ağ bağlantısı gerekir. Bir kopyanın her kaynağı içerdiğini varsaymak yerine, planladığınız sınıf etkinliklerini önceden çevrimdışı olarak test edin.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Belgeleri Yerel Olarak Çalıştırma

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Quiz Uygulamasını Yerel Olarak Çalıştırma

```bash
cd quiz-app
npm run serve
```

## Çevrilmiş İçeriğe Erişim

Çeviriler 40'tan fazla dilde mevcuttur:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Her çeviri, İngilizce sürümle aynı yapıyı korur.

## Ek Kaynaklar

### Microsoft müfredatlarıyla öğrenmeye devam edin

- [Yeni Başlayanlar İçin Makine Öğrenimi](https://github.com/microsoft/ML-For-Beginners): Veri hazırlama derslerinden sonra klasik regresyon, sınıflandırma, kümeleme ve model değerlendirme konularını derinlemesine inceleyin.
- [Yeni Başlayanlar İçin Yapay Zekâ](https://github.com/microsoft/AI-For-Beginners): Temel veri iş akışını anladıktan sonra sinir ağlarını, bilgisayarlı görü ve dil işlemeyi keşfedin.
- [Yeni Başlayanlar İçin Web Geliştirme](https://github.com/microsoft/Web-Dev-For-Beginners): 13. dersteki etkileşimli görselleştirmeyi genişletmeden önce HTML, CSS ve JavaScript becerileri edinin.

Bunlar isteğe bağlı sonraki adımlardır; her dersin ön koşulu değildir. Bu kurstaki bulut öğrenme rotası, klasik tablo verileriyle makine öğrenimi için **Azure Machine Learning** kullanır; güncel Studio iş akışlarını ve SDK v2'yi temel alır ve başka bir yapay zekâ platformuna geçmez.

### Öğrenmeye Devam Edin

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Ek öğrenme yolları
- [Öğrenci Merkezi](https://docs.microsoft.com/learn/student-hub) - Öğrenciler için kaynaklar
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Bu kurstaki klasik Azure ML öğrenme rotasından ayrı, isteğe bağlı yapay zekâ topluluk forumu

### İlgili Müfredatlar

- [Yeni Başlayanlar İçin Yapay Zekâ](https://aka.ms/ai-beginners)
- [Yeni Başlayanlar İçin Makine Öğrenimi](https://aka.ms/ml-beginners)
- [Yeni Başlayanlar İçin Web Geliştirme](https://aka.ms/webdev-beginners)
- [Yeni Başlayanlar İçin Üretken Yapay Zekâ](https://aka.ms/genai-beginners)

## Yardım Alma

- Yaygın sorunlar için [TROUBLESHOOTING.md](TROUBLESHOOTING.md) dosyasına bakın
- GitHub Issues'da [arama yapın](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Topluluğumuza [Discord üzerinden katılın](https://aka.ms/ds4beginners/discord)
- Sorun bildirmek veya katkıda bulunmak için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasını inceleyin

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->