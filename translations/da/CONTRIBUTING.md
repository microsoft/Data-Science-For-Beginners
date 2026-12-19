# Bidrag til Data Science for Beginners

Tak for din interesse i at bidrage til læseplanen Data Science for Beginners! Vi byder bidrag fra fællesskabet velkommen.

## Indholdsfortegnelse

- [Adfærdskodeks](#code-of-conduct)
- [Hvordan kan jeg bidrage?](#how-can-i-contribute)
- [Kom godt i gang](#getting-started)
- [Retningslinjer for bidrag](#contribution-guidelines)
- [Proces for pull requests](#pull-request-process)
- [Retningslinjer for stil](#style-guidelines)
- [Bidragyderlicensaftale](#contributor-license-agreement)

## Adfærdskodeks

Dette projekt har vedtaget [Microsofts adfærdskodeks for open source](https://opensource.microsoft.com/codeofconduct/).
Du kan finde flere oplysninger i [Ofte stillede spørgsmål om adfærdskodekset](https://opensource.microsoft.com/codeofconduct/faq/)
eller kontakte [opencode@microsoft.com](mailto:opencode@microsoft.com) med yderligere spørgsmål eller kommentarer.

## Hvordan kan jeg bidrage?

### Indberetning af fejl

Stil spørgsmål om kurset eller opsætningen i
[den dedikerede Discord-kanal](https://aka.ms/foundry/discord).
Hvis du finder en reproducerbar fejl i en lektion eller et eksempel, skal du tjekke de eksisterende
[issues](https://github.com/microsoft/Data-Science-For-Beginners/issues) for at undgå dubletter.
Hvis du er usikker på, om problemet er en fejl, kan du spørge på Discord og fortælle, hvad du har prøvet.
Når du opretter en fejlrapport, skal du medtage så mange detaljer som muligt:

- **Brug en tydelig og beskrivende titel**
- **Beskriv de nøjagtige trin til at genskabe problemet**
- **Giv konkrete eksempler** (kodestykker, skærmbilleder)
- **Beskriv den observerede adfærd, og hvad du forventede**
- **Medtag oplysninger om dit miljø** (OS, Python-version, browser)

Medtag ikke loginoplysninger eller private data i rapporter eller skærmbilleder. Indberet formodede
sikkerhedssårbarheder privat som beskrevet i [SECURITY.md](SECURITY.md).

### Forslag til forbedringer

Forslag til forbedringer er velkomne! Når du foreslår forbedringer:

- **Brug en tydelig og beskrivende titel**
- **Giv en detaljeret beskrivelse af den foreslåede forbedring**
- **Forklar, hvorfor forbedringen vil være nyttig**
- **Nævn eventuelle lignende funktioner i andre projekter**

### Bidrag til dokumentationen

Forbedringer af dokumentationen er altid værdsatte:

- **Ret stave- og grammatikfejl**
- **Gør forklaringerne tydeligere**
- **Tilføj manglende dokumentation**
- **Opdater forældede oplysninger**
- **Tilføj eksempler eller anvendelsestilfælde**

### Bidrag med kode

Vi byder kodebidrag velkommen, herunder:

- **Nye lektioner eller øvelser**
- **Fejlrettelser**
- **Forbedringer af eksisterende notesbøger**
- **Nye datasæt eller eksempler**
- **Forbedringer af quizprogrammet**

## Kom godt i gang

### Forudsætninger

Før du bidrager, skal du sikre dig, at du har:

1. En GitHub-konto
2. Git installeret på dit system
3. Python 3.12 eller 3.13 samt roden `requirements.txt` miljø til lokale Python-lektioner
4. Node.js og npm (til bidrag til quizprogrammet)
5. Kendskab til læseplanens struktur

Se [INSTALLATION.md](INSTALLATION.md) for detaljerede instruktioner til opsætning.

### Opret en fork og klon den

1. **Opret en fork af repositoryet** på GitHub
2. **Klon din fork** lokalt:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Tilføj et upstream-remote**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Opret en gren

Opret en ny gren til dit arbejde:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Navngivning af grene:

- `feature/` - Nye funktioner eller lektioner
- `fix/` - Fejlrettelser
- `docs/` - Dokumentationsændringer
- `refactor/` - Refaktorering af kode

## Retningslinjer for bidrag

### Til lektionsindhold

Når du bidrager med lektioner eller ændrer eksisterende lektioner:

1. **Følg den eksisterende struktur**:
   - README.md med lektionsindhold
   - Jupyter-notesbog med øvelser
   - Opgave (hvis relevant)
   - Link til quizzer før og efter lektionen

2. **Medtag disse elementer**:
   - Tydelige læringsmål
   - Trinvise forklaringer
   - Kodeeksempler med kommentarer
   - Øvelser til træning
   - Links til yderligere ressourcer

3. **Sørg for tilgængelighed**:
   - Brug et tydeligt og enkelt sprog
   - Tilføj alternativ tekst til billeder
   - Medtag kodekommentarer
   - Tag højde for forskellige læringsstile

### Til Jupyter-notesbøger

1. **Ryd alle output** før du foretager en commit:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Medtag Markdown-celler** med forklaringer

3. **Brug ensartet formatering**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Afprøv notesbogen** grundigt, før du indsender den

### Til Python-kode

Følg [PEP 8](https://www.python.org/dev/peps/pep-0008/) retningslinjerne for stil:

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

### Til bidrag til quizprogrammet

Når du ændrer quizprogrammet:

1. **Afprøv lokalt**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Kør linteren**:
   ```bash
   npm run lint
   ```

3. **Sørg for, at buildet gennemføres**:
   ```bash
   npm run build
   ```

4. **Følg stilguiden for Vue.js** og de eksisterende mønstre

### Til oversættelser

Når du tilføjer eller opdaterer oversættelser:

1. Følg strukturen i `translations/` mappen
2. Brug sprogkoden som mappenavn (f.eks. `fr` for fransk)
3. Bevar den samme filstruktur som i den engelske version
4. Opdater quizlinks, så de indeholder en sprogparameter: `?loc=fr`
5. Afprøv alle links og al formatering

## Proces for pull requests

### Før indsendelse

1. **Opdater din gren** med de seneste ændringer:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Afprøv dine ændringer**:
   - Kør alle ændrede notesbøger
   - Afprøv quizprogrammet, hvis det er ændret
   - Kontrollér, at alle links virker
   - Kontrollér for stave- og grammatikfejl

3. **Foretag en commit af dine ændringer**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Skriv tydelige commit-beskeder:
   - Brug nutid ("Add feature" i stedet for "Added feature")
   - Brug bydeform ("Move cursor to..." i stedet for "Moves cursor to...")
   - Begræns den første linje til 72 tegn
   - Henvis til issues og pull requests, når det er relevant

4. **Push til din fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Opret pull requesten

1. Gå til [repositoryet](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klik på "Pull requests" → "New pull request"
3. Klik på "compare across forks"
4. Vælg din fork og gren
5. Klik på "Create pull request"

### Format for PR-titel

Brug tydelige og beskrivende titler i dette format:

```text
[Component] Brief description
```

Eksempler:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### PR-beskrivelse

Medtag følgende i din PR-beskrivelse:

- **Hvad**: Hvilke ændringer har du foretaget?
- **Hvorfor**: Hvorfor er disse ændringer nødvendige?
- **Hvordan**: Hvordan implementerede du ændringerne?
- **Afprøvning**: Hvordan afprøvede du ændringerne?
- **Skærmbilleder**: Medtag skærmbilleder af visuelle ændringer
- **Relaterede issues**: Link til relaterede issues (f.eks. "Fixes #123")

### Gennemgangsproces

1. **Automatiske kontroller** køres på din PR
2. **Vedligeholdere gennemgår** dit bidrag
3. **Håndtér feedback** ved at foretage yderligere commits
4. Når den er godkendt, vil en **vedligeholder flette** din PR

### Når din PR er flettet

1. Slet din gren:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Opdater din fork:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Retningslinjer for stil

### Markdown

- Brug ensartede overskriftsniveauer
- Indsæt tomme linjer mellem afsnit
- Brug kodeblokke med sprogangivelse:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Tilføj alternativ tekst til billeder: `![Alt text](image.png)`
- Hold linjelængderne rimelige (omkring 80-100 tegn)

### Python

- Følg stilguiden PEP 8
- Brug sigende variabelnavne
- Tilføj docstrings til funktioner
- Medtag typeangivelser, hvor det er relevant:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Følg de eksisterende mønstre for Vue.js 3-komponenter
- Brug den medfølgende ESLint-konfiguration
- Skriv modulære komponenter, der kan genbruges
- Tilføj kommentarer til kompleks logik

### Filorganisering

- Hold relaterede filer samlet
- Brug beskrivende filnavne
- Følg den eksisterende mappestruktur
- Indsend ikke unødvendige filer (.DS_Store, .pyc, node_modules, osv.)

## Bidragyderlicensaftale

Dette projekt byder bidrag og forslag velkommen. De fleste bidrag kræver, at du
accepterer en bidragyderlicensaftale (CLA) og erklærer, at du har ret til at
og rent faktisk giver os rettighederne til at bruge dit bidrag. Du kan få flere oplysninger på
https://cla.microsoft.com.

Når du indsender en pull request, afgør en CLA-bot automatisk, om du skal
indsende en CLA, og mærker PR'en på passende vis (f.eks. med en etiket eller kommentar). Følg blot
instruktionerne fra botten. Du behøver kun at gøre dette én gang for alle repositories, der bruger vores CLA.

## Spørgsmål?

Få hjælp til kurset eller opsætningen i
[den dedikerede Discord-kanal](https://aka.ms/foundry/discord).
Se [SUPPORT.md](SUPPORT.md) for vejledninger til opsætning og
instruktioner til indberetning af reproducerbare fejl eller anmodning om funktioner.

## Tak!

Dine bidrag gør denne læseplan bedre for alle. Tak, fordi du tager dig tid til at bidrage!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->