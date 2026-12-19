# Johdanto pilvipohjaiseen datatieteeseen

|![ Luonnosmuistiinpano: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Datatiede pilvessä: Johdanto – _Luonnosmuistiinpano: [@nitya](https://twitter.com/nitya)_ |


Tällä oppitunnilla opit pilven perusperiaatteet ja näet, miksi pilvipalveluiden käyttäminen datatiedeprojektien toteuttamiseen voi olla hyödyllistä. Tutustumme myös esimerkkeihin pilvessä toteutetuista datatiedeprojekteista. 


## [Ennakkotietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Mikä pilvi on?

Pilvi eli pilvilaskenta tarkoittaa internetin kautta käytettävissä olevia monenlaisia laskentapalveluita, joita tarjotaan infrastruktuurissa käyttöön perustuvaa maksua vastaan. Palveluihin kuuluu esimerkiksi tallennus-, tietokanta-, verkko-, ohjelmisto-, analytiikka- ja älypalveluita. 

Julkinen, yksityinen ja hybridipilvi erotellaan tavallisesti seuraavasti: 

* Julkinen pilvi: julkisen pilven omistaa ja sitä ylläpitää kolmannen osapuolen pilvipalveluntarjoaja, joka tarjoaa laskentaresurssejaan yleisölle internetin välityksellä. 
* Yksityinen pilvi: tarkoittaa yhden yrityksen tai organisaation yksinomaiseen käyttöön tarkoitettuja pilvilaskentaresursseja, joiden palvelut ja infrastruktuuri ylläpidetään yksityisessä verkossa. 
* Hybridipilvi: yhdistää yksityisen pilven tai paikallisen infrastruktuurin julkisen pilven palveluihin, jolloin organisaatiot voivat valita, missä eri työkuormia ja tietoja käsitellään.

Useimmat pilvilaskentapalvelut kuuluvat kolmeen luokkaan: infrastruktuuri palveluna (IaaS), alusta palveluna (PaaS) ja ohjelmisto palveluna (SaaS).

* Infrastruktuuri palveluna (IaaS): käyttäjät vuokraavat IT-infrastruktuuria, kuten palvelimia ja virtuaalikoneita (VM:iä), tallennustilaa, verkkoja ja käyttöjärjestelmiä 
* Alusta palveluna (PaaS): käyttäjät vuokraavat ympäristön ohjelmistosovellusten kehittämiseen, testaamiseen, toimittamiseen ja hallintaan. Käyttäjien ei tarvitse huolehtia kehityksessä tarvittavan palvelin-, tallennus-, verkko- ja tietokantainfrastruktuurin käyttöönotosta tai hallinnasta. 
* Ohjelmisto palveluna (SaaS): käyttäjät saavat ohjelmistosovelluksia käyttöönsä internetin kautta tarpeen mukaan, yleensä tilauspohjaisesti. Käyttäjien ei tarvitse huolehtia sovelluksen isännöinnistä ja hallinnasta, taustalla olevasta infrastruktuurista tai ylläpidosta, kuten ohjelmistopäivityksistä ja tietoturvakorjauksista. 

Suurimpia pilvipalveluntarjoajia ovat Amazon Web Services, Google Cloud Platform ja Microsoft Azure.

Vastuu on jaettu: vaikka palveluntarjoaja hallinnoi palvelimia ja ohjelmistojen
päivityksiä, tarvitset silti asianmukaiset datan käyttöoikeudet ja käyttöoikeuksien hallinnan sekä päätökset
määrityksistä ja säilytysajoista. Käyttöön perustuva maksu ei ole kulukatto.
Tallennuksesta ja käyttöönotetusta päättelypäätepisteestä voi kertyä kuluja, vaikka
yksikään koulutustyö ei olisi käynnissä.

## Miksi valita pilvi datatieteeseen? 

Kehittäjät ja IT-ammattilaiset valitsevat pilvipalveluiden käytön monista syistä, kuten seuraavista:

* Innovointi: voit tehostaa sovelluksiasi integroimalla niihin suoraan pilvipalveluntarjoajien luomia innovatiivisia palveluita.
* Joustavuus: maksat vain tarvitsemistasi palveluista ja voit valita monista vaihtoehdoista. Yleensä maksat käytön mukaan ja mukautat palveluita tarpeidesi muuttuessa. 
* Budjetti: sinun ei tarvitse tehdä alkuinvestointeja laitteiden ja ohjelmistojen hankintaan tai paikallisten datakeskusten perustamiseen ja ylläpitoon, vaan voit maksaa vain käyttämästäsi. 
* Skaalautuvuus: resurssit voidaan skaalata projektisi tarpeiden mukaan. Sovelluksesi voivat siis käyttää enemmän tai vähemmän laskentatehoa, tallennustilaa ja kaistanleveyttä ja mukautua kulloisiinkin ulkoisiin tekijöihin. 
* Tuottavuus: voit keskittyä liiketoimintaasi sen sijaan, että käyttäisit aikaa tehtäviin, jotka joku muu voi hoitaa, kuten datakeskusten hallintaan. 
* Luotettavuus: pilvilaskenta tarjoaa useita tapoja varmuuskopioida tietosi jatkuvasti, ja voit laatia katastrofista palautumisen suunnitelmia, jotta liiketoimintasi ja palvelusi toimivat myös kriisiaikoina.
* Tietoturva: voit hyödyntää käytäntöjä, teknologioita ja hallintakeinoja, jotka vahvistavat projektisi tietoturvaa. 

 Nämä ovat yleisimpiä syitä pilvipalveluiden käyttämiseen. Nyt kun ymmärrämme paremmin, mikä pilvi on ja mitä hyötyjä siitä on, tutustumme tarkemmin datatieteilijöiden ja datan parissa työskentelevien kehittäjien tehtäviin sekä siihen, miten pilvi voi auttaa heitä kohtaamissaan haasteissa: 

* Suurten datamäärien tallentaminen: sen sijaan, että ostaisit, hallinnoisit ja suojaisit suuria palvelimia, voit tallentaa datasi suoraan pilveen esimerkiksi ratkaisuilla Azure Cosmos DB, Azure SQL Database ja Azure Data Lake Storage.
* Datan integrointi: dataintegrointi on olennainen osa datatiedettä, sillä sen avulla datan keräämisestä voidaan siirtyä toimenpiteisiin. Pilvessä tarjottavilla dataintegrointipalveluilla voit kerätä, muuntaa ja yhdistää eri lähteistä peräisin olevaa dataa yhteen tietovarastoon Data Factoryn avulla. 
* Datan käsittely: suurten datamäärien käsittely vaatii paljon laskentatehoa, eikä kaikilla ole siihen riittävän tehokkaita koneita. Siksi monet hyödyntävät suoraan pilven valtavaa laskentatehoa ratkaisujensa suorittamiseen ja käyttöönottoon. 
* Data-analytiikkapalveluiden käyttö: pilvipalvelut, kuten Azure Synapse Analytics, Azure Stream Analytics ja Azure Databricks, auttavat muuttamaan datasi hyödynnettäviksi havainnoiksi. 
* Koneoppimis- ja dataälypalveluiden käyttö: alusta aloittamisen sijaan voit hyödyntää pilvipalveluntarjoajan tarjoamia koneoppimisalgoritmeja esimerkiksi AzureML-palvelun avulla. Voit käyttää myös kognitiivisia palveluita, kuten puheen muuntamista tekstiksi, tekstin muuntamista puheeksi, konenäköä ja muita palveluita.

## Oppimistavoitteet ja esitiedot

Hyödynnä datan elinkaaren vaiheita selittääksesi, milloin etälaskenta ja/tallennus ovat hyödyllisiä,
vertaa pilvipalveluiden vastuita ja kustannuksia ja tunnista, milloin paikallinen
analyysi riittää. Tämä on lukemiseen perustuva/tutkimusoppitunti: tiliä, käyttöönottoa
tai maksullisia resursseja ei tarvita. Seuraavat kaksi oppituntia käsittelevät Azure Machine
Learningiä perinteisessä taulukkomuotoisen datan koneoppimisessa.

## Esimerkkejä datatieteestä pilvessä 

Tehdään tämä konkreettisemmaksi tarkastelemalla muutamaa tilannetta. 
 
### Sosiaalisen median mielipideanalyysi reaaliajassa

Tämä on historiallinen arkkitehtuurikuvaus, ei suoritettava harjoitus. Tämän kurssin tarkistuksen aikaan
11. joulukuuta 2026 (11. joulukuuta 2026), reaaliaikainen X/Twitter-data edellyttää erikseen
vahvistettua API-käyttöoikeutta, käyttöehtojen ja yksityisyyden huomioimista,/suostumukseen liittyviä päätöksiä ja hinnoittelun selvittämistä. Azuren suoratoisto-
resursseista voi myös kertyä kuluja. Älä ota niitä käyttöön tämän oppitunnin tutkimus
tehtävää varten; käsittele suunnittelua käyttämällä asianmukaisesti lisensoitua staattista esimerkkiaineistoa.

Aloitamme tilanteesta, jota koneoppimista opiskelevat usein tarkastelevat: sosiaalisen median mielipideanalyysistä reaaliajassa. 

Oletetaan, että ylläpidät uutismediasivustoa ja haluat hyödyntää reaaliaikaista dataa selvittääksesi, mistä sisällöstä lukijasi saattaisivat olla kiinnostuneita. Voit selvittää tämän rakentamalla ohjelman, joka analysoi reaaliajassa lukijoillesi merkityksellisiä aiheita käsittelevien Twitter-julkaisujen mielipiteitä. 

Keskeisiä seurattavia indikaattoreita ovat tiettyjä aiheita käsittelevien twiittien määrä (hashtagit) ja mielipiteet, jotka selvitetään analytiikkatyökaluilla, jotka tekevät mielipideanalyysin määritellyistä aiheista. 

Projektin toteuttamiseen tarvitaan seuraavat vaiheet: 

* Luo suoratoistosyötteen tapahtumakeskus, joka kerää tietoa Twitteristä 
* Määritä ja käynnistä Twitter-asiakassovellus, joka kutsuu Twitter Streaming -rajapintoja 
* Luo Stream Analytics -työ 
* Määritä työn syöte ja kysely 
* Luo tulostuskohde ja määritä työn tuloste 
* Käynnistä työ 

Katso koko prosessi [dokumentaatiosta](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Tieteellisten artikkelien analysointi

Tutustutaan vielä toiseen esimerkkiin, jonka on luonut [Dmitry Soshnikov](http://soshnikov.com), yksi tämän opetussuunnitelman laatijoista. 

Dmitry loi työkalun, joka analysoi COVID-artikkeleita. Tutustumalla tähän projektiin näet, miten voit luoda työkalun, joka poimii tieteellisistä artikkeleista tietoa, tuottaa havaintoja ja auttaa tutkijoita selaamaan laajoja artikkelikokoelmia tehokkaasti.

Tarkastellaan projektin eri vaiheita: 

* Tietojen poiminta ja esikäsittely työkalulla [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Käsittelyn rinnakkaistaminen työkalulla [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) käsittelyn rinnakkaistamiseen
* Tietojen tallentaminen ja kyselyiden tekeminen työkalulla [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Luo vuorovaikutteinen koontinäyttö datan tutkimiseen ja visualisointiin Power BI:llä

Katso koko prosessi [Dmitryn blogista](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Kuten huomaat, pilvipalveluita voidaan hyödyntää monin tavoin datatieteessä. 

## Alaviite

Lähteet:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Lopputietovisa

## [Lopputietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Tehtävä

[Markkinatutkimus](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->