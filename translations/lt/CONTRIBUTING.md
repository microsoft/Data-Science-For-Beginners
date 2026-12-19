# Prisidėjimas prie „Data Science for Beginners“

Dėkojame, kad domitės mokymo programa „Data Science for Beginners“ ir norite prie jos prisidėti! Kviečiame bendruomenę prisidėti.

## Turinys

- [Elgesio kodeksas](#code-of-conduct)
- [Kaip galiu prisidėti?](#how-can-i-contribute)
- [Darbo pradžia](#getting-started)
- [Prisidėjimo gairės](#contribution-guidelines)
- [Pakeitimų užklausos teikimo procesas](#pull-request-process)
- [Stiliaus gairės](#style-guidelines)
- [Pagalbininkų licencijos sutartis](#contributor-license-agreement)

## Elgesio kodeksas

Šiame projekte taikomas [„Microsoft“ atvirojo kodo elgesio kodeksas](https://opensource.microsoft.com/codeofconduct/).
Daugiau informacijos rasite [elgesio kodekso DUK](https://opensource.microsoft.com/codeofconduct/faq/)
arba susisiekite el. paštu [opencode@microsoft.com](mailto:opencode@microsoft.com) jei turite papildomų klausimų ar pastabų.

## Kaip galiu prisidėti?

### Pranešimas apie klaidas

Klausimų apie kursą ar sąranką užduokite
[specialiame „Discord“ kanale](https://aka.ms/foundry/discord).
Jei radote atkuriamą pamokos ar pavyzdžio klaidą, patikrinkite esamas
[problemas](https://github.com/microsoft/Data-Science-For-Beginners/issues) kad nedubliuotumėte įrašo.
Jei nesate tikri, ar tai klaida, paklauskite „Discord“ ir pasidalykite, ką bandėte.
Kurdami pranešimą apie klaidą, pateikite kuo daugiau informacijos:

- **Pasirinkite aiškų ir išsamų pavadinimą**
- **Aprašykite tikslius veiksmus, kuriuos atlikus problema pasikartoja**
- **Pateikite konkrečių pavyzdžių** (kodo fragmentų, ekrano kopijų)
- **Aprašykite pastebėtą elgseną ir tai, ko tikėjotės**
- **Pateikite informaciją apie savo aplinką** (OS, Python versija, naršyklė)

Pranešimuose ar ekrano kopijose nenurodykite prisijungimo duomenų ar privačios informacijos. Apie įtariamas
saugumo spragas praneškite privačiai, kaip aprašyta faile [SECURITY.md](SECURITY.md).

### Pasiūlymai dėl patobulinimų

Laukiame pasiūlymų dėl patobulinimų! Teikdami pasiūlymus dėl patobulinimų:

- **Pasirinkite aiškų ir išsamų pavadinimą**
- **Išsamiai aprašykite siūlomą patobulinimą**
- **Paaiškinkite, kodėl šis patobulinimas būtų naudingas**
- **Jei taikoma, išvardykite panašias kitų projektų funkcijas**

### Prisidėjimas prie dokumentacijos

Visada vertiname dokumentacijos patobulinimus:

- **Ištaisykite rašybos ir gramatikos klaidas**
- **Padarykite paaiškinimus aiškesnius**
- **Papildykite trūkstamą dokumentaciją**
- **Atnaujinkite pasenusią informaciją**
- **Pridėkite pavyzdžių arba naudojimo atvejų**

### Prisidėjimas prie kodo

Kviečiame prisidėti prie kodo, įskaitant:

- **Naujas pamokas ar užduotis**
- **Klaidų taisymus**
- **Esamų bloknotų patobulinimus**
- **Naujus duomenų rinkinius ar pavyzdžius**
- **Viktorinų programos patobulinimus**

## Darbo pradžia

### Būtinosios sąlygos

Prieš prisidėdami įsitikinkite, kad turite:

1. „GitHub“ paskyrą
2. Savo sistemoje įdiegtą „Git“
3. Python 3.12 arba 3.13 ir pagrindinę `requirements.txt` aplinką vietinėms Python pamokoms
4. Node.js ir npm (jei prisidedate prie viktorinų programos)
5. Mokymo programos struktūros išmanymą

Žr. [INSTALLATION.md](INSTALLATION.md) išsamias sąrankos instrukcijas.

### Sukurkite šaką ir klonuokite saugyklą

1. **Sukurkite saugyklos šaką** „GitHub“ svetainėje
2. **Klonuokite savo šaką** į vietinį kompiuterį:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Pridėkite pradinę nuotolinę saugyklą**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Sukurkite šaką

Savo darbui sukurkite naują šaką:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Šakų pavadinimų konvencijos:

- `feature/` - Naujos funkcijos ar pamokos
- `fix/` - Klaidų taisymai
- `docs/` - Dokumentacijos pakeitimai
- `refactor/` - Kodo pertvarkymas

## Prisidėjimo gairės

### Pamokų turiniui

Prisidėdami prie pamokų arba keisdami esamas pamokas:

1. **Laikykitės esamos struktūros**:
   - README.md su pamokos turiniu
   - Jupyter bloknotas su užduotimis
   - Užduotis (jei taikoma)
   - Nuoroda į priešpamokines ir popamokines viktorinas

2. **Įtraukite šiuos elementus**:
   - Aiškūs mokymosi tikslai
   - Nuoseklūs paaiškinimai
   - Kodo pavyzdžiai su komentarais
   - Praktinės užduotys
   - Nuorodos į papildomus išteklius

3. **Užtikrinkite prieinamumą**:
   - Vartokite aiškią ir paprastą kalbą
   - Pateikite vaizdų alternatyvųjį tekstą
   - Įtraukite kodo komentarus
   - Atsižvelkite į skirtingus mokymosi stilius

### Jupyter bloknotams

1. **Išvalykite visus rezultatus** prieš pateikdami pakeitimus:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Įtraukite „Markdown“ langelių** su paaiškinimais

3. **Nuosekliai formatuokite**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Išbandykite bloknotą** prieš pateikdami jį visiškai

### Python kodui

Laikykitės [PEP 8](https://www.python.org/dev/peps/pep-0008/) stiliaus gairių:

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

### Viktorinų programos pakeitimams

Keisdami viktorinų programą:

1. **Išbandykite vietoje**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Paleiskite linterį**:
   ```bash
   npm run lint
   ```

3. **Sėkmingai atlikite kūrimo procesą**:
   ```bash
   npm run build
   ```

4. **Laikykitės „Vue.js“ stiliaus vadovo** ir esamų šablonų

### Vertimams

Pridėdami arba atnaujindami vertimus:

1. Laikykitės struktūros, pateiktos aplanke `translations/` aplanką
2. Kaip aplanko pavadinimą naudokite kalbos kodą (pvz., `fr` prancūzų kalbai)
3. Išlaikykite tokią pačią failų struktūrą kaip angliškoje versijoje
4. Atnaujinkite viktorinų nuorodas, įtraukdami kalbos parametrą: `?loc=fr`
5. Patikrinkite visas nuorodas ir formatavimą

## Pakeitimų užklausos teikimo procesas

### Prieš pateikdami

1. **Atnaujinkite savo šaką** naujausiais pakeitimais:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Išbandykite pakeitimus**:
   - Paleiskite visus pakeistus bloknotus
   - Jei keitėte viktorinų programą, ją išbandykite
   - Patikrinkite, ar veikia visos nuorodos
   - Patikrinkite, ar nėra rašybos ir gramatikos klaidų

3. **Įrašykite pakeitimus**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Rašykite aiškius pakeitimų įrašų pranešimus:
   - Vartokite esamąjį laiką („Add feature“, o ne „Added feature“)
   - Vartokite liepiamąją nuosaką („Move cursor to...“, o ne „Moves cursor to...“)
   - Pirmąją eilutę apribokite iki 72 simbolių
   - Jei tinka, nurodykite problemas ir pakeitimų užklausas

4. **Nusiųskite pakeitimus į savo šaką**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Pakeitimų užklausos kūrimas

1. Eikite į [saugyklą](https://github.com/microsoft/Data-Science-For-Beginners)
2. Spustelėkite „Pull requests“ → „New pull request“
3. Spustelėkite „compare across forks“
4. Pasirinkite savo šaką ir atšaką
5. Spustelėkite „Create pull request“

### Pakeitimų užklausos pavadinimo formatas

Naudokite aiškius, išsamius pavadinimus pagal šį formatą:

```text
[Component] Brief description
```

Pavyzdžiai:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Pakeitimų užklausos aprašas

Pakeitimų užklausos apraše nurodykite:

- **Kas**: Kokius pakeitimus atlikote?
- **Kodėl**: Kodėl šie pakeitimai reikalingi?
- **Kaip**: Kaip įgyvendinote pakeitimus?
- **Testavimas**: Kaip išbandėte pakeitimus?
- **Ekrano kopijos**: Jei atlikote vizualinių pakeitimų, pridėkite ekrano kopijų
- **Susijusios problemos**: Nuoroda į susijusias problemas (pvz., „Fixes #123")

### Peržiūros procesas

1. **Automatinės patikros** bus vykdomos jūsų pakeitimų užklausai
2. **Palaikytojai peržiūrės** jūsų indėlį
3. **Atsižvelkite į pastabas** atlikdami papildomus pakeitimus
4. Kai pakeitimai bus patvirtinti, **palaikytojas juos sujungs** su pagrindine šaka

### Sujungus pakeitimų užklausą

1. Panaikinkite savo šaką:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Atnaujinkite savo šaką:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Stiliaus gairės

### „Markdown“

- Nuosekliai naudokite antraščių lygius
- Tarp skilčių palikite tuščias eilutes
- Kodo blokuose nurodykite kalbą:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Pridėkite vaizdų alternatyvųjį tekstą: `![Alt text](image.png)`
- Pasirūpinkite, kad eilučių ilgis būtų tinkamas (apie 80–100 simbolių)

### Python

- Laikykitės PEP 8 stiliaus vadovo
- Naudokite prasmingus kintamųjų pavadinimus
- Pridėkite funkcijų dokumentacijos eilutes
- Jei tinka, nurodykite tipus:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Laikykitės esamų „Vue.js 3“ komponentų šablonų
- Naudokite pateiktą ESLint konfigūraciją
- Rašykite modulinius, pakartotinai naudojamus komponentus
- Sudėtingą logiką paaiškinkite komentarais

### Failų tvarkymas

- Susijusius failus laikykite kartu
- Naudokite informatyvius failų pavadinimus
- Laikykitės esamos katalogų struktūros
- Nedėkite nereikalingų failų į saugyklą (.DS_Store, .pyc, node_modules, ir kt.)

## Pagalbininkų licencijos sutartis

Šiame projekte laukiame indėlio ir pasiūlymų. Teikiant daugumą indėlių reikia
sutikti su pagalbininkų licencijos sutartimi ((CLA)) ir patvirtinti, kad turite teisę,
taip pat suteikti mums teisę naudoti jūsų indėlį. Išsamesnės informacijos rasite
https://cla.microsoft.com.

Kai pateiksite pakeitimų užklausą, CLA robotas automatiškai nustatys, ar jums reikia
pateikti CLA, ir atitinkamai pažymės pakeitimų užklausą (pvz., pridės žymą ar komentarą). Tiesiog vykdykite
roboto pateiktas instrukcijas. Tai reikės atlikti tik vieną kartą visose saugyklose, kuriose naudojama mūsų CLA.

## Klausimų?

Jei reikia pagalbos dėl kurso ar sąrankos, klauskite
[specialiame „Discord“ kanale](https://aka.ms/foundry/discord).
Žr. [SUPPORT.md](SUPPORT.md) sąrankos vadovus ir
instrukcijas, kaip pranešti apie atkuriamas klaidas arba pasiūlyti funkcijų.

## Ačiū!

Jūsų indėlis padeda tobulinti šią mokymo programą visiems. Dėkojame, kad skyrėte laiko prisidėti.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->