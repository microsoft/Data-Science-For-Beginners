# Mga Visualization gamit ang R

Sinasaklaw ng mga alternatibong R sa Ingles ang mga aralin 09–12 gamit ang parehong mga naka-bundle na dataset gaya ng Python track. Ginagamit ng Aralin 13 ang [pinagsasaluhang proyekto ng network sa JavaScript](../13-meaningful-visualizations/README.md), hindi isang hiwalay na R application.

Maghanda ng kasalukuyang sinusuportahang pag-install ng R na may **ggplot2 4.0 o mas bago** at **dplyr 1.1 o mas bago** bago magsimula. Gamitin ang inaprubahan ng inyong organisasyon na proseso para sa mga package sa CRAN mirror/; hindi kailanman nag-i-install ng mga package o nagda-download ng data ang mga halimbawa ng pagsusuri. Hindi kailangan ang tidyverse, lubridate, colorspace, webr, o waffle para sa mga halimbawang ito.

## Magpatakbo ng aralin

Itakda ang working directory ng R sa direktoryong naglalaman ng README ng araling iyon (halimbawa `3-Data-Visualization/R/09-visualization-quantities`). Patakbuhin ang mga `r` Ang mga path ng data gaya ng `../../../data/birds.csv` ay relatibo sa direktoryong iyon. Luma na ang mga kasalukuyang larawan para sa ilustrasyon; itinatakda ng code ang kasalukuyang mga label, pagsasama-sama, at semantika ng chart.

Masusuri ang mga kinakailangang package nang walang ini-install:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Patunayan ang mga halimbawa sa Ingles

Mula sa root ng repository, kung may Python at `Rscript` nasa PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Kinukuha ng runner ang mga R fence lamang mula sa apat na README ng mga aralin sa Ingles, at pinapatakbo ang bawat pagkakasunod-sunod sa isang **bagong** `Rscript --vanilla` proseso, inilalabas ang mga ggplot object bilang PDF, at sinusuri ang mga kabuuan ng dataset at pagsasama-sama. Hindi nito kailanman pinapatakbo ang mga shell install fence o naka-localize na nilalaman. Isinusulat ang mga script, PDF, at log sa ilalim ng hindi sinusubaybayang/direktoryo `3-Data-Visualization/artifacts/r`; walang napapatungan na source notebook o larawan para sa ilustrasyon.

Ang nawawalang R runtime o package ay nangangahulugang **bagsak ang gate ng validation**, at hindi ito pasado. Patakbuhin ang command na ito sa makinang may R upang suriin ang mga pagbabago mo; hindi napatutunayan ng mga Python notebook o JavaScript test ang R. Tingnan ang [talaan ng validation](../../VALIDATION.md) ng repository para sa pagkakaiba ng pagkakaroon ng runtime sa lokal na makina at pagkumpleto ng mga R CI run.

## Magsanay at mga inaasahang resulta

- [09: Mga Dami](09-visualization-quantities/README.md): 443 tala ng species ng ibon; kabuuang 443 ang mga bilang ayon sa kategorya. Panatilihin sa source ang mga kahina-hinalang obserbasyon sa lawak ng pakpak.
- [10: Mga Distribusyon](10-visualization-distributions/README.md): 193 tala ng species sa subset na 1–60 g; pare-parehong mga bin at tapat na mga label ng bilang.
- [11: Mga Proporsyon](11-visualization-proportions/README.md): 8,124 obserbasyon ng kabute; 4,208 nakakain at 3,916 nakalalason. Gumagamit ang waffle na may 1,000 tile ng tahasang pag-round.
- [12: Mga Ugnayan](12-visualization-relationships/README.md): 626 obserbasyon ng pulot ayon sa estado/at taon; magkaiba ang mga kabuuan at ani na binigyan ng timbang ayon sa dami ng kolonya sa walang-timbang na karaniwang presyo ng pulot kada estado.
- [13: Mga Makabuluhang Visualization](13-meaningful-vizualizations/README.md): pinagsasaluhang pagsasanay at takdang-aralin sa graph.

Gawain ng mga mag-aaral ang mga takdang-aralin. Manu-manong pagsasanay sa pagsusuri ng chart ang aktibidad sa Excel; hindi ito natatapos sa pagpapatakbo ng mga pagsusuring ito.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->