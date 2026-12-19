# Yeniden üretilebilir bir Azure ML SDK v2 deneyi

## Yönergeler

Dersin kalp yetmezliği verilerini kullanın veya lisansı bulunan başka bir tablosal
sınıflandırma veri kümesi önerin; hedefi ve tahmin zamanını açıkça belirtin. Özel
hasta kayıtlarını kullanmayın. Bir veri sözlüğü, kaynak/lisansı/sağlama toplamı,
eğitim/test bölümü ve veri sızıntısını önlemek için özellikleri dışarıda bırakma gerekçesi hazırlayın.

Yerel şema/yük testi denetimlerini çalıştırın ve aşağıdakileri içeren bir SDK v2 AutoML işi oluşturun:
açık veri sürümleri, doğrulama metriği ve sınırlandırılmış işlem/süresi ayarları.
Basit bir temel yöntemle nasıl karşılaştıracağınızı açıklayın. Son test kümesini
model seçiminde kullanmayın.

Eğitimi çalıştırıp seçilen modeli yalnızca onaylı çalışma alanı, izinler, kota ve bütçe varsa
kaydedin. Kaynak/bölüm karmalarını, veri sürümünü, üst
ve alt iş kimliklerini, çözümlenmiş ortam sürümünü, metriği ve model sürümünü kaydedin.
İsteğe bağlı yönetilen HTTPS dağıtımı için ayrıca bütçe onayı, geçerli
istek/ve yanıt denetimleri ile kapsamı belirlenmiş temizliğin kanıtı gerekir. Modelin sınırlamalarını açıklayın;
klinik bir tahmin sistemi veya garantili etiketler olduğunu iddia etmeyin.

Erişiminiz yoksa yerel kanıtları gönderin ve canlı adımların her birini **engellendi**.
olarak işaretleyin. Dürüst bir çevrimdışı teslim öğrenme değerlendirme ölçütlerini karşılayabilir; bu, bulut
kabulü anlamına gelmez. Çalışmanızı [referansla](solution/notebook.ipynb).

## karşılaştırın

| Ölçüt | Üstün | Yeterli | Geliştirilmeli |
| --- | --- | --- | --- |
| Veri/değerlendirme tasarımı | Lisansı ve sağlama toplamını belirtir; özellikleri, tahmin zamanını, bölümü, metriği ve temel yöntemi gerekçelendirir. | Hedefi ve veri bölümünü bazı sınırlamalarla tanımlar. | Hedefin/gelecekteki bilgilerini sızdırır veya veri kökenini belirtmez. |
| SDK/yeniden üretilebilirlik | SDK v2'yi ve açık sürümleri kullanır; çevrimdışı şema/ve API denetimlerinden başarıyla geçer; canlı köken bilgisini veya açıkça engellenen adımları kaydeder. | Geçerli bir iş oluşturur ve girdilerin çoğunu kaydeder. | Kullanımdan kaldırılmış API'ler kullanır veya çalıştırılmamış adımların başarılı olduğunu iddia eder. |
| Yorumlama | Belirsizliği, sınıf dengesizliğini ve ayırılmış test verisinin kullanımını sonuç garantisi vermeden açıklar. | Sonuçları bir sınırlamayla birlikte bildirir. | Sıralama metriklerini klinik geçerlilik veya nedensellik olarak değerlendirir. |
| Maliyet/işlemleri | Sıfır dakikalık eğitim, sınırlandırılmış arama, isteğe bağlı sunum ve kapsamı belirlenmiş temizlik makbuzu kullanır (veya gerçekleştirilmemiş bir temizlik planını açıkça belirtir). | İşlem kaynaklarını ve temizliği açıklar ancak kalan maliyetleri gözden kaçırır. | Ücretli kaynakları hesaba katmaz veya kapsamı geniş bir silme işlemi önerir. |

## İsteğe bağlı ek öğrenme

Microsoft'un [Yeni Başlayanlar İçin Üretken Yapay Zekâ](https://github.com/microsoft/generative-ai-for-beginners)
uygulama geliştirmeye yönelik ayrı bir yol sunar. Notlandırılmayan bir okuma etkinliği olarak,
buradaki değerlendirme sorularını bu sınıflandırma görevinin metrikleri ve
ayrılmış test kümesiyle karşılaştırın. Azure ML SDK v2 iş akışının yerine bunu koymayın veya dağıtım için
bu karşılaştırma kapsamında ek kaynaklar kullanmayın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->