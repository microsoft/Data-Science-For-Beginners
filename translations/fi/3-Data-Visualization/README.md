# Visualisoinnit

![mehiläinen laventelikukalla](../../../translated_images/fi/bee.0aa1d91132b12e3a.webp)
> Kuva: <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> palvelussa <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Datan visualisointi on yksi datatieteilijän tärkeimmistä tehtävistä. Kuva kertoo enemmän kuin tuhat sanaa, ja visualisointi voi auttaa tunnistamaan datasta monenlaisia kiinnostavia piirteitä, kuten piikkejä, poikkeamia, ryhmittymiä ja suuntauksia. Ne voivat auttaa ymmärtämään tarinaa, jonka data pyrkii kertomaan.

Näillä viidellä oppitunnilla tutustut luonnosta peräisin olevaan dataan ja luot kiinnostavia ja kauniita visualisointeja erilaisilla tekniikoilla.

Valmistele [jaettu Python-ympäristö](../INSTALLATION.md) ennen muistikirjojen avaamista (pandas, NumPy, Matplotlib, Seaborn ja PyWaffle). Suorita kukin muistikirja niin, että sen oma hakemisto on työhakemistona: oppituntien README-esimerkeissä käytetään `../../data`, kun taas viitemuistikirjoissa hakemistossa `solution` käytetään `../../../data`. Pelkkiä otsikoita sisältävissä aloitusmuistikirjoissa analyysi on tarkoituksella jätetty sinun tehtäväksesi. R-pakettien, työhakemistojen ja suoritustarkistusten osalta noudata [R-asennusopasta](R/README.md).

Suorita rajatut Python-tarkistukset repositorion juuresta komennolla `python -m unittest discover -s 3-Data-Visualization/tests -v`. Ne suorittavat neljä viitemuistikirjaa, korrelaatiomuistikirjan ja englanninkieliset Python-oppituntien koodiaita­ukset, tallentavat renderöidyt kuvaajat ohitettuun hakemistoon `artifacts`, ja tarkistavat numeeriset tulokset. Jos haluat harjoitella lisää perinteistä ennustamista, Microsoftin [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) rakentuu näiden datan tutkimistaitojen pohjalle.

| Aiheen numero | Aihe | Linkitetty oppitunti | Tekijä |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Määrien visualisointi | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Jakauman visualisointi | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Osuuksien visualisointi | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Yhteyksien visualisointi | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Merkityksellisten visualisointien tekeminen | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Kiitokset

Nämä visualisointioppitunnit kirjoittivat 🌸 [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) ja [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Yhdysvaltojen hunajantuotantoa koskeva data on peräisin Jessica Lin projektista palvelussa [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). [Data](https://usda.library.cornell.edu/concern/publications/rn301137d) on peräisin lähteestä [Yhdysvaltain maatalousministeriö](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Agaricus-/ja Lepiota-sienten data on peräisin palvelusta [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), ja Hatteras Dunton on tarkistanut sen. Se kuvaa hypoteettisia näytteitä, jotka vastaavat 23 kiduksellisen sienilajia ja perustuvat teokseen *The Audubon Society Field Guide to North American Mushrooms* (1981). Alkuperäinen tietojoukko lahjoitettiin UCI Machine Learning Repositorylle vuonna 1987. Kyseessä on analyysiharjoitus, ei opas syötävien sienten tunnistamiseen.

🦆 Minnesotan lintuja koskeva data on peräisin palvelusta [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) ja poimittu lähteestä [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) Hannah Collinsin toimesta.

Kaikki nämä tietojoukot on lisensoitu lisenssillä [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->