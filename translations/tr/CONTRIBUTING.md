# Yeni Başlayanlar İçin Veri Bilimine Katkıda Bulunma

Yeni Başlayanlar İçin Veri Bilimi müfredatına katkıda bulunmakla ilgilendiğiniz için teşekkür ederiz! Topluluğun katkılarını memnuniyetle karşılıyoruz.

## İçindekiler

- [Davranış Kuralları](#code-of-conduct)
- [Nasıl Katkıda Bulunabilirim?](#how-can-i-contribute)
- [Başlarken](#getting-started)
- [Katkı Kuralları](#contribution-guidelines)
- [Çekme İsteği Süreci](#pull-request-process)
- [Biçem Kuralları](#style-guidelines)
- [Katılımcı Lisans Sözleşmesi](#contributor-license-agreement)

## Davranış Kuralları

Bu proje, [Microsoft Açık Kaynak Davranış Kuralları'nı](https://opensource.microsoft.com/codeofconduct/).
Daha fazla bilgi için [Davranış Kuralları SSS'sine](https://opensource.microsoft.com/codeofconduct/faq/)
veya şu adrese [opencode@microsoft.com](mailto:opencode@microsoft.com) ek sorularınızı veya yorumlarınızı iletebilirsiniz.

## Nasıl Katkıda Bulunabilirim?

### Hataları Bildirme

Kurs veya kurulumla ilgili sorularınızı
[özel Discord kanalında](https://aka.ms/foundry/discord).
Yeniden oluşturulabilir bir ders veya örnek hatası için yinelenen bildirimlerden kaçınmak üzere mevcut
[sorunları](https://github.com/microsoft/Data-Science-For-Beginners/issues) kontrol edin.
Sorunun hata olup olmadığından emin değilseniz Discord'da sorun ve neler denediğinizi paylaşın.
Hata bildirimi oluştururken mümkün olduğunca fazla ayrıntı ekleyin:

- **Açık ve açıklayıcı bir başlık kullanın**
- **Sorunu yeniden oluşturmak için gereken adımları tam olarak açıklayın**
- **Belirli örnekler verin** (kod parçacıkları, ekran görüntüleri)
- **Gözlemlediğiniz davranışı ve beklediğiniz sonucu açıklayın**
- **Ortamınızla ilgili ayrıntıları ekleyin** (İşletim sistemi, Python sürümü, tarayıcı)

Bildirime veya ekran görüntülerine kimlik bilgilerini ya da özel verileri eklemeyin. Şüphelendiğiniz
güvenlik açıklarını, açıklandığı şekilde özel olarak bildirin: [SECURITY.md](SECURITY.md).

### İyileştirme Önerileri

İyileştirme önerilerinizi memnuniyetle karşılıyoruz! İyileştirme önerirken:

- **Açık ve açıklayıcı bir başlık kullanın**
- **Önerilen iyileştirmeyi ayrıntılı olarak açıklayın**
- **Bu iyileştirmenin neden yararlı olacağını açıklayın**
- **Uygunsa diğer projelerdeki benzer özellikleri listeleyin**

### Belgelere Katkıda Bulunma

Belgelere yönelik iyileştirmeler her zaman memnuniyetle karşılanır:

- **Yazım ve dilbilgisi hatalarını düzeltin**
- **Açıklamaların anlaşılırlığını artırın**
- **Eksik belgeleri ekleyin**
- **Güncelliğini yitirmiş bilgileri güncelleyin**
- **Örnekler veya kullanım senaryoları ekleyin**

### Koda Katkıda Bulunma

Aşağıdakiler dahil kod katkılarını memnuniyetle karşılıyoruz:

- **Yeni dersler veya alıştırmalar**
- **Hata düzeltmeleri**
- **Mevcut not defterlerinde iyileştirmeler**
- **Yeni veri kümeleri veya örnekler**
- **Sınav uygulamasında iyileştirmeler**

## Başlarken

### Ön Koşullar

Katkıda bulunmadan önce şunlara sahip olduğunuzdan emin olun:

1. Bir GitHub hesabı
2. Sisteminizde Git'in yüklü olması
3. Python 3.12 veya 3.13 ve kök dizindeki `requirements.txt` yerel Python dersleri ortamı
4. Node.js ve npm (sınav uygulamasına katkı için)
5. Müfredat yapısına aşinalık

Ayrıntılı kurulum talimatları için [INSTALLATION.md](INSTALLATION.md) dosyasına bakın.

### Çatallama ve Klonlama

1. **Depoyu çatallayın** GitHub'da
2. **Çatalladığınız depoyu klonlayın** yerel olarak:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Üst depo uzak kaynağını ekleyin**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Dal Oluşturma

Çalışmanız için yeni bir dal oluşturun:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Dal adlandırma kuralları:

- `feature/` - Yeni özellikler veya dersler
- `fix/` - Hata düzeltmeleri
- `docs/` - Belge değişiklikleri
- `refactor/` - Kod yeniden düzenleme

## Katkı Kuralları

### Ders İçeriği İçin

Derslere katkıda bulunurken veya mevcut dersleri değiştirirken:

1. **Mevcut yapıyı izleyin**:
   - Ders içeriğini içeren README.md
   - Alıştırmalar içeren Jupyter not defteri
   - Ödev (uygunsa)
   - Ön ve son sınavlara bağlantı

2. **Şu öğeleri ekleyin**:
   - Açık öğrenme hedefleri
   - Adım adım açıklamalar
   - Açıklamalı kod örnekleri
   - Uygulama alıştırmaları
   - Ek kaynaklara bağlantılar

3. **Erişilebilirliği sağlayın**:
   - Açık ve basit bir dil kullanın
   - Görseller için alternatif metin sağlayın
   - Kod açıklamaları ekleyin
   - Farklı öğrenme biçimlerini göz önünde bulundurun

### Jupyter Not Defterleri İçin

1. **Tüm çıktıları temizleyin** değişiklikleri kaydetmeden önce:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Markdown hücreleri ekleyin** açıklamalarla birlikte

3. **Tutarlı biçimlendirme kullanın**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Not defterinizi** göndermeden önce tamamen test edin

### Python Kodu İçin

Şu standardı izleyin: [PEP 8](https://www.python.org/dev/peps/pep-0008/) biçem kuralları:

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### Sınav Uygulamasına Katkı İçin

Sınav uygulamasını değiştirirken:

1. **Yerel olarak test edin**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Linter'ı çalıştırın**:
   ```bash
   npm run lint
   ```

3. **Derlemenin başarılı olduğunu doğrulayın**:
   ```bash
   npm run build
   ```

4. **Vue.js biçem kılavuzunu izleyin** ve mevcut kalıplara uyun

### Çeviriler İçin

Çeviri eklerken veya güncellerken:

1. klasöründeki yapıyı izleyin `translations/` klasör
2. Klasör adı olarak dil kodunu kullanın (ör. `fr` Fransızca için)
3. İngilizce sürümle aynı dosya yapısını koruyun
4. Sınav bağlantılarını dil parametresini içerecek şekilde güncelleyin: `?loc=fr`
5. Tüm bağlantıları ve biçimlendirmeyi test edin

## Çekme İsteği Süreci

### Göndermeden Önce

1. **Dalınızı** en son değişikliklerle güncelleyin:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Değişikliklerinizi test edin**:
   - Değişiklik yaptığınız tüm not defterlerini çalıştırın
   - Değişiklik yaptıysanız sınav uygulamasını test edin
   - Tüm bağlantıların çalıştığını doğrulayın
   - Yazım ve dilbilgisi hatalarını kontrol edin

3. **Değişikliklerinizi kaydedin**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Açık kayıt iletileri yazın:
   - Şimdiki zaman kullanın ("Özellik ekle", "Özellik eklendi" değil)
   - Emir kipi kullanın ("İmleci taşı...", "İmleci taşır..." değil)
   - İlk satırı 72 karakterle sınırlayın
   - İlgili olduğunda sorunlara ve çekme isteklerine atıfta bulunun

4. **Çatalladığınız depoya gönderin**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Çekme İsteği Oluşturma

1. Şuraya gidin: [depo](https://github.com/microsoft/Data-Science-For-Beginners)
2. "Pull requests" → "New pull request" seçeneğine tıklayın
3. "compare across forks" seçeneğine tıklayın
4. Çatalladığınız depoyu ve dalı seçin
5. "Create pull request" seçeneğine tıklayın

### Çekme İsteği Başlık Biçimi

Şu biçime uygun, açık ve açıklayıcı başlıklar kullanın:

```text
[Component] Brief description
```

Örnekler:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Çekme İsteği Açıklaması

Çekme isteği açıklamanıza şunları ekleyin:

- **Ne**: Hangi değişiklikleri yaptınız?
- **Neden**: Bu değişiklikler neden gerekli?
- **Nasıl**: Değişiklikleri nasıl uyguladınız?
- **Test**: Değişiklikleri nasıl test ettiniz?
- **Ekran görüntüleri**: Görsel değişiklikler için ekran görüntüleri ekleyin
- **İlgili Sorunlar**: İlgili sorunlara bağlantı verin (ör. "Düzeltir #123")

### İnceleme Süreci

1. **Otomatik denetimler** çekme isteğinizde çalıştırılır
2. **Bakım sorumluları** katkınızı inceleyecektir
3. **Geri bildirimleri ele alın** ek kayıtlar oluşturarak
4. Onaylandıktan sonra bir **bakım sorumlusu çekme isteğinizi birleştirir** çekme isteğinizi

### Çekme İsteğiniz Birleştirildikten Sonra

1. Dalınızı silin:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Çatalladığınız depoyu güncelleyin:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Biçem Kuralları

### Markdown

- Tutarlı başlık düzeyleri kullanın
- Bölümler arasında boş satırlar bırakın
- Dil belirteçleriyle kod blokları kullanın:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Görsellere alternatif metin ekleyin: `![Alt text](image.png)`
- Satır uzunluklarını makul tutun (yaklaşık 80-100 karakter)

### Python

- PEP 8 biçem kılavuzuna uyun
- Anlamlı değişken adları kullanın
- İşlevlere docstring ekleyin
- Uygun olduğunda tür ipuçları ekleyin:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Mevcut Vue.js 3 bileşen kalıplarını izleyin
- Sağlanan ESLint yapılandırmasını kullanın
- Modüler ve yeniden kullanılabilir bileşenler yazın
- Karmaşık mantık için açıklamalar ekleyin

### Dosya Düzeni

- İlgili dosyaları bir arada tutun
- Açıklayıcı dosya adları kullanın
- Mevcut dizin yapısını izleyin
- Gereksiz dosyaları kaydetmeyin (.DS_Store, .pyc, node_modules, vb.)

## Katılımcı Lisans Sözleşmesi

Bu proje katkıları ve önerileri memnuniyetle karşılar. Çoğu katkı için
bir Katılımcı Lisans Sözleşmesi'ni kabul etmeniz gerekir (CLA) katkınızı kullanma haklarına sahip olduğunuzu
ve bu hakları bize gerçekten verdiğinizi beyan ederek. Ayrıntılar için şu adresi ziyaret edin:
https://cla.microsoft.com.

Bir çekme isteği gönderdiğinizde CLA-bot, aşağıdakileri sağlayıp sağlamanız gerek
tiğini otomatik olarak belirler ve çekme isteğinizi uygun şekilde işaretler (ör. etiket, yorum). Bot tarafından sağlanan
talimatları uygulamanız yeterlidir. CLA'yı kullanan tüm depolarda bu işlemi yalnızca bir kez yapmanız gerekir.

## Sorularınız mı var?

Kurs veya kurulum yardımı için
[özel Discord kanalında](https://aka.ms/foundry/discord).
Şuraya bakın: [SUPPORT.md](SUPPORT.md) kurulum kılavuzları ve
yeniden oluşturulabilir hataları bildirme veya özellik isteğinde bulunma talimatları için.

## Teşekkürler!

Katkılarınız bu müfredatı herkes için daha iyi hale getiriyor. Katkıda bulunmaya zaman ayırdığınız için teşekkür ederiz!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->