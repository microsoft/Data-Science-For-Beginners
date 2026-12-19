# Visualisoinnit R:llä

Englanninkieliset R-vaihtoehdot kattavat oppitunnit 09–12 samoilla Python-osuuden mukana toimitettavilla aineistoilla. Oppitunnilla 13 käytetään [yhteistä JavaScript-verkkoprojektia](../13-meaningful-visualizations/README.md), ei erillistä R-sovellusta.

Valmistele tuettu R-asennus, jossa on **ggplot2 4.0 tai uudempi** ja **dplyr 1.1 tai uudempi** ennen aloittamista. Käytä organisaatiosi hyväksymää CRAN-peilipalvelimen/pakettienhallintaprosessia; esimerkeissä ei koskaan asenneta paketteja eikä ladata aineistoja. Näitä esimerkkejä varten et tarvitse tidyverse-, lubridate-, colorspace-, webr- tai waffle-paketteja.

## Oppitunnin suorittaminen

Aseta R:n työhakemistoksi hakemisto, joka sisältää kyseisen oppitunnin README-tiedoston (esimerkiksi `3-Data-Visualization/R/09-visualization-quantities`). Suorita sen `r` koodilohkot järjestyksessä uudessa R-istunnossa. Aineistopolut, kuten `../../../data/birds.csv` ovat suhteessa kyseiseen hakemistoon. Olemassa olevat kuvituskuvat ovat historiallisia; koodi määrittää nykyiset tunnisteet, koostamisen ja kaavion semantiikan.

Vaaditut paketit voi tarkistaa asentamatta mitään:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Englanninkielisten esimerkkien validointi

Suorita komento tietovaraston juurihakemistosta, kun Python ja `Rscript` ovat PATH-muuttujassa:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Suoritusohjelma poimii R-koodilohkot vain neljästä englanninkielisestä oppituntien README-tiedostosta ja suorittaa kunkin kokonaisuuden **uudessa** `Rscript --vanilla` prosessissa, tulostaa ggplot-oliot PDF-tiedostoon ja tarkistaa aineistojen summat sekä koostamisen. Se ei koskaan suorita shell-asennuslohkoja eikä lokalisoitua sisältöä. Skriptit, PDF-tiedostot ja lokit kirjoitetaan ohitettuun hakemistoon/; lähdemuistikirjoja tai kuvituksia ei korvata. `3-Data-Visualization/artifacts/r`; lähdemuistikirjoja tai kuvituksia ei korvata.

Puuttuva R-ajonaikainen ympäristö tai paketti tarkoittaa **validoinnin epäonnistumista**, , ei hyväksyttyä tulosta. Tarkista muutoksesi tällä komennolla koneella, johon R on asennettu; Python-muistikirjojen tai JavaScriptin testit eivät validoi R:ää. Katso tietovaraston [validointitietueesta](../../VALIDATION.md) lisätietoja paikallisen ajonaikaisen ympäristön saatavuuden ja suoritettujen R CI -ajojen erosta.

## Harjoitukset ja odotetut tulokset

- [09: Määrät](09-visualization-quantities/README.md): 443 lintulajitietuetta; luokkien määrät summautuvat 443:een. Säilytä epäilyttävät siipivälihavainnot lähteessä.
- [10: Jakaumat](10-visualization-distributions/README.md): 193 lajitietuetta 1–60 g:n osajoukossa; käytä samoja luokkavälejä ja ilmoita havaintomäärät täsmällisesti.
- [11: Osuudet](11-visualization-proportions/README.md): 8 124 sienihavaintoa; 4 208 syötävää ja 3 916 myrkyllistä. 1 000 ruudun waffle-kaaviossa käytetään eksplisiittistä pyöristystä.
- [12: Yhteydet](12-visualization-relationships/README.md): 626 osavaltion/vuoden hunajahavaintoa; kokonaismäärät ja pesäkepainotettu tuotto eroavat painottamattomasta osavaltioiden keskihinnasta.
- [13: Merkitykselliset visualisoinnit](13-meaningful-vizualizations/README.md): yhteinen graafiharjoitus ja tehtävä.

Tehtävät ovat edelleen oppijoiden omaa työtä. Excel-harjoitus on manuaalinen kaavioiden tarkastelutehtävä; näiden tarkistusten suorittaminen ei tee sitä valmiiksi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->