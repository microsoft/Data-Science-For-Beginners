# Lomakkeella kerättyjen tietojen arviointi

Asiakas on testannut [pientä lomaketta](../../../../2-Working-With-Data/08-data-preparation/index.html) kerätäkseen perustietoja asiakaskunnastaan. Hän on tuonut havaintonsa sinulle tarkistettaviksi. Voit avata `index.html` sivun selaimessa ja tutustua lomakkeeseen.

Käytettävissäsi on [csv-tietueiden aineisto](../../../../data/form.csv) joka sisältää lomakkeen vastauksia sekä joitakin yksinkertaisia visualisointeja. Asiakas huomautti, että osa visualisoinneista näyttää virheellisiltä, mutta hän ei tiedä, miten ne korjataan. Voit tutkia sitä [tehtävän muistikirjassa](assignment.ipynb).

## Ohjeet

Käytä tämän oppitunnin tekniikoita ja anna suosituksia lomakkeesta, jotta sillä kerätään tarkkoja ja yhdenmukaisia tietoja. 

## Arviointiperusteet

Erinomainen | Tyydyttävä | Parannettavaa
--- | --- | -- |
Tunnistaa osavaltioiden nimien ja kuukausien epäyhtenäisyydet/sekä lomakkeen validointiin liittyviä ongelmia, ehdottaa saavutettavia korjauksia, säilyttää alkuperäiset arvot ja selittää puuttuvat/epäselvät merkinnät | Löytää vähintään kaksi ongelmaa ja ehdottaa uskottavia korjauksia, mutta perustelut tai epäselvyyksien käsittely puuttuvat | Käsittelee jokaista erilaista kirjoitusasua uutena luokkana tai poistaa huomaamatta/arvaamalla täydennettyjä arvoja |

## Vertailuratkaisu

HTML on **tarkoituksella virheellinen esimerkki**, eikä tuotantokäyttöön tarkoitettu lomake. Suorita tehtävän muistikirja tästä hakemistosta juuritason Python-ympäristössä; se lataa 10 riviä ja 3 saraketta `data/form.csv`.

Tarkastele yksilöllisiä `state` ja `birth_month` arvoja ennen puhdistamista. Yhdistä varmennetut lyhenteet ja täydelliset osavaltioiden nimet yhdeksi vakiomuotoiseksi arvoksi ja normalisoi välilyönnit/ja kirjainkoko. Tarkista kuukaudet tunnetun luettelon avulla. Säilytä raakaarvot sisältävät sarakkeet, merkitse ratkaisemattomat arvot ja vertaa ennen/jälkeen-lukumääriä; luokkien summan ja puuttuvien merkintöjen on edelleen katettava kaikki kymmenen riviä. Älä keksi henkilön osavaltiota tai syntymäkuukautta.

Suosittele selkeitä kenttien otsikoita, yksiselitteisiä muotoiluja, tarkoitukseen sopivia valintakenttiä, näppäimistökäyttöä ja hyödyllisiä virheilmoituksia. Selaimen validointi parantaa palautetta, mutta oikeassa sovelluksessa se on toistettava palvelimella. Kerää vain ilmoitettua tarkoitusta varten tarvittavia tietoja. Palauta käyttämäsi muunnokset, uudistetut kaaviot ja kolme perusteltua lomakesuositusta; älä palauta oikeita asiakastietoja.

## Päämuistikirjan haastetehtävän ratkaisuviite

Erillisen viimeisen TODO-kohdan osalta tiedostossa `notebook.ipynb`, rivillä 13 tulee säilyttää `customer_id=13` ja `purchase_amount=150.00`normalisoida nimi muotoon `Diana Prince`yhdistää `U.S.A.` arvoon `USA`ja merkitä ikä 250 puuttuvaksi, kunnes asia on selvitetty. Lisää se käyttäen `pd.concat` ja merkitse molemmat normalisoidun nimen perusteella löytyneet osumat tarkistettaviksi; älä hylkää uutta ostosta tai oleta, että tietueet koskevat samaa henkilöä. Täydellisessä vastauksessa selitetään jokainen muunnos ja säilytetään kaikki 13 tunnistetta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->