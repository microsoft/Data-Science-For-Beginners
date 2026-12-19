# Andmeteadus algajatele projektis kaasalöömine

Täname, et tunned huvi andmeteaduse algajatele mõeldud õppekavasse panustamise vastu! Ootame kogukonna panust.

## Sisukord

- [Käitumiskoodeks](#code-of-conduct)
- [Kuidas saan panustada?](#how-can-i-contribute)
- [Alustamine](#getting-started)
- [Panustamisjuhised](#contribution-guidelines)
- [Tõmbetaotluse esitamise protsess](#pull-request-process)
- [Stiilijuhised](#style-guidelines)
- [Kaastöölise litsentsileping](#contributor-license-agreement)

## Käitumiskoodeks

See projekt järgib [Microsofti avatud lähtekoodi käitumiskoodeksit](https://opensource.microsoft.com/codeofconduct/).
Lisateavet leiate [käitumiskoodeksi KKK-st](https://opensource.microsoft.com/codeofconduct/faq/)
või võtke ühendust aadressil [opencode@microsoft.com](mailto:opencode@microsoft.com) kui teil on lisaküsimusi või kommentaare.

## Kuidas saan panustada?

### Vigadest teatamine

Kursuse või seadistamisega seotud küsimuste korral küsige
[selleks mõeldud Discordi kanalis](https://aka.ms/foundry/discord).
Kui leiate tunnis või näites vea, mida saab korrata, vaadake olemasolevaid
[probleeme](https://github.com/microsoft/Data-Science-For-Beginners/issues) duplikaatide vältimiseks.
Kui te pole kindel, kas tegemist on veaga, küsige Discordis ja kirjeldage, mida proovisite.
Vearaportit koostades lisage võimalikult palju üksikasju:

- **Kasutage selget ja kirjeldavat pealkirja**
- **Kirjeldage täpseid samme probleemi kordamiseks**
- **Esitage konkreetsed näited** (koodilõigud, ekraanipildid)
- **Kirjeldage täheldatud käitumist ja seda, mida ootasite**
- **Lisage keskkonna üksikasjad** (operatsioonisüsteem, Pythoni versioon, brauser)

Ärge lisage raportitesse ega ekraanipiltidele mandaate või privaatseid andmeid. Kahtlustatavatest
turvaaukudest teatage privaatselt, nagu kirjeldatud failis [SECURITY.md](SECURITY.md).

### Täiustuste ettepanekud

Täiustuste ettepanekud on teretulnud! Täiustusi soovitades:

- **Kasutage selget ja kirjeldavat pealkirja**
- **Kirjeldage soovitatud täiustust üksikasjalikult**
- **Selgitage, miks see täiustus kasulik oleks**
- **Võimaluse korral nimetage sarnaseid funktsioone teistes projektides**

### Dokumentatsiooni täiendamine

Dokumentatsiooni täiustused on alati teretulnud:

- **Parandage trükivead ja grammatikavead**
- **Muutke selgitused selgemaks**
- **Lisage puuduv dokumentatsioon**
- **Uuendage aegunud teavet**
- **Lisage näiteid või kasutusjuhtumeid**

### Koodi panustamine

Ootame koodipanuseid, sealhulgas:

- **Uued õppetunnid või harjutused**
- **Veaparandused**
- **Olemasolevate märkmike täiustused**
- **Uued andmestikud või näited**
- **Viktoriinirakenduse täiustused**

## Alustamine

### Eeltingimused

Enne panustamist veenduge, et teil on olemas:

1. GitHubi konto
2. Git on teie arvutisse installitud
3. Python 3.12 või 3.13 ja juurkausta `requirements.txt` keskkond kohalike Pythoni õppetundide jaoks
4. Node.js ja npm (viktoriinirakendusse panustamiseks)
5. õppekava ülesehituse tundmine

Vaadake [INSTALLATION.md](INSTALLATION.md) üksikasjalike seadistusjuhiste saamiseks.

### Hargi ja klooni loomine

1. **Hargake repositoorium** GitHubis
2. **Kloonige oma hark** kohalikku arvutisse:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Lisage ülesvoolu kaug-repositoorium**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Harukoha loomine

Looge oma töö jaoks uus harukoht:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Harukohtade nimetamise kokkulepped:

- `feature/` - Uued funktsioonid või õppetunnid
- `fix/` - Veaparandused
- `docs/` - Dokumentatsiooni muudatused
- `refactor/` - Koodi ümbertegemine

## Panustamisjuhised

### Õppetundide sisu

Õppetundide lisamisel või olemasolevate muutmisel:

1. **Järgige olemasolevat struktuuri**:
   - README.md koos õppetunni sisuga
   - Jupyter Notebook harjutustega
   - Ülesanne (kui see on asjakohane)
   - Lingid eel- ja järelviktoriinidele

2. **Lisage järgmised elemendid**:
   - Selged õpieesmärgid
   - Samm-sammulised selgitused
   - Kommentaaridega koodinäited
   - Harjutused proovimiseks
   - Lingid täiendavatele materjalidele

3. **Tagage ligipääsetavus**:
   - Kasutage selget ja lihtsat keelt
   - Lisage piltidele alternatiivtekst
   - Lisage koodikommentaarid
   - Arvestage erinevate õppimisstiilidega

### Jupyter Notebookid

1. **Tühjendage kõik väljundid** enne sissekandmist:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Lisage Markdowni lahtrid** selgitustega

3. **Kasutage ühtset vormindust**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Testige oma märkmikku** enne esitamist põhjalikult

### Pythoni kood

Järgige [PEP 8](https://www.python.org/dev/peps/pep-0008/) stiilijuhiseid:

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

### Viktoriinirakenduse panused

Viktoriinirakendust muutes:

1. **Testige kohalikult**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Käivitage linter**:
   ```bash
   npm run lint
   ```

3. **Veenduge, et ehitamine õnnestub**:
   ```bash
   npm run build
   ```

4. **Järgige Vue.js-i stiilijuhendit** ja olemasolevaid tavasid

### Tõlked

Tõlkeid lisades või uuendades:

1. Järgige struktuuri `translations/` kaustas
2. Kasutage kausta nimena keelekoodi (nt `fr` prantsuse keele puhul)
3. Säilitage sama failistruktuur mis ingliskeelses versioonis
4. Uuendage viktoriinilinke, lisades keeleparameetri: `?loc=fr`
5. Testige kõiki linke ja vormindust

## Tõmbetaotluse esitamise protsess

### Enne esitamist

1. **Uuendage oma harukoht** uusimate muudatustega:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Testige oma muudatusi**:
   - Käivitage kõik muudetud märkmikud
   - Muudatuste korral testige viktoriinirakendust
   - Veenduge, et kõik lingid töötavad
   - Kontrollige õigekirja- ja grammatikavigu

3. **Salvestage muudatused sissekandena**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Kirjutage selged sissekandeteated:
   - Kasutage olevikuvormi („Add feature”, mitte „Added feature”)
   - Kasutage käskivat kõneviisi („Move cursor to...”, mitte „Moves cursor to...”)
   - Piirake esimene rida 72 tähemärgiga
   - Viidake asjakohastele probleemidele ja tõmbetaotlustele

4. **Lükake muudatused oma harki**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Tõmbetaotluse loomine

1. Minge [repositooriumisse](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klõpsake „Pull requests” → „New pull request”
3. Klõpsake „compare across forks”
4. Valige oma hark ja harukoht
5. Klõpsake „Create pull request”

### Tõmbetaotluse pealkirja vorming

Kasutage selgeid ja kirjeldavaid pealkirju järgmises vormingus:

```text
[Component] Brief description
```

Näited:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Tõmbetaotluse kirjeldus

Lisage tõmbetaotluse kirjeldusse:

- **Mis**: Milliseid muudatusi tegite?
- **Miks**: Miks on need muudatused vajalikud?
- **Kuidas**: Kuidas muudatused teostasite?
- **Testimine**: Kuidas muudatusi testisite?
- **Ekraanipildid**: Lisage visuaalsete muudatuste korral ekraanipildid
- **Seotud probleemid**: Link seotud probleemidele (nt „Fixes #123")

### Ülevaatusprotsess

1. **Automaatsed kontrollid** käivitatakse teie tõmbetaotluse puhul
2. **Haldajad vaatavad üle** teie panuse
3. **Arvestage tagasisidega** ja tehke lisakannete kaudu muudatusi
4. Pärast heakskiitmist **ühendab haldaja** teie tõmbetaotluse

### Pärast tõmbetaotluse ühendamist

1. Kustutage oma harukoht:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Uuendage oma harki:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Stiilijuhised

### Markdown

- Kasutage pealkirjade tasemeid järjepidevalt
- Jätke jaotiste vahele tühjad read
- Kasutage keele täpsustajaga koodiplokke:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Lisage piltidele alternatiivtekst: `![Alt text](image.png)`
- Hoidke rea pikkus mõistlikuna (umbes 80–100 tähemärki)

### Python

- Järgige PEP 8 stiilijuhendit
- Kasutage tähenduslikke muutujanimesid
- Lisage funktsioonidele dokstringid
- Lisage vajaduse korral tüübivihjed:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Järgige olemasolevaid Vue.js 3 komponendimustreid
- Kasutage etteantud ESLinti konfiguratsiooni
- Kirjutage modulaarseid ja korduvkasutatavaid komponente
- Lisage keeruka loogika kohta kommentaare

### Failide korraldus

- Hoidke omavahel seotud failid koos
- Kasutage kirjeldavaid failinimesid
- Järgige olemasolevat kataloogistruktuuri
- Ärge lisage sissekandesse tarbetuid faile (.DS_Store, .pyc, node_modules, jne.)

## Kaastöölise litsentsileping

See projekt ootab panuseid ja ettepanekuid. Enamiku panuste puhul peate
nõustuma kaastöölise litsentsilepinguga (CLA) millega kinnitate, et teil on õigus
ning annate meile tegelikult õiguse oma panust kasutada. Üksikasju vaadake aadressilt
https://cla.microsoft.com.

Tõmbetaotluse esitamisel kontrollib CLA-bot automaatselt, kas peate
esitama CLA, ja märgistab tõmbetaotluse vastavalt (nt sildi või kommentaariga). Järgige lihtsalt
boti antud juhiseid. Seda tuleb teha vaid üks kord kõigis meie CLA-d kasutavates repositooriumides.

## Küsimusi?

Kursuse või seadistamise kohta abi saamiseks küsige
[selleks mõeldud Discordi kanalis](https://aka.ms/foundry/discord).
Vaadake [SUPPORT.md](SUPPORT.md) seadistusjuhiseid ja
juhiseid korratavatest vigadest teatamiseks või funktsioonide taotlemiseks.

## Aitäh!

Teie panus muudab selle õppekava kõigi jaoks paremaks. Täname, et leidsite aega panustada!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->