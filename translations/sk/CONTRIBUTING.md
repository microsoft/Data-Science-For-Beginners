# Prispievanie k Data Science for Beginners

Ďakujeme za váš záujem prispieť k učebným osnovám Data Science for Beginners! Príspevky komunity vítame.

## Obsah

- [Kódex správania](#code-of-conduct)
- [Ako môžem prispieť?](#how-can-i-contribute)
- [Začíname](#getting-started)
- [Pokyny na prispievanie](#contribution-guidelines)
- [Postup pri vytváraní žiadosti o stiahnutie zmien](#pull-request-process)
- [Pokyny pre štýl](#style-guidelines)
- [Licenčná zmluva pre prispievateľov](#contributor-license-agreement)

## Kódex správania

Tento projekt prijal [Kódex správania pre open source od spoločnosti Microsoft](https://opensource.microsoft.com/codeofconduct/).
Ďalšie informácie nájdete v [často kladených otázkach ku kódexu správania](https://opensource.microsoft.com/codeofconduct/faq/)
alebo sa obráťte na adresu [opencode@microsoft.com](mailto:opencode@microsoft.com) ak máte ďalšie otázky alebo pripomienky.

## Ako môžem prispieť?

### Nahlasovanie chýb

Ak máte otázky k učebným osnovám alebo nastaveniu, opýtajte sa v
[vyhradenom kanáli Discord](https://aka.ms/foundry/discord).
V prípade reprodukovateľnej chyby v lekcii alebo ukážke si pozrite existujúce
[problémy](https://github.com/microsoft/Data-Science-For-Beginners/issues) aby ste predišli duplicitným hláseniam.
Ak si nie ste istí, či ide o chybu, opýtajte sa na Discorde a uveďte, čo ste už skúsili.
Pri nahlasovaní chyby uveďte čo najviac podrobností:

- **Použite jasný a výstižný názov**
- **Opíšte presné kroky na reprodukovanie problému**
- **Uveďte konkrétne príklady** (úryvky kódu, snímky obrazovky)
- **Opíšte pozorované správanie a uveďte, čo ste očakávali**
- **Uveďte podrobnosti o svojom prostredí** (operačný systém, verzia Pythonu, prehliadač)

V hláseniach ani na snímkach obrazovky neuvádzajte prihlasovacie údaje ani súkromné údaje. Podozrenie na
bezpečnostné zraniteľnosti nahlasujte súkromne podľa pokynov v súbore [SECURITY.md](SECURITY.md).

### Navrhovanie vylepšení

Návrhy na vylepšenia vítame! Pri navrhovaní vylepšení:

- **Použite jasný a výstižný názov**
- **Podrobne opíšte navrhované vylepšenie**
- **Vysvetlite, prečo by bolo toto vylepšenie užitočné**
- **V prípade potreby uveďte podobné funkcie v iných projektoch**

### Prispievanie k dokumentácii

Vylepšenia dokumentácie vždy vítame:

- **Opravujte preklepy a gramatické chyby**
- **Zlepšujte zrozumiteľnosť vysvetlení**
- **Dopĺňajte chýbajúcu dokumentáciu**
- **Aktualizujte zastarané informácie**
- **Pridávajte príklady alebo prípady použitia**

### Prispievanie kódom

Vítame príspevky s kódom vrátane:

- **nových lekcií alebo cvičení**
- **opráv chýb**
- **vylepšení existujúcich zápisníkov**
- **nových množín údajov alebo príkladov**
- **vylepšení kvízovej aplikácie**

## Začíname

### Predpoklady

Pred prispievaním sa uistite, že máte:

1. účet GitHub
2. nainštalovaný Git
3. Python 3.12 alebo 3.13 a koreňové `requirements.txt` prostredie pre lokálne lekcie v Pythone
4. Node.js a npm (ak prispievate do kvízovej aplikácie)
5. znalosť štruktúry učebných osnov

Pozrite si [INSTALLATION.md](INSTALLATION.md) kde nájdete podrobné pokyny na nastavenie.

### Vytvorenie forku a klonovanie

1. **Vytvorte fork repozitára** na GitHube
2. **Klonujte svoj fork** lokálne:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Pridajte vzdialený repozitár upstream**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Vytvorenie vetvy

Vytvorte novú vetvu pre svoju prácu:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Konvencie pomenovania vetiev:

- `feature/` - Nové funkcie alebo lekcie
- `fix/` - Opravy chýb
- `docs/` - Zmeny dokumentácie
- `refactor/` - Refaktoring kódu

## Pokyny na prispievanie

### Obsah lekcií

Pri prispievaní lekciami alebo úpravách existujúcich lekcií:

1. **Dodržiavajte existujúcu štruktúru**:
   - README.md s obsahom lekcie
   - zápisník Jupyter s cvičeniami
   - zadanie (ak je to relevantné)
   - odkazy na kvízy pred lekciou a po nej

2. **Zahrňte tieto prvky**:
   - jasne stanovené vzdelávacie ciele
   - vysvetlenia krok za krokom
   - príklady kódu s komentármi
   - cvičenia na precvičenie
   - odkazy na ďalšie zdroje

3. **Dbajte na prístupnosť**:
   - Používajte jasný a jednoduchý jazyk
   - Pridávajte alternatívny text k obrázkom
   - Zahŕňajte komentáre ku kódu
   - Zohľadňujte rôzne štýly učenia

### Zápisníky Jupyter

1. **Vymažte všetky výstupy** pred odovzdaním:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Zahrňte bunky Markdown** s vysvetleniami

3. **Používajte jednotné formátovanie**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Otestujte svoj zápisník** dôkladne pred odovzdaním

### Kód v jazyku Python

Dodržiavajte [PEP 8](https://www.python.org/dev/peps/pep-0008/) pokyny pre štýl:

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

### Príspevky do kvízovej aplikácie

Pri úprave kvízovej aplikácie:

1. **Otestujte ju lokálne**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Spustite linter**:
   ```bash
   npm run lint
   ```

3. **Úspešne zostavte projekt**:
   ```bash
   npm run build
   ```

4. **Dodržiavajte príručku štýlu Vue.js** a existujúce vzory

### Preklady

Pri pridávaní alebo aktualizácii prekladov:

1. Dodržiavajte štruktúru v priečinku `translations/` priečinku
2. Ako názov priečinka použite kód jazyka (napr. `fr` pre francúzštinu)
3. Zachovajte rovnakú štruktúru súborov ako v anglickej verzii
4. Aktualizujte odkazy na kvízy tak, aby obsahovali parameter jazyka: `?loc=fr`
5. Otestujte všetky odkazy a formátovanie

## Postup pri vytváraní žiadosti o stiahnutie zmien

### Pred odoslaním

1. **Aktualizujte svoju vetvu** najnovšími zmenami:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Otestujte svoje zmeny**:
   - Spustite všetky upravené zápisníky
   - Ak ste upravili kvízovú aplikáciu, otestujte ju
   - Overte funkčnosť všetkých odkazov
   - Skontrolujte pravopisné a gramatické chyby

3. **Potvrďte svoje zmeny**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Píšte jasné správy o potvrdení:
   - Používajte prítomný čas („Add feature“, nie „Added feature“)
   - Používajte rozkazovací spôsob („Move cursor to...“, nie „Moves cursor to...“)
   - Obmedzte prvý riadok na 72 znakov
   - V prípade potreby uveďte odkazy na problémy a žiadosti o stiahnutie zmien

4. **Odošlite zmeny do svojho forku**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Vytvorenie žiadosti o stiahnutie zmien

1. Prejdite do [repozitára](https://github.com/microsoft/Data-Science-For-Beginners)
2. Kliknite na „Pull requests“ → „New pull request“
3. Kliknite na „compare across forks“
4. Vyberte svoj fork a vetvu
5. Kliknite na „Create pull request“

### Formát názvu žiadosti o stiahnutie zmien

Používajte jasné a výstižné názvy v tomto formáte:

```text
[Component] Brief description
```

Príklady:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Opis žiadosti o stiahnutie zmien

Do opisu žiadosti o stiahnutie zmien zahrňte:

- **Čo**: Aké zmeny ste vykonali?
- **Prečo**: Prečo sú tieto zmeny potrebné?
- **Ako**: Ako ste zmeny implementovali?
- **Testovanie**: Ako ste zmeny otestovali?
- **Snímky obrazovky**: Pri vizuálnych zmenách priložte snímky obrazovky
- **Súvisiace problémy**: Odkaz na súvisiace problémy (napr. „Opravuje #123")

### Proces kontroly

1. **Automatické kontroly** sa spustia vo vašej žiadosti o stiahnutie zmien
2. **Správcovia skontrolujú** váš príspevok
3. **Zapracujte pripomienky** pridaním ďalších potvrdení zmien
4. Po schválení **správca zlúči** vašu žiadosť o stiahnutie zmien

### Po zlúčení vašej žiadosti o stiahnutie zmien

1. Odstráňte svoju vetvu:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Aktualizujte svoj fork:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Pokyny pre štýl

### Markdown

- Používajte jednotné úrovne nadpisov
- Medzi sekciami nechávajte prázdne riadky
- Používajte bloky kódu s označením jazyka:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Pridávajte alternatívny text k obrázkom: `![Alt text](image.png)`
- Udržujte primeranú dĺžku riadkov (približne 80 až 100 znakov)

### Python

- Dodržiavajte príručku štýlu PEP 8
- Používajte výstižné názvy premenných
- Pridávajte funkciám dokumentačné reťazce
- Vhodne používajte typové anotácie:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Dodržiavajte existujúce vzory komponentov Vue.js 3
- Používajte poskytnutú konfiguráciu ESLint
- Píšte modulárne a opakovane použiteľné komponenty
- Pridávajte komentáre ku zložitej logike

### Organizácia súborov

- Súvisiace súbory uchovávajte pohromade
- Používajte výstižné názvy súborov
- Dodržiavajte existujúcu štruktúru adresárov
- Nepridávajte do potvrdení nepotrebné súbory (.DS_Store, .pyc, node_modules, atď.)

## Licenčná zmluva pre prispievateľov

Tento projekt víta príspevky a návrhy. Väčšina príspevkov vyžaduje, aby ste
súhlasili s licenčnou zmluvou pre prispievateľov (CLA) a vyhlásili, že máte právo
a skutočne nám udeľujete práva na použitie svojho príspevku. Podrobnosti nájdete na adrese
https://cla.microsoft.com.

Po odoslaní žiadosti o stiahnutie zmien robot CLA automaticky určí, či musíte
poskytnúť CLA, a náležite označí žiadosť o stiahnutie zmien (napr. štítkom alebo komentárom). Stačí postupovať podľa
pokynov robota. Tento krok budete musieť vykonať iba raz pre všetky repozitáre, ktoré používajú našu CLA.

## Otázky?

Ak potrebujete pomoc s kurzom alebo nastavením, opýtajte sa v
[vyhradenom kanáli Discord](https://aka.ms/foundry/discord).
Pozrite si [SUPPORT.md](SUPPORT.md) kde nájdete príručky na nastavenie a
pokyny na nahlasovanie reprodukovateľných chýb alebo navrhovanie funkcií.

## Ďakujeme!

Vaše príspevky zlepšujú tieto učebné osnovy pre všetkých. Ďakujeme, že ste si našli čas a prispeli!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->