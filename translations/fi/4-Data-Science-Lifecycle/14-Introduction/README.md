# Johdanto datatieteen elinkaareen

|![ Sketchnote-kuvitus: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Johdanto datatieteen elinkaareen – _Sketchnote-kuvitus: [@nitya](https://twitter.com/nitya)_ |

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Oppimistavoitteet ja esitiedot

Rakenna oppituntien 1–8 oppeihin: erota datan keräämiseen, käsittelyyn ja ylläpitoon liittyvät päätökset;
esitä mitattavissa olevia kysymyksiä sidosryhmille ja arvioi, tukeeko aineisto
niiden ratkaisemista. Tehtävässä käytetään mukana toimitettua taksi-CSV-tiedostoa ja oppitunnin 7 perusasioita pandasista
(tai taulukkolaskentaohjelmaa). Et tarvitse pilvipalvelutiliä.

Olet luultavasti jo huomannut, että datatiede on prosessi. Tämä prosessi voidaan jakaa viiteen vaiheeseen:

- Kerääminen
- Käsittely
- Analysointi
- Viestintä
- Ylläpito


Tässä oppitunnissa keskitytään elinkaaren kolmeen osaan: keräämiseen, käsittelyyn ja ylläpitoon.

![Kaavio datatieteen elinkaaresta](../../../../translated_images/fi/data-science-lifecycle.a1e362637503c4fb.webp)
> Kuva: [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Kerääminen

Ennen tehtävän aloittamista käytä kurssin Python-ympäristöä ja avaa
`notebook.ipynb` tämä oppituntihakemisto työhakemistona. Azure-tiliä
ei tarvita: taksiaineisto sisältyy jo repositorioon.

Elinkaaren ensimmäinen vaihe on erittäin tärkeä, sillä seuraavat vaiheet riippuvat siitä. Siinä yhdistyy käytännössä kaksi vaihetta: datan hankkiminen sekä tarkoituksen määrittely ja ratkaistavien ongelmien tunnistaminen. 
Projektin tavoitteiden määrittely edellyttää syvällisempää perehtymistä ongelmaan tai kysymykseen. Ensin meidän on tunnistettava ne, joiden ongelma halutaan ratkaista, ja saatava heidät mukaan. He voivat olla yrityksen sidosryhmiä tai projektin rahoittajia, jotka voivat auttaa tunnistamaan, kuka tai mikä hyötyy projektista sekä mitä tarvitaan ja miksi. Hyvin määritellyn tavoitteen tulee olla mitattavissa ja määrällisesti ilmaistavissa, jotta voidaan määritellä hyväksyttävä tulos. 

Datatieteilijä voi kysyä esimerkiksi seuraavia kysymyksiä:

-	Onko tätä ongelmaa käsitelty aiemmin? Mitä silloin havaittiin?
-	Ymmärtävätkö kaikki osalliset tarkoituksen ja tavoitteen?
-	Liittyykö asiaan epäselvyyksiä, ja miten niitä voidaan vähentää?
-	Mitä rajoitteita on?
-	Miltä lopputulos mahdollisesti näyttää?
-	Kuinka paljon resursseja ((aikaa, ihmisiä, laskentatehoa)) on käytettävissä?

Seuraavaksi tunnistetaan ja kerätään data, jota tarvitaan määriteltyjen tavoitteiden saavuttamiseen, ja lopuksi tutkitaan sitä. Hankintavaiheessa datatieteilijöiden on myös arvioitava datan määrä ja laatu. Tämä edellyttää datan tutkimista, jotta voidaan varmistaa, että hankittu data auttaa saavuttamaan halutun tuloksen.  

Datatieteilijä voi kysyä datasta esimerkiksi seuraavia kysymyksiä:

-	Mitä dataa minulla on jo käytettävissä?
-	Kuka omistaa tämän datan?
-	Mitä tietosuojaan liittyviä huolenaiheita on? 
-	Onko dataa riittävästi tämän ongelman ratkaisemiseen?
-	Onko data laadultaan riittävää tämän ongelman ratkaisemiseksi?
-	Jos löydän tästä datasta lisätietoja, pitäisikö meidän harkita tavoitteiden muuttamista tai uudelleenmäärittelyä?

## Käsittely

Elinkaaren käsittelyvaiheessa etsitään datasta säännönmukaisuuksia ja rakennetaan malleja. Tässä vaiheessa käytetään tekniikoita, joissa säännönmukaisuuksien selvittämiseen tarvitaan tilastollisia menetelmiä. Suuren aineiston käsittely olisi ihmiselle työlästä, joten yleensä tehtävässä hyödynnetään tietokoneita prosessin nopeuttamiseksi. Tässä vaiheessa datatiede ja koneoppiminen myös kohtaavat. Kuten ensimmäisessä oppitunnissa opit, koneoppimisessa rakennetaan malleja datan ymmärtämiseksi. Mallit kuvaavat datan muuttujien välisiä suhteita ja auttavat ennustamaan tuloksia.

Tässä vaiheessa käytettäviä yleisiä tekniikoita käsitellään Aloittelijoille suunnatun koneoppimisen opetussuunnitelmassa. Seuraa linkkejä saadaksesi lisätietoja:

- [Luokittelu](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Datan järjestäminen luokkiin, jotta sitä voidaan hyödyntää tehokkaammin.
- [Klusterointi](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Datan ryhmittely samankaltaisiin ryhmiin.
- [Regressio](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Muuttujien välisten suhteiden selvittäminen arvojen ennustamiseksi.

## Ylläpito

Olet ehkä huomannut elinkaarikaaviosta, että ylläpito sijoittuu keräämisen ja käsittelyn väliin. Ylläpito on jatkuvaa datan hallintaa, tallennusta ja suojaamista koko projektin ajan, ja se on otettava huomioon projektin kaikissa vaiheissa. 

### Datan tallentaminen

Datan tallennuspaikka ja -tapa voivat vaikuttaa tallennuskustannuksiin sekä siihen, kuinka nopeasti dataan päästään käsiksi. Datatieteilijä ei todennäköisesti tee tällaisia päätöksiä yksin, mutta hän saattaa joutua tekemään valintoja siitä, miten dataa käsitellään sen tallennustavan perusteella.

Seuraavat nykyisten datan tallennusjärjestelmien ominaisuudet voivat vaikuttaa näihin valintoihin: 

**Paikallinen tallennus, ulkoinen tallennus sekä julkinen tai yksityinen pilvipalvelu**

**Paikallinen tallennus** tarkoittaa datan isännöintiä ja hallintaa organisaatiosi sijaintipaikassa olevassa infrastruktuurissa; **ulkoinen tallennus** tarkoittaa sen isännöintiä muualla. Julkisten pilvipalvelujen tarjoajat jakavat taustalla olevan infrastruktuurin asiakkaiden kesken mutta erottelevat niiden resurssit loogisesti. Sinun on silti valittava sopivat alueet, käyttöoikeuksien hallintamenetelmät, säilytysasetukset ja tietosuojatoimet; pilvipalvelun käyttö ei poista näitä vastuita. Yksityinen pilvipalvelu on yhden organisaation käytössä, ja se voidaan isännöidä paikallisesti tai muualla. Voit tutustua näihin valintoihin [pilvipalveluita käsittelevillä oppitunneilla](../../5-Data-Science-In-Cloud/README.md).

**Kylmä ja kuuma data**

Mallien kouluttamiseen saatat tarvita lisää koulutusdataa. Kun olet tyytyväinen malliisi, dataa kertyy lisää mallin käyttötarkoituksen täyttämiseksi. Joka tapauksessa datan tallentamisen ja käyttämisen kustannukset kasvavat datan karttuessa. Harvoin käytetyn, kylmäksi dataksi kutsutun datan erottaminen usein käytetystä eli kuumasta datasta voi olla laitteisto- tai ohjelmistopalvelujen avulla edullisempi tallennusratkaisu. Kylmän datan haku voi kestää hieman kauemmin kuin kuuman datan haku.

### Datan hallinta

Dataa käsitellessäsi saatat huomata, että osa siitä on puhdistettava käyttämällä joitakin oppitunnilla käsiteltyjä tekniikoita, jonka aiheena on [datan valmistelu](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) tarkkojen mallien rakentamiseksi. Kun uutta dataa saapuu, sen laadun yhdenmukaisuuden ylläpitämiseksi tarvitaan samoja käsittelytapoja. Joissakin projekteissa käytetään automaattista työkalua datan puhdistamiseen, koostamiseen ja pakkaamiseen ennen sen siirtämistä lopulliseen sijaintiinsa. Azure Data Factory on esimerkki tällaisesta työkalusta.

### Datan suojaaminen

Yksi datan suojaamisen tärkeimmistä tavoitteista on varmistaa, että sen parissa työskentelevät voivat hallita sitä, mitä kerätään ja missä yhteydessä dataa käytetään. Datan suojaaminen tarkoittaa käyttöoikeuksien rajaamista vain niitä tarvitseville, paikallisten lakien ja säädösten noudattamista sekä eettisten periaatteiden ylläpitämistä, kuten [etiikkaa käsittelevällä oppitunnilla](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Seuraavat asiat voivat olla osa tiimin tietoturvatoimia:

- Varmista, että kaikki data on salattu
- Kerro asiakkaille, miten heidän dataansa käytetään
- Poista projektista lähteneiden henkilöiden datan käyttöoikeudet 
- Salli vain tiettyjen projektin jäsenten muokata dataa


## 🚀 Haaste

Datatieteen elinkaaresta on monia versioita. Niissä vaiheilla voi olla eri nimet ja vaiheiden määrä voi vaihdella, mutta ne sisältävät tässä oppitunnissa mainitut samat prosessit.

Tutustu seuraaviin: [Team Data Science Process -elinkaari](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) ja [Cross-industry standard process for data mining](https://www.datascience-pm.com/crisp-dm-2/). Nimeä näiden kahden mallin kolme yhtäläisyyttä ja eroa.

|Team Data Science Process (TDSP)|Cross-industry standard process for data mining (CRISP-DM)|
|--|--|
|![Team Data Science Lifecycle](../../../../translated_images/fi/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Data Science Process Alliance -kuva](../../../../translated_images/fi/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Kuvan tekijä: [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Kuvan tekijä: [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Jälkikysely](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Kertaus ja itsenäinen opiskelu

Datatieteen elinkaaren soveltamiseen liittyy useita rooleja ja tehtäviä, joista osa voi keskittyä tiettyihin elinkaaren vaiheisiin. Team Data Science Process tarjoaa resursseja, joissa kuvataan projektin mahdollisia rooleja ja tehtäviä.

* [Team Data Science Processin roolit ja tehtävät](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Datatieteen tehtävien suorittaminen: tutkiminen, mallintaminen ja käyttöönotto](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Tehtävä

[Aineiston arviointi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->