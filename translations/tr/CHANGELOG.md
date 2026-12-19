# Değişiklik günlüğü

Bu değişiklik günlüğünde, İngilizce müfredatta öğrenenleri etkileyen değişiklikler ve
müfredatı korumak için kullanılan kontroller kaydedilir. Kursa geri dönüyorsanız
en yeni kayıttan başlayın.

Dersler arasında bir rota için [çalışma kılavuzunu](study_guide.md).
tekrarlanabilir komutlar ve her kontrolün sınırları için
[VALIDATION.md](VALIDATION.md)kullanın. Yayınlanmamış bir kayıt,
değişikliklerin birleştirildiği veya dağıtıldığı anlamına gelmez.

## Yayınlanmamış

Kurs ve kurulumla ilgili sorular artık
[özel Discord kanalında](https://aka.ms/foundry/discord).
soruluyor. Tekrarlanabilir hatalar ve özellik istekleri GitHub Issues'ta, güvenlik
bildirimleri ise açıklandığı gibi gizli kalmaya devam ediyor: `SECURITY.md`.

Bu Studio takip düzeltmeleri ve doğrulama notları,
aşağıdaki birleştirilmiş yenilemeye dahil edilmedi.

### Studio takip çalışmaları

- **PDF düzeni**: Kenar boşlukları eklendi ve okunabilirliği artırmak için başlıkların kendilerinden sonraki
  içerikle birlikte kalması sağlandı.
- **Studio oturum açma yönergeleri**: Studio'nun CLI
  kimliğini paylaştığını varsaymak yerine onaylı hesabı kullandığını doğrulayan kontrollerle birlikte tam tarayıcıda oturum açma yönergeleri eklendi.
  kimliği.
- **Hizmet sunumu doğrulama kanıtı**: Düzeltilmiş canlı takip çalışması, hem SDK hem de kimliği doğrulanmış HTTPS üzerinden geçerli
  ve hatalı istekleri doğruladı; kapsamı belirlenmiş temizleme de doğrulandı. Studio kullanıcı arayüzü kanıtları, bu canlı
  hizmet sunumu kontrollerinden ve çevrimdışı hata işleme regresyonlarından ayrı tutuluyor.
  hizmet sunumu kontrollerinden ve çevrimdışı hata işleme regresyonlarından ayrı tutuluyor.
- **Studio'ya veri yükleme**: Yalnızca CSV dosyası kullanılmasına ilişkin yönergeler, mevcut
  Tablo (mltable) sihirbazına göre düzeltildi. Yalnızca hazırlanmış eğitim klasörünü yükleyin; bu klasör
  CSV dosyasını ve onun `MLTable` okuma yönergelerini içermelidir; ayırma verilerini yerel ortamda tutun.
- **Sınıflandırma hedefi şeması**: Hazırlama yardımcı aracı artık MLTable yönergelerinde
  dönüştürme işlemini açıkça `DEATH_EVENT` bir tamsayıya dönüştürecek şekilde belirtiyor. Studio, değerleri 0 ve 1 olmasına rağmen
  çıkarımla belirlenen ondalık etiketleri reddetti.
  Düzeltme, CSV baytlarını ve ayrılmış veri kümesini koruyor; mevcut varlıklar
  üzerine yazılmak yerine yeni bir sürüm gerektiriyor. Studio, düzeltilmiş Integer hedefini doğruladı.
  Kılavuzda ayrıca güncellenen varlıklar yeniden seçiliyor
  ve veri seçimi değiştirildikten sonra doğrulama katları yeniden denetleniyor.
- **Studio iş sınırları**: Arayüzdeki 15 dakikalık asgari deneme
  zaman aşımı ve ayrı yığınlama denetimi belgelendi. SDK'daki beş dakikalık denemeler ve
  her iki topluluk yönteminin açıkça devre dışı bırakılması farklı bir profildir;
  arama zaman aşımları da asgari sıfır küme boyutu da harcama sınırını garanti etmez.
- **Studio sonuçlarını inceleme**: Yalnızca gezinmeye dayalı kanıtlar yerine tamamlanmış bir tarayıcı gönderimli
  deney, karmaşıklık matrisi yorumu, MLflow çalışma zamanı incelemesi
  ve model kaydı eklendi. Gelişmiş dağıtım
  yönergeleri artık Entra/özel puanlama desteğini, kullanılabilirlikten
  ayrıştırıyor: tam olarak seçilmiş ortam sürümü listelenmiyorsa
  incelenmemiş daha yeni bir çalışma zamanı değil, açıkça belirtilen SDK yedeği gerekir.
- **Studio hizmet sunumu kanıtı**: Studio'da eğitilen model SDK
  ve kimliği doğrulanmış HTTPS üzerinden geçerli ve hatalı isteklerle doğrulandı. Tarayıcının
  Test panelinde bunun yerine bir ağ hatası görüntülendi; kılavuz bu çözümlenmemiş kullanıcı arayüzü yolunu
  kaydediyor, ancak hizmet kontrollerinin tarayıcıda çıkarım yapıldığını kanıtladığını iddia etmiyor
  veya daha zayıf kimlik doğrulamasını önermiyor.

## 2026-12-11

İngilizce yenileme şu tarihte birleştirildi:
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Mevcut 20 derslik yapıyı ve klasik Azure Machine Learning
izini korurken örnekleri, açıklamaları ve doğrulamayı güncelliyor.

Çeviriler ve oluşturulan çeviri bölümleri bu yenilemenin dışındadır.
Mevcut öğrenen alıştırmaları alıştırma olarak kalıyor: otomatik kontrolleri geçirmek
için kasıtlı TODO'lar doldurulmadı.

### Eklendi

- **Başlangıç düzeyinde bir çalışma kılavuzu**: On haftalık bir rota, ders kontrol noktaları, aşamalı
  Python örnekleri, alıştırma açıklamaları ve isteğe bağlı devam niteliğindeki Microsoft
  başlangıç kursları.
- **Açık doğrulama kapsamı**: Envanterler çalıştırılabilir
  başvuruları, alıştırma kurulumlarını, boş başlangıç dosyalarını ve ayrı/R Cloud yollarını birbirinden ayırır.
  Not defteri yürütmesi yeni çekirdekler kullanır ve sonuçları
  checkout dışına yazar.
- **Regresyon kontrolleri**: Testler; giriş düzeyindeki betikleri, yerel SQL verilerini,
  istatistikleri, pandas ile hazırlığı, R hesaplamalarını, grafikleri, sınavları, tarayıcı
  rotalarını, grafik davranışını, PDF teslimini ve çevrimdışı Azure SDK sözleşmelerini kapsar.
- **Markdown ve iş akışı kalite kapıları**: Yalnızca İngilizce kontrolleri belge
  yapısını ve yerel başvuruları kapsar. PR kontrolleri ayrıca iş akışı sözleşmelerini,
  iş akışı sözdizimini ve hata durumunda tarayıcı temizliğini doğrular.
- **Gerçek elektronik tablo motoruyla kontroller**: Kullan-at çalışma kitabı kopyaları
  yeniden hesaplanır ve grafikleri bir Linux CI profilinde oluşturulur; değiştirilen girdi
  durumları, eski formül sonuçlarını ve grafik serilerini saptar.
- **İsteğe bağlı NoSQL doğrulaması**: Ayrı bir Cosmos SDK profili ve çalıştırıcısı
  dersin içe aktarımlarını, sorgularını ve ret durumlarını denetler. PR'lar yalnızca çevrimdışı
  fikstür/yalıtım kontrollerini çalıştırır; canlı test için yetkilendirilmiş, özel bir
  hedef ve açıkça belirlenmiş temizleme sorumluluğu gerekir.
- **Tekrarlanabilir profiller**: Linux ve Windows kontrolleri Python 3.12, 3.13
  ve tam 3.13.5 öğretim temel sürümünü kapsar; ayrıca pandas 3
  uyumluluğu da kontrol edilir. Daha eski ve tam olarak belirtilmiş temel sürüm, güncel güvenlik yamalarından
  kaçınılması gerektiği anlamına gelmez.

### Değiştirildi

- **Klasik Azure ML dersleri**: Eski SDK v1 iş akışı, SDK v2 istemcileriyle
  değiştirildi; sürümlenmiş veri girdileri, sınırlandırılmış AutoML işleri ve kimliği doğrulanmış
  uç nokta sözleşmeleri eklendi. Bulut izinleri, kota, çalışma zamanı sınırları ve
  temizleme açıkça belirtildi.
- **Öğrenme yönergeleri**: Kurulum, sorun giderme ve öğretmen
  yönergeleri güncellendi; depoda Dev Container bulunmadığı,
  sınav geliştirmesinin mevcut davranışı ve Docsify'ın ağ gereksinimleri dahil edildi.
- **Araçlar ve hizmetler hakkında bağlam**: Tarihsel kaynaklar ve kullanımdan kaldırılmış hizmetler,
  desteklenen öğrenme yollarından ayrıştırıldı. İlgili üretken yapay zekâ
  materyali, klasik ML'nin yerine geçmez; isteğe bağlı bir devam çalışmasıdır.
- **Bakım sorumlularına yönelik yönergeler**: Güncellendi `AGENTS.md` gerçek
  ortamları, yalnızca İngilizce olan sınırları, kaynak envanterlerini ve doğrulama
  sorumluluklarını açıklayacak şekilde.

### Düzeltildi

- **Analiz ve hazırlık**: İstatistik açıklamaları ve SQL
  örnekleri, pandas toplulaştırma/ve atama davranışı, takvim işleme ve
  terminalin başlangıç dizinine bağlı yollar düzeltildi. Ortalama atama artık sütun bazında ortalamaları ve tümüyle eksik sütunları doğru biçimde açıklıyor.
  artık sütun bazında ortalamaları ve tümüyle eksik sütunları doğru biçimde açıklıyor.
- **Verileri yorumlama**: Tür sayılarını popülasyon
  yoğunluğundan, Tehdide Yakın'ı tehdit altındaki kategorilerden, ilişkiyi
  nedensellikten ve metin duygu analizini kişinin ruh hâline ilişkin kanıtlardan ayırdı.
- **Görselleştirme ve sınavlar**: Başvuru grafiklerindeki bağlantılar,
  grafik yorumları ve belirsiz ya da hatalı İngilizce yanıt anahtarları düzeltildi;
  sınav tanımlayıcıları ve kasıtlı başlangıç durumu korundu.
- **Teslim**: Kullanımdan kaldırılmış Static Web Apps yönlendirme yapılandırması değiştirildi,
  izlenen sınav çıktısı yeniden oluşturuldu ve PDF/bağlantısı kontrolleri güçlendirildi.
- **Kaynak envanteri**: Oluşturulan `artifacts` dizinler hariç tutularak yerel
  doğrulama çıktısının müfredat kaynağı sanılması önlendi.
- **Hizmet sunumu sözleşmeleri**: Model imzasını dikkate alan bir puanlama bağdaştırıcısı,
  yapılandırılmış geçersiz istek yanıtları, doğrulanmış model yapıtı meta verileri
  ve sınırlandırılmış Azure işlem beklemeleri eklendi. Canlı kanıt, çevrimdışı hata işleme regresyonlarından ayrı tutuluyor.
  ve sınırlandırılmış Azure işlem beklemeleri eklendi. Canlı kanıt, çevrimdışı hata işleme regresyonlarından ayrı tutuluyor.

### Güvenlik temeli ve birleştirme

- **Güvenlik ön koşulu**: Bu çalışma, daha önceki güvenlik güncellemesini
  de içeriyor: [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  şunlar dahil: `css-what` geçersiz kılma. Bu güncelleme bir ön koşuldur; bu değişiklik günlüğüyle sunulan yeni bir
  güvenlik düzeltmesi değildir.
- **Markdown bağımlılık güvenliği**: Doğrulayıcının math bağımlılığı,
  yamalanmış KaTeX 0.18.2 sürümüyle sınırlandırıldı ve mevcut güven ayarlarının devralınmasını denetleyen regresyon kontrolleri eklendi;
  mevcut ön uç uyumluluk profili değiştirilmedi.
- **Tek bir yenileme PR'ı**: Şu kaynaktaki birbirini tamamlayan iyileştirmeler
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  şuna dahil edildi: #877. Yinelenen PR, dalı ve
  geçmişi korunarak kapatıldı.
- **Katkıda bulunanların düzeltmeleri korundu**: Şunun yararlı amacı:
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  @kmsudhir tarafından ve
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  @aman7052 tarafından yapılan çalışmalar, sütun bazında ortalama açıklaması da dahil olmak üzere birleştirilmiş yenilemede ele alındı.
  Bu PR'lar, inceleme ve onayın ardından yerlerine yenileri geçtiği için
  dalları korunarak kapatıldı.

### Doğrulama sınırları

- **Yerel kontroller ile canlı hizmetler birbirinden farklıdır**: Başarılı bir derleme veya
  çevrimdışı SDK testi; Azure izinlerinin, model kaydının,
  dağıtılmış çıkarımın ya da mevcut Studio arayüzünün çalıştığını kanıtlamaz.
- **Elektronik tablo ve tarayıcı davranışları çalıştırılarak doğrulanmalıdır**: Çalışma kitabının yapısı,
  yeniden hesaplama yapıldığını kanıtlamaz; başarılı ve boş bir tarayıcı sayfası da
  kurs rotalarının ve etkileşimlerinin çalıştığını kanıtlamaz.
- **Kanıt, belirli bir revizyona aittir**: Test edilen commit için tam komutları, yazılım
  sürümlerini, sonuçları ve çözümlenmemiş kontrolleri kaydedin. Daha sonraki düzenlemeler için kanıt saymak yerine
  PR'ın güncel kanıtlarını kullanın; önceki başarılı bir çalıştırmayı
  dayanak olarak görmeyin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->