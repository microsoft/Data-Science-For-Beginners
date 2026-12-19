# Kuchangia katika Sayansi ya Data kwa Wanaoanza

Asante kwa kuvutiwa kuchangia mtaala wa Sayansi ya Data kwa Wanaoanza! Tunakaribisha michango kutoka kwa jamii.

## Yaliyomo

- [Kanuni za Maadili](#code-of-conduct)
- [Ninawezaje Kuchangia?](#how-can-i-contribute)
- [Kuanza](#getting-started)
- [Mwongozo wa Michango](#contribution-guidelines)
- [Mchakato wa Ombi la Kuvuta (Pull Request)](#pull-request-process)
- [Miongozo ya Mtindo](#style-guidelines)
- [Mkataba wa Leseni ya Wachangiaji](#contributor-license-agreement)

## Kanuni za Maadili

Mradi huu umepitisha [Kanuni za Maadili za Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
Kwa maelezo zaidi, tazama [Maswali Yanayoulizwa Mara kwa Mara kuhusu Kanuni za Maadili](https://opensource.microsoft.com/codeofconduct/faq/)
au wasiliana na [opencode@microsoft.com](mailto:opencode@microsoft.com) ukiwa na maswali au maoni mengine yoyote.

## Ninawezaje Kuchangia?

### Kuripoti Hitilafu

Kwa maswali kuhusu kozi au usanidi, uliza katika
[chaneli maalum ya Discord](https://aka.ms/foundry/discord).
Kwa hitilafu inayoweza kurudiwa katika somo au mfano, angalia
[masuala yaliyopo](https://github.com/microsoft/Data-Science-For-Beginners/issues) ili kuepuka marudio.
Ikiwa huna uhakika kama tatizo ni hitilafu, uliza kwenye Discord na ushiriki ulichokijaribu.
Unapotuma ripoti ya hitilafu, jumuisha maelezo mengi iwezekanavyo:

- **Tumia kichwa kilicho wazi na kinachoeleza tatizo**
- **Eleza hatua kamili za kurudia tatizo**
- **Toa mifano mahususi** (vipande vya msimbo, picha za skrini)
- **Eleza tabia uliyoiona na uliyotarajia**
- **Jumuisha maelezo ya mazingira yako** (mfumo wa uendeshaji, toleo la Python, kivinjari)

Usijumuishe vitambulisho vya kuingia au data ya faragha kwenye ripoti au picha za skrini. Ripoti udhaifu unaoshukiwa wa
usalama kwa faragha kama ilivyoelezwa katika [SECURITY.md](SECURITY.md).

### Kupendekeza Maboresho

Tunakaribisha mapendekezo ya maboresho! Unapopendekeza maboresho:

- **Tumia kichwa kilicho wazi na kinachoeleza pendekezo**
- **Toa maelezo ya kina kuhusu uboreshaji unaopendekezwa**
- **Eleza kwa nini uboreshaji huu utakuwa na manufaa**
- **Orodhesha vipengele vinavyofanana katika miradi mingine, ikiwezekana**

### Kuchangia Nyaraka

Maboresho ya nyaraka yanathaminiwa kila wakati:

- **Sahihisha makosa ya tahajia na sarufi**
- **Boresha uwazi wa maelezo**
- **Ongeza nyaraka zinazokosekana**
- **Sasisha maelezo yaliyopitwa na wakati**
- **Ongeza mifano au matumizi yanayowezekana**

### Kuchangia Msimbo

Tunakaribisha michango ya msimbo ikijumuisha:

- **Masomo au mazoezi mapya**
- **Marekebisho ya hitilafu**
- **Maboresho ya daftari zilizopo**
- **Seti mpya za data au mifano**
- **Maboresho ya programu ya maswali**

## Kuanza

### Mahitaji ya Awali

Kabla ya kuchangia, hakikisha una:

1. Akaunti ya GitHub
2. Git iliyosakinishwa kwenye mfumo wako
3. Python 3.12 au 3.13 na mazingira ya `requirements.txt` mizizi kwa masomo ya Python ya ndani
4. Node.js na npm (kwa michango ya programu ya maswali)
5. Uelewa wa muundo wa mtaala

Tazama [INSTALLATION.md](INSTALLATION.md) kwa maagizo ya kina ya usanidi.

### Nakili Fork na Clone

1. **Tengeneza fork ya hazina** kwenye GitHub
2. **Fanya clone ya fork yako** kwenye kifaa chako:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Ongeza remote ya upstream**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Tengeneza Tawi

Tengeneza tawi jipya kwa ajili ya kazi yako:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Kanuni za majina ya matawi:

- `feature/` - Vipengele au masomo mapya
- `fix/` - Marekebisho ya hitilafu
- `docs/` - Mabadiliko ya nyaraka
- `refactor/` - Urekebishaji wa msimbo

## Mwongozo wa Michango

### Kwa Maudhui ya Masomo

Unapochangia masomo au kurekebisha yaliyopo:

1. **Fuata muundo uliopo**:
   - README.md yenye maudhui ya somo
   - Daftari la Jupyter lenye mazoezi
   - Kazi ya kutekeleza (ikihitajika)
   - Kiungo cha maswali ya kabla na baada ya somo

2. **Jumuisha vipengele hivi**:
   - Malengo ya kujifunza yaliyo wazi
   - Maelezo ya hatua kwa hatua
   - Mifano ya msimbo yenye maoni
   - Mazoezi ya kujifunzia
   - Viungo vya nyenzo za ziada

3. **Hakikisha upatikanaji kwa wote**:
   - Tumia lugha iliyo wazi na rahisi
   - Toa maandishi mbadala ya picha
   - Jumuisha maoni kwenye msimbo
   - Zingatia mitindo mbalimbali ya kujifunza

### Kwa Daftari za Jupyter

1. **Futa matokeo yote** kabla ya kutuma mabadiliko:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Jumuisha seli za Markdown** zenye maelezo

3. **Tumia uumbizaji unaolingana**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Jaribu daftari lako** kikamilifu kabla ya kuwasilisha

### Kwa Msimbo wa Python

Fuata miongozo ya mtindo ya [PEP 8](https://www.python.org/dev/peps/pep-0008/) :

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

### Kwa Michango ya Programu ya Maswali

Unaporekebisha programu ya maswali:

1. **Ijaribu kwenye kifaa chako**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Endesha kikagua mtindo wa msimbo**:
   ```bash
   npm run lint
   ```

3. **Hakikisha inajengwa kwa mafanikio**:
   ```bash
   npm run build
   ```

4. **Fuata mwongozo wa mtindo wa Vue.js** na mifumo iliyopo

### Kwa Tafsiri

Unapoongeza au kusasisha tafsiri:

1. Fuata muundo katika folda ya `translations/` folda
2. Tumia msimbo wa lugha kama jina la folda (kwa mfano, `fr` kwa Kifaransa)
3. Dumisha muundo sawa wa faili na toleo la Kiingereza
4. Sasisha viungo vya maswali ili vijumuishe kigezo cha lugha: `?loc=fr`
5. Jaribu viungo na uumbizaji wote

## Mchakato wa Ombi la Kuvuta (Pull Request)

### Kabla ya Kuwasilisha

1. **Sasisha tawi lako** kwa mabadiliko ya hivi karibuni:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Jaribu mabadiliko yako**:
   - Endesha daftari zote zilizorekebishwa
   - Jaribu programu ya maswali ikiwa imebadilishwa
   - Thibitisha kuwa viungo vyote vinafanya kazi
   - Angalia makosa ya tahajia na sarufi

3. **Wasilisha mabadiliko yako**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Andika ujumbe wa uwasilishaji ulio wazi:
   - Tumia wakati uliopo ("Ongeza kipengele" badala ya "Kiliongezwa kipengele")
   - Tumia hali ya amri ("Hamisha kishale hadi..." badala ya "Husogeza kishale hadi...")
   - Punguza mstari wa kwanza hadi herufi 72
   - Rejelea masuala na maombi ya kuvuta yanapofaa

4. **Sukuma mabadiliko kwenye fork yako**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Kuunda Ombi la Kuvuta

1. Nenda kwenye [hazina](https://github.com/microsoft/Data-Science-For-Beginners)
2. Bofya "Pull requests" → "New pull request"
3. Bofya "compare across forks"
4. Chagua fork na tawi lako
5. Bofya "Create pull request"

### Muundo wa Kichwa cha PR

Tumia vichwa vilivyo wazi na vinavyoeleza, kwa kufuata muundo huu:

```text
[Component] Brief description
```

Mifano:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Maelezo ya PR

Jumuisha yafuatayo katika maelezo ya PR yako:

- **Nini**: Umefanya mabadiliko gani?
- **Kwa nini**: Kwa nini mabadiliko haya yanahitajika?
- **Vipi**: Umetekelezaje mabadiliko hayo?
- **Majaribio**: Umejaribuje mabadiliko hayo?
- **Picha za skrini**: Jumuisha picha za skrini kwa mabadiliko ya mwonekano
- **Masuala Yanayohusiana**: Weka kiungo cha masuala yanayohusiana (k.m., "Hurekebisha #123")

### Mchakato wa Mapitio

1. **Ukaguzi wa kiotomatiki** utaendeshwa kwenye PR yako
2. **Wasimamizi watapitia** mchango wako
3. **Shughulikia maoni** kwa kufanya mawasilisho ya ziada
4. Baada ya kuidhinishwa, **msimamizi ataunganisha** PR yako

### Baada ya PR Yako Kuunganishwa

1. Futa tawi lako:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Sasisha fork yako:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Miongozo ya Mtindo

### Markdown

- Tumia viwango vya vichwa vinavyolingana
- Weka mistari tupu kati ya sehemu
- Tumia vizuizi vya msimbo vyenye vibainishi vya lugha:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Ongeza maandishi mbadala kwenye picha: `![Alt text](image.png)`
- Weka urefu wa mistari katika kiwango kinachofaa (takriban herufi 80-100)

### Python

- Fuata mwongozo wa mtindo wa PEP 8
- Tumia majina ya vigeu yenye maana
- Ongeza docstring kwenye vitendaji
- Jumuisha vidokezo vya aina inapofaa:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Fuata mifumo iliyopo ya vipengele vya Vue.js 3
- Tumia usanidi uliotolewa wa ESLint
- Andika vipengele vya msimbo vya moduli vinavyoweza kutumika tena
- Ongeza maoni kwa mantiki tata

### Upangaji wa Faili

- Weka faili zinazohusiana pamoja
- Tumia majina ya faili yanayoeleza yaliyomo
- Fuata muundo wa saraka uliopo
- Usiwasilishe faili zisizohitajika (.DS_Store, .pyc, node_modules, n.k.)

## Mkataba wa Leseni ya Wachangiaji

Mradi huu unakaribisha michango na mapendekezo. Michango mingi inahitaji ukubali
Mkataba wa Leseni ya Wachangiaji (CLA) ukithibitisha kuwa una haki ya
na kwa hakika unatupa haki za kutumia mchango wako. Kwa maelezo zaidi, tembelea
https://cla.microsoft.com.

Unapotuma ombi la kuvuta, roboti ya CLA itaamua kiotomatiki ikiwa unahitaji
kuwasilisha CLA na kuweka lebo inayofaa kwenye PR (k.m., lebo, maoni). Fuata tu
maagizo yaliyotolewa na roboti. Utahitaji kufanya hili mara moja tu katika hazina zote zinazotumia CLA yetu.

## Maswali?

Kwa msaada wa kozi au usanidi, uliza kwenye
[chaneli maalum ya Discord](https://aka.ms/foundry/discord).
Tazama [SUPPORT.md](SUPPORT.md) kwa miongozo ya usanidi na
maagizo ya kuripoti hitilafu zinazoweza kurudiwa au kuomba vipengele.

## Asante!

Michango yako inaboresha mtaala huu kwa kila mtu. Asante kwa kutenga muda wako kuchangia!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->