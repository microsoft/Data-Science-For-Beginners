# Bir Formdaki Verileri Değerlendirme

Bir müşteri, [küçük bir formu](../../../../2-Working-With-Data/08-data-preparation/index.html) müşteri tabanları hakkında bazı temel veriler toplamak için test ediyor. Topladıkları verileri doğrulamanız için bulgularını size getirdiler. Forma göz atmak için `index.html` sayfayı tarayıcıda açabilirsiniz.

Size bir [CSV kayıtlarından oluşan veri kümesi](../../../../data/form.csv) sağlandı. Bu veri kümesinde formdan gelen kayıtların yanı sıra bazı temel görselleştirmeler de yer alıyor. Müşteri, görselleştirmelerden bazılarının yanlış göründüğünü belirtti, ancak bunları nasıl düzelteceğinden emin değil. Verileri [ödev not defterinde](assignment.ipynb).

## Talimatlar

Doğru ve tutarlı bilgiler toplayacak şekilde form hakkında önerilerde bulunmak için bu dersteki teknikleri kullanın. 

## Değerlendirme ölçütleri

Üstün | Yeterli | Geliştirilmeli
--- | --- | -- |
Tutarsız eyalet/aylarını ve form doğrulama sorunlarını belirler, erişilebilir çözümler önerir, ham değerleri korur ve eksik/veya belirsiz girişleri açıklar | En az iki sorun bulur ve makul çözümler önerir, ancak kanıt sunmaz veya belirsizlikleri ele almaz | Her farklı yazımı yeni bir kategori olarak ele alır veya tahmin edilen değerleri sessizce siler/değerleri |

## Örnek yaklaşım

HTML, **kasıtlı olarak kusurlu bir örnektir**, ve dağıtım için kullanılacak bir üretim formu değildir. Ödev not defterini bu dizinden kök Python ortamını kullanarak çalıştırın; not defteri, şu dosyadan 10 satır ve 3 sütun yükler: `data/form.csv`.

Temizlemeden önce benzersiz `state` ve `birth_month` değerleri inceleyin. Doğrulanmış kısaltmaları ve eyaletlerin tam adlarını tek bir standart değere eşleyin, boşlukları/ve harf büyüklüğünü normalleştirin, ayları bilinen bir listeye göre doğrulayın. Ham sütunları koruyun, çözümlenmemiş değerleri işaretleyin ve temizlik öncesi/ve sonrası sayıları karşılaştırın; kategori toplamları ile eksik girişlerin toplamı yine de on satırın tümünü kapsamalıdır. Bir kişinin eyaletini veya doğum ayını uydurmayın.

Açık alan etiketleri, net biçimler, uygun seçim denetimleri, klavye erişimi ve yararlı hata mesajları önerin. Tarayıcı doğrulaması geri bildirimi iyileştirir, ancak gerçek bir uygulamada sunucuda da tekrarlanmalıdır. Yalnızca belirtilen bir amaç için gerekli bilgileri toplayın. Eşlemenizi, düzeltilmiş grafikleri ve gerekçelendirilmiş üç form önerinizi gönderin; gerçek müşteri verilerini göndermeyin.

## Ana not defteri alıştırması için örnek yanıt

Ayrı final TODO'su için `notebook.ipynb`, 13. satırda şu değer korunmalıdır: `customer_id=13` ve `purchase_amount=150.00`adını `Diana Prince`olarak normalleştirin, `U.S.A.` değerini `USA`olarak eşleyin ve 250 yaşını açıklama beklenene kadar eksik olarak işaretleyin. Kaydı şu değerle ekleyin: `pd.concat` ve normalleştirilmiş adla eşleşen her iki kaydı da inceleme için işaretleyin; yeni satın almayı silmeyin veya iki kaydın aynı kişiye ait olduğunu varsaymayın. Eksiksiz bir yanıt, her dönüşümü açıklar ve 13 kimliğin tümünü korur.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->