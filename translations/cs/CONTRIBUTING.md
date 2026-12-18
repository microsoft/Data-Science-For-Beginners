# Přispívání do Data Science for Beginners

Děkujeme za váš zájem přispívat do kurikula Data Science for Beginners! Příspěvky komunity vítáme.

## Obsah

- [Kodex chování](#code-of-conduct)
- [Jak mohu přispět?](#how-can-i-contribute)
- [Začínáme](#getting-started)
- [Pokyny pro přispívání](#contribution-guidelines)
- [Proces žádosti o začlenění změn](#pull-request-process)
- [Pokyny ke stylu](#style-guidelines)
- [Licenční smlouva pro přispěvatele](#contributor-license-agreement)

## Kodex chování

Tento projekt přijal [Kodex chování Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
Další informace najdete v [častých dotazech ke Kodexu chování](https://opensource.microsoft.com/codeofconduct/faq/)
nebo kontaktujte [opencode@microsoft.com](mailto:opencode@microsoft.com) s případnými dalšími dotazy či připomínkami.

## Jak mohu přispět?

### Hlášení chyb

S dotazy ke kurzu nebo nastavení se obraťte na
[vyhrazený kanál na Discordu](https://aka.ms/foundry/discord).
Pokud narazíte na chybu, kterou lze zopakovat, v lekci nebo ukázce, podívejte se na existující
[problémy](https://github.com/microsoft/Data-Science-For-Beginners/issues) abyste předešli duplicitám.
Pokud si nejste jistí, zda jde o chybu, zeptejte se na Discordu a popište, co jste vyzkoušeli.
Při vytváření hlášení o chybě uveďte co nejvíce podrobností:

- **Použijte jasný a výstižný název**
- **Popište přesné kroky potřebné k zopakování problému**
- **Uveďte konkrétní příklady** (úryvky kódu, snímky obrazovky)
- **Popište chování, které jste zaznamenali, a očekávané chování**
- **Uveďte podrobnosti o svém prostředí** (operační systém, verzi Pythonu, prohlížeč)

V hlášeních ani na snímcích obrazovky neuvádějte přihlašovací údaje ani soukromé informace. Podezření na
bezpečnostní zranitelnosti oznamujte soukromě podle pokynů v souboru [SECURITY.md](SECURITY.md).

### Návrhy na vylepšení

Návrhy na vylepšení vítáme! Při navrhování vylepšení:

- **Použijte jasný a výstižný název**
- **Podrobně popište navrhované vylepšení**
- **Vysvětlete, proč by toto vylepšení bylo užitečné**
- **V případě potřeby uveďte podobné funkce v jiných projektech**

### Přispívání do dokumentace

Vylepšení dokumentace vždy uvítáme:

- **Opravujte překlepy a gramatické chyby**
- **Zpřehledňujte vysvětlení**
- **Doplňujte chybějící dokumentaci**
- **Aktualizujte zastaralé informace**
- **Přidávejte příklady nebo případy použití**

### Přispívání kódem

Vítáme příspěvky s kódem, například:

- **Nové lekce nebo cvičení**
- **Opravy chyb**
- **Vylepšení stávajících notebooků**
- **Nové datové sady nebo ukázky**
- **Vylepšení kvízové aplikace**

## Začínáme

### Předpoklady

Než začnete přispívat, ujistěte se, že máte:

1. Účet na GitHubu
2. Nainstalovaný Git
3. Python 3.12 nebo 3.13 a kořenové `requirements.txt` prostředí pro místní lekce Pythonu
4. Node.js a npm (pro příspěvky do kvízové aplikace)
5. Znalost struktury kurikula

Viz [INSTALLATION.md](INSTALLATION.md) kde najdete podrobné pokyny k nastavení.

### Vytvoření forku a klonu

1. **Vytvořte fork repozitáře** na GitHubu
2. **Naklonujte svůj fork** do místního počítače:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Přidejte vzdálený repozitář upstream**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Vytvoření větve

Vytvořte novou větev pro svou práci:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Konvence pojmenování větví:

- `feature/` - Nové funkce nebo lekce
- `fix/` - Opravy chyb
- `docs/` - Změny dokumentace
- `refactor/` - Refaktoring kódu

## Pokyny pro přispívání

### Obsah lekcí

Při přispívání lekcemi nebo úpravách stávajících lekcí:

1. **Dodržujte stávající strukturu**:
   - README.md s obsahem lekce
   - Notebook Jupyter se cvičeními
   - Zadání (pokud je to relevantní)
   - Odkazy na kvízy před lekcí a po ní

2. **Zařaďte tyto prvky**:
   - Jasně formulované vzdělávací cíle
   - Vysvětlení krok za krokem
   - Ukázky kódu s komentáři
   - Cvičení k procvičení
   - Odkazy na další zdroje

3. **Zajistěte přístupnost**:
   - Používejte jasný a jednoduchý jazyk
   - U obrázků uvádějte alternativní text
   - Doplňujte komentáře ke kódu
   - Zohledňujte různé styly učení

### Notebooky Jupyter

1. **Před odevzdáním vymažte všechny výstupy** z notebooků:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Zařaďte buňky Markdown** s vysvětlením

3. **Používejte jednotné formátování**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Notebook důkladně otestujte** před odevzdáním

### Kód Pythonu

Dodržujte pokyny pro styl [PEP 8](https://www.python.org/dev/peps/pep-0008/) :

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

### Příspěvky do kvízové aplikace

Při úpravách kvízové aplikace:

1. **Otestujte místně**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Spusťte linter**:
   ```bash
   npm run lint
   ```

3. **Ověřte úspěšné sestavení**:
   ```bash
   npm run build
   ```

4. **Dodržujte pravidla stylu Vue.js** a stávající postupy

### Překlady

Při přidávání nebo aktualizaci překladů:

1. Dodržujte strukturu ve složce `translations/` soubory
2. Jako název složky použijte kód jazyka (např. `fr` pro francouzštinu)
3. Zachovejte stejnou strukturu souborů jako v anglické verzi
4. Aktualizujte odkazy na kvízy tak, aby obsahovaly parametr jazyka: `?loc=fr`
5. Otestujte všechny odkazy a formátování

## Proces žádosti o začlenění změn

### Před odesláním

1. **Aktualizujte svou větev** o nejnovější změny:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Otestujte své změny**:
   - Spusťte všechny upravené notebooky
   - Pokud jste upravili kvízovou aplikaci, otestujte ji
   - Ověřte funkčnost všech odkazů
   - Zkontrolujte pravopisné a gramatické chyby

3. **Potvrďte své změny**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Pište jasné zprávy potvrzení:
   - Používejte přítomný čas („Add feature“, nikoli „Added feature“)
   - Používejte rozkazovací způsob („Move cursor to...“, nikoli „Moves cursor to...“)
   - První řádek omezte na 72 znaků
   - V případě potřeby odkazujte na problémy a žádosti o začlenění změn

4. **Odešlete změny do svého forku**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Vytvoření žádosti o začlenění změn

1. Přejděte do [repozitáře](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klikněte na „Pull requests“ → „New pull request“
3. Klikněte na „compare across forks“
4. Vyberte svůj fork a větev
5. Klikněte na „Create pull request“

### Formát názvu žádosti o začlenění změn

Používejte jasné a výstižné názvy v tomto formátu:

```text
[Component] Brief description
```

Příklady:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Popis žádosti o začlenění změn

V popisu žádosti o začlenění změn uveďte:

- **Co**: Jaké změny jste provedli?
- **Proč**: Proč jsou tyto změny potřeba?
- **Jak**: Jak jste změny implementovali?
- **Testování**: Jak jste změny otestovali?
- **Snímky obrazovky**: U vizuálních změn přiložte snímky obrazovky
- **Související problémy**: Odkaz na související problémy (např. „Fixes #123")

### Proces kontroly

1. **Automatické kontroly** se spustí u vaší žádosti o začlenění změn
2. **Správci zkontrolují** váš příspěvek
3. **Zapracujte připomínky** přidáním dalších potvrzení
4. Po schválení **správce začlení** vaši žádost o začlenění změn

### Po začlenění vaší žádosti o začlenění změn

1. Odstraňte svou větev:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Aktualizujte svůj fork:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Pokyny ke stylu

### Markdown

- Používejte jednotné úrovně nadpisů
- Mezi oddíly vkládejte prázdné řádky
- Používejte bloky kódu s označením jazyka:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Obrázkům přidávejte alternativní text: `![Alt text](image.png)`
- Udržujte přiměřenou délku řádků (přibližně 80–100 znaků)

### Python

- Dodržujte pravidla stylu PEP 8
- Používejte výstižné názvy proměnných
- Funkcím přidávejte docstringy
- Podle potřeby uvádějte typové anotace:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Dodržujte stávající vzory komponent Vue.js 3
- Používejte dodanou konfiguraci ESLint
- Pište modulární a opakovaně použitelné komponenty
- Složitou logiku opatřujte komentáři

### Organizace souborů

- Související soubory uchovávejte pohromadě
- Používejte výstižné názvy souborů
- Dodržujte stávající strukturu adresářů
- Nezařazujte nepotřebné soubory (.DS_Store, .pyc, node_modules, atd.)

## Licenční smlouva pro přispěvatele

Tento projekt vítá příspěvky a návrhy. Většina příspěvků vyžaduje, abyste
souhlasili s licenční smlouvou pro přispěvatele (CLA) kterou prohlašujete, že máte právo
a že nám skutečně udělujete práva k použití svého příspěvku. Podrobnosti najdete na
https://cla.microsoft.com.

Když odešlete žádost o začlenění změn, bot CLA automaticky určí, zda potřebujete
poskytnout CLA, a žádost o začlenění změn příslušně označí (např. štítkem nebo komentářem). Stačí se řídit
pokyny bota. To bude potřeba udělat pouze jednou pro všechny repozitáře, které používají naši CLA.

## Máte dotazy?

S dotazy ke kurzu nebo nastavení se obraťte na
[vyhrazený kanál na Discordu](https://aka.ms/foundry/discord).
Viz [SUPPORT.md](SUPPORT.md) kde najdete návody k nastavení a
pokyny k hlášení chyb, které lze zopakovat, nebo k žádostem o nové funkce.

## Děkujeme!

Díky vašim příspěvkům je toto kurikulum lepší pro všechny. Děkujeme, že jste si našli čas přispět.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->