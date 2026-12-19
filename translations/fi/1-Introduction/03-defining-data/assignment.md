# Tietoaineistojen luokittelu

## Ohjeet

Noudata tässä tehtävässä annettuja kehotteita tunnistaaksesi ja luokitellaksesi tiedot yhteen kutakin seuraavista tietotyypeistä edustavaan luokkaan:

**Rakennetyypit**: Rakenteinen, puolirakenteinen tai rakenteistamaton

**Arvotyypit**: Laadullinen tai määrällinen 

**Lähdetyypit**: Ensisijainen tai toissijainen

Kerro, kenen näkökulmasta tarkastelet tietoja ja mitkä kentät luokittelet. Perustele kukin valinta yhdellä virkkeellä; kenttien sekamuotoisuus ja perustellut vaihtoehtoiset vastaukset ovat sallittuja. Pelkkä tiedostopääte ei ratkaise vastausta.

1. Yritys on ostettu, ja sillä on nyt emoyhtiö. Datatieteilijät ovat saaneet emoyhtiöltä laskentataulukon, joka sisältää asiakkaiden puhelinnumeroita. 

Rakennetyyppi:

Arvotyyppi: 

Lähdetyyppi: 

---

2. Älykello on kerännyt käyttäjänsä syketietoja, ja raakadata on JSON-muodossa.

Rakennetyyppi:

Arvotyyppi: 

Lähdetyyppi: 

---

3. Työpaikalla tehty työntekijöiden työtyytyväisyyskysely, joka on tallennettu CSV-tiedostoon. 

Rakennetyyppi:

Arvotyyppi: 

Lähdetyyppi: 

---

4. Astrofyysikot käyttävät avaruusluotaimen keräämää galakseja koskevaa tietokantaa. Tiedot sisältävät kunkin galaksin planeettojen lukumäärän.

Rakennetyyppi:

Arvotyyppi: 

Lähdetyyppi: 

---

5. Henkilökohtaisen talouden sovellus käyttää API-rajapintoja käyttäjän taloustilien yhdistämiseen nettovarallisuuden laskemista varten. Käyttäjä näkee kaikki tapahtumansa riveiksi ja sarakkeiksi järjestettynä, laskentataulukkoa muistuttavassa muodossa.

Rakennetyyppi:

Arvotyyppi: 

Lähdetyyppi: 

## Arviointiperusteet

Erinomainen | Riittävä | Parannettavaa
--- | --- | -- |
Luokittelee kaikki viisi tilannetta, selittää kenttätyypit ja tutkijan näkökulman sekä perustelee monitulkintaisuuden | Antaa vähintään kolmesta tilanteesta perusteltavissa olevat luokitukset ja perustelut | Antaa perustelemattomia luokituksia tai käsittelee alle kolme tilannetta |

## Perusteluesimerkkejä

1. **Asiakkaiden puhelinnumerot**: rakenteinen laskentataulukko; laadullisia tunnistetietoja; vastaanottaville analyytikoille toissijainen aineisto. Puhelinnumeroilla tehtävillä laskutoimituksilla ei ole mielekästä merkitystä.
2. **Älykellon mittaustulokset**: puolirakenteinen JSON (tai rakenteinen, jos käytössä on kiinteä skeema); määrällisiä syketietoja sekä ajallisia aikaleimoja; käyttäjälle ensisijainen aineisto, kun hän kerää mittaustuloksia tätä tutkimusta varten, ja toissijainen aineisto tutkijalle, joka käyttää niitä uudelleen.
3. **Työtyytyväisyyskysely**: rakenteinen CSV; järjestysasteikollisia luokkia arviointiasteikoille ja laadullista avointa tekstiä. Pisteytys edellyttää perusteltua analyysia sen sijaan, että kategorioiden väliset etäisyydet oletettaisiin yhtä suuriksi. Kyselyn toteuttavalle tiimille ensisijainen aineisto; toissijainen, kun sitä käytetään uudelleen.
4. **Galaksitietokanta**: rakenteinen taulukko; määrällisiä lukumääriä sekä laadullisia galaksien tunnisteita; aineistoa keräävän tutkimusmatkan tutkimuksessa ensisijainen ja muille analyytikoille toissijainen. Se, tukevatko mittaukset todella ilmoitettuja planeettamääriä, on erillinen tiedon laatua koskeva kysymys.
5. **Taloussovellus**: rakenteinen tapahtumataulukko, joka sisältää määrällisiä summia, laadullisia tilitunnisteita ja ajallisia päivämääriä. Sovelluksen analyysissä yleensä toissijainen aineisto, koska pankki keräsi tapahtumat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->