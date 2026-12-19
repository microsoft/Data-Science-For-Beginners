# Englanninkielisen kurssin validointi

Kurssi sisältää suoritettavia viite-esimerkkejä, tarkoituksella keskeneräisiä opiskelijan
harjoituksia sekä selain-, taulukkolaskenta-, R- tai Azure-tiliä edellyttäviä tehtäviä.
Nämä vaativat erilaisia tarkistuksia. Python-tuonnin tai JavaScript-koonnin onnistuminen ei
todista, että jokainen oppitunti toimii.

Noudata ensin [INSTALLATION.md-tiedoston](INSTALLATION.md) ohjeita. Käytä eristettyä Python-ympäristöä
ja versionhallintaan tallennettua riippuvuusprofiilia. Paikallinen profiili on erillinen
[Azure Machine Learning SDK -profiilista.](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Pilvipolku käsittelee edelleen perinteistä taulukkomuotoista koneoppimista Azure ML Studiossa
ja SDK v2:ssa, eikä kyseessä ole siirtyminen toiselle tekoälyalustalle.

## Vain englanninkielinen sisältö

`scripts/english-manifest.json` yksilöi englanninkieliset oppitunnit ja toimituslähteet.
lajittelee muistikirjat niiden roolin ja suoritusvaatimusten mukaan. Sisällytä kirjoitettu englanninkielinen tietokilpailuluettelo hakemiston alle `scripts/python-assets.json` ja suoritusvaatimusten mukaan. Sisällytä kirjoitettu englanninkielinen tietokilpailuluettelo hakemiston alle
vaatimukset. Sisällytä kirjoitettu englanninkielinen tietokilpailuluettelo hakemiston alle
`quiz-app/src/assets/translations/en`; sulje pois kaikki muun kieliset luettelot,
juuri-/ja sisäkkäiset käännöshakemistot sekä `translated_images`.
luodut `artifacts` hakemistot, jotta paikallisen validoinnin tulostetta ei
lasketa opetussuunnitelman lähdekoodiksi.

Älä täytä opiskelijan TODO-kohtia vain saadaksesi testin läpi. Älä korjaa valmistelutehtävän
tarkoituksella virheellistä HTML-lomaketta ikään kuin se olisi
malliratkaisu. Älä muokkaa juuritiedostojen luotuja käännösosioita.
Kun lisäät englanninkielisen resurssin, päivitä sen luettelo ja hyväksymistarkistukset.

## Paikalliset Python-esimerkit

Suorita komennot tietovaraston juurihakemistosta:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Esimerkkitestit käynnistävät komentosarjat tietovaraston juuresta, niiden omasta hakemistosta
ja muusta kuin niihin liittyvästä hakemistosta; ne tarkistavat merkitykselliset tulokset ja kuusi varsinaista PNG-
tiedostoa. Testit kattavat myös uudelleenohjatun Windows-tulosteen ja lintujen työnkulun
vuorovaikutteiset/ja vuorovaikutuksettomat tilat. Luodut tiedostot pysyvät väliaikaisessa hakemistossa.

Lukittu profiili selvitettiin Windowsissa/Python 3.13 -versiolla; vain Windowsissa toimivat riippuvuudet
on merkitty vastaavasti. CI asentaa profiilin uusiin Linux- ja Windows-ympäristöihin
täsmälleen CPython 3.13.5 -opetuksen perustasoa sekä nykyisiä 3.12- ja/3.13-ylläpito-
versioita varten. Vanhempi perustaso ei ole suositus tietoturvapäivityksistä; katso
[INSTALLATION.md](INSTALLATION.md). Kirjaa kunkin työn todellinen tulkin versio ja
tulos sen sijaan, että päättelisit yhteensopivuuden erilaisesta paikallisesta suorituksesta.
`requirements.in` dokumentoi suorien riippuvuuksien versioalueet; ylläpitäjien tulee selvittää
ja testata muutokset harkiten sen sijaan, että kaikkien riippuvuuksien lukitukset poistettaisiin yhden paketin korjaamiseksi.
Tässä opetusprofiilissa pandas on lukittu versioon 2.3. Erillinen Linuxin/CPython 3.13.5 -
yhteensopivuustyö päivittää vain pandas-kirjaston nykyiseen 3.x-versioon ja suorittaa samat tarkistukset
muuttamatta opetuksen lukitustiedostoa. Ilmoita kyseisen työn todellinen
pandas-versio ja tulos erikseen.

## Uuden ytimen muistikirjat

Tarkista ensin rakenne ja ilmoita kunkin resurssin rooli:

```console
python scripts/validate_notebooks.py
```

Suorita tarkistetut paikalliset Python-viitemuistikirjat:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Käytä `--only <path-fragment>` kohdennettuun uudelleenajoon. Suorittaja käyttää tämän tulkin
ydintä, ei mitä tahansa käyttäjän asentamaa Jupyter-ydintä. Se kopioi tukiresurssit väliaikaiseen
hakemistoon, suorittaa muistikirjan sille ilmoitetusta sijainnista,
rajoittaa solujen suoritusaikaa ja tallentaa suoritetut muistikirjat sekä raportit `notebook-results.json`
tietovaraston ulkopuolelle. Se ei koskaan kirjoita suoritustulosteita oppituntien lähteisiin.

Odottamattomat virheet saavat suorituksen epäonnistumaan. Datan valmistelun oppitunnin tarkoituksellinen
opetuksellinen poikkeus yksilöidään solun ja poikkeuksen tyypin perusteella; se ei anna lupaa
sallia kaikkia virheitä. Asennuksen/komentosolut hylätään paikallisessa suorituspolussa. Asenna riippuvuudet ennen analyysin suorittamista.
Asenna riippuvuudet ennen analyysin suorittamista.

Ilmoita tulokset **onnistuneina**, **epäonnistuneina**, **estettyinä**, **tarkoituksellisina harjoituksina**, tai
**rakenteellisesti läpäisseinä** tarkasti. Rakenteellinen läpäisy ei ole näyttöä suorittamisesta.
Pilvi- ja R-muistikirjat pysyvät Python-suorittimessa estettyinä, kunnes niiden
erilliset tarkistukset on tehty. `--require-all` palauttaa virheen, jos viitemerkintä on edelleen estetty; tavallinen paikallinen komento
testaa tarkoituksella vain ilmoitetun paikallisen laajuuden.
testaa tarkoituksella vain ilmoitetun paikallisen laajuuden.

## Kaaviot, R, tietokannat ja tehtävät

Kun olet suorittanut kaaviota piirtävän muistikirjan, tarkastele kaavioita poistumistilan lisäksi:
yksiköiden, otsikoiden, koontien, selitteiden, harvojen ryhmien varoitusten ja päätelmien on
vastattava dataa. Pelkkä ei-tyhjä kuva ei todista, että kaavio on oikein.

Noudata [englanninkielistä R-opasta](3-Data-Visualization/R/README.md) oikeassa R-
ympäristössä. Python-tulokset ja aiemmat kuvat eivät validoi R-koodia. Suorita
ilman asennusta toimivat esimerkit komennolla `Rscript --vanilla`ja tarkastele sitten luotuja kuvaajia.

Validoi SQL-esimerkit uusia paikallisia testiaineistoja ja toimitettua lentokenttätietokantaa vasten, mukaan lukien odotetut JOIN-lukumäärät. Taulukkolaskentaharjoitukset edellyttävät oikeaa
taulukkolaskentasovellusta tai yhteensopivaa laskentamoottoria; ZIP-tiedoston eheys ei
todista kaavojen tai kaavioiden oikeellisuutta. Älä ota työkirjan makroja käyttöön vain
tarkastellaksesi kaavaoppituntia. Noudata avointen
analyysitehtävien arviointiperusteita sen sijaan, että edellyttäisit kaikilta oppijoilta
samoja päätelmiä.

### Taulukkolaskennan uudelleenlaskenta ja renderöinti

Toistettava taulukkolaskennan tarkistus edellyttää asennettua LibreOffice Calcia ja
Poppler-työkaluja (`pdftotext` sekä `pdftoppm`). Se käyttää kertakäyttöisiä kopioita oppitunnin 6 taloustyökirjasta ja
oppitunnin 16 viestintätyökirjasta:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Suorittaja poistaa kaavojen välimuistissa olevat vastaukset, pyytää Calcia laskemaan arvot uudelleen ja tarkistaa
bruttovoiton ja keskiarvon laskelmat. Se muuttaa syötearvoja erillisissä
kopioissa varmistaakseen, että kaavat ja kaaviosarjat päivittyvät. Lisäksi se renderöi
viestintäkaaviot PDF- ja PNG-muotoon ja tarkistaa odotetut kaavioiden otsikot.
Raportit ja kertakäyttöiset työkirjat tallennetaan hakemistoon
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; lähdetyökirjojen
tiivisteiden on pysyttävä ennallaan.

Puuttuva laskentamoottori palauttaa poistumiskoodin 2 ja merkitään **estetyksi**, eikä hyväksytyksi. Päätön
Calc-tarkistus osoittaa laskennan ja renderöinnin yhteensopivuuden, ei Microsoft
Excelin käyttöliittymän toimintaa. Kirjaa erikseen Excelin käyttöohjeistus, jossa syötetään kaavoja,
muutetaan kaavion tietoja ja tarkastellaan tuloksena olevia arvoja ja otsikoita.

### Cosmos DB for NoSQL

Valinnainen Cosmos-profiili on erillinen paikallisesta Python-ympäristöstä:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Nämä yksikkötestit tarkistavat testiaineistot, päätepisterajoitukset, siivouksen vastuunjaon ja
virheenkäsittelyn muodostamatta yhteyttä palveluun. Ne eivät osoita, että
emulaattori tai Azure-tili toimii.

Jos käytössä on paikallinen emulaattori, aseta `COSMOS_KEY` yksityisesti ja luota sen
varmenteeseen komennolla `COSMOS_CA_BUNDLE` tarvittaessa. Älä poista TLS-
varmennusta käytöstä. Oletuspäätepiste on `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Azure-testi edellyttää lisäksi nimenomaisesti valtuutettua erillistä
`dsbeg-validate-*` tiliä, `dsbeg-validation-*` tietokantaa sekä `Persons` ja
`Tweets` säilöjä, joiden osioavain on `/id`. Luo ne hallintarajapintojen kautta,
käytä vähimmäistason käyttöoikeuksia rajatusti ja aseta `COSMOS_ENDPOINT`
yksityisesti kyseisen tilin HTTPS-päätepisteeksi. Korvaa alla olevat paikkamerkit
vahvistetulla testauksen tilauksella ja tietokannalla:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Suorittaja tarkistaa kuusi henkilöä, neljä alle 40-vuotiasta henkilöä, kymmenen twiittiä ja kuusi
kirjainkoon huomioivaa Microsoft-osumaa. Se edellyttää kaksoiskappaleelle HTTP 409 -virhettä
ja virheelliselle kyselylle HTTP 400 -virhettä sekä varmistaa, etteivät testiaineiston tiedostot
muuttuneet. Raporteissa ei ole tunnistetietoja eikä palveluntarjoajan raakaa virhetekstiä.

Pilviapuohjelma ei luo eikä poista valmisteltua tiliä/eikä tietokantaa:
valtuutetun resurssiryhmän omistajan on poistettava kyseiset testiresurssit ja varmistettava
siivous myös virhetilanteessa. Paikallinen emulaattoripolku poistaa vain oman
väliaikaisen tietokantansa. Puuttuvat riippuvuudet tai käyttöönottoliput merkitään **estetyiksi**, eikä
hyväksytyiksi. NoSQL SDK:n reaaliaikainen näyttö ei ole näyttöä emulaattorin käyttöliittymästä.

## Englanninkieliset tietokilpailut, verkkosivusto ja PDF

Asenna juurihakemiston ja tietokilpailujen riippuvuudet niiden omista lukitustiedostoista:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Käytä juuren englanninkielisiä validointikomentoja `package.json` luettelon, paikallisten linkkien ja selaintarkistusten
osalta. Suorita oppitunnin 13 lint-/koonti- ja graafikäyttäytymisen
tarkistukset aloitus- ja/ratkaisuhakemistoissa. Aloitusratkaisussa ei tarkoituksella ole yhtään kaarta
ennen harjoituksen tekemistä; ratkaisussa sen sijaan on virhe, jos kaari yhdistää
väärään merkkiin.

Suorita Markdown-muutoksille seuraava komento:

```console
npm run test:markdown
npm run validate:markdown
```

Laaduntarkistus käyttää englanninkielistä luetteloa ja sisältää myös juurihakemiston
`AGENTS.md`. Se tarkistaa otsakerakenteen, nimikoidut ja suljetut koodilohkot,
taulukoiden sarakkeet, lohkojen luettavuutta parantavat välit, tyhjät linkit ja paikalliset
kohteet/sekä ankkurit. Luodut käännöslohkot suljetaan pois muuttamatta
ilmoitettuja lähderivien numeroita. Selityksen merkitys, kaavion esteetön kuvaus tai tieteellinen
väite on silti tarkistettava käsin; lintteri ei voi vahvistaa tosiasioiden
paikkansapitävyyttä.

Johdantotason Python-testisarja suorittaa myös kolme tarkistettua esimerkkiä
itsenäisesti ja tarkistaa niiden laskelmat sekä tyhjän syötteen `study_guide.md` käyttäytymisen. Se ei suorita mielivaltaisia Markdownista kopioituja komentotulkkikomentoja.
käyttäytymisen. Se ei suorita mielivaltaisia Markdownista kopioituja komentotulkkikomentoja.

Selaimen hyväksymistestit sisältävät ensimmäisen ja viimeisen englanninkielisen tietokilpailun, virheelliset tunnisteet,
pisteytyksen/ja suorittamisen, suoran uudelleenlatauksen sekä dokumentoidun käyttöönoton peruspolun. Verkkosivuston
tarkistuksiin kuuluvat navigointi ja edustavat paikalliset kuvat. Säilytä muiden kielten
toiminta muokkaamatta niiden luotua sisältöä.

PDF-hyväksynnässä on tarkistettava kaikki 20 lukua, edustava teksti ja kuvat
sekä linkkien kohteet, ei pelkästään tiedoston `%PDF-` allekirjoitusta. Jaettuun PDF-
tiedostoon sisältyvät linkit eivät saa paljastaa kehittäjän paikallista tietovaraston polkua. Luodut
PDF-tiedostot ja eristetyt testikoosteet eivät ole lähdemuutoksia; älä toimita niitä. Olemassa oleva versionhallintaan tallennettu
`quiz-app/dist` poikkeus on tarkoituksellinen: luo se uudelleen lopullisesta lähteestä
komennolla `npm --prefix quiz-app run build`äläkä koskaan kopioi koostetta toisesta haarasta.

## Azure Machine Learningin reaaliaikainen tarkistus

Suorita [oppitunnin 19 offline-testit](5-Data-Science-In-Cloud/19-Azure/README.md)
ennen pilvityön pyytämistä. Ne luovat oikeita SDK-entiteettejä ilman verkkoyhteyttä
ja validoivat lähdeskeeman, deterministisen jaon sekä pisteytyksen hyötykuorman.
Ne **eivät** todista Azure-käyttöoikeuksia, koulutusta, mallin rekisteröintiä tai päättelyä.

Reaaliaikaista hyväksyntää varten valitse nimenomaisesti tilaus, työtila,/resurssi-
ryhmä ja alue ja tarkista sitten käyttöoikeudet, kiintiö, SKU:n saatavuus ja budjetti.
Käytä yksilöllistä, tunnisteilla merkittyä testiajoa; koulutussolmujen vähimmäismäärä nolla, enimmäismäärä yksi; rajatut
AutoML-kokeilut ja suoritusaika; valinnainen lyhytikäinen, tunnistautumista käyttävä HTTPS-päättely.
Älä koskaan käytä uudelleen jonkun toisen päätepistettä tai heikennä organisaation käytäntöjä testin
läpäisemiseksi.

Kirjaa lähteen ja johdettujen aineistojen tiivisteet, datan/ja mallin/ympäristöversiot, ylemmän tason/ja alemman tason
työtunnisteet, äärelliset arviointimittarit, pisteytysvastauksen rakenne ja virheellisen syötteen odotettu
toiminta. Ennusteet eivät ole taattuja tunnisteitä eivätkä kliinisiä neuvoja. Testaa
Studion nykyinen työnkulku erikseen SDK-orkestroinnista.

Oppitunnin pisteytyssovitin suoritetaan tarkistetussa ja versioidussa etäympäristössä,
ei paikallisessa SDK-ympäristössä. Vahvista sekä kelvolliset ennusteet että virheellinen
pyyntö varsinaista käyttöönotettua sovitinta vasten. Odotettu hylkäys on HTTP 400/422,
tai HTTP 424, ja mallivirheen otsakkeen tulee ilmoittaa 400/tai 422. Tunnistautumisen
epäonnistuminen, SDK:n jäsennyspoikkeus tai HTTP 404 purkamisen jälkeen ei todista, että
syötesopimus toimii. Tallenna vastaus ennen siivousta ja kirjaa
tarkka pisteytyslähteen tiiviste, jotta myöhempää paikallista korjausta ei erehdytä pitämään reaaliaikaisena hyväksyntänä.

Peru keskeneräiset työt, poista vain valtuutetut testiresurssit
ja varmista siivous. Tallennustilasta, kuvista ja lokeista voi kertyä kuluja laskennan
pysähtymisen jälkeenkin. Poista koko resurssiryhmä vain, jos se oli nimenomaisesti varattu tälle
ajolle ja sen poistaminen on hyväksytty. Kulutustavoite ei ole Azure-laskutuksen
pakotettu enimmäisraja.

## Vetopyyntöjen automaatio

Englanninkielisen opetussuunnitelman työnkulku suoritetaan, kun muutoksia tehdään englanninkielisiin oppitunteihin, tukitietoihin,
esimerkkeihin, toimituskoodiin ja sen omiin tarkistuksiin. Vain käännöksiä sisältävät polut
suljetaan pois, mutta kirjoitettu englanninkielinen tietokilpailuluettelo sisällytetään nimenomaisesti.

Työnkulku tarkistaa Markdownin ja paikalliset linkit, tietokilpailut, selaimen toiminnan, graafien
vuorovaikutukset, PDF-jakelun, Python-esimerkit ja uuden ytimen muistikirjat. Erilliset
työt testaavat R:ää ja Azure SDK:n offline-sopimuksia. SDK-työ asentaa ja
tarkistaa erilliset ML- ja Cosmos-profiilit sekä suorittaa Cosmosin testiaineisto- ja
eristystestit ilman tunnistautumista. Yksi lukittu Linuxin/Python 3.13 -
työ asentaa oikean taulukkolaskentamoottorin ja säilyttää uudelleenlaskennan ja
renderöinnin todisteet, mukaan lukien epäonnistuneiden ajojen raportit.

Työnkulun sopimustestit ja tarkistussummilla lukittu actionlint tarkistavat myös itse automaation.
Toiminnoissa käytetään muuttumattomia versioita, kassaus ei tallenna tunnistetietoja
ja vetopyyntöjen käyttöoikeudet ovat vain luku -muodossa. Tavalliset vetopyyntöajot eivät saa Azure-
tunnistetietoja eivätkä luo maksullisia pilviresursseja. Reaaliaikaiset Azure-testit ja tunnistautumista edellyttävät
portaalin käyttöohjeistukset pysyvät erikseen valtuutettuina hyväksymistarkistuksina.

## Suorituksen todistusaineisto

Kirjaa tulkin,/Noden,/R:n,/selaimen ja/SDK:n versiot, tarkat komennot, tulokset, merkitykselliset
assertiot ja jäljellä olevat esteet vetopyyntöön tai validointiraporttiin.
Älä toimita tunnistetietoja, yksityisiä pakettien URL-osoitteita, tilauskohtaisia asetuksia,
suoritettujen muistikirjojen ylimääräistä tulostetta tai luotuja aineistoja/tai malleja.

Kaikilla 20 oppitunnilla on oltava tarkistettu harjoituksen tulos ja nimenomainen validointitila.
Käytettävissä olemattomat R-, taulukkolaskenta-, Studio- tai reaaliaikaiset pilvitarkistukset pysyvät näkyvinä
esteinä kurssin kokonaisvaltaiselle ”täysin toimiva” -väitteelle, vaikka paikallinen CI läpäisisi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->