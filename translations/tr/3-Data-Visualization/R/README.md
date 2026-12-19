# R ile Görselleştirmeler

İngilizce R alternatifleri, Python öğrenim yolundakiyle aynı paketlenmiş veri kümelerini kullanarak 09–12. dersleri kapsar. 13. derste [paylaşılan JavaScript ağ projesi](../13-meaningful-visualizations/README.md)kullanılır; ayrı bir R uygulaması yoktur.

Başlamadan önce, şu anda desteklenen bir R kurulumunun yanı sıra **ggplot2 4.0 veya üzeri** ve **dplyr 1.1 veya üzeri** kurun. Kurumunuzun onayladığı CRAN yansısı/paket sürecini kullanın; analiz örnekleri hiçbir zaman paket yüklemez veya veri indirmez. Bu örnekler için tidyverse, lubridate, colorspace, webr ya da waffle gerekmez.

## Bir dersi çalıştırma

R çalışma dizinini, ilgili dersin README dosyasını içeren dizin olarak ayarlayın (örneğin `3-Data-Visualization/R/09-visualization-quantities`). Dersin `r` kod bloklarını yeni bir R oturumunda sırayla çalıştırın. Şu tür veri yolları `../../../data/birds.csv` bu dizine göredir. Mevcut illüstrasyon görselleri geçmişe aittir; kod güncel etiketleri, toplulaştırmayı ve grafik anlamını tanımlar.

Gerekli paketler, hiçbir şey yüklemeden denetlenebilir:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## İngilizce örnekleri doğrulama

Depo kök dizininden, Python ve `Rscript` PATH üzerinde olacak şekilde:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Çalıştırıcı yalnızca dört İngilizce ders README dosyasındaki R kod bloklarını çıkarır, her kod dizisini ayrı bir **yeni** `Rscript --vanilla` süreçte çalıştırır, ggplot nesnelerini PDF'ye yazdırır ve veri kümesi toplamlarıyla toplulaştırmayı denetler. Kabuk/yükleme kod bloklarını veya yerelleştirilmiş içeriği çalıştırmaz. Betikler, PDF'ler ve günlükler, yok sayılan `3-Data-Visualization/artifacts/r`dizininin altına yazılır; hiçbir kaynak not defterinin veya illüstrasyonun üzerine yazılmaz.

R çalışma zamanının ya da bir paketin eksik olması, **başarısız bir doğrulama kapısıdır**, başarılı bir doğrulama değildir. Değişikliklerinizi denetlemek için bu komutu R yüklü bir makinede çalıştırın; Python not defteri veya JavaScript testleri R'yi doğrulamaz. Yerel çalışma zamanı kullanılabilirliği ile tamamlanmış R CI çalıştırmaları arasındaki fark için deponun [doğrulama kaydına](../../VALIDATION.md) bakın.

## Alıştırmalar ve beklenen sonuçlar

- [09: Nicelikler](09-visualization-quantities/README.md): 443 kuş türü kaydı; kategori sayılarının toplamı 443'tür. Şüpheli kanat açıklığı gözlemlerini kaynakta koruyun.
- [10: Dağılımlar](10-visualization-distributions/README.md): 1–60 g alt kümesinde 193 tür kaydı; ortak aralıklar ve doğru sayım etiketleri.
- [11: Oranlar](11-visualization-proportions/README.md): 8.124 mantar gözlemi; 4.208 yenilebilir ve 3.916 zehirli. 1.000 döşemeli waffle grafiğinde açık yuvarlama kullanılır.
- [12: İlişkiler](12-visualization-relationships/README.md): 626 eyalet/yılı bal gözlemi; toplamlar ve koloni ağırlıklı verim, ağırlıksız ortalama eyalet fiyatından farklıdır.
- [13: Anlamlı görselleştirmeler](13-meaningful-vizualizations/README.md): ortak grafik alıştırması ve ödevi.

Ödevler öğrencinin kendi çalışması olarak kalır. Excel etkinliği, grafiklerin elle incelendiği bir alıştırmadır; bu denetimleri çalıştırmak etkinliği tamamlamaz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->