# Bidra till Data Science för nybörjare

Tack för ditt intresse för att bidra till läroplanen Data Science för nybörjare! Vi välkomnar bidrag från communityn.

## Innehållsförteckning

- [Uppförandekod](#code-of-conduct)
- [Hur kan jag bidra?](#how-can-i-contribute)
- [Kom igång](#getting-started)
- [Riktlinjer för bidrag](#contribution-guidelines)
- [Process för pull requests](#pull-request-process)
- [Riktlinjer för kodstil](#style-guidelines)
- [Licensavtal för bidragsgivare](#contributor-license-agreement)

## Uppförandekod

Det här projektet har antagit [Microsofts uppförandekod för öppen källkod](https://opensource.microsoft.com/codeofconduct/).
Mer information finns i [Vanliga frågor om uppförandekoden](https://opensource.microsoft.com/codeofconduct/faq/)
eller kontakta [opencode@microsoft.com](mailto:opencode@microsoft.com) om du har fler frågor eller kommentarer.

## Hur kan jag bidra?

### Rapportera buggar

Ställ frågor om kursen eller installationen i
[den särskilda Discord-kanalen](https://aka.ms/foundry/discord).
Om du hittar en bugg i en lektion eller ett exempel som går att återskapa kan du kontrollera de befintliga
[ärendena](https://github.com/microsoft/Data-Science-For-Beginners/issues) för att undvika dubbletter.
Om du är osäker på om problemet är en bugg kan du fråga i Discord och berätta vad du har provat.
Ta med så många detaljer som möjligt när du skapar en buggrapport:

- **Använd en tydlig och beskrivande titel**
- **Beskriv exakt hur problemet återskapas, steg för steg**
- **Ge konkreta exempel** (kodsnuttar, skärmbilder)
- **Beskriv beteendet du såg och vad du förväntade dig**
- **Ange detaljer om din miljö** (operativsystem, Python-version, webbläsare)

Ta inte med inloggningsuppgifter eller privata data i rapporter eller skärmbilder. Rapportera misstänkta
säkerhetsbrister privat enligt beskrivningen i [SECURITY.md](SECURITY.md).

### Föreslå förbättringar

Förslag på förbättringar är välkomna! När du föreslår förbättringar:

- **Använd en tydlig och beskrivande titel**
- **Beskriv den föreslagna förbättringen utförligt**
- **Förklara varför förbättringen skulle vara användbar**
- **Lista eventuella liknande funktioner i andra projekt**

### Bidra till dokumentationen

Förbättringar av dokumentationen uppskattas alltid:

- **Rätta stavfel och grammatiska fel**
- **Gör förklaringarna tydligare**
- **Lägg till dokumentation som saknas**
- **Uppdatera inaktuell information**
- **Lägg till exempel eller användningsfall**

### Bidra med kod

Vi välkomnar kodbidrag, till exempel:

- **Nya lektioner eller övningar**
- **Buggfixar**
- **Förbättringar av befintliga anteckningsböcker**
- **Nya datauppsättningar eller exempel**
- **Förbättringar av frågeappen**

## Kom igång

### Förkunskaper

Se till att du har följande innan du bidrar:

1. Ett GitHub-konto
2. Git installerat på ditt system
3. Python 3.12 eller 3.13 och projektets rot `requirements.txt` miljö för lokala Python-lektioner
4. Node.js och npm (för bidrag till frågeappen)
5. Kännedom om läroplanens struktur

Se [INSTALLATION.md](INSTALLATION.md) för detaljerade installationsanvisningar.

### Skapa en fork och klona den

1. **Skapa en fork av lagringsplatsen** på GitHub
2. **Klona din fork** lokalt:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Lägg till fjärrlagringsplatsen upstream**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Skapa en gren

Skapa en ny gren för ditt arbete:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Namngivningskonventioner för grenar:

- `feature/` - Nya funktioner eller lektioner
- `fix/` - Buggfixar
- `docs/` - Dokumentationsändringar
- `refactor/` - Kodrefaktorering

## Riktlinjer för bidrag

### Lektionsinnehåll

När du bidrar med lektioner eller ändrar befintliga lektioner:

1. **Följ den befintliga strukturen**:
   - README.md med lektionsinnehåll
   - Jupyter-anteckningsbok med övningar
   - Uppgift (om tillämpligt)
   - Länka till för- och eftertest

2. **Ta med följande delar**:
   - Tydliga lärandemål
   - Förklaringar steg för steg
   - Kոդexempel med kommentarer
   - Övningar att träna på
   - Länkar till ytterligare resurser

3. **Säkerställ tillgänglighet**:
   - Använd ett tydligt och enkelt språk
   - Ange alternativtext för bilder
   - Ta med kodkommentarer
   - Ta hänsyn till olika inlärningsstilar

### Jupyter-anteckningsböcker

1. **Rensa alla utdata** innan du checkar in:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Ta med Markdown-celler** med förklaringar

3. **Använd konsekvent formatering**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Testa anteckningsboken** grundligt innan du skickar in den

### Python-kod

Följ [PEP 8](https://www.python.org/dev/peps/pep-0008/) riktlinjerna för kodstil:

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

### Bidrag till frågeappen

När du ändrar frågeappen:

1. **Testa lokalt**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Kör lintverktyget**:
   ```bash
   npm run lint
   ```

3. **Säkerställ att bygget lyckas**:
   ```bash
   npm run build
   ```

4. **Följ stilguiden för Vue.js** och befintliga mönster

### Översättningar

När du lägger till eller uppdaterar översättningar:

1. Följ strukturen i mappen `translations/` mapp
2. Använd språkkoden som mappnamn (t.ex. `fr` för franska)
3. Behåll samma filstruktur som den engelska versionen
4. Uppdatera frågelänkarna så att de innehåller en språkparameter: `?loc=fr`
5. Testa alla länkar och all formatering

## Process för pull requests

### Innan du skickar in

1. **Uppdatera din gren** med de senaste ändringarna:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Testa dina ändringar**:
   - Kör alla ändrade anteckningsböcker
   - Testa frågeappen om den har ändrats
   - Kontrollera att alla länkar fungerar
   - Kontrollera stavning och grammatik

3. **Checka in dina ändringar**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Skriv tydliga incheckningsmeddelanden:
   - Använd presens ("Add feature" i stället för "Added feature")
   - Använd imperativ ("Move cursor to..." i stället för "Moves cursor to...")
   - Begränsa den första raden till 72 tecken
   - Hänvisa till ärenden och pull requests när det är relevant

4. **Skicka ändringarna till din fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Skapa pull requesten

1. Gå till [lagringsplatsen](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klicka på "Pull requests" → "New pull request"
3. Klicka på "compare across forks"
4. Välj din fork och gren
5. Klicka på "Create pull request"

### Format för PR-titlar

Använd tydliga, beskrivande titlar i följande format:

```text
[Component] Brief description
```

Exempel:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Beskrivning av PR

Ta med följande i beskrivningen av din PR:

- **Vad**: Vilka ändringar gjorde du?
- **Varför**: Varför behövs dessa ändringar?
- **Hur**: Hur genomförde du ändringarna?
- **Testning**: Hur testade du ändringarna?
- **Skärmbilder**: Ta med skärmbilder för visuella ändringar
- **Relaterade ärenden**: Länka till relaterade ärenden (t.ex. "Fixes #123")

### Granskningsprocess

1. **Automatiska kontroller** körs på din PR
2. **Ansvariga underhållare granskar** ditt bidrag
3. **Åtgärda synpunkter** genom att göra ytterligare incheckningar
4. När PR:en har godkänts kommer en **underhållare att slå samman** din PR

### När din PR har slagits samman

1. Ta bort din gren:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Uppdatera din fork:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Riktlinjer för kodstil

### Markdown

- Använd konsekventa rubriknivåer
- Lämna tomma rader mellan avsnitt
- Använd kodblock med språkspecifikationer:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Lägg till alternativtext för bilder: `![Alt text](image.png)`
- Håll radlängderna rimliga (cirka 80–100 tecken)

### Python

- Följ stilguiden PEP 8
- Använd beskrivande variabelnamn
- Lägg till docstrings för funktioner
- Ange typhintar där det är lämpligt:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Följ de befintliga mönstren för Vue.js 3-komponenter
- Använd den medföljande ESLint-konfigurationen
- Skriv modulära komponenter som kan återanvändas
- Lägg till kommentarer för komplicerad logik

### Filorganisation

- Samla relaterade filer
- Använd beskrivande filnamn
- Följ den befintliga katalogstrukturen
- Checka inte in onödiga filer (.DS_Store, .pyc, node_modules, osv.)

## Licensavtal för bidragsgivare

Det här projektet välkomnar bidrag och förslag. De flesta bidrag kräver att du
godkänner ett licensavtal för bidragsgivare (CLA) och intygar att du har rätt att
och faktiskt ger oss rätt att använda ditt bidrag. Mer information finns på
https://cla.microsoft.com.

När du skickar in en pull request avgör en CLA-bot automatiskt om du behöver
lämna in ett CLA och märker PR:en på lämpligt sätt (t.ex. med en etikett eller kommentar). Följ bara
instruktionerna från boten. Du behöver bara göra detta en gång för alla lagringsplatser som använder vårt CLA.

## Frågor?

Ställ frågor om kursen eller få hjälp med installationen i
[den särskilda Discord-kanalen](https://aka.ms/foundry/discord).
Se [SUPPORT.md](SUPPORT.md) för installationsguider och
anvisningar för att rapportera buggar som går att återskapa eller föreslå funktioner.

## Tack!

Dina bidrag gör den här läroplanen bättre för alla. Tack för att du tar dig tid att bidra!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->