# Maliit na Pag-aaral sa Diyabetis

Sa takdang-araling ito, gagamit tayo ng maliit na dataset ng mga pasyenteng may diyabetis na kinuha mula sa [dito](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Mga Tagubilin

* Buksan ang [notebook ng takdang-aralin](assignment.ipynb) sa isang kapaligiran ng Jupyter Notebook
* Kumpletuhin ang lahat ng gawaing nakalista sa notebook, gaya ng:
   * [ ] Kuwentahin ang mga mean at variance ng lahat ng value
   * [ ] Gumawa ng mga boxplot para sa BMI, BP, at Y ayon sa naitalang kategorya ng SEX; huwag ipagpalagay ang pagkakakilanlang pangkasarian batay sa code na ito
   * [ ] Ano ang distribusyon ng mga variable na Age, Sex, BMI, at Y?
   * [ ] Suriin ang ugnayan sa pagitan ng iba’t ibang variable at ng paglala ng sakit (Y)
   * [ ] Gumamit ng two-sided Welch test upang paghambingin ang mean na Y sa dalawang naitalang kategorya ng SEX; iulat ang statistic, p-value, at mga limitasyon

Patakbuhin mula sa direktoryo ng araling ito gamit ang root Python environment. Ang kasamang dataset ay may **442 row at 11 column**. Ang Y ay isang sukat na dami ng paglala ng sakit pagkaraan ng isang taon. Kategoryikal ang SEX sa kabila ng numerikong pagkakakodigo rito, kaya walang makabuluhang pisikal na kahulugan ang arithmetic mean nito. Ang S5 ay log ng serum triglycerides at ang S6 ay blood sugar.

## Sanggunian sa kinalabasan

Ang [notebook ng solusyon](solution/assignment.ipynb) ay tumatakbo mula sa `solution` direktoryo. Pinakamalaki ang positibong ugnayan ng BMI at S5 sa Y sa mga feature. Nagbabalik ang Welch test ng tinatayang `p = 0.3674`: sa paunang itinakdang threshold na 0.05, hindi ito sapat na ebidensya na magkaiba ang mean na Y; hindi ito patunay na magkapantay ang mga mean o ebidensya ng sanhi. Hindi sapat ang mga histogram lamang upang patunayan ang isang pamilya ng distribusyon. Ang makasaysayang obserbasyonal na pagsasanay na ito ay hindi payong klinikal.
   
## Pamantayan sa Pagmamarka

Napakahusay | Katamtaman | Nangangailangan ng Pagpapahusay
--- | --- | -- |
Kumpleto ang lahat ng kinakailangang gawain, naipakita ang mga ito sa pamamagitan ng mga grap at naipaliwanag | Karamihan sa mga gawain ay kumpleto, ngunit may mga paliwanag o konklusyon mula sa mga grap na/o nakuhang value na nawawala | Mga pangunahing gawain lamang, gaya ng pagkukuwenta ng mean/at variance at paggawa ng mga pangunahing grap, ang kumpleto; walang nabuong konklusyon mula sa datos

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->