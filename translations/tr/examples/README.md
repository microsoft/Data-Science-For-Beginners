# Yeni Başlayanlara Uygun Veri Bilimi Örnekleri

Örnekler dizinine hoş geldiniz! Bu basit ve iyi açıklamalar içeren örnekler koleksiyonu, tamamen yeni başlayan biri olsanız bile veri bilimine başlamanıza yardımcı olmak için hazırlandı.

## 📚 Burada Neler Bulacaksınız?

Her örnek kendi başına çalışır ve şunları içerir:

- **Açık açıklamalar** her adımı açıklar
- **Basit, okunabilir kod** her seferinde tek bir kavramı gösterir
- **Gerçek yaşam bağlamı** bu teknikleri ne zaman ve neden kullanacağınızı anlamanıza yardımcı olur
- **Beklenen çıktı** böylece nelere dikkat etmeniz gerektiğini bilirsiniz

## 🚀 Başlarken

### Ön koşullar

Bu örnekleri çalıştırmadan önce şunlara sahip olduğunuzdan emin olun:

- şuradaki ortam: [Kurulum Kılavuzu](../INSTALLATION.md): CPython 3.13.5, tekrarlanabilir eğitim için temel sürümdür; Python 3.12 ve bakımı sürdürülen 3.13 yamaları da desteklenir. Daha eski ve tam olarak belirtilmiş yamayı seçmeden önce kılavuzdaki güvenlik uyarısını okuyun.
- Python betiklerini çalıştırma konusunda temel bilgi

### Gerekli Kitaplıkları Yükleme

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Örnekleri çalıştırma

Betikler, paketlenmiş veri kümelerini kendi dosyalarına göre bulur; bu nedenle depo kök dizininden olduğu gibi `examples`dizininden de çalışırlar. Örneğin:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Örnek 05, sorularını tanıttıktan sonra duraklar. Gözetimsiz çalıştırma için `--no-pause` kullanın. Örnek 04 ve 05 sırasıyla dört bal grafiği ve iki kuş grafiği yazar; `--output-dir`olmadan görseller geçerli dizininize kaydedilir. Oluşturulan grafikleri commit etmeyin. Başsız bir makinede çalıştırıyorsanız, çalıştırmadan önce kabuğunuzda `MPLBACKEND=Agg` ayarlayın.

Beklenen kontrol noktaları: örnek 01, ortalama olarak **87.60** ve Diana'nın en yüksek puanı olarak **95**; bildirir; örnek 02, **443 satır ve 13 sütun**; yükler; örnek 03, **ND** olarak tanımlar ve **33.120.000 pound** değerini 2012 yılıyla ilişkilendirir. Örnek 05, paketlenmiş verilerde en ağır kuşun sessiz kuğu, kanat açıklığı en büyük kuşun ise kel kartal olduğunu belirler. Bunlar geçmiş veri kümesi sonuçlarıdır; güncel nüfus veya üretim tahminleri değildir.

Betiklerin, çalışma dizinlerinin, yönlendirilen çıktının ve oluşturulan PNG dosyalarının doğruluğunu kontrol etmek için `python -m unittest discover -s scripts -p "test_examples.py"` komutunu depo kök dizininden çalıştırın.

## 📖 Örneklere Genel Bakış

### 1. Merhaba Dünya - Veri Bilimi Tarzında

**Dosya:** `01_hello_world_data_science.py`

İlk veri bilimi programınız! Şunları öğrenin:

- Basit bir veri kümesini yüklemeyi
- Verilerinizle ilgili temel bilgileri görüntülemeyi
- İlk veri bilimi çıktınızı yazdırmayı

İlk veri bilimi programının işleyişini görmek isteyen mutlak yeni başlayanlar için idealdir.

---

### 2. Verileri Yükleme ve Keşfetme

**Dosya:** `02_loading_data.py`

Verilerle çalışmanın temellerini öğrenin:

- CSV dosyalarından veri okumayı
- Veri kümenizin ilk birkaç satırını görüntülemeyi
- Verilerinizle ilgili temel istatistikleri elde etmeyi
- Veri türlerini anlamayı

Bu, çoğu veri bilimi projesinde genellikle ilk adımdır!

---

### 3. Basit Veri Analizi

**Dosya:** `03_simple_analysis.py`

