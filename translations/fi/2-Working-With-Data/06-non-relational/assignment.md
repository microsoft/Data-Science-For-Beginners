# Virvoitusjuomien voitot

## Ohjeet

Tässä [Coca-Cola Co:n laskentataulukossa](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) puuttuu joitakin laskelmia. Avaa ensin siitä erillinen kopio Excelissä tai LibreOffice Calcissa. Perusvähennyslaskutoimitukset ja `AVERAGE` ovat tuettuja molemmissa, vaikka muotoilu voi vaihdella. Pidä makrot poissa käytöstä; tämä harjoitus ei tarvitse niitä.

Tehtäväsi on:

1. Laske tilikausien '15, '16, '17 ja '18 bruttovoitot
    - Bruttovoitto = liiketoiminnan nettotuotot - myytyjen tuotteiden kustannukset
1. Laske kaikkien bruttovoittojen keskiarvo. Yritä tehdä se funktiolla.
    - Keskiarvo = bruttovoittojen summa jaettuna tilikausien määrällä (10)
    - Dokumentaatio [AVERAGE-funktiosta](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Tietolähde: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Arviointiperusteet

Erinomainen | Riittävä | Parantamisen varaa
--- | --- | -- |
Kaikki neljä puuttuvaa voittoa lasketaan kaavoilla, kymmenen vuoden keskiarvo viittaa kymmeneen numeeriseen voittoon ja yksi tulos tarkistetaan erikseen | Voitot ja keskiarvo ovat oikein, mutta kaavat tai erillinen tarkistus puuttuvat | Vuosia puuttuu, vähennyslasku on virheellinen tai keskiarvon alue on väärä |

## Viitemenetelmä

Kirjoita kunkin tilikausisarakkeen bruttovoittoriville `=<revenue cell>-<cost cell>` ja täytä sitten kaava neljälle puuttuvalle vuodelle. Käytä yhteenvetoon kaavaa `=AVERAGE(<ten gross-profit cells>)` ja tarkista, että alue sisältää kymmenen lukua eikä otsikoita tai tyhjiä soluja. Valitse täytetty solu ja varmista, että viittaukset osoittavat **samaan vuoteen**. `SUM` näiden kymmenen voiton keskiarvon pitäisi olla `AVERAGE`.

Kirjoita mukana toimitettuun työkirjaan `=I4-I5` soluun `I6` ja täytä kaava soluun `L6`. Odotetut voitot (miljoonaa USD) ovat **26,812**, **25,398**, **22,155**, ja **20,086**. Solussa `C8`, `=AVERAGE(C6:L6)` tulokseksi saadaan **25 061,2 miljoonaa USD**. Tarkista `=SUM(C6:L6)/10` tulos erikseen. Nämä luvut koskevat tilikausia 2009–2018, eivätkä kuvaa yhtiön nykyistä taloustilannetta.

Tallenna erillinen valmis työkirja ja palauta neljä voittoa, kymmenen vuoden keskiarvo, kaavaviittaukset sekä kuvakaappaus tai saavutettava tekstivienti. ZIP-säilön avaaminen onnistuneesti ei varmista kaavojen uudelleenlaskentaa.

Suorita ylläpitäjän toistettavia tarkistuksia varten `python 2-Working-With-Data/tests/validate_spreadsheets.py` tietovaraston juurihakemistossa LibreOffice Calc- ja Poppler-ohjelmien ollessa (`pdftotext` molemmat `pdftoppm`) asennettuina. Se suorittaa ja laskee uudelleen väliaikaiset kopiot, muuttaa yhtä tuottosyötettä varmistaakseen, että siitä riippuvat tulokset päivittyvät, ja tarkistaa erikseen oppitunnin 16 kaavioesimerkin. Raportit ja renderöidyt tiedostot tallennetaan kohteeseen `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Tämä Calc-ohjelman päätön tarkistus ei takaa yhteensopivuutta Excelin käyttöliittymän kanssa eikä täytä oppijan alkuperäistä työkirjaa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->