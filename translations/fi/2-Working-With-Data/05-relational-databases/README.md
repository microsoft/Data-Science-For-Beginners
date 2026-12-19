# Tietojen käsittely: relaatiotietokannat

|![ Sketchnoten tekijä [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Tietojen käsittely: relaatiotietokannat – _Sketchnoten tekijä [@nitya](https://twitter.com/nitya)_ |

Olet todennäköisesti käyttänyt aiemmin taulukkolaskentaohjelmaa tietojen tallentamiseen. Sinulla oli joukko rivejä ja sarakkeita, joissa rivit sisälsivät tiedot (tai datan)ja sarakkeet kuvasivat tietoja (joita kutsutaan joskus metatiedoiksi). Relaatiotietokanta perustuu tähän sarakkeiden ja rivien muodostamien taulukoiden perusperiaatteeseen, jolloin tietoja voidaan jakaa useisiin taulukoihin. Näin voit käsitellä monimutkaisempia tietoja, välttää päällekkäisyyksiä ja tutkia tietoja joustavammin. Tutustutaan relaatiotietokannan käsitteisiin.

## [Luentoa edeltävä tietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Kaikki alkaa taulukoista

Relaatiotietokannan ytimessä ovat taulukot. Kuten taulukkolaskentaohjelmassa, taulukko koostuu sarakkeista ja riveistä. Rivi sisältää tiedot, joita haluamme käsitellä, kuten kaupungin nimen tai sademäärän. Sarakkeet kuvaavat tallentamiaan tietoja.

Aloitetaan tutustuminen luomalla taulukko kaupunkeja koskevien tietojen tallentamista varten. Voimme aloittaa niiden nimistä ja maista. Tiedot voisi tallentaa taulukkoon näin:

| Kaupunki     | Maa       |
| -------- | ------------- |
| Tokio    | Japani         |
| Atlanta  | Yhdysvallat |
| Auckland | Uusi-Seelanti   |

Huomaa, että sarakkeiden nimet **Kaupunki** ja **Maa** kuvaavat tallennettavia tietoja, ja jokainen rivi sisältää yhden kaupungin tiedot.

## Yhden taulukon lähestymistavan puutteet

Yllä oleva taulukko näyttää sinusta todennäköisesti melko tutulta. Lisätään kasvavaan tietokantaamme vielä tietoja vuotuisesta sademäärästä (millimetreinä). Keskitymme vuosiin 2018, 2019 ja 2020. Jos lisäisimme tiedot Tokiosta, taulukko voisi näyttää tältä:

| Kaupunki  | Maa | Vuosi | Määrä |
| ----- | ------- | ---- | ------ |
| Tokio | Japani   | 2020 | 1690   |
| Tokio | Japani   | 2019 | 1874   |
| Tokio | Japani   | 2018 | 1445   |

Mitä huomaat taulukossamme? Saatat huomata, että kaupungin nimi ja maa toistuvat kerta toisensa jälkeen. Se voi viedä melko paljon tallennustilaa, eikä useiden kopioiden säilyttäminen ole tarpeen. Tokion nimistä meitä kiinnostaa loppujen lopuksi vain yksi.

Kokeillaanpa jotain muuta. Lisätään uusi sarake jokaiselle vuodelle:

| Kaupunki     | Maa       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokio    | Japani         | 1445 | 1874 | 1690 |
| Atlanta  | Yhdysvallat | 1779 | 1111 | 1683 |
| Auckland | Uusi-Seelanti   | 1386 | 942  | 1176 |

Tämä välttää rivien toistamisen, mutta aiheuttaa pari muuta haastetta. Taulukon rakennetta pitäisi muuttaa aina uuden vuoden tullessa. Lisäksi kun tietomme kasvavat, vuosien tallentaminen sarakkeisiin vaikeuttaa arvojen hakemista ja laskemista.

Siksi tarvitsemme useita taulukoita ja niiden välisiä suhteita. Jakamalla tiedot erillisiin osiin voimme välttää päällekkäisyyksiä ja käsitellä tietoja joustavammin.

## Suhteiden käsitteet

Palataan tietoihimme ja päätetään, miten haluamme jakaa ne. Haluamme tallentaa kaupunkiemme nimet ja maat, joten ne kannattaa luultavasti tallentaa yhteen taulukkoon.

| Kaupunki     | Maa       |
| -------- | ------------- |
| Tokio    | Japani         |
| Atlanta  | Yhdysvallat |
| Auckland | Uusi-Seelanti   |

Ennen seuraavan taulukon luomista meidän on kuitenkin päätettävä, miten viittaamme kuhunkin kaupunkiin. Tarvitsemme jonkinlaisen tunnisteen eli ID:n tai (tietokantatermein) pääavaimen. Pääavain on arvo, jonka avulla taulukosta tunnistetaan tietty rivi. Vaikka se voisi perustua itse arvoon (voisimme esimerkiksi käyttää kaupungin nimeä), sen pitäisi lähes aina olla luku tai muu tunniste. Emme halua tunnisteen koskaan muuttuvan, sillä se rikkoisi taulukoiden välisen suhteen. Useimmissa tapauksissa pääavain eli tunniste on automaattisesti luotu luku.

> ✅ Pääavaimesta käytetään usein lyhennettä PK

### kaupungit

| city_id | Kaupunki     | Maa       |
| ------- | -------- | ------------- |
| 1       | Tokio    | Japani         |
| 2       | Atlanta  | Yhdysvallat |
| 3       | Auckland | Uusi-Seelanti   |

> ✅ Näissä taulukoissa jokainen `city_id` on pääavain: sen on oltava yksilöllinen eikä se saa olla tyhjä. Myöhemmin esitelty pandas DataFrame -indeksi ei ole automaattisesti pääavain; pandas sallii indeksinimien toistumisen, ellei niitä tarkisteta tai rajoiteta.

Kun kaupunkitaulukko on luotu, tallennetaan sademäärät. Sen sijaan, että toistaisimme kunkin kaupungin kaikki tiedot, voimme viitata sen tunnisteeseen. Tässä annamme jokaiselle sademäärätietueelle `rainfall_id` pääavaimen. Pääavain voi koostua myös useista sarakkeista: jos kustakin kaupungista on yksi vuotuinen mittaustulos, `(city_id, year)` yhdistelmä voi olla yksilöllinen.

### sademäärät

| rainfall_id | city_id | Vuosi | Määrä |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Huomaa **city_id** sarake juuri luodussa **sademäärät** taulukossa. Sarake sisältää arvoja, jotka viittaavat taulukon **kaupungit** tunnisteisiin. Relaatiotietokantojen teknisessä sanastossa tätä kutsutaan **viiteavaimeksi**; se on toisen taulukon pääavain. Voit ajatella sitä viittauksena tai osoittimena. **city_id** 1 viittaa Tokioon.

> [!NOTE] 
> Viiteavaimesta käytetään usein lyhennettä FK

## Tietojen hakeminen

Kun tiedot on jaettu kahteen taulukkoon, saatat miettiä, miten ne haetaan. Jos käytämme relaatiotietokantaa, kuten MySQL:ää, SQL Serveriä tai Oraclea, voimme käyttää Structured Query Language- eli SQL-kieltä. SQL (lausutaan joskus ”sequel”) on vakiokieli, jolla haetaan ja muokataan relaatiotietokannan tietoja.

Tietojen hakemiseen käytetään komentoa `SELECT`. Sen ytimessä ovat **valitse** sarakkeet, jotka haluat nähdä, **taulukosta,** johon ne kuuluvat. Jos haluaisit näyttää vain kaupunkien nimet, voisit käyttää seuraavaa:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` tässä luetellaan sarakkeet, ja `FROM` tässä luetellaan taulukot.

> [!NOTE] 
> SQL-syntaksi ei erottele isoja ja pieniä kirjaimia, eli `select` ja `SELECT` tarkoittavat samaa asiaa. Käyttämäsi tietokannan tyypistä riippuen sarakkeissa ja taulukoissa voidaan kuitenkin erotella isot ja pienet kirjaimet. Siksi ohjelmoinnissa kannattaa aina käsitellä kaikkea niin, että kirjainkoolla on merkitystä. SQL-kyselyissä on yleisenä käytäntönä kirjoittaa avainsanat kokonaan isoilla kirjaimilla.

Yllä oleva kysely näyttää kaikki kaupungit. Kuvitellaan, että haluamme näyttää vain Uuden-Seelannin kaupungit. Tarvitsemme jonkinlaisen suodattimen. SQL:n avainsana tähän on `WHERE`, eli ”missä jokin ehto on tosi”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Oppimistavoitteet ja esitiedot

Yllä esiteltyjen taulukoiden avulla valitset sarakkeita, suodatat rivejä ja yhdistät tietueita avainten perusteella. Lukumateriaali ei edellytä käyttäjätiliä tai tietokantapalvelinta. Tehtävää varten käytä mukana toimitettua SQLite-tiedostoa ja paikallista SQLite-asiakasohjelmaa; viite-ehtokyselyissä selitetään odotetut lukumäärät ja täsmäämättömät rivit.

## Tietojen yhdistäminen

Tähän asti olemme hakeneet tietoja yhdestä taulukosta. Nyt haluamme koota tiedot yhteen sekä **kaupungit** että **sademäärät**. Tämä tehdään *yhdistämällä* ne. Käytännössä luot taulukoiden välille liitoksen ja yhdistät kummankin taulukon sarakkeen arvot toisiinsa.

Esimerkissämme yhdistämme **city_id** sarakkeen taulukossa **sademäärät** ja **city_id** sarakkeen taulukossa **kaupungit**. Näin sademäärä yhdistyy sitä vastaavaan kaupunkiin. Käytämme niin sanottua *sisäistä* liitosta. Jos rivit eivät täsmää minkään toisen taulukon rivin kanssa, niitä ei näytetä. Tässä tapauksessa jokaisella kaupungilla on sademäärätiedot, joten kaikki näytetään.

Haetaan kaikkien kaupunkiemme sademäärät vuodelta 2019.

Teemme tämän vaiheittain. Ensimmäisessä vaiheessa yhdistämme tiedot osoittamalla liitoksen sarakkeet – **city_id** kuten edellä korostettiin.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Olemme korostaneet kaksi haluamaamme saraketta sekä sen, että haluamme yhdistää taulukot **city_id**. Nyt voimme lisätä `WHERE` lausekkeen, jolla suodatetaan näkyviin vain vuoden 2019 tiedot.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Yhteenveto

Relaatiotietokantojen perustana on tietojen jakaminen useisiin taulukoihin, joista ne kootaan takaisin yhteen näyttämistä ja analysointia varten. Tämä mahdollistaa laskelmien tekemisen ja tietojen muun käsittelyn joustavasti. Olet tutustunut relaatiotietokannan keskeisiin käsitteisiin ja siihen, miten kaksi taulukkoa yhdistetään.

## 🚀 Haaste

Internetissä on saatavilla lukuisia relaatiotietokantoja. Voit tutkia tietoja käyttämällä edellä oppimiasi taitoja.

## [Luentoa seuraava tietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Kertaus ja itseopiskelu

Seuraavassa on useita resursseja [Microsoft Learnissa](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) SQL:n ja relaatiotietokantojen käsitteisiin tutustumisen jatkamista varten

- [Kuvaile relaatiotietojen käsitteitä](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Aloita Transact-SQL-kyselyiden tekeminen](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL on SQL:n versio)
- [Microsoft Learnin SQL-sisältö](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Tehtävä

[Lentokenttätietojen näyttäminen](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->