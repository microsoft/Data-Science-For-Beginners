# Doprinos projektu Data Science for Beginners

Hvala vam na interesu za doprinos kurikulumu Data Science for Beginners! Dobrodošli su doprinosi zajednice.

## Sadržaj

- [Kodeks ponašanja](#code-of-conduct)
- [Kako mogu doprinijeti?](#how-can-i-contribute)
- [Početak rada](#getting-started)
- [Smjernice za doprinose](#contribution-guidelines)
- [Postupak za zahtjev za povlačenje promjena](#pull-request-process)
- [Smjernice za stil](#style-guidelines)
- [Ugovor o licenci za doprinositelje](#contributor-license-agreement)

## Kodeks ponašanja

Ovaj je projekt prihvatio [Microsoftov kodeks ponašanja za otvoreni kod](https://opensource.microsoft.com/codeofconduct/).
Dodatne informacije potražite u [čestim pitanjima o Kodeksu ponašanja](https://opensource.microsoft.com/codeofconduct/faq/)
ili se obratite na adresu [opencode@microsoft.com](mailto:opencode@microsoft.com) ako imate dodatnih pitanja ili komentara.

## Kako mogu doprinijeti?

### Prijava pogrešaka

Pitanja o tečaju ili postavljanju okruženja postavite u
[namjenskom Discord kanalu](https://aka.ms/foundry/discord).
Ako se pogreška može reproducirati u lekciji ili primjeru, provjerite postojeće
[prijave](https://github.com/microsoft/Data-Science-For-Beginners/issues) kako biste izbjegli duplikate.
Ako niste sigurni je li problem pogreška, pitajte na Discordu i navedite što ste pokušali.
Pri izradi prijave pogreške navedite što više pojedinosti:

- **Upotrijebite jasan i opisni naslov**
- **Opišite točne korake za reprodukciju problema**
- **Navedite konkretne primjere** (isječke koda, snimke zaslona)
- **Opišite ponašanje koje ste uočili i ono koje ste očekivali**
- **Navedite pojedinosti o svojem okruženju** (operacijski sustav, verziju Pythona, preglednik)

U prijave ili snimke zaslona nemojte uključivati vjerodajnice ni privatne podatke. Sumnju na
sigurnosne ranjivosti prijavite privatno, kako je opisano u datoteci [SECURITY.md](SECURITY.md).

### Prijedlozi poboljšanja

Prijedlozi poboljšanja dobrodošli su! Pri predlaganju poboljšanja:

- **Upotrijebite jasan i opisni naslov**
- **Navedite detaljan opis predloženog poboljšanja**
- **Objasnite zašto bi to poboljšanje bilo korisno**
- **Navedite slične značajke u drugim projektima, ako postoje**

### Doprinos dokumentaciji

Poboljšanja dokumentacije uvijek su dobrodošla:

- **Ispravite tipfelere i gramatičke pogreške**
- **Poboljšajte jasnoću objašnjenja**
- **Dodajte dokumentaciju koja nedostaje**
- **Ažurirajte zastarjele informacije**
- **Dodajte primjere ili slučajeve upotrebe**

### Doprinos kodu

Dobrodošli su doprinosi kodu, uključujući:

- **Nove lekcije ili vježbe**
- **Ispravke pogrešaka**
- **Poboljšanja postojećih bilježnica**
- **Nove skupove podataka ili primjere**
- **Poboljšanja aplikacije za kviz**

## Početak rada

### Preduvjeti

Prije doprinosa provjerite imate li:

1. GitHub račun
2. Git instaliran na sustavu
3. Python 3.12 ili 3.13 i root `requirements.txt` okruženje za lokalne lekcije iz Pythona
4. Node.js i npm (za doprinose aplikaciji za kviz)
5. Poznavanje strukture kurikuluma

Pogledajte [INSTALLATION.md](INSTALLATION.md) za detaljne upute za postavljanje.

### Izrada račve i kloniranje

1. **Izradite račvu repozitorija** na GitHubu
2. **Klonirajte svoju račvu** lokalno:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Dodajte udaljeni repozitorij izvornog projekta**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Izrada grane

Izradite novu granu za svoj rad:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Pravila imenovanja grana:

- `feature/` - Nove značajke ili lekcije
- `fix/` - Ispravci pogrešaka
- `docs/` - Promjene dokumentacije
- `refactor/` - Refaktoriranje koda

## Smjernice za doprinose

### Sadržaj lekcija

Pri dodavanju lekcija ili izmjeni postojećih:

1. **Slijedite postojeću strukturu**:
   - README.md sa sadržajem lekcije
   - Jupyter bilježnicu s vježbama
   - Zadatak (ako je primjenjivo)
   - Poveznicu na kvizove prije i nakon lekcije

2. **Uključite sljedeće elemente**:
   - Jasne ciljeve učenja
   - Objašnjenja korak po korak
   - Primjere koda s komentarima
   - Vježbe za uvježbavanje
   - Poveznice na dodatne resurse

3. **Osigurajte pristupačnost**:
   - Upotrebljavajte jasan i jednostavan jezik
   - Dodajte zamjenski tekst slikama
   - Uključite komentare u kod
   - Uzmite u obzir različite stilove učenja

### Jupyter bilježnice

1. **Očistite sve izlazne podatke** prije predaje promjena:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Uključite Markdown ćelije** s objašnjenjima

3. **Dosljedno oblikujte sadržaj**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Testirajte bilježnicu** u cijelosti prije slanja

### Python kod

Slijedite smjernice za stil [PEP 8](https://www.python.org/dev/peps/pep-0008/) :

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

### Doprinosi aplikaciji za kviz

Pri izmjeni aplikacije za kviz:

1. **Testirajte lokalno**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Pokrenite linter**:
   ```bash
   npm run lint
   ```

3. **Uspješno izgradite projekt**:
   ```bash
   npm run build
   ```

4. **Slijedite vodič za stil Vue.js** i postojeće obrasce

### Prijevodi

Pri dodavanju ili ažuriranju prijevoda:

1. Slijedite strukturu u mapi `translations/` folder
2. Naziv mape neka bude jezična oznaka (npr. `fr` za francuski)
3. Zadržite istu strukturu datoteka kao u engleskoj verziji
4. Ažurirajte poveznice kviza tako da uključuju parametar jezika: `?loc=fr`
5. Testirajte sve poveznice i oblikovanje

## Postupak za zahtjev za povlačenje promjena

### Prije slanja

1. **Ažurirajte svoju granu** najnovijim promjenama:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Testirajte svoje promjene**:
   - Pokrenite sve izmijenjene bilježnice
   - Testirajte aplikaciju za kviz ako ste je izmijenili
   - Provjerite rade li sve poveznice
   - Provjerite pravopisne i gramatičke pogreške

3. **Predajte svoje promjene**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Pišite jasne poruke za predaju:
   - Upotrebljavajte prezent („Add feature”, a ne „Added feature”)
   - Upotrebljavajte imperativ („Move cursor to...”, a ne „Moves cursor to...”)
   - Ograničite prvi redak na 72 znaka
   - Po potrebi navedite povezane prijave i zahtjeve za povlačenje promjena

4. **Pošaljite promjene u svoju račvu**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Izrada zahtjeva za povlačenje promjena

1. Otvorite [repozitorij](https://github.com/microsoft/Data-Science-For-Beginners)
2. Kliknite „Pull requests” → „New pull request”
3. Kliknite „compare across forks”
4. Odaberite svoju račvu i granu
5. Kliknite „Create pull request”

### Oblik naslova zahtjeva za povlačenje promjena

Upotrijebite jasne, opisne naslove u sljedećem obliku:

```text
[Component] Brief description
```

Primjeri:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Opis zahtjeva za povlačenje promjena

U opis zahtjeva za povlačenje promjena uključite:

- **Što**: Koje ste promjene napravili?
- **Zašto**: Zašto su te promjene potrebne?
- **Kako**: Kako ste implementirali promjene?
- **Testiranje**: Kako ste testirali promjene?
- **Snimke zaslona**: Uključite snimke zaslona za vizualne promjene
- **Povezane prijave**: Poveznica na povezane prijave (npr. „Fixes #123")

### Postupak pregleda

1. **Automatizirane provjere** pokrenut će se za vaš zahtjev za povlačenje promjena
2. **Održavatelji će pregledati** vaš doprinos
3. **Uzmite u obzir povratne informacije** tako da dodate nove predaje
4. Nakon odobrenja, **održavatelj će spojiti** vaš zahtjev za povlačenje promjena

### Nakon spajanja zahtjeva za povlačenje promjena

1. Izbrišite svoju granu:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Ažurirajte svoju račvu:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Smjernice za stil

### Markdown

- Dosljedno upotrebljavajte razine naslova
- Između odjeljaka ostavite prazne retke
- Upotrebljavajte blokove koda s oznakama jezika:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Dodajte zamjenski tekst slikama: `![Alt text](image.png)`
- Održavajte razumnu duljinu redaka (oko 80–100 znakova)

### Python

- Slijedite stilski vodič PEP 8
- Upotrebljavajte smislene nazive varijabli
- Dodajte docstringove funkcijama
- Po potrebi uključite naznake tipova:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Slijedite postojeće obrasce komponenti za Vue.js 3
- Upotrebljavajte priloženu konfiguraciju ESLinta
- Pišite modularne komponente koje se mogu ponovno upotrijebiti
- Dodajte komentare za složenu logiku

### Organizacija datoteka

- Povezane datoteke držite zajedno
- Upotrebljavajte opisne nazive datoteka
- Slijedite postojeću strukturu direktorija
- Nemojte predavati nepotrebne datoteke (.DS_Store, .pyc, node_modules, itd.)

## Ugovor o licenci za doprinositelje

Ovaj projekt pozdravlja doprinose i prijedloge. Za većinu doprinosa potrebno je
prihvatiti Ugovor o licenci za doprinositelje (CLA) kojim izjavljujete da imate pravo
i da nam doista dajete prava na upotrebu svojeg doprinosa. Pojedinosti potražite na
https://cla.microsoft.com.

Kada pošaljete zahtjev za povlačenje promjena, bot za CLA automatski će utvrditi trebate li
dostaviti CLA i u skladu s tim označiti zahtjev za povlačenje promjena (npr. oznakom, komentarom). Jednostavno slijedite
upute koje je bot dao. To ćete trebati učiniti samo jednom za sve repozitorije koji upotrebljavaju naš CLA.

## Imate pitanja?

Za pomoć s tečajem ili postavljanjem okruženja pitajte u
[namjenskom Discord kanalu](https://aka.ms/foundry/discord).
Pogledajte [SUPPORT.md](SUPPORT.md) za vodiče za postavljanje i
upute za prijavu pogrešaka koje se mogu reproducirati ili predlaganje novih značajki.

## Hvala!

Vaši doprinosi čine ovaj kurikulum boljim za sve. Hvala vam što ste odvojili vrijeme za doprinos.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->