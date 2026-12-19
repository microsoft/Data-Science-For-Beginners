# Tutki Planetary Computer -aineistoa

## Ohjeet

Käytä julkista [luetteloa](https://planetarycomputer.microsoft.com/catalog) ja
[Exploreriä](https://planetarycomputer.microsoft.com/explore) tutkiaksesi yhtä
pientä, toistettavaa kestävyyteen liittyvää esimerkkiä. Tätä ydintehtävää varten et tarvitse Azure-tilausta, tiliä
sovellusta tai hallinnoitua Hubia.

1. Lue [Explorer-opas](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   sekä kokoelman kuvaus, lisenssi, tarjoajat, yksiköt ja erotuskyky.
2. Valitse [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   tai jokin muu dokumentoitu kokoelma. Rajattua esimerkkiä varten käytä Seattlen
   aluetta (pituusaste -122.4–-122.2; leveysaste 47.5–47.7) ja heinäkuuta 2023.
3. Visualisoi yksi kuva ennen kyselyn laajentamista. Kirjaa kokoelman/kohteen tunnus,
   rajattu alue, päivämäärät ja valitut kaistat/väriskaala ja käyttöpäivä. Älä
   lataa koko kokoelmaa.
4. Liitä mukaan kuvakaappaus ja tekstikuvaus samasta näkyvästä aineistosta.
   Erota havaintosi hypoteeseista, joiden vahvistaminen edellyttää lisätietoja.

### Julkisten metatietojen vaihtoehto

Seuraava Python-esimerkki käyttää vain vakiokirjastoa ja lukee enintään yhden sivun, jolla on yksi
kohde. Se vaatii internetyhteyden, mutta ei kirjautumista tai maksullista laskentaa. Se ei lataa
satelliittirastereita eikä todista, että Explorer olisi visualisoinut ne.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

Tämä kysely palautti `LC08_L2SP_046027_20230731_02_T1` 11. joulukuuta 2026 tehdyn
tarkistuksen aikana. Luettelon järjestys tai sisältö voi muuttua; kirjaa saamasi todellinen kohde
sen sijaan, että pakottaisit sen tunnuksen. Kuvan jalanjälki voi ulottua pyydetyn
rajatun alueen ulkopuolelle. Metatiedot kuvaavat havaintoa, eivät ympäristöä koskevaa
johtopäätöstä.

Avaa palautettu HTTPS-esikatselulinkki nähdäksesi kyseisen kuvan lataamatta
sen täyden erotuskyvyn rasterikaistoja. Esimerkin 1,24 Mt:n PNG-tiedosto haettiin ja
tarkasteltiin silmämääräisesti arvioinnin aikana: siinä näkyy vettä, rakennettuja alueita, kasvillisuutta,
vuoria ja hajanaisia kirkkaita pilviä/lunta. Nämä havainnot eivät osoita
maankäytön muutosta tai ilmastotrendiä. Kirjaa valitut punaiset/vihreät/siniset kaistat ja
värimääritykset palautetusta linkistä; interaktiivisen Explorerin toiminnan hyväksyntä on
erillinen tarkistus.

### Offline-vaihtoehto

Jos palvelu, selain tai verkko ei ole käytettävissä, käytä tätä mukana toimitettua historiallista
Explorer-kuvitusta. Merkitse se **historialliseksi kuvitukseksi, älä tuoreen kyselyn tulokseksi**.
Kuvaile vain näkyvää; merkitse tuntemattomiksi kokoelman/päivämäärä- ja/kaistatiedot ja selitä, mitä pitäisi varmistaa. Voit vastata samoihin viiteen
kysymykseen, mutta et saa väittää, että kyseessä olisi uusi ympäristömittaus tai käyttöliittymän
nykyisen toiminnan
validointi.

![Historiallinen Planetary Computer Explorer -käyttöliittymä offline-arviointia varten](../../../../translated_images/fi/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Tehtäväsi

Vastaa kaikkiin viiteen kysymykseen:

1. Mitä ominaisuuksia, yksiköitä sekä alueellista ja/ajallista kattavuutta aineistolla on?
2. Mitä havaintoja visualisointi tukee, ja mikä jää hypoteesiksi?
3. Miten nämä havainnot voisivat auttaa kestävyyskysymyksessä?
4. Mitä rajoituksia aiheutuu erotuskyvystä, pilvistä, näytteenotosta, ajanjaksosta tai visualisoinnista?
5. Millainen vaihtoehtoinen visualisointi auttaisi, ja mitä lisäaineistoa se edellyttäisi?

## Valinnainen lisätehtävä

Käytä kokoelman dokumentoitua esimerkkimuistikirjaa **omalla tietokoneellasi** ja
tutki pientä osajoukkoa ja luo vaihtoehtoinen visualisointi. Selvitä ensin sen
riippuvuudet, latauskoko ja lisenssivaatimukset. Allekirjoitetut resurssien URL-osoitteet
voivat vanhentua; käytä dokumentoitua Planetary Computerin allekirjoitustyönkulkua sen sijaan, että
julkaisisit tunnisteita. Pilvipalvelussa tapahtuvaa käsittelyä ei vaadita eikä siihen anneta lupaa
tässä tehtävässä.

## Arviointikriteerit

| Erinomainen | Riittävä | Parannettavaa |
| --- | --- | --- |
| Vastaa kaikkiin viiteen kysymykseen; kirjaa toistettavan kyselyn/ja visualisoinnin valinnat tai merkitse offline-vaihtoehto selvästi; mainitse lisenssi/ja tarjoaja; erottaa havainnot, epävarmuuden ja kestävyyttä koskevat hypoteesit; tarjoaa tekstimuotoisen vaihtoehdon. | Vastaa kaikkiin viiteen kysymykseen lähteeseen viitaten ja tuo esiin joitakin rajoituksia, mutta toistettavuus tai tulkinta kaipaa tarkennusta. | Jättää kysymyksiä tai lähdemerkintöjä pois, esittää historiallisen kuvan tuoreena näyttönä tai tekee johtopäätöksiä, joita visualisointi ei tue. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->