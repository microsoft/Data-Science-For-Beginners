# Python'da Veri İşleme Ödevi

Bu ödevde, meydan okumalarımızda geliştirmeye başladığımız kodu genişletmenizi isteyeceğiz. Ödev iki bölümden oluşuyor:

## COVID-19 Yayılım Modellemesi

 - [ ] Not defterindeki 5-6 ülke için dört günlük bildirilen vaka artış oranını, aynı tarihlerde karşılaştırarak çizin; bunun doğrulanmış bir Rₜ tahmini değil, bir vekil gösterge olduğunu belirtin
 - [ ] Ölüm ve iyileşme sayılarının, enfekte vaka sayısıyla nasıl ilişkili olduğunu inceleyin.
 - [ ] Kaydırılmış vaka//ölüm eğrilerini karşılaştırın; bildirim gecikmelerini ve anormallikleri tartışın. Toplu eğrilerin bir kişinin hastalık süresini neden belirleyemeyeceğini açıklayın.
 - [ ] Tanımlayıcı bir bildirilen ölüm//bildirilen vaka oranını, sıfır değerlerini açıkça/eksik olarak ele alarak hesaplayın. Bunun neden enfeksiyon ölüm oranı olmadığını ve eksik vaka tespiti ile takibin bu oranı nasıl etkilediğini açıklayın.

## COVID-19 Makalelerinin Analizi

- [ ] Farklı ilaçların birlikte görülme matrisini oluşturun ve hangi ilaçların sıklıkla birlikte kullanıldığını inceleyin (yani aynı özette adı geçen). İlaçlar ve tanılar için birlikte görülme matrisi oluşturan kodu değiştirebilirsiniz.
- [ ] Bu matrisi bir ısı haritası kullanarak görselleştirin.
- [ ] Ek hedef olarak, ilaçların birlikte görülmesini şu yöntemi kullanarak görselleştirin: [kord diyagramı](https://en.wikipedia.org/wiki/Chord_diagram). [Bu kütüphane](https://pypi.org/project/chord/) bir kord diyagramı çizmenize yardımcı olabilir.
- [ ] Başka bir ek hedef olarak, farklı ilaçların dozajlarını çıkarın (örneğin **400 mg** şu kullanımda *her gün 400 mg klorokin alın*) düzenli ifadeler kullanarak, farklı ilaçların farklı dozajlarını gösteren bir veri çerçevesi oluşturun. **Not**: ilaç adının metin içinde yakınında bulunan sayısal değerleri dikkate alın.

## Değerlendirme Ölçütleri

Üstün | Yeterli | Geliştirilmeli
--- | --- | -- |
Dört zaman serisi görevini ve ilaçların birlikte görülme/ısı haritasını tamamlar; girdi kaynaklarını ve sınırlamaları bildirir ve anlamlı değişmezleri denetler | Okunabilir grafikler ve bazı sınırlama açıklamalarıyla en az dört temel görevi tamamlar | Dörtten az temel görev tamamlanmıştır veya tıbbi/nedensel sonuçlar bu verilerle desteklenmemektedir |

Ek hedefler isteğe bağlıdır ve tam puan almak için gerekli değildir. Varsayılan sentetik özetlerle veya açıkça belirtilmiş gerçek bir CORD-19 sürümüyle çalışın; sentetik sonuçları hiçbir zaman biyomedikal bulgular gibi sunmayın.

## Referans denetimleri

İlaç//ilaçların birlikte görülmesi için ikili bir varlık matrisi oluşturun `present = df[medications].gt(0).to_numpy(dtype=int)` ve şunu hesaplayın: `present.T @ present`. Sonuç 11 × 11 boyutundadır, simetriktir ve negatif olmayan değerlerden oluşur; köşegeni, her ilaçtan söz eden özetlerin sayısına eşittir. Bir özette yinelenen sözler yalnızca bir kez sayılır.

COVID için her ülke//tarih toplamı, o ülkenin il satırlarının toplamına eşit olmalıdır. Paydalar sıfır olduğunda veya bildirim düzeltmeleri negatif olduğunda, eksik büyüme oranı pencerelerini eksik olarak bırakın. Gerçek anlık görüntü tarihlerini belirtin ve geçmişte bildirilen sayıları mevcut koşullardan ayırın. Belirsizliği iyi açıklamak, görsel olarak pürüzsüz bir eğriden daha önemlidir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->