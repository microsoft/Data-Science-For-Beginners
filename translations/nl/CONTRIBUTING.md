# Bijdragen aan Data Science for Beginners

Bedankt voor je interesse om bij te dragen aan het curriculum Data Science for Beginners! Bijdragen vanuit de community zijn welkom.

## Inhoudsopgave

- [Gedragscode](#code-of-conduct)
- [Hoe kan ik bijdragen?](#how-can-i-contribute)
- [Aan de slag](#getting-started)
- [Richtlijnen voor bijdragen](#contribution-guidelines)
- [Pullrequestproces](#pull-request-process)
- [Stijlr richtlijnen](#style-guidelines)
- [Licentieovereenkomst voor bijdragers](#contributor-license-agreement)

## Gedragscode

Dit project heeft de [Microsoft Open Source-gedragscode](https://opensource.microsoft.com/codeofconduct/).
Zie voor meer informatie de [veelgestelde vragen over de gedragscode](https://opensource.microsoft.com/codeofconduct/faq/)
of neem contact op met [opencode@microsoft.com](mailto:opencode@microsoft.com) voor aanvullende vragen of opmerkingen.

## Hoe kan ik bijdragen?

### Bugs melden

Stel vragen over de cursus of de installatie in het
[speciaal daarvoor bestemde Discord-kanaal](https://aka.ms/foundry/discord).
Controleer voor een reproduceerbare bug in een les of voorbeeld de bestaande
[issues](https://github.com/microsoft/Data-Science-For-Beginners/issues) om dubbele meldingen te voorkomen.
Weet je niet zeker of het probleem een bug is? Vraag het in Discord en vertel wat je hebt geprobeerd.
Vermeld bij het melden van een bug zoveel mogelijk details:

- **Gebruik een duidelijke en beschrijvende titel**
- **Beschrijf de exacte stappen om het probleem te reproduceren**
- **Geef specifieke voorbeelden** (codefragmenten, schermafbeeldingen)
- **Beschrijf het waargenomen gedrag en wat je had verwacht**
- **Vermeld details over je omgeving** (besturingssysteem, Python-versie, browser)

Vermeld geen inloggegevens of privégegevens in meldingen of schermafbeeldingen. Meld vermoedelijke
beveiligingsproblemen privé, zoals beschreven in [SECURITY.md](SECURITY.md).

### Verbeteringen voorstellen

Suggesties voor verbeteringen zijn welkom! Houd bij het voorstellen van verbeteringen rekening met het volgende:

- **Gebruik een duidelijke en beschrijvende titel**
- **Geef een gedetailleerde beschrijving van de voorgestelde verbetering**
- **Leg uit waarom deze verbetering nuttig zou zijn**
- **Vermeld vergelijkbare functies in andere projecten, indien van toepassing**

### Bijdragen aan de documentatie

Verbeteringen aan de documentatie zijn altijd welkom:

- **Verbeter typ- en grammaticafouten**
- **Maak uitleg duidelijker**
- **Voeg ontbrekende documentatie toe**
- **Werk verouderde informatie bij**
- **Voeg voorbeelden of gebruikssituaties toe**

### Bijdragen aan de code

Bijdragen aan de code zijn welkom, waaronder:

- **Nieuwe lessen of oefeningen**
- **Bugfixes**
- **Verbeteringen aan bestaande notebooks**
- **Nieuwe datasets of voorbeelden**
- **Verbeteringen aan de quizapplicatie**

## Aan de slag

### Vereisten

Zorg voordat je bijdraagt dat je het volgende hebt:

1. Een GitHub-account
2. Git geïnstalleerd op je systeem
3. Python 3.12 of 3.13 en de hoofdmap `requirements.txt` omgeving voor lokale Python-lessen
4. Node.js en npm (voor bijdragen aan de quizapp)
5. Bekendheid met de structuur van het curriculum

Zie [INSTALLATION.md](INSTALLATION.md) voor gedetailleerde installatie-instructies.

### Forken en klonen

1. **Fork de repository** op GitHub
2. **Kloon je fork** lokaal:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Voeg de upstream-remote toe**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Een branch maken

Maak een nieuwe branch voor je werk:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Conventies voor branchnamen:

- `feature/` - Nieuwe functies of lessen
- `fix/` - Bugfixes
- `docs/` - Documentatiewijzigingen
- `refactor/` - Code refactoren

## Richtlijnen voor bijdragen

### Voor lesmateriaal

Houd bij het bijdragen aan lessen of het aanpassen van bestaande lessen rekening met het volgende:

1. **Volg de bestaande structuur**:
   - README.md met lesmateriaal
   - Jupyter-notebook met oefeningen
   - Opdracht (indien van toepassing)
   - Link naar toetsen vooraf en achteraf

2. **Neem de volgende onderdelen op**:
   - Duidelijke leerdoelen
   - Stapsgewijze uitleg
   - Codevoorbeelden met opmerkingen
   - Oefeningen om mee te oefenen
   - Links naar aanvullende bronnen

3. **Zorg voor toegankelijkheid**:
   - Gebruik duidelijke, eenvoudige taal
   - Voeg alternatieve tekst toe aan afbeeldingen
   - Voeg opmerkingen toe aan code
   - Houd rekening met verschillende leerstijlen

### Voor Jupyter-notebooks

1. **Wis alle uitvoer** voordat je wijzigingen vastlegt:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Voeg Markdown-cellen toe** met uitleg

3. **Gebruik consistente opmaak**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Test je notebook** volledig voordat je het indient

### Voor Python-code

Volg de [PEP 8](https://www.python.org/dev/peps/pep-0008/) stijlr ichtlijnen:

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

### Voor bijdragen aan de quizapp

Houd bij het aanpassen van de quizapplicatie rekening met het volgende:

1. **Test lokaal**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Voer de linter uit**:
   ```bash
   npm run lint
   ```

3. **Zorg dat de build slaagt**:
   ```bash
   npm run build
   ```

4. **Volg de Vue.js-stijlgids** en bestaande patronen

### Voor vertalingen

Houd bij het toevoegen of bijwerken van vertalingen rekening met het volgende:

1. Volg de structuur in de `translations/` map
2. Gebruik de taalcode als mapnaam (bijv. `fr` voor Frans)
3. Behoud dezelfde bestandsstructuur als de Engelse versie
4. Werk quizlinks bij zodat ze de taalparameter bevatten: `?loc=fr`
5. Test alle links en de opmaak

## Pullrequestproces

### Voordat je indient

1. **Werk je branch bij** met de nieuwste wijzigingen:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Test je wijzigingen**:
   - Voer alle aangepaste notebooks uit
   - Test de quizapp als die is aangepast
   - Controleer of alle links werken
   - Controleer op spel- en grammaticafouten

3. **Leg je wijzigingen vast**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Schrijf duidelijke commitberichten:
   - Gebruik de tegenwoordige tijd ("Add feature" en niet "Added feature")
   - Gebruik de gebiedende wijs ("Move cursor to..." en niet "Moves cursor to...")
   - Beperk de eerste regel tot 72 tekens
   - Verwijs indien relevant naar issues en pullrequests

4. **Push naar je fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

### De pullrequest aanmaken

1. Ga naar de [repository](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klik op "Pull requests" → "New pull request"
3. Klik op "compare across forks"
4. Selecteer je fork en branch
5. Klik op "Create pull request"

### Opmaak van de PR-titel

Gebruik duidelijke, beschrijvende titels volgens deze opmaak:

```text
[Component] Brief description
```

Voorbeelden:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### PR-beschrijving

Vermeld het volgende in je PR-beschrijving:

- **Wat**: Welke wijzigingen heb je aangebracht?
- **Waarom**: Waarom zijn deze wijzigingen nodig?
- **Hoe**: Hoe heb je de wijzigingen geïmplementeerd?
- **Testen**: Hoe heb je de wijzigingen getest?
- **Schermafbeeldingen**: Voeg schermafbeeldingen toe voor visuele wijzigingen
- **Gerelateerde issues**: Link naar gerelateerde issues (bijv. "Fixes #123")

### Beoordelingsproces

1. **Geautomatiseerde controles** worden uitgevoerd voor je PR
2. **Onderhouders beoordelen** je bijdrage
3. **Verwerk feedback** door extra commits te maken
4. Na goedkeuring zal een **onderhouder je PR samenvoegen** je PR

### Nadat je PR is samengevoegd

1. Verwijder je branch:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Werk je fork bij:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Stijlr ichtlijnen

### Markdown

- Gebruik consistente kopniveaus
- Laat lege regels tussen secties
- Gebruik codeblokken met taalaanduidingen:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Voeg alternatieve tekst toe aan afbeeldingen: `![Alt text](image.png)`
- Houd regels redelijk kort (ongeveer 80-100 tekens)

### Python

- Volg de PEP 8-stijlgids
- Gebruik betekenisvolle variabelenamen
- Voeg docstrings toe aan functies
- Voeg waar nodig typeaanduidingen toe:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Volg de bestaande Vue.js 3-patroon voor componenten
- Gebruik de meegeleverde ESLint-configuratie
- Schrijf modulaire, herbruikbare componenten
- Voeg opmerkingen toe bij complexe logica

### Bestandsorganisatie

- Houd verwante bestanden bij elkaar
- Gebruik beschrijvende bestandsnamen
- Volg de bestaande mappenstructuur
- Leg geen onnodige bestanden vast (.DS_Store, .pyc, node_modules, enz.)

## Licentieovereenkomst voor bijdragers

Dit project verwelkomt bijdragen en suggesties. Voor de meeste bijdragen moet je
akkoord gaan met een licentieovereenkomst voor bijdragers (CLA) waarin je verklaart dat je het recht hebt om,
en dit ook daadwerkelijk doet, ons het recht te verlenen je bijdrage te gebruiken. Ga voor meer informatie naar
https://cla.microsoft.com.

Wanneer je een pullrequest indient, bepaalt een CLA-bot automatisch of je
een CLA moet verstrekken en voorziet de PR van de juiste aanduiding (bijv. label, opmerking). Volg gewoon de
instructies van de bot. Dit hoef je slechts één keer te doen voor alle repositories die onze CLA gebruiken.

## Vragen?

Vraag om hulp bij de cursus of installatie in het
[speciaal daarvoor bestemde Discord-kanaal](https://aka.ms/foundry/discord).
Zie [SUPPORT.md](SUPPORT.md) voor installatiehandleidingen en
instructies voor het melden van reproduceerbare bugs of het aanvragen van functies.

## Bedankt!

Dankzij jouw bijdragen wordt dit curriculum voor iedereen beter. Bedankt dat je de tijd neemt om bij te dragen.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->