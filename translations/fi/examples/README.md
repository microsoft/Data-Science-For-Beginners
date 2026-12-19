# Aloittelijaystävällisiä datatieteen esimerkkejä

Tervetuloa esimerkkihakemistoon! Tämä kokoelma yksinkertaisia ja hyvin kommentoituja esimerkkejä auttaa sinua pääsemään alkuun datatieteen parissa, vaikka olisit aivan aloittelija.

## 📚 Mitä täältä löytyy

Jokainen esimerkki toimii itsenäisesti ja sisältää:

- **Selkeät kommentit** jotka selittävät jokaisen vaiheen
- **Yksinkertaista ja luettavaa koodia** joka havainnollistaa yhden käsitteen kerrallaan
- **Käytännönläheisen kontekstin** jotta ymmärrät, milloin ja miksi näitä tekniikoita kannattaa käyttää
- **Odotetun tulosteen** jotta tiedät, mitä odottaa

## 🚀 Aloittaminen

### Edellytykset

Varmista ennen näiden esimerkkien suorittamista, että sinulla on:

- Ympäristö, joka on kuvattu oppaassa [Asennusopas](../INSTALLATION.md): CPython 3.13.5 on toistettavien opetusmateriaalien perustaso. Tuetut ovat myös Python 3.12 ja ylläpidetyt 3.13-korjausversiot. Lue oppaan tietoturvahuomautus ennen kuin valitset vanhemman tarkan korjausversion.
- Perustiedot Python-skriptien suorittamisesta

### Vaadittujen kirjastojen asentaminen

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Esimerkkien suorittaminen

Skriptit paikantavat mukana toimitetut aineistot suhteessa omiin tiedostoihinsa, joten ne toimivat sekä tietovaraston juuresta että `examples`. Esimerkiksi:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Esimerkki 05 pysähtyy esitettyään kysymyksensä. Käytä komentoa `--no-pause` suorittaaksesi sen ilman valvontaa. Esimerkit 04 ja 05 luovat vastaavasti neljä hunajakarttaa ja kaksi lintukaaviota; ilman asetusta `--output-dir`kuvat tallennetaan nykyiseen hakemistoosi. Älä lisää luotuja kaavioita versionhallintaan. Jos käytössäsi ei ole näyttöä, aseta `MPLBACKEND=Agg` komentorivillä ennen suorittamista.

Odotetut tarkistustulokset: esimerkki 01 ilmoittaa keskiarvoksi **87.60** ja Dianan korkeimmaksi pistemääräksi **95**; esimerkki 02 lataa **443 riviä ja 13 saraketta**; esimerkki 03 tunnistaa **ND:n** arvolla **33 120 000 paunaa** vuonna 2012. Esimerkki 05 tunnistaa mukana toimitetun aineiston painavimmaksi linnuksi kyhmyjoutsenen ja suurimman siipivälin omaavaksi linnuksi kaljukotkan. Nämä ovat historiallisen aineiston tuloksia, eivät nykyisiä populaatio- tai tuotantoarvioita.

Suorita komento `python -m unittest discover -s scripts -p "test_examples.py"` tietovaraston juuresta tarkistaaksesi skriptit, työhakemistot, uudelleenohjatun tulosteen ja luodut PNG-tiedostot.

## 📖 Esimerkkien yleiskatsaus

### 1. Hello World – datatieteen tyyliin

**Tiedosto:** `01_hello_world_data_science.py`

Ensimmäinen datatiedeohjelmasi! Opi, miten:

- ladataan yksinkertainen aineisto
- näytetään perustietoja aineistosta
- tulostetaan ensimmäinen datatieteen tuloste

Täydellinen valinta aivan aloittelijoille, jotka haluavat nähdä ensimmäisen datatiedeohjelmansa toiminnassa.

---

### 2. Datan lataaminen ja tutkiminen

**Tiedosto:** `02_loading_data.py`

Opi datan käsittelyn perusteet:

- datan lukeminen CSV-tiedostoista
- aineiston ensimmäisten rivien tarkastelu
- aineiston perustilastojen selvittäminen
- tietotyyppien ymmärtäminen

Tämä on usein ensimmäinen vaihe kaikissa datatiedeprojekteissa!

