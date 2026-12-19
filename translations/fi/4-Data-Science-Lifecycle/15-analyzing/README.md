# Datatieteen elinkaari: analysointi

|![ Luonnosmuistiinpanon tekijä [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Datatieteen elinkaari: analysointi – _Luonnosmuistiinpanon tekijä [@nitya](https://twitter.com/nitya)_ |

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Oppimistavoitteet ja esitiedot

Käytä kurssin Python-ympäristöä ja käynnistä tämän oppitunnin muistikirja
hakemistosta. Aiempiin oppitunteihin 7 ja 14 pohjautuen teet yhteenvedon datasta, otat siitä otoksia ja
teet kyselyitä; tunnistat epäjohdonmukaisuuksia ja selität, miksi kuviot eivät yksinään osoita syy-yhteyttä tai
edustavuutta.

Datan elinkaaren analysointivaiheessa selvitetään, voiko käytettävissä oleva data auttaa vastaamaan kysymykseen. Se voi paljastaa, että tarvitaan lisää tai erilaista näyttöä. Tässä vaiheessa voidaan myös arvioida, vastaako malli sille tarkoitettua ongelmaa. Tämä oppitunti keskittyy eksploratiiviseen data-analyysiin (EDA): tekniikoihin, joilla selvitetään ominaisuuksia, yhteyksiä ja rajoituksia ennen mallintamista.

 Käytämme esimerkkiaineistoa lähteestä [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) havainnollistamaan, miten tätä voidaan soveltaa Pythonilla ja Pandas-kirjastolla. Aineisto sisältää lukumäärän joistakin sähköposteissa yleisesti esiintyvistä sanoista; sähköpostien lähteet ovat anonyymejä. Seuraa mukana tämän hakemiston [muistikirjan](notebook.ipynb) avulla.

## Eksploratiivinen data-analyysi

Elinkaaren keräysvaiheessa data hankitaan ja määritellään käsillä olevat ongelmat ja kysymykset, mutta mistä tiedämme, voiko data auttaa saavuttamaan lopputuloksen? 
Palauta mieleen, mitä kysymyksiä datatieteilijä voi esittää hankkiessaan dataa:

-   Onko minulla riittävästi dataa tämän ongelman ratkaisemiseen?
-   Onko data riittävän laadukasta tämän ongelman ratkaisemiseen?
-   Jos löydän tämän datan avulla lisätietoa, pitäisikö meidän harkita tavoitteiden muuttamista tai uudelleenmäärittelyä?
Eksploratiivinen data-analyysi on prosessi, jossa aineistoon tutustutaan. Sen avulla voidaan vastata näihin kysymyksiin sekä tunnistaa aineiston käsittelyyn liittyviä haasteita. Tarkastellaan joitakin tähän käytettäviä tekniikoita.

## Datan profilointi, kuvailevat tunnusluvut ja Pandas

Miten arvioimme, onko meillä riittävästi dataa tämän ongelman ratkaisemiseen? Datan profilointi voi tiivistää aineistoa ja kerätä siitä yleisiä tietoja kuvailevien tilastollisten menetelmien avulla. Datan profilointi auttaa ymmärtämään, mitä on käytettävissä, ja kuvailevat tunnusluvut auttavat hahmottamaan käytettävissä olevien tietojen määrää. 

Aiemmilla oppitunneilla käytimme pandas-kirjaston [`describe()` menetelmää](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) numeeristen sarakkeiden yhteenvetoon. Se ilmoittaa ei-puuttuvien arvojen määrän, minimi- ja maksimiarvot, keskiarvot, keskihajonnat ja kvantiilit. Näiden yhteenvetojen avulla voit tarkastella kattavuutta ja poikkeavia arvoja, mutta ne eivät yksinään osoita, että data olisi riittävää tai edustavaa.

## Otantaan perustuva tarkastelu ja kyselyt

Suuren aineiston tutkiminen kokonaisuudessaan voi viedä paljon aikaa. Otos on pienempi valikoima, jonka avulla aineistoa voidaan tarkastella. Suurempi, hyvin suunniteltu otos voi vähentää satunnaista epävarmuutta, mutta pelkkä otoksen koko ei korjaa valikoitumisharhaa. Perusjoukkoa koskevien yleistysten tekeminen edellyttää sen ymmärtämistä, miten havainnot valittiin. Muistikirjassa käytetään `random_state=42` jotta kymmenen rivin tarkastelu voidaan toistaa; tämä ei tee alkuperäisestä sähköpostilähteestä edustavaa.
Pandas sisältää kirjastossaan [`sample()` funktion](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) jolle voit antaa argumenttina haluamasi satunnaisotosten määrän ja käyttää niitä. 

Datan yleinen kysely voi auttaa vastaamaan yleisiin kysymyksiin ja testaamaan teorioita, joita sinulla saattaa olla. Toisin kuin otanta, kyselyt antavat mahdollisuuden rajata tarkastelua datan tiettyihin osiin, joista sinulla on kysymyksiä. 
Menetelmä [`query()` menetelmä](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) suodattaa **rivejä** ehdon perusteella. Muistikirjassa `email_df.query("the < to")` valitsee sähköpostit, joissa sanaa ”to” esiintyy useammin kuin sanaa ”the”. Sarakkeiden valitseminen on erillinen toiminto, kuten `email_df[["the", "to"]]`.

## Visualisointien avulla tutkiminen

Sinun ei tarvitse odottaa, että data on täysin puhdistettu ja analysoitu, ennen kuin alat luoda visualisointeja. Itse asiassa visuaalinen esitys voi auttaa tunnistamaan datan kuvioita, yhteyksiä ja ongelmia jo tarkasteluvaiheessa. Lisäksi visualisoinnit mahdollistavat viestinnän niiden kanssa, jotka eivät osallistu datan hallintaan, ja niiden avulla voidaan tuoda esiin ja selventää lisäkysymyksiä, joita keräysvaiheessa ei käsitelty. Katso [visualisointeja käsittelevästä osiosta](../../3-Data-Visualization/README.md) lisää suosituista tavoista tarkastella dataa visuaalisesti.

## Epäjohdonmukaisuuksien tunnistaminen tarkastelemalla

Kaikki tämän oppitunnin aiheet voivat auttaa tunnistamaan puuttuvia tai epäjohdonmukaisia arvoja, mutta pandas tarjoaa funktioita joidenkin niistä tarkistamiseen. [isna() tai isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) voi tarkistaa puuttuvat arvot. Tärkeää näiden arvojen tarkastelussa on selvittää, miksi ne ovat alun perin päätyneet tällaisiksi. Tämä voi auttaa päättämään, mitä [toimia niiden ratkaisemiseksi](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Loppukysely](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Tehtävä

[Vastausten etsiminen tutkimalla](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->