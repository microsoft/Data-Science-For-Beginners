# Prispevanje k učnemu načrtu Podatkovna znanost za začetnike

Hvala za vaše zanimanje za prispevanje k učnemu načrtu Podatkovna znanost za začetnike! Veseli bomo prispevkov skupnosti.

## Kazalo vsebine

- [Kodeks ravnanja](#code-of-conduct)
- [Kako lahko prispevam?](#how-can-i-contribute)
- [Začetek](#getting-started)
- [Smernice za prispevke](#contribution-guidelines)
- [Postopek za zahteve za vključitev sprememb](#pull-request-process)
- [Smernice za slog](#style-guidelines)
- [Licenčna pogodba za prispevke](#contributor-license-agreement)

## Kodeks ravnanja

Ta projekt je sprejel [Microsoftov kodeks ravnanja za odprtokodne projekte](https://opensource.microsoft.com/codeofconduct/).
Za več informacij si oglejte [pogosta vprašanja o kodeksu ravnanja](https://opensource.microsoft.com/codeofconduct/faq/)
ali pišite na [opencode@microsoft.com](mailto:opencode@microsoft.com) če imate dodatna vprašanja ali komentarje.

## Kako lahko prispevam?

### Prijava napak

Za vprašanja o učnem načrtu ali nastavitvi vprašajte v
[namenskem kanalu Discord](https://aka.ms/foundry/discord).
Če ste naleteli na ponovljivo napako v lekciji ali vzorcu, preverite obstoječe
[težave](https://github.com/microsoft/Data-Science-For-Beginners/issues) da se izognete podvajanju.
Če niste prepričani, ali gre za napako, vprašajte na Discordu in navedite, kaj ste poskusili.
Pri prijavi napake navedite čim več podrobnosti:

- **Uporabite jasen in opisni naslov**
- **Opišite natančne korake za ponovitev težave**
- **Navedite konkretne primere** (izseke kode, posnetke zaslona)
- **Opišite opaženo vedenje in pričakovani rezultat**
- **Navedite podrobnosti o svojem okolju** (operacijski sistem, različica Pythona, brskalnik)

V prijavah ali posnetkih zaslona ne navajajte poverilnic ali zasebnih podatkov. Domnevne
varnostne ranljivosti prijavite zasebno, kot je opisano v datoteki [SECURITY.md](SECURITY.md).

### Predlogi za izboljšave

Veseli bomo predlogov za izboljšave! Pri predlaganju izboljšav:

- **Uporabite jasen in opisni naslov**
- **Podrobno opišite predlagano izboljšavo**
- **Pojasnite, zakaj bi bila ta izboljšava koristna**
- **Po potrebi navedite podobne funkcije v drugih projektih**

### Prispevanje k dokumentaciji

Izboljšave dokumentacije so vedno dobrodošle:

- **Popravite tipkarske in slovnične napake**
- **Izboljšajte jasnost pojasnil**
- **Dodajte manjkajočo dokumentacijo**
- **Posodobite zastarele informacije**
- **Dodajte primere ali primere uporabe**

### Prispevanje kode

Veseli bomo prispevkov kode, med drugim:

- **novih lekcij ali vaj**
- **popravkov napak**
- **izboljšav obstoječih zvezkov**
- **novih naborov podatkov ali primerov**
- **izboljšav kvizne aplikacije**

## Začetek

### Predpogoji

Pred prispevanjem se prepričajte, da imate:

1. račun GitHub
2. nameščen Git
3. Python 3.12 ali 3.13 in root `requirements.txt` okolje za lokalne lekcije v Pythonu
4. Node.js in npm (za prispevke kvizni aplikaciji)
5. poznavanje strukture učnega načrta

Oglejte si [INSTALLATION.md](INSTALLATION.md) za podrobna navodila za nastavitev.

### Ustvarjanje razcepa in kloniranje

1. **Razcep ustvari v repozitoriju** na GitHubu
2. **Klonirajte svoj razcep** lokalno:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Dodajte oddaljeni repozitorij upstream**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Ustvarjanje veje

Ustvarite novo vejo za svoje delo:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Dogovori za poimenovanje vej:

- `feature/` - Nove funkcije ali lekcije
- `fix/` - Popravki napak
- `docs/` - Spremembe dokumentacije
- `refactor/` - Preoblikovanje kode

## Smernice za prispevke

### Vsebina lekcij

Pri prispevanju lekcij ali spreminjanju obstoječih:

1. **Upoštevajte obstoječo strukturo**:
   - README.md z vsebino lekcije
   - zvezek Jupyter z vajami
   - naloga (če je ustrezno)
   - povezava do kvizov pred lekcijo in po njej

2. **Vključite naslednje elemente**:
   - jasne učne cilje
   - razlage po korakih
   - primere kode s komentarji
   - vaje za utrjevanje
   - povezave do dodatnih virov

3. **Zagotovite dostopnost**:
   - Uporabljajte jasen in preprost jezik
   - Slike opremite z nadomestnim besedilom
   - Vključite komentarje v kodi
   - Upoštevajte različne učne sloge

### Zvezki Jupyter

1. **Počistite vse izhode** pred potrditvijo sprememb:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Vključite celice Markdown** z razlagami

3. **Uporabljajte dosledno oblikovanje**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Temeljito preizkusite zvezek** pred oddajo

### Koda Python

Upoštevajte slogovne smernice [PEP 8](https://www.python.org/dev/peps/pep-0008/) :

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

### Prispevki kvizni aplikaciji

Pri spreminjanju kvizne aplikacije:

1. **Preizkusite lokalno**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Zaženite linter**:
   ```bash
   npm run lint
   ```

3. **Uspešno izvedite gradnjo**:
   ```bash
   npm run build
   ```

4. **Upoštevajte slogovni priročnik Vue.js** in obstoječe vzorce

### Prevodi

Pri dodajanju ali posodabljanju prevodov:

1. Upoštevajte strukturo v mapi `translations/` mapa
2. Kot ime mape uporabite jezikovno kodo (npr. `fr` za francoščino)
3. Ohranite enako strukturo datotek kot v angleški različici
4. Posodobite povezave kviza tako, da vključujejo parameter jezika: `?loc=fr`
5. Preizkusite vse povezave in oblikovanje

## Postopek za zahteve za vključitev sprememb

### Pred oddajo

1. **Posodobite svojo vejo** z najnovejšimi spremembami:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Preizkusite svoje spremembe**:
   - Zaženite vse spremenjene zvezke
   - Če ste spremenili kvizno aplikacijo, jo preizkusite
   - Preverite, ali vse povezave delujejo
   - Preverite črkovalne in slovnične napake

3. **Potrdite svoje spremembe**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Pišite jasna sporočila potrditev:
   - Uporabljajte sedanjik (»Add feature«, ne »Added feature«)
   - Uporabljajte velelni naklon (»Move cursor to...«, ne »Moves cursor to...«)
   - Prvo vrstico omejite na 72 znakov
   - Po potrebi navedite težave in zahteve za vključitev sprememb

4. **Potisnite spremembe v svoj razcep**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Ustvarjanje zahteve za vključitev sprememb

1. Odprite [repozitorij](https://github.com/microsoft/Data-Science-For-Beginners)
2. Kliknite »Pull requests« → »New pull request«
3. Kliknite »compare across forks«
4. Izberite svoj razcep in vejo
5. Kliknite »Create pull request«

### Oblika naslova zahteve za vključitev sprememb

Uporabite jasne, opisne naslove v naslednji obliki:

```text
[Component] Brief description
```

Primeri:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Opis zahteve za vključitev sprememb

V opis zahteve za vključitev sprememb vključite:

- **Kaj**: Katere spremembe ste naredili?
- **Zakaj**: Zakaj so te spremembe potrebne?
- **Kako**: Kako ste izvedli spremembe?
- **Testiranje**: Kako ste preizkusili spremembe?
- **Posnetki zaslona**: Pri vizualnih spremembah priložite posnetke zaslona
- **Povezane težave**: Povezava do povezanih težav (npr. "Odpravi #123")

### Postopek pregleda

1. **Samodejni pregledi** bodo izvedeni za vašo zahtevo za vključitev sprememb
2. **Vzdrževalci bodo pregledali** vaš prispevek
3. **Upoštevajte povratne informacije** in dodajte nove potrditve
4. Ko bo zahteva odobrena, bo **vzdrževalec združil** vašo zahtevo za vključitev sprememb

### Ko bo vaša zahteva za vključitev sprememb združena

1. Izbrišite svojo vejo:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Posodobite svoj razcep:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Smernice za slog

### Markdown

- Dosledno uporabljajte ravni naslovov
- Med razdelki pustite prazne vrstice
- Uporabljajte bloke kode z oznakami jezika:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Slike opremite z nadomestnim besedilom: `![Alt text](image.png)`
- Vrstice naj bodo primerno dolge (približno 80–100 znakov)

### Python

- Upoštevajte slogovne smernice PEP 8
- Uporabljajte smiselna imena spremenljivk
- Funkcijam dodajte docstringe
- Po potrebi vključite namige za tipe:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Upoštevajte obstoječe vzorce komponent Vue.js 3
- Uporabite priloženo konfiguracijo ESLint
- Pišite modularne komponente za ponovno uporabo
- Za zapleteno logiko dodajte komentarje

### Organizacija datotek

- Sorodne datoteke hranite skupaj
- Uporabljajte opisna imena datotek
- Upoštevajte obstoječo strukturo imenikov
- Ne potrjujte nepotrebnih datotek (.DS_Store, .pyc, node_modules, itd.)

## Licenčna pogodba za prispevke

Ta projekt sprejema prispevke in predloge. Za večino prispevkov morate
sprejeti licenčno pogodbo za prispevke (CLA) in izjaviti, da imate pravico
ter nam to pravico tudi podeliti, da lahko uporabimo vaš prispevek. Za podrobnosti obiščite
https://cla.microsoft.com.

Ko oddate zahtevo za vključitev sprememb, bo bot CLA samodejno ugotovil, ali morate
predložiti CLA, in ustrezno označil zahtevo za vključitev sprememb (npr. z oznako ali komentarjem). Preprosto upoštevajte
navodila, ki jih poda bot. To boste morali storiti samo enkrat za vse repozitorije, ki uporabljajo naš CLA.

## Vprašanja?

Za pomoč pri učnem načrtu ali nastavitvi vprašajte v
[namenskem kanalu Discord](https://aka.ms/foundry/discord).
Oglejte si [SUPPORT.md](SUPPORT.md) za vodnike za nastavitev in
navodila za prijavo ponovljivih napak ali predlaganje novih funkcij.

## Hvala!

Zaradi vaših prispevkov je ta učni načrt boljši za vse. Hvala, ker ste si vzeli čas za prispevanje!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->