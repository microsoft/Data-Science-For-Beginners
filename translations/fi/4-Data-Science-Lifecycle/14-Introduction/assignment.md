# Aineiston arviointi

Asiakas on pyytänyt tiimiänne selvittämään taksiasiakkaan kausittaisia kulutustottumuksia New Yorkissa.

Hän haluaa tietää: **Jättävätkö New Yorkin keltaisten taksien matkustajat kuljettajille enemmän tippiä talvella vai kesällä?**

Tiimisi on datatieteen elinkaaren [tiedonkeruu](README.md#capturing) vaiheessa, ja vastuullasi on aineiston käsittely. Saat käyttöösi muistikirjan ja [aineiston](../../../../data/taxi.csv) tutkimista varten.

Tässä hakemistossa on [muistikirja](notebook.ipynb) joka lataa Pythonilla keltaisten taksien matkatietoja lähteestä [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Voit myös avata taksidatatiedoston tekstieditorissa tai taulukkolaskentaohjelmassa, kuten Excelissä.

## Ohjeet

- Arvioi, voiko tämän aineiston avulla vastata kysymykseen.
- Tutustu [NYC Open Data -luetteloon](https://data.cityofnewyork.us/browse). Tunnista jokin lisäaineisto, josta voisi olla apua asiakkaan kysymykseen vastaamisessa.
- Kirjoita kolme kysymystä, jotka esittäisit asiakkaalle ongelman tarkentamiseksi.

Katso lisätietoja [tietosanastosta](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) ja [käyttöoppaasta](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .

## Arviointiperusteet

| Arviointikriteeri | Erinomainen | Riittävä | Kehitettävää |
| --- | --- | --- | --- |
| Aineiston soveltuvuus | Tarkistaa päivämäärät, yksiköt, puuttuvat arvot ja 200 rivin otoksen; erottaa tämän otoksen kaikista NYC:n matkoista. Selittää, että tallennetut tipit eivät sisällä käteistippejä. | Tarkistaa päivämäärät ja olennaiset sarakkeet; tunnistaa vähintään yhden rajoituksen. | Olettaа otoksen edustavan kaikkia matkoja tarkistamatta asiaa. |
| Lisänäyttö | Mainitsee lisäaineiston ja selittää sen yhdistämisavaimet, kattavuuden sekä sen, miten se auttaisi vastaamaan kysymykseen. | Tunnistaa olennaisen aineiston ja sen tarkoituksen. | Ei mainitse lähdettä tai sen yhteyttä kysymykseen. |
| Sidosryhmälle esitettävät kysymykset | Esittää kolme erillistä kysymystä, jotka kattavat sen, mitä ”enemmän” tarkoittaa: (summaa vai prosenttiosuutta), väestöä,/ajanjaksoa ja tavoiteltua päätöstä. | Esittää kolme asiaankuuluvaa kysymystä, jotka menevät osittain päällekkäin. | Esittää alle kolme asiaankuuluvaa kysymystä. |
| Johtopäätös | Perustelee, tarvitaanko lisää näyttöä, väittämättä kausivaihtelun aiheuttavan vaikutusta. | Esittää johtopäätöksen ja mainitsee yhden rajoituksen. | Nimeää perusteettomasti kauden voittajaksi. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->