# Veri kümelerini sınıflandırma

## Talimatlar

Bu ödevdeki yönergeleri izleyerek verileri belirleyin ve aşağıdaki veri türlerinin her birinden birini kullanarak sınıflandırın:

**Yapı türleri**: Yapılandırılmış, yarı yapılandırılmış veya yapılandırılmamış

**Değer türleri**: Nitel veya nicel 

**Kaynak türleri**: Birincil veya ikincil

Hangi bakış açısını kullandığınızı ve hangi alanları sınıflandırdığınızı belirtin. Her seçiminiz için tek cümlelik bir gerekçe verin; alanlar karışık olabilir ve savunulabilir alternatifler de kabul edilir. Tek başına dosya uzantısı yanıtı belirlemez.

1. Bir şirket satın alınmış ve artık bir ana şirketi var. Veri bilimcileri, ana şirketten müşterilerin telefon numaralarını içeren bir elektronik tablo aldı. 

Yapı türü:

Değer türü: 

Kaynak türü: 

---

2. Bir akıllı saat, kullanıcısının kalp atış hızı verilerini topluyor ve ham veriler JSON biçiminde.

Yapı türü:

Değer türü: 

Kaynak türü: 

---

3. CSV dosyasında saklanan, çalışanların iş yeri moraline ilişkin bir anket. 

Yapı türü:

Değer türü: 

Kaynak türü: 

---

4. Astrofizikçiler, bir uzay sondası tarafından toplanan gökada veritabanına erişiyor. Veriler her gökadadaki gezegen sayısını içeriyor.

Yapı türü:

Değer türü: 

Kaynak türü: 

---

5. Kişisel finans uygulaması, kullanıcının net varlığını hesaplamak için kullanıcının finansal hesaplarına API'ler aracılığıyla bağlanıyor. Kullanıcılar tüm işlemlerini satır ve sütunlardan oluşan, elektronik tabloya benzeyen bir biçimde görebiliyor.

Yapı türü:

Değer türü: 

Kaynak türü: 

## Değerlendirme ölçütleri

Üstün | Yeterli | Geliştirilmeli
--- | --- | -- |
Beş senaryonun tümünü sınıflandırır, alan türlerini ve araştırmacının bakış açısını açıklar, belirsizlikleri gerekçelendirir | En az üç senaryo için savunulabilir sınıflandırmalar ve gerekçeler sunar | Desteklenmeyen etiketler kullanır veya üçten az senaryoyu ele alır |

## Gerekçelendirme örnekleri

1. **Müşteri telefon numaraları**: Yapılandırılmış elektronik tablo; nitel tanımlayıcılar; verileri alan analistler için ikincil. Telefon numaraları üzerinde aritmetik işlem yapmak anlamlı değildir.
2. **Saat ölçümleri**: Yarı yapılandırılmış JSON (veya sabit bir şema uygulanıyorsa yapılandırılmış); nicel kalp atış hızı verileri ve zamansal zaman damgaları; bu çalışma için ölçümleri toplayan kullanıcı açısından birincil, verileri yeniden kullanan araştırmacı açısından ikincil.
3. **Moral anketi**: Yapılandırılmış CSV; puanlama ölçekleri için sıralı kategoriler ve nitel serbest metin içerir. Kategoriler arasındaki aralıkların eşit olduğunu varsaymak yerine, puanlar gerekçeli bir analiz gerektirir. Anketi yürüten ekip için birincil; yeniden kullanıldığında ikincildir.
4. **Gökada veritabanı**: Yapılandırılmış tablo; nicel sayımlar ve nitel gökada tanımlayıcıları içerir; verileri toplayan görevin çalışması için birincil, diğer analistler için ikincildir. Ölçümlerin belirtilen gezegen sayılarını gerçekten destekleyip desteklemediği ayrı bir veri kalitesi sorusudur.
5. **Finans uygulaması**: Nicel tutarlar, nitel hesap tanımlayıcıları ve zamansal tarihler içeren yapılandırılmış işlem tablosu. İşlemleri banka topladığı için uygulamanın analizinde genellikle ikincildir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->