# Opas opiskeluun: rakenna varmuutta datan avulla

Tervetuloa! Sinun ei tarvitse ymmärtää koko datatieteen alaa ennen kuin
aloitat. Aloita itseäsi kiinnostavasta kysymyksestä, käy läpi yksi pieni esimerkki
ja käytä oppimaasi paremman kysymyksen esittämiseen.

Tämä opas auttaa sinua etenemään [20 oppitunnin opetussuunnitelmassa](README.md#lessons).
Se täydentää oppitunteja, mutta ei korvaa niiden selityksiä,
aineistoja, tietokilpailuja tai tehtäviä. Tee samalla omia muistiinpanoja.

## Johdanto

Datatieteessä havaintoja käytetään kysymysten tutkimiseen. Esimerkiksi luettelo
päivittäisistä lämpötiloista voi auttaa kuvailemaan viikon säätä, mutta se ei selitä kaikkia
syitä sään muuttumiseen. On yhtä tärkeää oppia erottamaan, mitä data osoittaa ja mitä
sen perusteella ei voida päätellä, kuin oppia kirjoittamaan koodia.

Etenet kysymyksistä ja vastuullisesta datan käytöstä valmisteluun, kaavioihin
ja viestintään. Myöhemmillä oppitunneilla tutustutaan pilvipalveluihin ja kone-
oppimiseen, jossa ohjelma oppii malleja esimerkeistä. Tee ensin paikalliset
harjoitukset; et tarvitse Azure-tiliä päästäksesi alkuun.

## Oppimistavoitteet

Tavoitteena on perustella valintasi, ei vain tuottaa sama tulos uudelleen. Hyödyllinen
tulos sisältää kysymyksen, käytetyn datan, tekemäsi vaiheet ja johtopäätöksesi
rajoitukset.

Tarkista edistymisesi seuraavien tavoitteiden avulla. Jos jokin niistä tuntuu yhä vieraalta,
palaa sitä käsittelevään oppituntiin ja kokeile pienempää esimerkkiä ennen kuin jatkat.

- **Esitä hyödyllinen kysymys**: Määritä, mitä haluat selvittää ja voiko
  käytettävissä olevista havainnoista olla apua vastauksen löytämisessä.
- **Käsittele dataa vastuullisesti**: Tarkista käyttöoikeudet, yksityisyys ja mahdolliset vinoumat,
  eli datan tai sen tulkinnan systemaattinen vääristyminen.
- **Valmistele ja tutki havaintoja**: Etsi puuttuvia arvoja, vertaile ryhmiä ja
  valitse kysymykseen sopivat laskutoimitukset.
- **Selitä tulos selkeästi**: Valitse sopiva kaavio, kuvaile sen yksiköt
  äläkä väitä, että yhteys todistaisi syy-seuraussuhteen.
- **Tee työstäsi toistettavaa**: Kirjaa riittävästi tietoa, jotta toinen henkilö
  voi toistaa vaiheet samoilla tiedoilla ja ohjelmistoilla.

## Keskeiset lähtötiedot

Aloita [asennusoppaasta](INSTALLATION.md), ja suorita sitten yksi
[aloittelijoille tarkoitetuista esimerkeistä](examples/README.md). Näiden pienten ohjelmien avulla voit
tarkistaa asetukset ennen pitkän muistikirjan avaamista.

Muistikirjassa yhdistyvät selitykset ja suoritettavat koodisolut. Sen *ydin* on
prosessi, joka suorittaa koodin ja säilyttää arvoja solujen välillä. Ytimen käynnistäminen
uudelleen ja solujen suorittaminen järjestyksessä auttaa havaitsemaan vaiheet, jotka vahingossa
riippuvat aiemmasta kokeilusta.

- **Pythonin perusteet**: Harjoittele arvojen tallentamista, luettelon käyttöä ja
  funktion kutsumista. Funktio on nimetty toiminto, joka voi ottaa syötteitä ja palauttaa
  tuloksen. Oppitunti 07 rakentuu näiden ajatusten varaan sen sijaan, että opettaisi koko Pythonin.
- **Erillinen ympäristö**: Käytä kurssilla dokumentoitua Python-ympäristöä,
  pakettikokoelmaa, joka pidetään erillään muista projekteistasi. Noudata
  asennusoppaan tuettuja versioita ja tietoturvaohjeita sen sijaan, että
  asentaisit sattumalta saatavilla olevat versiot.
- **Paikka omalle työllesi**: Pidä muistiinpanot ja harjoitusten kopiot erillään
  malliratkaisuista. Älä sisällytä haarukkaa jakaessasi tunnistetietoja, yksityisiä tietueita tai luotuja
  tulosteita.

## Suunnittele etenemisesi

Kurssin suositeltu kesto on kymmenen viikkoa, kaksi oppituntia viikossa. Pidä tätä
suunnittelun apuvälineenä, älä määräaikana: tilastotiede tai uusi ohjelmointityökalu voi
vaatia ylimääräisen opiskelukerran.

Taulukossa on kullekin vaiheelle pieni tavoite. Tee myös
oppitunnin omat harjoitukset; nämä lyhyet välietapit eivät korvaa sen
tehtävää tai arviointiohjeita.

| Viikko | Oppitunnit | Hyödyllinen välietappi |
| --- | --- | --- |
| 1 | [01: Datatieteen määrittely](1-Introduction/01-defining-data-science/README.md) ja [02: Etiikka](1-Introduction/02-ethics/README.md) | Kirjoita kysymys ja tunnista, keihin datan käytöllä voi olla vaikutusta. |
| 2 | [03: Datan määrittely](1-Introduction/03-defining-data/README.md) ja [04: Tilastotiede ja todennäköisyys](1-Introduction/04-stats-and-probability/README.md) | Kuvaile tietojoukon arvotyyppejä ja selitä yksi yhteenveto tekemättä syy-seurausväitettä. |
| 3 | [05: Relaatiodata](2-Working-With-Data/05-relational-databases/README.md) ja [06: Ei-relationaalinen data](2-Working-With-Data/06-non-relational/README.md) | Selitä, milloin toisiinsa liittyvät taulukot tai dokumenttimuotoiset tietueet sopivat kysymykseen. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) ja [08: Valmistelu](2-Working-With-Data/08-data-preparation/README.md) | Lataa taulukko, tarkastele puuttuvia arvoja ja perustele yksi puhdistuspäätös. |
| 5 | [09: Määrät](3-Data-Visualization/09-visualization-quantities/README.md) ja [10: Jakaumat](3-Data-Visualization/10-visualization-distributions/README.md) | Vertaile ryhmiä ja havainnollista mittausten hajontaa. |
| 6 | [11: Suhteelliset osuudet](3-Data-Visualization/11-visualization-proportions/README.md) ja [12: Yhteydet](3-Data-Visualization/12-visualization-relationships/README.md) | Nimeä osien ja kokonaisuuden vertailu ja selitä, miksi korrelaatio ei todista syy-seuraussuhdetta. |
| 7 | [13: Merkitykselliset visualisoinnit](3-Data-Visualization/13-meaningful-visualizations/README.md) ja [14: Datatieteen elinkaari](4-Data-Science-Lifecycle/14-Introduction/README.md) | Valitse kohderyhmälle sopiva kaavio ja kirjaa, mistä data on peräisin. |
| 8 | [15: Analyysi](4-Data-Science-Lifecycle/15-analyzing/README.md) ja [16: Viestintä](4-Data-Science-Lifecycle/16-communication/README.md) | Esitä yksi havainto sitä tukevine todisteineen ja rajoituksineen. |
| 9 | [17: Pilvipalvelujen käsitteet](5-Data-Science-In-Cloud/17-Introduction/README.md) ja [18: Vähäkoodinen koneoppiminen](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Selitä, milloin pilviresursseista on apua, ja tunnista niiden käyttöoikeudet, kustannukset ja siivoustarpeet. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) ja [20: Tosielämän esimerkkejä](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Erota mallin (oppimat mallit) päättelystä (eli koulutetun mallin käyttämisestä ennusteiden tekemiseen), ja arvioi tosielämään liittyvä väite. |

Jos haluat käyttää vaihtoehtoista piirroskieltä,
[R-visualisointipolku](3-Data-Visualization/R/README.md) kattaa oppitunnit 09–12.
Noudata sen omia asennusohjeita; toimiva Python-ympäristö ei asenna R:ää.

## Rakenna oppituntirutiini

Sinulla on nyt kurssin etenemispolku. Toistettava rutiini helpottaa sen
selvittämistä, johtuuko vaikeus uudesta käsitteestä, datasta vai asetuksistasi.

Kokeile samaa järjestystä jokaisella oppitunnilla. Tietokilpailut auttavat huomaamaan,
mihin pitää palata; niiden tarkoitus ei ole kiirehtiä tai verrata omaa tahtiasi
jonkun toisen tahtiin.

1. **Tee ennen oppituntia oleva tietokilpailu** ja merkitse muistiin vieraat käsitteet.
2. **Lue oppitunti pienissä osissa**, ja selitä jokainen uusi ajatus omin
   sanoin ennen koodin kopioimista.
3. **Suorita esimerkki dokumentoidussa ympäristössään ja työhakemistossaan**.
   Työhakemisto on kansio, jota käytetään suhteellisten tiedostopolkujen ratkaisemiseen.
4. **Muuta yhtä syötettä ja ennusta tulos**. Vertaa ennustettasi
   todelliseen tulokseen ja kokeile sitten tehtävää ennen ratkaisun avaamista.
5. **Tee oppitunnin jälkeinen tietokilpailu ja kirjoita lyhyt pohdinta:**: mikä toimi,
   mikä yllätti ja mihin haluat palata.

Keskeneräinen harjoitussolu voi olla tarkoituksellinen. Käytä oppitunnin
ohjeita ja [validointiopasta](VALIDATION.md) erottaaksesi opiskelijan
TODO-merkinnän malliesimerkistä, jonka pitäisi toimia ilman muutoksia.

## Harjoittele pientä laskutoimitusta

Kokeile tarkistettavissa olevaa laskutoimitusta ennen työskentelyä suuremman tietojoukon kanssa.
Alla olevat kolme linnun massaa ovat **keksittyjä harjoitusarvoja grammoina,**, eivätkä ne ole
havaintoja kurssin lintudatasetistä tai otos todellisesta populaatiosta.

Suorita kukin esimerkki omassa Python-solussaan. Jokainen lohko sisältää tarvitsemansa syötteet,
joten voit suorittaa sen myös erikseen. Ensin lasketaan havaintojen määrä,
sitten niiden keskiarvo ja lopuksi tehdään laskutoimituksesta uudelleenkäytettävä.

### Vaihe 1: laske havaintojen määrä

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Hakasulkeilla luodaan *lista,*, eli järjestetty arvojen kokoelma.
`len` laskee sen alkiot ja `print` näyttää tuloksen: `3`. Ajattele tätä
sen tarkistamisena, montako mittausta on kirjauslomakkeessa ennen yhteenvetoa.

### Vaihe 2: laske keskiarvo

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Keskiarvo *on* mittausten summa jaettuna niiden lukumäärällä.
Tässä `20 + 35 + 45` on `100`, ja `100 / 3` on noin `33.3` grammaa.
Voit myös kuvitella, että kokonaismassa jaetaan tasan kolmen havainnon kesken.

Ohjelma tulostaa `Mean mass: 33.3 g`. Ennen `f` lainausmerkkejä oleva
antaa aaltosulkeissa olevan arvon näkyä tekstissä; `:.1f` näyttää yhden desimaalin
tarkkuudella. Tulosteen pyöristäminen ei muuta tallennettua laskutoimitusta.

### Vaihe 3: käytä laskutoimitusta uudelleen

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` määrittelee funktion, ja `masses` on luettelon nimi, joka annetaan sille, kun funktiota
kutsutaan. `return` palauttaa lasketun keskiarvon kutsujalle. Tulos on
yhä `Mean mass: 33.3 g`, mutta nyt voit käyttää samaa toimintoa uudelleen toisen
grammoina ilmoitetuista numeerisista mittauksista koostuvan luettelon kanssa.

`if not masses` tarkistaa, onko luettelo tyhjä. Siinä tapauksessa
`raise ValueError(...)` pysäyttää suorituksen ja antaa selkeän viestin sen sijaan, että jakaisi nollalla.
Tyhjä luettelo ei tarkoita nollan keskiarvoa, vaan sitä, ettei keskiarvoa voi laskea
annetuista havainnoista.

## Kootaan kaikki yhteen

Pieni esimerkki noudattaa samaa kaavaa kuin suurempi analyysi: esitä
kysymys, tutki havaintoja, tee sopiva laskutoimitus ja selitä, mitä
tulos tarkoittaa. Kaavio tai koulutettu malli tuo prosessiin työkaluja;
se ei poista harkinnan tarvetta.

Yhdistä kurssin osiot tämän silmukan avulla. Käyttöoikeudet, yksityisyys ja mahdolliset
vinoumat ovat tärkeitä koko prosessin ajan, ja odottamaton tulos voi palauttaa sinut
alkuperäisen kysymyksesi äärelle.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Kaavio käyttää Mermaidia, GitHubin tukemaa tekstipohjaista kaavioformaattia.
Jos lukulaitteesi näyttää lähdekoodin piirroksen sijaan, lue vaiheet näin:
kysymys, data, valmistelu, analyysi, viestintä ja sitten uusi kysymys.

## Ohjattua harjoittelua

Olet laskenut havaintoja ja laskenut keskiarvon. Muuta nyt syötteitä
nähdäksesi, mitkä tuloksen osat riippuvat datasta ja mitkä sen
järjestyksestä.

Tee ennuste ennen jokaista muutosta ja suorita sitten kolmas esimerkki uudelleen.
Säilytä alkuperäiset arvot muistiinpanoissasi, jotta voit vertailla tuloksia sen sijaan,
että yrittäisit muistaa ne.

1. Lisää `100` harjoitusluetteloon. Ennusta, nouseeko vai laskeeko keskiarvo.
2. Palauta alkuperäiset arvot ja järjestä ne uudelleen muodossa `[45, 20, 35]`. Ennusta,
   muuttaako uudelleenjärjestäminen keskiarvoa.
3. Kokeile `mean_mass([])` funktion määrittelyn jälkeen. Lue virheilmoitus
   ja selitä, miksi nollan palauttaminen olisi harhaanjohtavaa.
4. Kirjoita kaksi virkettä: toisessa kuvailet laskettua keskiarvoa ja toisessa
   selität, miksi nämä keksityt havainnot eivät kuvaa kaikkia lintuja.

Jos haluat jatkaa kurssin varsinaisella datalla, kokeile
[lataus- ja analyysiesimerkkejä](examples/README.md). Tarkista niiden datalähde,
sarakkeiden kuvaukset ja yksiköt ennen arvojen tulkitsemista.

## Ratkaisun läpikäynti

Vertaa päättelyäsi näihin selityksiin, kun olet ensin kokeillut harjoitusta.
Odottamaton tulos on hyödyllinen todiste: tarkista syötearvot ja
laskutoimitus ennen kuin oletat tarvitsevasi monimutkaisemman menetelmän.

Sama funktio käsittelee kaksi ensimmäistä muutosta, koska se ottaa syötteekseen luettelon.
Kolmas muutos testaa tarkoituksella tyhjän syötteen tarkistuksen; tämä
virhe on odotettu, eikä se tarkoita, että asennuksesi olisi rikki.

- **Suuremman havainnon lisääminen**: Summaksi tulee `200` ja lukumääräksi
  tulee `4`, joten keskiarvo on `50.0 g`. Suurempi arvo voi muuttaa keskiarvoa
  huomattavasti, mikä on yksi syy tarkastella myös jakaumaa.
- **Järjestyksen muuttaminen**: Summa ja lukumäärä pysyvät `100` ja `3`, joten
  näytettävä keskiarvo pysyy samana. `33.3 g`.
- **Kaikkien havaintojen poistaminen**: Funktio antaa virheen `ValueError` ilmoituksella
  `Provide at least one mass in grams.` Kerää tai anna kelvollisia havaintoja
  ennen keskiarvon laskemista.
- **Rajoituksen selittäminen**: Voisit kirjoittaa: ”Näiden kolmen harjoitus-
  arvon keskiarvo on noin 33,3 g. Arvot keksittiin tätä harjoitusta varten, joten ne eivät
  osoita minkään lintupopulaation keskimääräistä massaa.”

## Tietotesti

Pysähdy selittämään nämä ajatukset katsomatta koodia. Kyky antaa
selitys omin sanoin auttaa tarkistamaan, että laskutoimitus tuntuu
sinusta järkevältä.

Jos vastaus ei ole selkeä, palaa pieneen esimerkkiin sen sijaan, että lisäisit työkaluja.
Voit verrata päättelyäsi alla oleviin ehdotettuihin vastauksiin.

1. Miksi tyhjän luettelon ei pitäisi tuottaa nollan keskiarvoa?
2. Jos kahdella mittauksella on taipumus kasvaa yhdessä, todistaako se, että toinen aiheuttaa
   toisen muuttumisen?

<details>
<summary>Vertaa päättelyäsi</summary>

Tyhjässä luettelossa ei ole havaintoja. Nolla on mahdollinen mittaustulos,
ei korvaa puuttuvaa näyttöä.

Ei. Yhteys voi johtua muista vaikutuksista, siitä, miten havaintoja
valittiin, tai sattumasta. Syy-yhteyden osoittaminen edellyttää lisänäyttöä ja
sopivaa tutkimusasetelmaa.

</details>

## Juhlista edistymistäsi ja valitse seuraava askel

Sinulla on opintopolku, toistettava oppituntirutiini ja pieni laskutoimitus,
jonka osaat selittää ja jota voit muokata. Säilytä nämä tavat, kun aineistot kasvavat:
tarkastele syötettä, tarkista laskutoimitus ja kerro tuloksen rajoituksista.

Jatka seuraavalla opetussuunnitelman oppitunnilla ennen uuden alustan lisäämistä.
Pilviaktiviteetit edellyttävät omia käyttöoikeuksiaan ja resurssien siivoamista, eikä onnistunut
paikallinen tai automatisoitu tarkistus osoita, että kaikki isännöidyt palvelut ovat
tilisi käytettävissä.

- **Syvennä klassisen koneoppimisen osaamistasi**: Jatka kurssilla
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  kun haluat harjoitella lisää mallien valintaa ja arviointia.
- **Tutustu laajempiin tekoälyn käsitteisiin**: Hyödynnä
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) -kurssia opiskellaksesi
  tämän datatieteen kurssin ulkopuolisia lähestymistapoja.
- **Tutustu generatiiviseen tekoälyyn erikseen**: Hyödynnä
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  -kurssia sisältöä tuottavien järjestelmien opiskeluun. Tämä valinnainen laajennus ei korvaa
  kurssin klassista Azure Machine Learning -opintopolkua.

Jos jokin vaihe ei toimi, tutustu [vianmääritysohjeisiin](TROUBLESHOOTING.md) ja
[tukeen](SUPPORT.md), tai kysy
[erillisellä Discord-kanavalla](https://aka.ms/foundry/discord).
Kun pyydät apua, ilmoita oppitunti, komento,
ohjelmistoversiot ja virheilmoitus, mutta poista tunnistetiedot ja henkilötiedot.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->