---

### 3. Yksinkertainen data-analyysi

**Tiedosto:** `03_simple_analysis.py`

Tee ensimmäinen data-analyysisi:

- laske perustilastoja (keskiarvo, mediaani, moodi)
- etsi suurimmat ja pienimmät arvot
- laske arvojen esiintymiskerrat
- suodata dataa ehtojen perusteella

Katso, miten voit vastata yksinkertaisiin dataasi koskeviin kysymyksiin.

---

### 4. Datan visualisoinnin perusteet

**Tiedosto:** `04_basic_visualization.py`

Luo ensimmäiset visualisointisi:

- tee yksinkertainen pylväskaavio
- luo viivakaavio
- luo ympyräkaavio
- tallenna visualisoinnit kuvina

Opi esittämään havaintosi visuaalisesti!

---

### 5. Todellisen datan käsittely

**Tiedosto:** `05_real_world_example.py`

Yhdistä kaikki kattavassa esimerkissä:

- lataa todellista dataa tietovarastosta
- tarkastele puuttuvia tietoja ja perustele sopivat siivousratkaisut
- tee analyysi
- luo havainnollisia visualisointeja
- tee johtopäätöksiä

Tämä esimerkki esittelee koko työnkulun alusta loppuun.

---

## 🎯 Näin käytät näitä esimerkkejä

1. **Aloita alusta**: Esimerkit on numeroitu vaikeusjärjestykseen. Aloita esimerkistä `01_hello_world_data_science.py` ja etene siitä järjestyksessä.

2. **Lue kommentit**: Jokaisessa tiedostossa on yksityiskohtaiset kommentit, jotka selittävät, mitä koodi tekee ja miksi. Lue ne huolellisesti!

3. **Kokeile**: Kokeile muuttaa koodia. Mitä tapahtuu, jos muutat arvoa? Riko asioita ja korjaa ne – niin opit!

4. **Suorita koodi**: Suorita jokainen esimerkki ja tarkastele tulostetta. Vertaa sitä siihen, mitä odotit.

5. **Kehitä eteenpäin**: Kun ymmärrät esimerkin, kokeile laajentaa sitä omilla ideoillasi.

## 💡 Vinkkejä aloittelijoille

- **Älä kiirehdi**: Käytä aikaa kunkin esimerkin ymmärtämiseen ennen seuraavaan siirtymistä
- **Kirjoita koodi itse**: Älä vain kopioi ja liitä. Kirjoittaminen auttaa oppimaan ja muistamaan
- **Selvitä tuntemattomat käsitteet**: Jos vastaan tulee jotain, mitä et ymmärrä, etsi siitä tietoa verkosta tai oppituntien pääosiosta
- **Esitä kysymyksiä**: Liity [erilliselle Discord-kanavalle](https://aka.ms/foundry/discord) jos tarvitset apua
- **Harjoittele säännöllisesti**: Koodaa mieluummin vähän joka päivä kuin pitkiä jaksoja kerran viikossa

## 🔗 Seuraavat vaiheet

Kun olet käynyt nämä esimerkit läpi, voit:

- opiskella opetussuunnitelman oppitunnit
- kokeilla kunkin oppituntikansion tehtäviä
- tutustua Jupyter-muistikirjoihin ja oppia aiheista syvällisemmin
- luoda omia datatiedeprojekteja

## 📚 Lisäresurssit

- [Opetussuunnitelma](../README.md) - Koko 20 oppitunnin kurssi
- [Opettajille](../for-teachers.md) - Opetussuunnitelman käyttäminen luokassa
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Maksuttomia verkko-oppimateriaaleja
- [Python-dokumentaatio](https://docs.python.org/3/) - Pythonin virallinen viiteopas

## 🤝 Osallistuminen

Löysitkö virheen tai onko sinulla idea uudesta esimerkistä? Otamme mielellämme vastaan osallistumisia! Katso [osallistumisoppaastamme](../CONTRIBUTING.md).

---

**Hauskoja oppimishetkiä! 🎉**

Muista: jokainen asiantuntija on joskus ollut aloittelija. Etene askel kerrallaan äläkä pelkää tehdä virheitä – ne kuuluvat oppimisprosessiin.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->