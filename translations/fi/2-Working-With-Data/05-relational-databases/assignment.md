# Lentokenttätietojen näyttäminen

Sinulle on annettu [tietokanta](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) joka on rakennettu [SQLite](https://sqlite.org/index.html) lla ja sisältää tietoja lentokentistä. Tietokannan rakenne näkyy alla. Käytät [SQLite-laajennusta](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) sovelluksessa [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) eri kaupunkien lentokenttätietojen näyttämiseen.

## Ohjeet

Tehtävän aloittamiseksi sinun on tehtävä muutama asia. Sinun on asennettava tarvittavat työkalut ja ladattava esimerkkitietokanta.

### Järjestelmän käyttöönotto

Voit käyttää Visual Studio Codea ja SQLite-laajennusta tietokannan käsittelyyn.

1. Siirry osoitteeseen [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) ja asenna Visual Studio Code ohjeiden mukaisesti
1. Asenna [SQLite-laajennus](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) Marketplace-sivun ohjeiden mukaisesti

### Tietokannan lataaminen ja avaaminen

Seuraavaksi lataat ja avaat tietokannan.

1. Lataa [tietokantatiedosto GitHubista](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) ja tallenna se hakemistoon
1. Avaa Visual Studio Code
1. Avaa tietokanta SQLite-laajennuksessa valitsemalla **Ctl-Shift-P** (tai **Cmd-Shift-P** Macissa) ja kirjoittamalla `SQLite: Open database`
1. Valitse **Choose database from file** ja avaa aiemmin lataamasi **airports.db** tiedosto
1. Kun olet avannut tietokannan (näytöllä ei näy muutoksia), luo uusi kyselyikkuna valitsemalla **Ctl-Shift-P** (tai **Cmd-Shift-P** Macissa) ja kirjoittamalla `SQLite: New query`

Kun uusi kyselyikkuna on avattu, voit suorittaa sillä SQL-lauseita tietokannassa. Voit suorittaa tietokantakyselyitä komennolla **Ctl-Shift-Q** (tai **Cmd-Shift-Q** Macissa) .

> [!NOTE] 
> Lisätietoja SQLite-laajennuksesta löydät sen [dokumentaatiosta](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Tietokannan rakenne

Tietokannan skeema kuvaa sen taulujen suunnittelua ja rakennetta. Tietokannassa **airports** on kaksi taulukkoa, `cities`, joka sisältää luettelon Yhdistyneen kuningaskunnan ja Irlannin kaupungeista, ja `airports`, joka sisältää kaikkien lentokenttien luettelon. Koska joissakin kaupungeissa voi olla useita lentokenttiä, tietojen tallentamiseen luotiin kaksi taulukkoa. Tässä harjoituksessa käytät liitoksia eri kaupunkien tietojen näyttämiseen.

| Kaupungit           |
| ---------------- |
| id (PK, kokonaisluku) |
| city (teksti)      |
| country (teksti)   |

| Lentokentät                         |
| -------------------------------- |
| id (PK, kokonaisluku)                 |
| name (teksti)                      |
| code (teksti)                      |
| city_id (FK: viite taulun **Cities**) |

## Tehtävä

Laadi kyselyt, jotka palauttavat seuraavat tiedot:

1. kaikki kaupungit taulusta `Cities` -taulukko
1. kaikki Irlannin kaupungit taulusta `Cities` -taulukko
1. kaikkien lentokenttien nimet sekä niiden kaupunki ja maa
1. kaikki Lontoon lentokentät Yhdistyneessä kuningaskunnassa

## Arviointiperusteet

| Erinomainen | Tyydyttävä | Parannettavaa |
| --------- | -------- | ----------------- |
| Neljä suoritettavaa, vain lukuun tarkoitettua kyselyä palauttaa pyydetyt sarakkeet ja oikeat rivit; selittää lentokentät, joille ei löydy vastinetta | Vähintään kolme kyselyä toimii, mutta liitokset tai tulkinta vaativat selvennystä | Alle kolme kyselyä on oikein, tai liitoksessa ei käytetä vastaavaa avainta |

## Viitekyselyt ja tarkistukset

Tietovarasto sisältää jo `airports.db`; kloonauksen jälkeen lataamista ei tarvita. SQLitea tukeva editori tai Pythonin vakiokirjaston `sqlite3` avulla voit tehdä kyselyitä paikallisesti. Älä muokkaa tietokantaa saadaksesi rivimäärät täsmäämään.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

Mukana toimitetussa versiossa odotettavissa ovat **170**, **16**, **180** ja **6** riviä vastaavasti. Lentokenttiä on 181, mutta yhdelle ei löydy vastaavaa kaupunkia; sisäliitos jättää sen pois. Etsi se kyselyllä `LEFT JOIN` ja `WHERE cities.id IS NULL`. Liitos voi myös kasvattaa rivimäärää, jos avaimet eivät ole yksilöllisiä, joten tarkista avaimet aina sen sijaan, että olettaisit taulukoiden olevan samankokoisia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->