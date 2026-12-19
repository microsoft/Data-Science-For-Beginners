# Osallistuminen Data Science for Beginners -opetussuunnitelmaan

Kiitos, että olet kiinnostunut osallistumaan Data Science for Beginners -opetussuunnitelman kehittämiseen! Yhteisön panos on tervetullutta.

## Sisällysluettelo

- [Toimintaohjeet](#code-of-conduct)
- [Miten voin osallistua?](#how-can-i-contribute)
- [Aloittaminen](#getting-started)
- [Osallistumisohjeet](#contribution-guidelines)
- [Pull request -prosessin vaiheet](#pull-request-process)
- [Tyyliä koskevat ohjeet](#style-guidelines)
- [Avustajan lisenssisopimus](#contributor-license-agreement)

## Toimintaohjeet

Tässä projektissa noudatetaan [Microsoftin avoimen lähdekoodin toimintaohjeita](https://opensource.microsoft.com/codeofconduct/).
Lisätietoja on [toimintaohjeiden UKK:ssa](https://opensource.microsoft.com/codeofconduct/faq/)
tai ota yhteyttä osoitteeseen [opencode@microsoft.com](mailto:opencode@microsoft.com) jos sinulla on muita kysymyksiä tai kommentteja.

## Miten voin osallistua?

### Virheistä ilmoittaminen

Kurssia tai käyttöönottoa koskevat kysymykset voi esittää
[asiaankuuluvalla Discord-kanavalla](https://aka.ms/foundry/discord).
Jos kyseessä on toistettavissa oleva oppitunnin tai esimerkin virhe, tarkista ensin olemassa olevat
[ongelmat](https://github.com/microsoft/Data-Science-For-Beginners/issues) päällekkäisten ilmoitusten välttämiseksi.
Jos et ole varma, onko kyseessä virhe, kysy Discordissa ja kerro, mitä olet kokeillut.
Kun teet virheilmoituksen, lisää siihen mahdollisimman paljon tietoja:

- **Käytä selkeää ja kuvaavaa otsikkoa**
- **Kuvaile tarkat vaiheet ongelman toistamiseksi**
- **Anna konkreettisia esimerkkejä** (koodikatkelmia, kuvakaappauksia)
- **Kuvaile havaitsemasi toiminta ja se, mitä odotit tapahtuvan**
- **Kerro ympäristösi tiedot** (käyttöjärjestelmä, Python-versio, selain)

Älä sisällytä ilmoituksiin tai kuvakaappauksiin tunnistetietoja tai yksityisiä tietoja. Ilmoita epäillyistä
tietoturva-aukosta luottamuksellisesti kohdassa [SECURITY.md](SECURITY.md).

### Parannusehdotukset

Parannusehdotukset ovat tervetulleita! Kun ehdotat parannuksia:

- **Käytä selkeää ja kuvaavaa otsikkoa**
- **Kuvaile ehdotettua parannusta yksityiskohtaisesti**
- **Kerro, miksi tästä parannuksesta olisi hyötyä**
- **Luettele vastaavat ominaisuudet muissa projekteissa, jos niitä on**

### Dokumentaatioon osallistuminen

Dokumentaation parannukset ovat aina tervetulleita:

- **Korjaa kirjoitus- ja kielioppivirheet**
- **Selkeytä selityksiä**
- **Lisää puuttuvaa dokumentaatiota**
- **Päivitä vanhentuneet tiedot**
- **Lisää esimerkkejä tai käyttötapauksia**

### Koodiin osallistuminen

Koodiin liittyvät panokset, kuten seuraavat, ovat tervetulleita:

- **Uudet oppitunnit tai harjoitukset**
- **Virheenkorjaukset**
- **Olemassa olevien muistikirjojen parannukset**
- **Uudet tietojoukot tai esimerkit**
- **Tietovisäsovelluksen parannukset**

## Aloittaminen

### Edellytykset

Varmista ennen osallistumista, että sinulla on:

1. GitHub-tili
2. Git asennettuna järjestelmääsi
3. Python 3.12 tai 3.13 sekä juurihakemiston `requirements.txt` ympäristö paikallisia Python-oppitunteja varten
4. Node.js ja npm (tietovisäsovellukseen osallistumista varten)
5. Opetussuunnitelman rakenteen tuntemus

Katso [INSTALLATION.md](INSTALLATION.md) josta löydät yksityiskohtaiset käyttöönotto-ohjeet.

### Haarauta ja kloonaa

1. **Haarauta tietovarasto** GitHubissa
2. **Kloonaa haarauttamasi tietovarasto** paikallisesti:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Lisää alkuperäinen etätietovarasto**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Luo haara

Luo työtäsi varten uusi haara:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Haarojen nimeämiskäytännöt:

- `feature/` - Uudet ominaisuudet tai oppitunnit
- `fix/` - Virheenkorjaukset
- `docs/` - Dokumentaatiomuutokset
- `refactor/` - Koodin uudelleenjärjestely

## Osallistumisohjeet

### Oppituntien sisältö

Kun lisäät oppitunteja tai muokkaat olemassa olevia:

1. **Noudata olemassa olevaa rakennetta**:
   - README.md, jossa on oppitunnin sisältö
   - Jupyter-muistikirja, jossa on harjoituksia
   - Tehtävä (tarvittaessa)
   - Linkki ennakko- ja jälkivisoihin

2. **Sisällytä seuraavat osat**:
   - Selkeät oppimistavoitteet
   - Vaiheittaiset selitykset
   - Kommentoidut koodiesimerkit
   - Harjoituksia
   - Linkkejä lisäresursseihin

3. **Varmista saavutettavuus**:
   - Käytä selkeää ja yksinkertaista kieltä
   - Lisää kuville vaihtoehtoinen teksti
   - Lisää koodikommentteja
   - Huomioi erilaiset oppimistyylit

### Jupyter-muistikirjat

1. **Tyhjennä kaikki tulosteet** ennen muutosten tekemistä
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Sisällytä Markdown-soluja** selityksineen

3. **Käytä johdonmukaista muotoilua**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Testaa muistikirjasi** kokonaan ennen lähettämistä

### Python-koodi

Noudata [PEP 8:n](https://www.python.org/dev/peps/pep-0008/) tyyliohjeita:

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### Tietovisäsovellukseen osallistuminen

Kun muokkaat tietovisäsovellusta:

1. **Testaa paikallisesti**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Suorita linteri**:
   ```bash
   npm run lint
   ```

3. **Varmista, että koonti onnistuu**:
   ```bash
   npm run build
   ```

4. **Noudata Vue.js:n tyyliopasta** ja olemassa olevia käytäntöjä

### Käännökset

Kun lisäät tai päivität käännöksiä:

1. Noudata kohteessa `translations/` kansiossa
2. Käytä kansion nimenä kielikoodia (esim. `fr` ranskalle)
3. Säilytä sama tiedostorakenne kuin englanninkielisessä versiossa
4. Päivitä tietovisalinkit sisältämään kieliparametri: `?loc=fr`
5. Testaa kaikki linkit ja muotoilu

## Pull request -prosessi

### Ennen lähettämistä

1. **Päivitä haarasi** uusimmilla muutoksilla:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Testaa muutoksesi**:
   - Suorita kaikki muokatut muistikirjat
   - Testaa tietovisäsovellus, jos muokkasit sitä
   - Varmista, että kaikki linkit toimivat
   - Tarkista kirjoitus- ja kielioppivirheet

3. **Tee muutoksistasi commit**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Kirjoita selkeitä commit-viestejä:
   - Käytä preesensiä ("Add feature", ei "Added feature")
   - Käytä imperatiivimuotoa ("Move cursor to...", ei "Moves cursor to...")
   - Rajaa ensimmäinen rivi 72 merkkiin
   - Viittaa tarvittaessa ongelmiin ja pull requesteihin

4. **Vie muutokset omaan haarautettuun tietovarastoosi**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Pull requestin luominen

1. Siirry [tietovarastoon](https://github.com/microsoft/Data-Science-For-Beginners)
2. Valitse "Pull requests" → "New pull request"
3. Valitse "compare across forks"
4. Valitse haarauttamasi tietovarasto ja haara
5. Valitse "Create pull request"

### Pull requestin otsikon muoto

Käytä selkeitä ja kuvaavia otsikoita seuraavassa muodossa:

```text
[Component] Brief description
```

Esimerkkejä:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Pull requestin kuvaus

Sisällytä pull requestin kuvaukseen:

- **Mitä**: Mitä muutoksia teit?
- **Miksi**: Miksi nämä muutokset ovat tarpeellisia?
- **Miten**: Miten toteutit muutokset?
- **Testaus**: Miten testasit muutokset?
- **Kuvakaappaukset**: Lisää kuvakaappauksia visuaalisista muutoksista
- **Liittyvät ongelmat**: Linkitä asiaankuuluviin ongelmiin (esim. "Korjaa #123")

### Tarkistusprosessi

1. **Automaattiset tarkistukset** suoritetaan pull requestillesi
2. **Ylläpitäjät tarkistavat** panoksesi
3. **Käsittele palautetta** tekemällä lisämuutoksia
4. Kun pull request on hyväksytty, **ylläpitäjä yhdistää** pull requestisi

### Pull requestin yhdistämisen jälkeen

1. Poista haarasi:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Päivitä haarauttamasi tietovarasto:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Tyyliä koskevat ohjeet

### Markdown

- Käytä otsikkotasoja johdonmukaisesti
- Jätä osioiden väliin tyhjä rivi
- Käytä koodilohkoissa kielen määrittelyä:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Lisää kuville vaihtoehtoinen teksti: `![Alt text](image.png)`
- Pidä rivien pituus kohtuullisena (noin 80–100 merkkiä)

### Python

- Noudata PEP 8 -tyyliopasta
- Käytä kuvaavia muuttujanimiä
- Lisää funktioihin docstring-kuvaukset
- Lisää tyyppivihjeitä tarvittaessa:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Noudata olemassa olevia Vue.js 3 -komponenttikäytäntöjä
- Käytä annettua ESLint-määritystä
- Kirjoita modulaarisia ja uudelleenkäytettäviä komponentteja
- Kommentoi monimutkainen logiikka

### Tiedostojen järjestäminen

- Pidä toisiinsa liittyvät tiedostot yhdessä
- Käytä kuvaavia tiedostonimiä
- Noudata olemassa olevaa hakemistorakennetta
- Älä lisää tietovarastoon tarpeettomia tiedostoja (.DS_Store, .pyc, node_modules, jne.)

## Avustajan lisenssisopimus

Tämä projekti toivottaa tervetulleiksi osallistumisen ja ehdotukset. Useimpien osallistumistapojen yhteydessä sinun on
hyväksyttävä avustajan lisenssisopimus ((CLA)) ja vahvistettava, että sinulla on oikeus
ja että todella myönnät meille oikeuden käyttää panostasi. Lisätietoja on osoitteessa
https://cla.microsoft.com.

Kun lähetät pull requestin, CLA-botti määrittää automaattisesti, onko sinun
toimitettava CLA, ja merkitsee pull requestin asianmukaisesti (esim. tunnisteella tai kommentilla). Noudata vain botin
antamia ohjeita. Tämä tarvitsee tehdä vain kerran kaikissa tietovarastoissa, joissa CLA-sopimustamme käytetään.

## Kysyttävää?

Kurssia tai käyttöönottoa koskevaa apua saa kysyä
[asiaankuuluvalta Discord-kanavalta](https://aka.ms/foundry/discord).
Katso [SUPPORT.md](SUPPORT.md) käyttöönotto-ohjeet ja
ohjeet toistettavissa olevista virheistä ilmoittamiseen tai ominaisuuksien pyytämiseen.

## Kiitos!

Panoksesi tekee tästä opetussuunnitelmasta paremman kaikille. Kiitos, että käytät aikaa osallistumiseen!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->