İlk veri analizinizi yapın:

- Temel istatistikleri hesaplayın (aritmetik ortalama, ortanca, mod)
- En büyük ve en küçük değerleri bulun
- Değerlerin kaç kez tekrarlandığını sayın
- Verileri koşullara göre filtreleyin

Verilerinizle ilgili basit soruları nasıl yanıtlayacağınızı görün.

---

### 4. Veri Görselleştirme Temelleri

**Dosya:** `04_basic_visualization.py`

İlk görselleştirmelerinizi oluşturun:

- Basit bir çubuk grafik oluşturun
- Bir çizgi grafiği oluşturun
- Bir pasta grafiği oluşturun
- Görselleştirmelerinizi resim olarak kaydedin

Bulgularınızı görsel olarak aktarmayı öğrenin!

---

### 5. Gerçek Verilerle Çalışma

**Dosya:** `05_real_world_example.py`

Eksiksiz bir örnekle hepsini bir araya getirin:

- Depodan gerçek verileri yükleyin
- Eksik verileri inceleyin ve uygun temizleme tercihlerini açıklayın
- Analiz yapın
- Anlamlı görselleştirmeler oluşturun
- Sonuçlar çıkarın

Bu örnek, baştan sona eksiksiz bir iş akışı gösterir.

---

## 🎯 Bu Örnekleri Kullanma

1. **Başlangıçtan başlayın**: Örnekler zorluk sırasına göre numaralandırılmıştır. Şununla başlayın: `01_hello_world_data_science.py` ve sırayla ilerleyin.

2. **Açıklamaları okuyun**: Her dosyada kodun ne yaptığını ve neden yaptığını açıklayan ayrıntılı açıklamalar bulunur. Bunları dikkatlice okuyun!

3. **Deneyin**: Kodu değiştirmeyi deneyin. Bir değeri değiştirirseniz ne olur? Bir şeyleri bozup düzeltin; öğrenmenin yolu budur!

4. **Kodu çalıştırın**: Her örneği çalıştırıp çıktıyı gözlemleyin. Beklediğinizle karşılaştırın.

5. **Üzerine ekleyin**: Bir örneği anladıktan sonra kendi fikirlerinizle genişletmeyi deneyin.

## 💡 Yeni Başlayanlara İpuçları

- **Acele etmeyin**: Bir sonrakine geçmeden önce her örneği anlamaya zaman ayırın
- **Kodu kendiniz yazın**: Yalnızca kopyalayıp yapıştırmayın. Yazmak öğrenmenize ve hatırlamanıza yardımcı olur
- **Bilmediğiniz kavramları araştırın**: Anlamadığınız bir şey görürseniz internette veya ana derslerde araştırın
- **Soru sorun**: Yardıma ihtiyacınız varsa [özel Discord kanalına](https://aka.ms/foundry/discord) katılın
- **Düzenli pratik yapın**: Haftada bir uzun oturum yapmak yerine her gün biraz kod yazmaya çalışın

## 🔗 Sonraki Adımlar

Bu örnekleri tamamladıktan sonra şunları yapmaya hazırsınız:

- Ana müfredat derslerini takip etmek
- Her ders klasöründeki ödevleri denemek
- Daha derinlemesine öğrenmek için Jupyter not defterlerini keşfetmek
- Kendi veri bilimi projelerinizi oluşturmak

## 📚 Ek Kaynaklar

- [Ana Müfredat](../README.md) - 20 derslik eksiksiz kurs
- [Öğretmenler İçin](../for-teachers.md) - Bu müfredatı sınıfınızda kullanma
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Ücretsiz çevrimiçi öğrenme kaynakları
- [Python Belgeleri](https://docs.python.org/3/) - Resmî Python başvuru kaynağı

## 🤝 Katkıda Bulunma

Bir hata mı buldunuz ya da yeni bir örnek fikriniz mi var? Katkılarınızı memnuniyetle karşılıyoruz! Lütfen [Katkıda Bulunma Kılavuzumuza](../CONTRIBUTING.md).

---

**İyi öğrenmeler! 🎉**

Unutmayın: Her uzman bir zamanlar acemiydi. Adım adım ilerleyin ve hata yapmaktan korkmayın; hatalar öğrenme sürecinin bir parçasıdır!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->