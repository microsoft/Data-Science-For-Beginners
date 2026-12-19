# Vastausten etsiminen

Tämä on jatkoa edellisen oppitunnin [tehtävälle](../14-Introduction/assignment.md), jossa tarkastelimme lyhyesti tietojoukkoa. Nyt perehdymme tietoihin tarkemmin.

Asiakas haluaa jälleen tietää: **Jättävätkö New Yorkin keltaisten taksien matkustajat kuljettajille enemmän tippiä talvella vai kesällä?**

Tiimisi on [Analysointi](README.md) -vaiheessa datatieteen elinkaarta. Vastaat tietojoukon eksploratiivisesta data-analyysistä. Käytössäsi on muistikirja ja tietojoukko, joka sisältää 200 taksimatkaa tammikuulta ja heinäkuulta 2019.

## Ohjeet

Tästä hakemistosta löytyvät [muistikirja](assignment.ipynb) ja tiedot lähteestä [Taxi & Limousine Commission](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Katso [tietojoukon sanastosta](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) ja [käyttöoppaasta](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) lisätietoja tiedoista.


Käytä joitakin tämän oppitunnin tekniikoista ja tee oma eksploratiivinen data-analyysisi muistikirjassa (voit lisätä soluja halutessasi) ja vastaa seuraaviin kysymyksiin:

- Mitkä muut tiedoissa näkyvät tekijät voivat vaikuttaa tipin määrään?
- Mitä sarakkeita ei todennäköisesti tarvita asiakkaan kysymyksiin vastaamiseen?
- Vaikuttaako tähän mennessä annettujen tietojen perusteella siltä, että tiedot tarjoavat näyttöä kausittaisesta tippaamiskäyttäytymisestä?


## Arviointiperusteet

| Kriteeri | Erinomainen | Riittävä | Parannettavaa |
| --- | --- | --- | --- |
| Toistettava tarkastelu | Muistikirja suoritetaan tästä hakemistosta; siinä tarkistetaan 200 riviä, päivämäärät, puuttuvat arvot ja yksiköt sekä dokumentoidaan mahdolliset suodatukset. | Koodi suoritetaan ja sisältää perustason yhteenvetoja. | Tuloksia ei voi toistaa tai suodatuksia ei ole selitetty. |
| Vertailut | Vertaa tammikuuta ja heinäkuuta yhteenvetojen ja selitteellisen kaavion avulla; erottaa tipin määrän tipin prosenttiosuudesta ja käsittelee nollahinnat selkeästi. | Tekee selitteellisen vertailun yhden sopivan yhteenvedon avulla. | Vertaa keskenään yhteensopimattomia määriä tai jättää yksiköt epäselviksi. |
| Harha ja sekoittavat tekijät | Käsittelee maksutapaa (käteisellä maksettuja tippejä ei kirjata), hintoja/matkojen pituuksia ja pientä, epäedustavaa otosta. | Selittää vähintään yhden olennaisen sekoittavan tekijän tai otantaan liittyvän rajoitteen. | Pitää korrelaatiota todisteena siitä, että vuodenaika aiheuttaa tippaamista. |
| Vastaus | Vastaa kaikkiin kolmeen kysymykseen näyttöön ja epävarmuuteen perustuen; myös vastaus ”näyttö ei riitä” hyväksytään. | Vastaa kysymyksiin jonkinlaisen näytön avulla. | Pakottaa tekemään talvi-/kesäpäätelmän ilman näyttöä. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->