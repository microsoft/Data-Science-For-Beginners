# Küçük Bir Diyabet Araştırması

Bu ödevde, şu kaynaktan alınan küçük bir diyabet hastaları veri kümesiyle çalışacağız: [buradan](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Yönergeler

* Şunu açın: [ödev not defterini](assignment.ipynb) bir Jupyter not defteri ortamında
* Not defterinde listelenen tüm görevleri tamamlayın; bunlar şunlardır:
   * [ ] Tüm değerlerin ortalamalarını ve varyanslarını hesaplayın
   * [ ] BMI, BP ve Y için, kaydedilen SEX kategorisine göre kutu grafikleri çizin; bu koddan cinsiyet kimliği çıkarımında bulunmayın
   * [ ] Age, Sex, BMI ve Y değişkenlerinin dağılımı nasıldır?
   * [ ] Farklı değişkenlerle hastalığın ilerlemesi arasındaki korelasyonu test edin (Y)
   * [ ] Kaydedilen iki SEX kategorisi arasındaki Y ortalamalarını karşılaştırmak için iki yönlü Welch testi kullanın; test istatistiğini, p değerini ve sınırlılıkları bildirin

Bu ders dizininden, kök Python ortamını kullanarak çalıştırın. Paketle birlikte gelen veri kümesinde **442 satır ve 11 sütun**. Y, bir yıl sonraki hastalık ilerlemesinin nicel bir ölçüsüdür. Sayısal olarak kodlanmış olsa da SEX kategoriktir; bu nedenle aritmetik ortalaması anlamlı bir fiziksel nicelik değildir. S5, logaritması alınmış serum trigliseritlerini; S6 ise kan şekerini ifade eder.

## Referans sonuç

Şu [çözüm not defteri](solution/assignment.ipynb) kendi dizininden çalıştırılır. `solution` Özellikler arasında BMI ve S5, Y ile en yüksek pozitif korelasyona sahiptir. Welch testi yaklaşık olarak şu sonucu verir: `p = 0.3674`: önceden belirlenmiş 0,05 eşiğinde bu, ortalama Y değerlerinin farklı olduğuna dair yeterli kanıt olmadığı anlamına gelir; ortalamaların eşit olduğunun kanıtı ya da nedenselliğe ilişkin kanıt değildir. Yalnızca histogramlara bakarak bir dağılım ailesi kanıtlanamaz. Bu tarihsel gözlemsel çalışma tıbbi tavsiye niteliği taşımaz.
   
## Değerlendirme Ölçütleri

Üstün | Yeterli | Geliştirilmeli
--- | --- | -- |
Gerekli tüm görevler tamamlanmış, grafiklerle gösterilmiş ve açıklanmıştır | Görevlerin çoğu tamamlanmıştır; grafiklere ilişkin açıklamalar veya çıkarımlar ve/ya da elde edilen değerler eksiktir | Yalnızca ortalama hesaplama gibi temel görevler,/varyans ve temel grafikler tamamlanmıştır; verilerden hiçbir sonuç çıkarılmamıştır

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->