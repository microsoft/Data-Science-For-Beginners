# Suhteiden visualisointi: kaikki hunajasta 🍯

|![ Sketchnote-kuvitus: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/fi/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Suhteiden visualisointi – _Sketchnote-kuvitus: [@nitya](https://twitter.com/nitya)_ |

Jatka luontoaiheisten esimerkkien parissa tutkimalla hunajantuotannon, yhdyskuntien määrän, sadon ja hinnan välisiä suhteita aineistossa, joka on johdettu lähteestä [Yhdysvaltain maatalousministeriö](https://www.nass.usda.gov/About_NASS/index.php). Rivien tiedot koskevat osavaltioita ja vuosia, eivät hunajalajikkeita.

Aineisto sisältää 626 osavaltion raportointi/vuosihavaintoa vuosilta 1998–2012. Sarakkeissa on yhdyskuntien määrät, sato yhdyskuntaa kohti, kokonaistuotanto, varastot, hinta naulaa kohti ja tuotannon arvo. Kaikki osavaltiot eivät ole mukana jokaisena vuonna.

Voit selvittää, miten tuotanto ja hinta vaihtelevat osavaltion sisällä, tai vertailla satoa yhdyskuntaa kohti eri osavaltioiden välillä. Ajanjakso osuu yhteen raporttien kanssa, jotka käsittelevät ilmiötä nimeltä [yhdyskuntien romahdushäiriö](https://npic.orst.edu/envir/ccd.html), mutta tämä aineisto ei sisällä suoria mittauksia kyseisestä häiriöstä, taudeista tai yksittäisten mehiläisten terveydestä.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Käytä ggplot2:n `geom_point()` ja `geom_line()` tutkiaksesi [tilastollisia suhteita](https://ggplot2.tidyverse.org/). Aloita yksittäisistä havainnoista ja kokoa sitten erikseen yhteen vuosittaisessa viivakaaviossa tarvittavat arvot.

## Hajontakaaviot

Näytä hajontakaaviolla, miten hunajan hinta on muuttunut osavaltioittain vuodesta toiseen. ggplot2:n avulla `ggplot` ja `geom_point`, osavaltioiden tiedot ryhmittyvät kätevästi, ja kaaviossa näkyvät datapisteet sekä kategorisille että numeerisille tiedoille. 

Aloitetaan tuomalla aineisto:

Käynnistä R tässä oppitunnin hakemistossa, kun `ggplot2` on jo asennettu; katso [R:n asennus- ja validointiopas](../README.md). Aineiston 626 havaintoa kattavat 44 raportointiosavaltiota vuosina 1998–2012, mutta kattavuus vaihtelee vuosittain. Tuotannon yksikkö on pauna, sadon yksikkö paunaa yhdyskuntaa kohti ja hinnat ovat nimellisiä Yhdysvaltain dollareita paunaa kohti (eikä niitä ole korjattu inflaation mukaan). Tämä historiallinen aineisto ei voi osoittaa mehiläisten terveyden muutosten syitä eikä kuvata nykytilannetta.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Hunaja-aineistossa on useita kiinnostavia sarakkeita, kuten vuosi ja hinta paunaa kohti. Tutkitaan aineistoa Yhdysvaltain osavaltioittain ryhmiteltynä:

| osavaltio | yhdyskuntien määrä | sato yhdyskuntaa kohti | kokonaistuotanto | varastot   | hinta paunaa kohti | tuotannon arvo | vuosi |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Luo yksinkertainen hajontakaavio, joka näyttää hunajan paunakohtaisen hinnan ja sen alkuperäosavaltion välisen suhteen. Tee `y` akselista riittävän korkea, jotta kaikki osavaltiot mahtuvat näkyviin:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![hajontakaavio 1](../../../../../translated_images/fi/scatter1.86b8900674d88b26.webp)

Kuvaa seuraavaksi vuosi jatkuvalla väriskaalalla, jotta näet, milloin kukin havainto on kirjattu:

> ✅ Lue lisää havaintokyvyltään tasaisista [viridis-väriskaaloista](https://ggplot2.tidyverse.org/reference/scale_viridis.html), jotka on suunniteltu toimimaan hyvin myös yleisimmissä värinäön puutoksissa.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![hajontakaavio 2](../../../../../translated_images/fi/scatter2.4d1cbc693bad20e2.webp)

Tarkista osavaltion todelliset arvot sen sijaan, että luottaisit vain väreihin. Arizonan nimellinen hinta on jakson lopussa korkeampi kuin alussa, mutta se ei nouse joka vuosi. Pidä taulukko kaavion rinnalla, jotta tarkat arvot ovat helposti saatavilla:

| osavaltio | yhdyskuntien määrä | sato yhdyskuntaa kohti | kokonaistuotanto | varastot  | hinta paunaa kohti | tuotannon arvo | vuosi |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Vuoden voi esittää myös pisteen koolla. Suuremmat pisteet kuvaavat myöhempiä vuosia, eivät korkeampia hintoja; vaakasijainti näyttää edelleen hinnan. Pidä kokolegendassa näkyvissä nämä eri esitystavat.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Pisteiden koko näyttää kasvavan vähitellen.

![hajontakaavio 3](../../../../../translated_images/fi/scatter3.722d21e6f20b3ea2.webp)

Voisivatko tuotannon muutokset auttaa selittämään hintakehitystä? Tätä kysymystä kannattaa tutkia, mutta siitä ei pidä vetää suoraa johtopäätöstä. Näiden tietojen perusteella ei voida erottaa toisistaan tarjonnan, kysynnän, inflaation, raportointimuutosten tai ympäristötekijöiden vaikutuksia. Aloita vertailemalla vuosittaisia yhteenvetoja.

## Viivakaaviot

Kysymys: Nouseeko hunajan paunakohtainen hinta selvästi vuodesta toiseen? Tämän selvittämiseksi helpointa on luoda yksi viivakaavio:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` on raportointiosavaltioiden hintojen painottamaton keskiarvo, ei painotettu kansallinen hinta. `totalprod` ja `numcol` ovat osavaltioiden ilmoittamia kokonaissummia; `yieldpercol` on kokonaistuotanto jaettuna yhdyskuntien kokonaismäärällä. `geom_line()` yhdistää nämä vuosittaiset yhteenvedot suorilla viivoilla ilman tasoitusta tai luottamuskaistaa. Osavaltioiden keskiarvojen ympärille piirretty väli ei kuvaisi kansalliseen kokonaissummaan liittyvää epävarmuutta.

Osavaltioiden keskihinta nousee yleisesti koko ajanjakson aikana, mutta ei joka vuosi. Esimerkiksi se nousee noin $1.37/naulasta vuonna 2002 $1.49/naulaan vuonna 2003, minkä jälkeen se laskee $1.28/naulaan vuonna 2004. Myös raportointiosavaltioiden määrä muuttuu: vuonna 2004 niitä on 41, kun aiemmin niitä oli 44.

![viivakaavio 1](../../../../../translated_images/fi/line1.299b576fbb2a59e6.webp)

Kasvoiko vai vähenikö hunajan tuotanto raportointiosavaltioissa vuosina 2002–2003? Vertaa vuosittaisia kokonaissummia:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![viivakaavio 2](../../../../../translated_images/fi/line2.3b18fcda7176ceba.webp)

Tuotanto kasvaa 171 265 000 paunasta vuonna 2002 181 372 000 paunaan vuonna 2003; raportointiosavaltioita on molempina vuosina 44. Sekä tuotanto että osavaltioiden keskihinta nousivat tällä aikavälillä, joten yksinkertainen selitys ”vähäisempi tuotanto tarkoittaa korkeampaa hintaa” ei kuvaa tätä vertailua.

Vertailu ei paljasta hinnanmuutoksen syytä. Tarkastele seuraavaksi osavaltiokohtaisia havaintoja nähdäksesi, mitkä kuviot jäävät vuosittaisten kokonaissummien taakse.

## Fasettiruudukot

Fasettiruudukko **fasettiruudukko** toistaa saman kaavion havaintoryhmille erillisissä paneeleissa (tässä yksi vuosi paneelia kohti). Käytä samoja akselimuuttujia ja asteikkoja, jotta vertailu on helpompaa. ggplot2 piirtää kunkin osavaltion/vuosihavainnon pisteenä; älä yhdistä eri osavaltioita viivalla, sillä niillä ei ole tällä akselilla luontaista järjestystä.

Luo fasettiruudukko käyttämällä `facet_wrap` kuten [ggplot2:n dokumentaatiossa suositellaan](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Tässä visualisoinnissa voit vertailla satoa yhdyskuntaa kohti ja yhdyskuntien määrää rinnakkain vuodesta toiseen. Sarakkeiden rivimääräksi on asetettu 3:

![fasettiruudukko](../../../../../translated_images/fi/facet.491ad90d61c2a7cc.webp)

Etsi osavaltioita, joissa yhdyskuntien määrä tai sato on poikkeuksellisen suuri, ja tarkista kiinnostavat datapisteet taulukosta. Paneelien samankaltaisuus ei todista, etteivät olosuhteet olisi muuttuneet.

## Kaksiakseliset viivakaaviot

Kaksiakselinen **viivakaavio** käyttää yhteistä vaaka-akselia mutta kummallekin aikasarjalle omaa pystysuuntaista asteikkoa. R:n `par()` ja `plot()` avulla voit vertailla yhdyskuntien kokonaismäärää ja satoa yhdyskuntaa kohti, joiden mittayksiköt ovat erilaiset. Lue kumpaakin viivaa sille kuuluvalta nimetyltä akselilta:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![päällekkäiset kaaviot](../../../../../translated_images/fi/dual-line.fc4665f360a54018.webp)

Kaksiakselisissa kaavioissa asteikot valitaan toisistaan riippumatta; viivojen leikkauskohdat eivät tarkoita yhtä suuria arvoja tai syy-seuraussuhdetta. Kokeile vaihtoehtona pystysuunnassa rinnakkain asetettuja erillisiä kaavioita. Yllä olevat historialliset kuvat ovat ajalta ennen eksplisiittisiä summia ja hajontakaavioiden fasetteja: tulkitse nykyistä koodia, vuosia 1998–2012 ja muuttuvaa raportointiosavaltioiden kattavuutta, älä nykyistä mehiläisten terveyttä.

Mehiläiset, matkaan!!

🐝❤️

## 🚀 Haaste

Tässä oppitunnissa opit lisää hajontakaavioiden ja viivaruudukoiden käyttötavoista, fasettiruudukot mukaan lukien. Haasta itsesi luomaan fasettiruudukko toisesta aineistosta, ehkä jostakin, jota käytit ennen näitä oppitunteja. Kiinnitä huomiota siihen, kuinka kauan niiden luominen kestää ja miksi on tärkeää harkita, montako ruudukkoa näillä tekniikoilla kannattaa piirtää.

## [Lopputesti](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Kertaus ja itseopiskelu

Viivakaaviot voivat olla yksinkertaisia tai varsin monimutkaisia. Lue hieman [ggplot2:n dokumentaatiosta](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) ja tutustu sen erilaisiin tapoihin luoda viivakaavioita. Kokeile täydentää tällä oppitunnilla tekemiäsi viivakaavioita dokumentaatiossa luetelluilla muilla menetelmillä.

## Tehtävä

[Sukella mehiläispesään](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->