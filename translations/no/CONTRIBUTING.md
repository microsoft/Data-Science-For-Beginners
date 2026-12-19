# Bidra til Data Science for Beginners

Takk for at du er interessert i å bidra til læreplanen for Data Science for Beginners! Vi ønsker bidrag fra fellesskapet velkommen.

## Innholdsfortegnelse

- [Retningslinjer for god oppførsel](#code-of-conduct)
- [Hvordan kan jeg bidra?](#how-can-i-contribute)
- [Kom i gang](#getting-started)
- [Retningslinjer for bidrag](#contribution-guidelines)
- [Prosessen for pull-forespørsler](#pull-request-process)
- [Retningslinjer for stil](#style-guidelines)
- [Bidragsyterlisensavtale](#contributor-license-agreement)

## Retningslinjer for god oppførsel

Dette prosjektet har tatt i bruk [Microsofts retningslinjer for god oppførsel for åpen kildekode](https://opensource.microsoft.com/codeofconduct/).
Hvis du vil ha mer informasjon, kan du se [Vanlige spørsmål om retningslinjene for god oppførsel](https://opensource.microsoft.com/codeofconduct/faq/)
eller kontakte [opencode@microsoft.com](mailto:opencode@microsoft.com) hvis du har flere spørsmål eller kommentarer.

## Hvordan kan jeg bidra?

### Rapportere feil

Hvis du har spørsmål om kurset eller oppsettet, kan du spørre i
[den dedikerte Discord-kanalen](https://aka.ms/foundry/discord).
Hvis du har funnet en reproduserbar feil i en leksjon eller et eksempel, bør du sjekke eksisterende
[saker](https://github.com/microsoft/Data-Science-For-Beginners/issues) for å unngå duplikater.
Hvis du er usikker på om problemet er en feil, kan du spørre på Discord og fortelle hva du har prøvd.
Når du oppretter en feilrapport, bør du ta med så mange detaljer som mulig:

- **Bruk en tydelig og beskrivende tittel**
- **Beskriv de nøyaktige trinnene for å gjenskape problemet**
- **Gi konkrete eksempler** (kodebiter, skjermbilder)
- **Beskriv atferden du observerte, og hva du forventet**
- **Ta med informasjon om miljøet ditt** (operativsystem, Python-versjon, nettleser)

Ikke ta med påloggingsinformasjon eller private data i rapporter eller skjermbilder. Rapporter mistenkte
sikkerhetssårbarheter privat, slik det er beskrevet i [SECURITY.md](SECURITY.md).

### Foreslå forbedringer

Forslag til forbedringer er velkomne! Når du foreslår forbedringer:

- **Bruk en tydelig og beskrivende tittel**
- **Gi en detaljert beskrivelse av den foreslåtte forbedringen**
- **Forklar hvorfor denne forbedringen vil være nyttig**
- **Nevn eventuelle lignende funksjoner i andre prosjekter**

### Bidra til dokumentasjonen

Forbedringer av dokumentasjonen settes alltid pris på:

- **Rett skrivefeil og grammatiske feil**
- **Gjør forklaringene tydeligere**
- **Legg til manglende dokumentasjon**
- **Oppdater utdatert informasjon**
- **Legg til eksempler eller brukstilfeller**

### Bidra med kode

Vi ønsker kodebidrag velkommen, blant annet:

- **Nye leksjoner eller øvelser**
- **Feilrettinger**
- **Forbedringer av eksisterende notatbøker**
- **Nye datasett eller eksempler**
- **Forbedringer av quizprogrammet**

## Kom i gang

### Forutsetninger

Før du bidrar, må du sørge for at du har:

1. En GitHub-konto
2. Git installert på systemet ditt
3. Python 3.12 eller 3.13 og rotens `requirements.txt` miljø for lokale Python-leksjoner
4. Node.js og npm (for bidrag til quizprogrammet)
5. Kjennskap til læreplanens struktur

Se [INSTALLATION.md](INSTALLATION.md) for detaljerte instruksjoner om oppsett.

### Opprett en fork og klon den

1. **Opprett en fork av repositoriet** på GitHub
2. **Klon forken din** lokalt:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Legg til et eksternt oppstrømslager**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Opprett en gren

Opprett en ny gren for arbeidet ditt:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Navnekonvensjoner for grener:

- `feature/` - Nye funksjoner eller leksjoner
- `fix/` - Feilrettinger
- `docs/` - Dokumentasjonsendringer
- `refactor/` - Refaktorering av kode

## Retningslinjer for bidrag

### For leksjonsinnhold

Når du bidrar med leksjoner eller endrer eksisterende leksjoner:

1. **Følg den eksisterende strukturen**:
   - README.md med leksjonsinnhold
   - Jupyter-notatbok med øvelser
   - Oppgave (hvis aktuelt)
   - Lenke til forkunnskaps- og etterfølgende quizer

2. **Ta med følgende elementer**:
   - Tydelige læringsmål
   - Trinnvise forklaringer
   - Kodeeksempler med kommentarer
   - Øvelser til egenøving
   - Lenker til flere ressurser

3. **Sørg for tilgjengelighet**:
   - Bruk et tydelig og enkelt språk
   - Legg til alternativ tekst for bilder
   - Ta med kodekommentarer
   - Ta hensyn til ulike læringsstiler

### For Jupyter-notatbøker

1. **Fjern alle utdata** før du utfører en commit:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Ta med Markdown-celler** med forklaringer

3. **Bruk konsekvent formatering**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Test notatboken** grundig før innsending

### For Python-kode

Følg [PEP 8](https://www.python.org/dev/peps/pep-0008/) retningslinjene for stil:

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

### For bidrag til quizprogrammet

Når du endrer quizprogrammet:

1. **Test lokalt**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Kjør linting**:
   ```bash
   npm run lint
   ```

3. **Sørg for at byggingen fullføres**:
   ```bash
   npm run build
   ```

4. **Følg stilveiledningen for Vue.js** og eksisterende mønstre

### For oversettelser

Når du legger til eller oppdaterer oversettelser:

1. Følg strukturen i `translations/` mappen
2. Bruk språkkoden som mappenavn (f.eks. `fr` for fransk)
3. Behold samme filstruktur som den engelske versjonen
4. Oppdater quizlenkene slik at de inkluderer språkparameteren: `?loc=fr`
5. Test alle lenker og all formatering

## Prosessen for pull-forespørsler

### Før innsending

1. **Oppdater grenen din** med de nyeste endringene:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Test endringene dine**:
   - Kjør alle endrede notatbøker
   - Test quizprogrammet hvis det er endret
   - Kontroller at alle lenker fungerer
   - Se etter stave- og grammatikkfeil

3. **Utfør commit av endringene dine**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Skriv tydelige commit-meldinger:
   - Bruk presens («Add feature», ikke «Added feature»)
   - Bruk imperativ («Move cursor to...», ikke «Moves cursor to...»)
   - Begrens den første linjen til 72 tegn
   - Henvis til saker og pull-forespørsler når det er relevant

4. **Push til forken din**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Opprett pull-forespørselen

1. Gå til [repositoriet](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klikk på «Pull requests» → «New pull request»
3. Klikk på «compare across forks»
4. Velg forken og grenen din
5. Klikk på «Create pull request»

### Format for PR-tittel

Bruk tydelige og beskrivende titler i dette formatet:

```text
[Component] Brief description
```

Eksempler:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### PR-beskrivelse

Ta med følgende i PR-beskrivelsen:

- **Hva**: Hvilke endringer har du gjort?
- **Hvorfor**: Hvorfor er disse endringene nødvendige?
- **Hvordan**: Hvordan implementerte du endringene?
- **Testing**: Hvordan testet du endringene?
- **Skjermbilder**: Ta med skjermbilder av visuelle endringer
- **Relaterte saker**: Lenke til relaterte saker (f.eks. «Fixes #123")

### Gjennomgangsprosessen

1. **Automatiske kontroller** kjøres på PR-en din
2. **Vedlikeholderne vil gjennomgå** bidraget ditt
3. **Følg opp tilbakemeldinger** ved å gjøre flere commits
4. Når den er godkjent, vil en **vedlikeholder slå sammen** PR-en din

### Etter at PR-en er slått sammen

1. Slett grenen din:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Oppdater forken din:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Retningslinjer for stil

### Markdown

- Bruk konsekvente overskriftsnivåer
- Ha tomme linjer mellom avsnittene
- Bruk kodeblokker med språkangivelse:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Legg til alternativ tekst for bilder: `![Alt text](image.png)`
- Hold linjelengdene på et rimelig nivå (omtrent 80–100 tegn)

### Python

- Følg stilveiledningen i PEP 8
- Bruk beskrivende variabelnavn
- Legg til docstrings i funksjoner
- Ta med typehint der det passer:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Følg de eksisterende mønstrene for Vue.js 3-komponenter
- Bruk den medfølgende ESLint-konfigurasjonen
- Skriv modulære komponenter som kan gjenbrukes
- Legg til kommentarer for kompleks logikk

### Filorganisering

- Hold relaterte filer samlet
- Bruk beskrivende filnavn
- Følg den eksisterende katalogstrukturen
- Ikke inkluder unødvendige filer i commits (.DS_Store, .pyc, node_modules, osv.)

## Bidragsyterlisensavtale

Dette prosjektet ønsker bidrag og forslag velkommen. De fleste bidrag krever at du
godtar en bidragsyterlisensavtale (CLA) der du erklærer at du har rett til å
og faktisk gir oss rettighetene til å bruke bidraget ditt. Du finner mer informasjon på
https://cla.microsoft.com.

Når du sender inn en pull-forespørsel, avgjør en CLA-bot automatisk om du må
levere en CLA, og merker PR-en på riktig måte (f.eks. med en etikett eller kommentar). Følg ganske enkelt
instruksjonene fra boten. Du trenger bare å gjøre dette én gang for alle repositorier som bruker CLA-en vår.

## Spørsmål?

Hvis du trenger hjelp med kurset eller oppsettet, kan du spørre i
[den dedikerte Discord-kanalen](https://aka.ms/foundry/discord).
Se [SUPPORT.md](SUPPORT.md) for veiledninger om oppsett og
instruksjoner for rapportering av reproduserbare feil eller forespørsler om funksjoner.

## Takk!

Bidragene dine gjør denne læreplanen bedre for alle. Takk for at du tar deg tid til å bidra!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->