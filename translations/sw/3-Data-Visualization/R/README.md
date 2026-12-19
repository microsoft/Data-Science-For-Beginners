# Taswira za data kwa kutumia R

Njia mbadala za R za Kiingereza zinajumuisha masomo ya 09–12 zikiwa na seti zilezile za data zilizojumuishwa kama mkondo wa Python. Somo la 13 linatumia [mradi wa mtandao wa JavaScript unaoshirikiwa](../13-meaningful-visualizations/README.md), si programu tofauti ya R.

Andaa usakinishaji wa R unaoungwa mkono kwa sasa ukiwa na **ggplot2 4.0 au toleo jipya zaidi** na **dplyr 1.1 au toleo jipya zaidi** kabla ya kuanza. Tumia mchakato wa vifurushi wa kioo cha CRAN kilichoidhinishwa na shirika lako/; mifano ya uchanganuzi haisakinishi vifurushi wala kupakua data kamwe. Huhitaji tidyverse, lubridate, colorspace, webr, au waffle kwa mifano hii.

## Endesha somo

Weka saraka ya kufanya kazi ya R iwe saraka iliyo na README ya somo hilo (kwa mfano `3-Data-Visualization/R/09-visualization-quantities`). Endesha `r` vitalu vyake vya msimbo kwa mpangilio katika kipindi kipya cha R. Njia za data kama vile `../../../data/birds.csv` ni za kadiri ya saraka hiyo. Picha zilizopo za vielelezo ni za zamani; msimbo hufafanua lebo, ujumlishaji na maana za chati za sasa.

Vifurushi vinavyohitajika vinaweza kukaguliwa bila kusakinisha chochote:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Thibitisha mifano ya Kiingereza

Kutoka kwenye mzizi wa hazina, ukiwa na Python na `Rscript` kwenye PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Kitekelezaji huchukua tu vizuizi vya R kutoka README nne za masomo ya Kiingereza, kisha hutekeleza kila mfuatano katika **mchakato mpya** `Rscript --vanilla` na kuchapisha vitu vya ggplot kwenye PDF, huku kikikagua jumla za seti za data na ujumlishaji. Hakitekelezi kamwe vizuizi vya usakinishaji vya shell/au maudhui yaliyotafsiriwa. Hati, PDF na kumbukumbu huandikwa chini ya `3-Data-Visualization/artifacts/r`; hakuna daftari chanzo wala kielelezo kinachofutwa au kubadilishwa.

Kukosekana kwa mazingira ya R au kifurushi ni **kizuizi cha uthibitishaji kilichofeli**, bali si ufaulu. Endesha amri hii kwenye mashine yenye R ili kukagua mabadiliko yako; majaribio ya daftari la Python au ya JavaScript hayathibitishi R. Tazama [rekodi ya uthibitishaji](../../VALIDATION.md) ili kuona tofauti kati ya upatikanaji wa mazingira ya wakati wa utekelezaji ya ndani na utekelezaji kamili wa majaribio ya CI ya R.

## Mazoezi na matokeo yanayotarajiwa

- [09: Kiasi](09-visualization-quantities/README.md): rekodi 443 za spishi za ndege; hesabu za kategoria zina jumla ya 443. Hifadhi vipimo vya mabawa vinavyotia shaka kwenye chanzo.
- [10: Usambazaji](10-visualization-distributions/README.md): rekodi 193 za spishi katika sehemu ya 1–60 g; vipindi vinavyolingana na lebo sahihi za hesabu.
- [11: Uwiano](11-visualization-proportions/README.md): uchunguzi 8,124 wa uyoga; 4,208 ni salama kuliwa na 3,916 ni sumu. Chati ya waffle yenye vigae 1,000 hutumia uzungushaji uliofafanuliwa wazi.
- [12: Mahusiano](12-visualization-relationships/README.md): uchunguzi 626 wa asali katika ngazi ya jimbo/na mwaka; jumla na mavuno yaliyopimwa kwa idadi ya makundi ya nyuki ni tofauti na bei ya wastani ya jimbo isiyopimwa kwa uzito.
- [13: Taswira za data zenye maana](13-meaningful-vizualizations/README.md): zoezi na kazi ya mtandao wa pamoja.

Kazi za ziada hubaki kuwa jukumu la mwanafunzi. Shughuli ya Excel ni zoezi la kukagua chati kwa mikono; kuendesha ukaguzi huu hakukamilishi shughuli hiyo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->