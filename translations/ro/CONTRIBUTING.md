# Contribuții la Data Science for Beginners

Vă mulțumim pentru interesul de a contribui la programa Data Science for Beginners! Contribuțiile comunității sunt binevenite.

## Cuprins

- [Cod de conduită](#code-of-conduct)
- [Cum pot contribui?](#how-can-i-contribute)
- [Primii pași](#getting-started)
- [Ghid pentru contribuții](#contribution-guidelines)
- [Procesul de trimitere a unei solicitări pull](#pull-request-process)
- [Ghid de stil](#style-guidelines)
- [Acordul de licență pentru contribuitori](#contributor-license-agreement)

## Cod de conduită

Acest proiect a adoptat [Codul de conduită pentru proiectele open source Microsoft](https://opensource.microsoft.com/codeofconduct/).
Pentru mai multe informații, consultați [Întrebări frecvente despre Codul de conduită](https://opensource.microsoft.com/codeofconduct/faq/)
sau contactați [opencode@microsoft.com](mailto:opencode@microsoft.com) dacă aveți întrebări sau comentarii suplimentare.

## Cum pot contribui?

### Raportarea erorilor

Pentru întrebări despre curs sau configurare, întrebați în
[canalul Discord dedicat](https://aka.ms/foundry/discord).
Pentru o eroare reproductibilă dintr-o lecție sau un exemplu, verificați
[problemele existente](https://github.com/microsoft/Data-Science-For-Beginners/issues) pentru a evita duplicatele.
Dacă nu sunteți sigur dacă problema este o eroare, întrebați pe Discord și spuneți ce ați încercat.
Când creați un raport de eroare, includeți cât mai multe detalii posibil:

- **Folosiți un titlu clar și descriptiv**
- **Descrieți pașii exacți pentru a reproduce problema**
- **Oferiți exemple concrete** (fragmente de cod, capturi de ecran)
- **Descrieți comportamentul observat și ce vă așteptați să se întâmple**
- **Includeți detalii despre mediul dvs.** (sistemul de operare, versiunea Python, browserul)

Nu includeți acreditări sau date private în rapoarte ori capturi de ecran. Raportați vulnerabilitățile de
securitate suspectate în mod privat, conform descrierii din [SECURITY.md](SECURITY.md).

### Propunerea de îmbunătățiri

Propunerile de îmbunătățire sunt binevenite! Când propuneți îmbunătățiri:

- **Folosiți un titlu clar și descriptiv**
- **Oferiți o descriere detaliată a îmbunătățirii propuse**
- **Explicați de ce ar fi utilă această îmbunătățire**
- **Enumerați funcții similare din alte proiecte, dacă este cazul**

### Contribuții la documentație

Îmbunătățirile documentației sunt întotdeauna apreciate:

- **Corectați greșelile de scriere și gramaticale**
- **Îmbunătățiți claritatea explicațiilor**
- **Adăugați documentația lipsă**
- **Actualizați informațiile învechite**
- **Adăugați exemple sau cazuri de utilizare**

### Contribuții la cod

Contribuțiile la cod sunt binevenite, inclusiv:

- **Lecții sau exerciții noi**
- **Corectări de erori**
- **Îmbunătățiri ale notebookurilor existente**
- **Seturi de date sau exemple noi**
- **Îmbunătățiri ale aplicației de chestionare**

## Primii pași

### Cerințe preliminare

Înainte de a contribui, asigurați-vă că aveți:

1. Un cont GitHub
2. Git instalat pe sistemul dvs.
3. Python 3.12 sau 3.13 și mediul root `requirements.txt` pentru lecțiile Python locale
4. Node.js și npm (pentru contribuțiile la aplicația de chestionare)
5. Familiaritate cu structura programei

Consultați [INSTALLATION.md](INSTALLATION.md) pentru instrucțiuni detaliate de configurare.

### Creați un fork și clonați depozitul

1. **Creați un fork al depozitului** pe GitHub
2. **Clonați fork-ul** local:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Adăugați depozitul remote din amonte**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Creați o ramură

Creați o ramură nouă pentru lucrul dvs.:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Convenții de denumire a ramurilor:

- `feature/` - Funcții sau lecții noi
- `fix/` - Corectări de erori
- `docs/` - Modificări ale documentației
- `refactor/` - Refactorizarea codului

## Ghid pentru contribuții

### Conținutul lecțiilor

Când contribuiți cu lecții sau le modificați pe cele existente:

1. **Respectați structura existentă**:
   - README.md cu conținutul lecției
   - Notebook Jupyter cu exerciții
   - Temă (dacă este cazul)
   - Link către chestionarele de dinainte și de după lecție

2. **Includeți următoarele elemente**:
   - Obiective de învățare clare
   - Explicații pas cu pas
   - Exemple de cod cu comentarii
   - Exerciții de practică
   - Linkuri către resurse suplimentare

3. **Asigurați accesibilitatea**:
   - Folosiți un limbaj clar și simplu
   - Adăugați text alternativ pentru imagini
   - Includeți comentarii în cod
   - Luați în considerare diferite stiluri de învățare

### Pentru notebookurile Jupyter

1. **Ștergeți toate rezultatele** înainte de a face commit:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Includeți celule Markdown** cu explicații

3. **Folosiți o formatare consecventă**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Testați complet notebookul** înainte de a-l trimite

### Pentru cod Python

Respectați [PEP 8](https://www.python.org/dev/peps/pep-0008/) ghidul de stil:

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

### Pentru contribuții la aplicația de chestionare

Când modificați aplicația de chestionare:

1. **Testați local**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Rulați linterul**:
   ```bash
   npm run lint
   ```

3. **Asigurați-vă că compilarea reușește**:
   ```bash
   npm run build
   ```

4. **Respectați ghidul de stil Vue.js** și modelele existente

### Pentru traduceri

Când adăugați sau actualizați traduceri:

1. Urmați structura din dosarul `translations/` dosar
2. Folosiți codul limbii ca nume de dosar (de ex., `fr` pentru franceză)
3. Păstrați aceeași structură de fișiere ca în versiunea în engleză
4. Actualizați linkurile chestionarelor pentru a include parametrul de limbă: `?loc=fr`
5. Testați toate linkurile și formatarea

## Procesul de trimitere a unei solicitări pull

### Înainte de trimitere

1. **Actualizați ramura** cu cele mai recente modificări:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Testați modificările**:
   - Rulați toate notebookurile modificate
   - Testați aplicația de chestionare dacă a fost modificată
   - Verificați dacă toate linkurile funcționează
   - Verificați dacă există greșeli de scriere sau gramaticale

3. **Faceți commit la modificări**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Scrieți mesaje de commit clare:
   - Folosiți timpul prezent („Add feature”, nu „Added feature”)
   - Folosiți modul imperativ („Move cursor to...”, nu „Moves cursor to...”)
   - Limitați prima linie la 72 de caractere
   - Faceți referire la probleme și solicitări pull când este cazul

4. **Trimiteți modificările în fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Crearea solicitării pull

1. Accesați depozitul [depozitul](https://github.com/microsoft/Data-Science-For-Beginners)
2. Faceți clic pe „Pull requests” → „New pull request”
3. Faceți clic pe „compare across forks”
4. Selectați fork-ul și ramura dvs.
5. Faceți clic pe „Create pull request”

### Formatul titlului solicitării pull

Folosiți titluri clare și descriptive, respectând acest format:

```text
[Component] Brief description
```

Exemple:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Descrierea solicitării pull

Includeți în descrierea solicitării pull:

- **Ce**: Ce modificări ați făcut?
- **De ce**: De ce sunt necesare aceste modificări?
- **Cum**: Cum ați implementat modificările?
- **Testare**: Cum ați testat modificările?
- **Capturi de ecran**: Includeți capturi de ecran pentru modificările vizuale
- **Probleme asociate**: Link către problemele asociate (de ex., „Fixes #123")

### Procesul de examinare

1. **Verificările automate** vor fi rulate pentru solicitarea pull
2. **Responsabilii proiectului vă vor examina** contribuția
3. **Răspundeți la feedback** făcând commituri suplimentare
4. După aprobare, un **responsabil al proiectului va integra** solicitarea dvs. pull

### După integrarea solicitării pull

1. Ștergeți ramura:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Actualizați fork-ul:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Ghid de stil

### Markdown

- Folosiți niveluri consecvente pentru titluri
- Lăsați linii goale între secțiuni
- Folosiți blocuri de cod cu indicarea limbajului:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Adăugați text alternativ imaginilor: `![Alt text](image.png)`
- Păstrați o lungime rezonabilă a liniilor (în jur de 80-100 de caractere)

### Python

- Respectați ghidul de stil PEP 8
- Folosiți nume descriptive pentru variabile
- Adăugați docstringuri funcțiilor
- Includeți adnotări de tip acolo unde este potrivit:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Respectați modelele existente pentru componentele Vue.js 3
- Folosiți configurația ESLint furnizată
- Scrieți componente modulare și reutilizabile
- Adăugați comentarii pentru logica complexă

### Organizarea fișierelor

- Păstrați fișierele asociate împreună
- Folosiți nume descriptive pentru fișiere
- Respectați structura de directoare existentă
- Nu includeți în commit fișiere inutile (.DS_Store, .pyc, node_modules, etc.)

## Acordul de licență pentru contribuitori

Acest proiect încurajează contribuțiile și sugestiile. Pentru majoritatea contribuțiilor, trebuie să
acceptați un Acord de licență pentru contribuitori (CLA) prin care declarați că aveți dreptul să
și că acordați efectiv drepturile de utilizare a contribuției dvs. Pentru detalii, vizitați
https://cla.microsoft.com.

Când trimiteți o solicitare pull, un bot CLA va stabili automat dacă trebuie să
furnizați un CLA și va adăuga marcajele corespunzătoare solicitării pull (de ex., etichetă, comentariu). Urmați pur și simplu
instrucțiunile oferite de bot. Va trebui să faceți acest lucru o singură dată pentru toate depozitele care folosesc CLA-ul nostru.

## Întrebări?

Pentru ajutor cu cursul sau configurarea, întrebați în
[canalul Discord dedicat](https://aka.ms/foundry/discord).
Consultați [SUPPORT.md](SUPPORT.md) pentru ghiduri de configurare și
instrucțiuni pentru raportarea erorilor reproductibile sau solicitarea de funcționalități.

## Vă mulțumim!

Contribuțiile dvs. îmbunătățesc această programă pentru toată lumea. Vă mulțumim că vă faceți timp să contribuiți!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->