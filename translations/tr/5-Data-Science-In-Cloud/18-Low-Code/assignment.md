# Düşük kodlu bir sınıflandırma deneyi planlayın ve değerlendirin

## Talimatlar

Ders veri kümesini kullanın veya lisanslı, kişisel olmayan bir tablo veri kümesi önerin.
Hedefi, tahmin zamanını ve kaynağı açıklayın;/lisansı, sütun türlerini ve veri sızıntısı
risklerini belirtin. Ayrı eğitim ve nihai test verileri hazırlayın ve değerlendirme
ölçütünü ve basit bir temel modeli gerekçelendirin.

Yapılandırın (veya erişiminiz yoksa belgeleyin) sınırlandırılmış bir Azure ML Studio AutoML işini:
sürümlendirilmiş veri, sıfır minimum/eğitim düğümü, eşzamanlı tek deneme ve
açık zaman/ve deneme sınırları. Canlı yürütme için onaylanmış çalışma alanı, roller,
kota ve bütçe gerekir. Gerçek veri/modeli/ortamı/iş kimliklerini ve ölçümleri yalnızca çalıştırdıysanız kaydedin;
aksi takdirde bu adımları **engellenmiş**.

olarak işaretleyin. Yönetilen HTTPS dağıtımı isteğe bağlıdır ve ayrı bir bütçe gerektirir. Gerçekleştirilirse,
kimliği doğrulanmış isteğin/yanıt biçimini ve hatalı girdi işlemesini kontrol edin,
nihai bekletilen veri kümesini yeniden ayarlama yapmadan değerlendirin ve kapsamı belirlenmiş temizliği doğrulayın. Neden bu
modelin bir klinik aracı olmadığını açıklayın. Belirli bir algoritmanın veya etiketin
garantili olduğunu iddia etmeyin.

## Değerlendirme ölçütleri

| Ölçüt | Üstün | Yeterli | Geliştirilmeli |
| --- | --- | --- | --- |
| Veri sözleşmesi | Lisansı/ve kaynağı belirtir, şemayı ve sürümleri kontrol eder, tahmin zamanını ve hariç tutulan veri sızıntısını açıklar. | Hedefi tanımlar ve sütunların çoğunu kontrol eder. | Kaynak bilgisi eksiktir veya geleceğe ait/hedef sızıntısı içerir. |
| Deney | Tekrarlanabilir, sınırlandırılmış ayarlar; gerekçelendirilmiş doğrulama/bekletme verisi ve temel model; canlı kanıtları veya açık engelleri kaydeder. | Temel ayarları açıklar, ancak bazı sınırları veya kanıtları atlar. | Kontrolsüz varsayılan ayarları kullanır veya başarılı bir yürütme gerçekleştiğini uydurur. |
| Yorumlama | Ölçütü, dengesizliği, belirsizliği ve nedensel olmayan açıklamaları açıklar. | Sonuçları bir sınırlamayla birlikte raporlar. | Liderlik tablosundaki en iyi sonucu gerçek dünyadaki güvenliğin kanıtı sayar. |
| Operasyonlar | İsteğe bağlı sunum yetkilendirilmiştir; kapsamı belirlenmiş temizlik ve kalan maliyetler kaydedilir ya da dürüstçe planlanır, ancak uygulanmaz. | Temizliği içerir, ancak bazı kaynakları gözden kaçırır. | Çalışan kaynakları hesaba katmaz veya kapsamı geniş silme işlemi önerir. |

## İsteğe bağlı ek öğrenme

Microsoft'un [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
kaynaklarını okuyarak içerik üretmeyi tablo biçimindeki bir sınıflandırma hedefini tahmin etmekle karşılaştırın.
Bu ayrı konu burada değerlendirilmez ve ek dağıtım gerektirmez;
bu ödevi klasik Azure ML Studio üzerinde tutun.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->