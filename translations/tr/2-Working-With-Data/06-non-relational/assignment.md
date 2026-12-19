# Soda Kârları

## Talimatlar

Bu [Coca Cola Co. e-tablosu](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) bazı hesaplamalardan yoksun. Önce Excel veya LibreOffice Calc'te ayrı bir kopya açın. Temel çıkarma işlemleri ve `AVERAGE` her ikisinde de desteklenir, ancak biçimlendirme farklılık gösterebilir. Makroları devre dışı bırakın; bu alıştırmada makro gerekmez.

Göreviniz:

1. 15, 16, 17 ve 18. mali yılların brüt kârlarını hesaplamak
    - Brüt Kâr = Net Faaliyet Gelirleri - Satılan Malların Maliyeti
1. Tüm brüt kârların ortalamasını hesaplamak. Bunu bir işlev kullanarak yapmayı deneyin.
    - Ortalama = Brüt kârların toplamının mali yıl sayısına bölünmesi (10)
    - AVERAGE işleviyle ilgili [belgeler](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Veri kaynağı: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Değerlendirme ölçütleri

Üstün | Yeterli | Geliştirilmeli
--- | --- | -- |
Eksik dört kârın tamamı formüllerle hesaplanmış, on yıllık ortalama on sayısal kârı referans almış ve sonuçlardan biri bağımsız olarak kontrol edilmiş | Kârlar ve ortalama doğru, ancak formüller veya bağımsız kontrol eksik | Yıllar eksik, çıkarma işlemi yanlış veya ortalama yanlış aralık üzerinden hesaplanmış |

## Referans yöntemi

Her mali yıl sütunu için, Brüt Kâr satırına `=<revenue cell>-<cost cell>` girin ve ardından eksik dört yılın tümüne kopyalayın. Özet için `=AVERAGE(<ten gross-profit cells>)` kullanın ve aralığın etiket veya boş hücreler yerine on sayı içerdiğini kontrol edin. Başvuruların **aynı yıla**. `SUM` ait bu on kârın 10'a bölünmesiyle elde edilen değer `AVERAGE`.

Birlikte sunulan çalışma kitabında `=I4-I5` hücresine girin `I6` ve şu hücreye kadar doldurun `L6`. Beklenen kârlar (milyon USD) şunlardır: **26,812**, **25,398**, **22,155**, ve **20,086**. hücresinde `C8`, `=AVERAGE(C6:L6)` şu sonucu verir: **25.061,2 milyon USD**. Bağımsız olarak `=SUM(C6:L6)/10` kontrol edin. Bu değerler 2009–2018 mali yıllarına aittir; şirketin güncel mali durumunu göstermez.

Tamamlanmış çalışma kitabının ayrı bir kopyasını kaydedin ve dört kârı, on yıllık ortalamayı, formül başvurularını ve ekran görüntüsünü veya erişilebilir bir metin dışa aktarımını gönderin. ZIP kapsayıcısının başarıyla açılması, formüllerin yeniden hesaplandığını doğrulamaz.

Bakım sorumlularının tekrarlanabilir kontroller yapması için, `python 2-Working-With-Data/tests/validate_spreadsheets.py` depo kök dizininden LibreOffice Calc ve Poppler ile çalıştırın (`pdftotext` ve `pdftoppm`) yüklü olmalıdır. Bu işlem geçici kopyaları tamamlayıp yeniden hesaplar, bağımlı sonuçların güncellenip güncellenmediğini kontrol etmek için bir gelir girdisini değiştirir ve 16. dersin grafik örneğini ayrıca doğrular. Raporlar ve oluşturulan çıktılar `2-Working-With-Data/tests/artifacts/spreadsheets-*`konumuna kaydedilir. Bu başsız Calc denetimi, Excel kullanıcı arayüzüyle uyumluluk iddiasında bulunmaz veya öğrencinin özgün çalışma kitabını doldurmaz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->