# Bulutta Veri Bilimi

![bulut-görseli](../../../translated_images/tr/cloud-picture.f5526de3c6c6387b.webp)

> Fotoğraf: [Jelleke Vanooteghem](https://unsplash.com/@ilumire) kaynak: [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Veri veya eğitim iş yükleri bir dizüstü bilgisayarın kapasitesini aştığında bulut kaynakları yardımcı olabilir.
Bu üç ders önce bulutu tanıtıyor, ardından Azure Machine Learning Studio ve desteklenen Python SDK
v2 ile klasik tablo sınıflandırmasını inceliyor.
v2 (`azure-ai-ml`). Tarihî kalp yetmezliği veri kümesi, kalp yetmezliği olan hastalarda **takip süresi boyunca gerçekleşen ölümleri
kaydeder;**, kalp krizlerini veya
kalp yetmezliğinin başlangıcını değil. Bu, eğitim amaçlı bir örnektir; klinik karar aracı değildir.

Her iki yol da aynı veri/şeması sözleşmesini ve isteğe bağlı yönetilen HTTPS dağıtımını kullanır.
Yerel hazırlık ve SDK nesne kontrolleri için Azure hesabı gerekmez. Canlı eğitim
ve dağıtım için açık çalışma alanı, izin, kota ve bütçe
onayı gerekir; bunlar **henüz** çevrimdışı kontrollerle doğrulanmamıştır.

![proje-şeması](../../../translated_images/tr/project-schema.420e56d495624541.webp)

## Konular

1. [Veri Bilimi için neden Bulut kullanmalı?](17-Introduction/README.md)
2. [Bulutta Veri Bilimi: "Az kodlu/Kodsuz" yöntem ](18-Low-Code/README.md)
3. [Bulutta Veri Bilimi: "Azure ML SDK" yöntemi ](19-Azure/README.md)

## İsteğe bağlı ek öğrenme

Microsoft'un [Yeni Başlayanlar için Üretken Yapay Zekâ](https://github.com/microsoft/generative-ai-for-beginners)
üretken yapay zekâ uygulamaları geliştirmeyi ele alıyor. Bu, ayrı ve isteğe bağlı bir öğrenme
yoludur; bu modüldeki Azure Machine Learning Studio ve SDK v2 ile klasik tablo makine öğrenimi için bir ön koşul ya da alternatif değildir.
Azure Machine Learning Studio ve SDK v2 ile klasik tablo makine öğrenimidir.

## Teşekkürler

Bu dersler ☁️ ve 💕 eşliğinde [Maud Levy](https://twitter.com/maudstweets) ve [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Bulut örneklerinde kullanılan veri kümesi [UCI Kalp Yetmezliği Klinik Kayıtları Veri Kümesi](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
lisansı [CC BY 4.0'tır](https://creativecommons.org/licenses/by/4.0/).
19. derste, her iki bulut dersinde kullanılan kaynak dosya ve sağlama toplamı açıkça belirtilir. Veri kümesinin ayrıca
bir [Larxel tarafından paylaşılan Kaggle yansıması](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
da vardır; denetlenen kaynak dosyanın baytları yerine bir yansının baytlarını sessizce kullanmayın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->