# Pag-aambag sa Data Science for Beginners

Salamat sa interes mong mag-ambag sa kurikulum ng Data Science for Beginners! Tinatanggap namin ang mga kontribusyon mula sa komunidad.

## Talaan ng mga Nilalaman

- [Kodigo ng Pag-uugali](#code-of-conduct)
- [Paano Ako Makakapag-ambag?](#how-can-i-contribute)
- [Pagsisimula](#getting-started)
- [Mga Alituntunin sa Pag-aambag](#contribution-guidelines)
- [Proseso ng Pull Request](#pull-request-process)
- [Mga Alituntunin sa Estilo](#style-guidelines)
- [Kasunduan sa Lisensya ng Kontributor](#contributor-license-agreement)

## Kodigo ng Pag-uugali

Pinagtibay ng proyektong ito ang [Kodigo ng Pag-uugali ng Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
Para sa higit pang impormasyon, tingnan ang [Mga Madalas Itanong tungkol sa Kodigo ng Pag-uugali](https://opensource.microsoft.com/codeofconduct/faq/)
o makipag-ugnayan sa [opencode@microsoft.com](mailto:opencode@microsoft.com) kung mayroon pang mga tanong o komento.

## Paano Ako Makakapag-ambag?

### Pag-uulat ng mga Bug

Para sa mga tanong tungkol sa kurso o pagse-set up, magtanong sa
[nakalaang channel sa Discord](https://aka.ms/foundry/discord).
Para sa bug sa aralin o halimbawa na maaaring ulitin, tingnan muna ang mga kasalukuyang
[isyu](https://github.com/microsoft/Data-Science-For-Beginners/issues) upang maiwasan ang mga duplicate.
Kung hindi ka sigurado kung bug ang problema, magtanong sa Discord at ibahagi kung ano ang sinubukan mo.
Kapag gumagawa ng ulat ng bug, magsama ng maraming detalye hangga't maaari:

- **Gumamit ng malinaw at naglalarawang pamagat**
- **Ilarawan ang eksaktong mga hakbang para muling magawa ang problema**
- **Magbigay ng mga partikular na halimbawa** (mga snippet ng code, screenshot)
- **Ilarawan ang naobserbahan mong gawi at ang inaasahan mo**
- **Isama ang mga detalye ng iyong kapaligiran** (OS, bersyon ng Python, browser)

Huwag magsama ng mga kredensyal o pribadong data sa mga ulat o screenshot. Iulat nang pribado ang mga pinaghihinalaang
kahinaan sa seguridad gaya ng inilalarawan sa [SECURITY.md](SECURITY.md).

### Magrungkahi ng mga Pagpapahusay

Tinatanggap ang mga mungkahi para sa pagpapahusay! Kapag nagmumungkahi ng mga pagpapahusay:

- **Gumamit ng malinaw at naglalarawang pamagat**
- **Magbigay ng detalyadong paglalarawan ng iminumungkahing pagpapahusay**
- **Ipaliwanag kung bakit magiging kapaki-pakinabang ang pagpapahusay na ito**
- **Ilista ang mga katulad na feature sa iba pang proyekto, kung mayroon**

### Pag-aambag sa Dokumentasyon

Palaging pinahahalagahan ang mga pagpapahusay sa dokumentasyon:

- **Itama ang mga maling baybay at pagkakamali sa gramatika**
- **Gawing mas malinaw ang mga paliwanag**
- **Magdagdag ng nawawalang dokumentasyon**
- **I-update ang lipas na impormasyon**
- **Magdagdag ng mga halimbawa o sitwasyon ng paggamit**

### Pag-aambag ng Code

Tinatanggap namin ang mga kontribusyon sa code, kabilang ang:

- **Mga bagong aralin o pagsasanay**
- **Mga pag-aayos ng bug**
- **Mga pagpapahusay sa mga kasalukuyang notebook**
- **Mga bagong dataset o halimbawa**
- **Mga pagpapahusay sa quiz application**

## Pagsisimula

### Mga Kinakailangan

Bago mag-ambag, tiyaking mayroon ka ng:

1. Isang GitHub account
2. Naka-install na Git sa iyong system
3. Python 3.12 o 3.13 at ang root `requirements.txt` environment para sa mga lokal na aralin sa Python
4. Node.js at npm (para sa mga kontribusyon sa quiz app)
5. Pagkaunawa sa estruktura ng kurikulum

Tingnan ang [INSTALLATION.md](INSTALLATION.md) para sa detalyadong mga tagubilin sa pagse-set up.

### I-fork at I-clone

1. **I-fork ang repository** sa GitHub
2. **I-clone ang iyong fork** nang lokal:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Magdagdag ng upstream remote**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Gumawa ng Branch

Gumawa ng bagong branch para sa iyong gawain:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Mga kumbensiyon sa pagbibigay-pangalan sa branch:

- `feature/` - Mga bagong feature o aralin
- `fix/` - Mga pag-aayos ng bug
- `docs/` - Mga pagbabago sa dokumentasyon
- `refactor/` - Muling pagsasaayos ng code

## Mga Alituntunin sa Pag-aambag

### Para sa Nilalaman ng Aralin

Kapag nag-aambag ng mga aralin o nagbabago ng mga kasalukuyan:

1. **Sundin ang kasalukuyang estruktura**:
   - README.md na may nilalaman ng aralin
   - Jupyter notebook na may mga pagsasanay
   - Takdang-aralin (kung naaangkop)
   - Link sa mga pagsusulit bago at pagkatapos ng aralin

2. **Isama ang mga elementong ito**:
   - Malinaw na mga layunin sa pagkatuto
   - Mga paliwanag na sunod-sunod ang mga hakbang
   - Mga halimbawa ng code na may mga komento
   - Mga pagsasanay para sa praktis
   - Mga link sa karagdagang mapagkukunan

3. **Tiyaking naa-access ito**:
   - Gumamit ng malinaw at payak na wika
   - Magbigay ng alt text para sa mga larawan
   - Magsama ng mga komento sa code
   - Isaalang-alang ang iba't ibang estilo ng pagkatuto

### Para sa mga Jupyter Notebook

1. **I-clear ang lahat ng output** bago mag-commit:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Magsama ng mga markdown cell** na may mga paliwanag

3. **Gumamit ng pare-parehong pag-format**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Subukan nang lubusan ang iyong notebook** bago isumite

### Para sa Python Code

Sundin ang mga alituntunin sa estilo ng [PEP 8](https://www.python.org/dev/peps/pep-0008/) :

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

### Para sa mga Kontribusyon sa Quiz App

Kapag binabago ang quiz application:

1. **Subukan nang lokal**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Patakbuhin ang linter**:
   ```bash
   npm run lint
   ```

3. **Tiyaking matagumpay ang build**:
   ```bash
   npm run build
   ```

4. **Sundin ang gabay sa estilo ng Vue.js** at ang mga kasalukuyang padron

### Para sa mga Pagsasalin

Kapag nagdaragdag o nag-a-update ng mga pagsasalin:

1. Sundin ang estruktura sa `translations/` folder
2. Gamitin ang code ng wika bilang pangalan ng folder (hal., `fr` para sa French)
3. Panatilihin ang kaparehong estruktura ng file gaya ng bersiyong Ingles
4. I-update ang mga link ng quiz upang isama ang parameter ng wika: `?loc=fr`
5. Subukan ang lahat ng link at pag-format

## Proseso ng Pull Request

### Bago Isumite

1. **I-update ang iyong branch** gamit ang pinakabagong mga pagbabago:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Subukan ang iyong mga pagbabago**:
   - Patakbuhin ang lahat ng binagong notebook
   - Subukan ang quiz app kung binago ito
   - Tiyaking gumagana ang lahat ng link
   - Suriin kung may mga pagkakamali sa baybay at gramatika

3. **I-commit ang iyong mga pagbabago**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Sumulat ng malinaw na mga mensahe ng commit:
   - Gumamit ng pangkasalukuyang panahunan ("Add feature" sa halip na "Added feature")
   - Gumamit ng pautos na pananalita ("Move cursor to..." sa halip na "Moves cursor to...")
   - Limitahan sa 72 karakter ang unang linya
   - Banggitin ang mga isyu at pull request kung may kaugnayan

4. **I-push sa iyong fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Paggawa ng Pull Request

1. Pumunta sa [repository](https://github.com/microsoft/Data-Science-For-Beginners)
2. I-click ang "Pull requests" → "New pull request"
3. I-click ang "compare across forks"
4. Piliin ang iyong fork at branch
5. I-click ang "Create pull request"

### Format ng Pamagat ng PR

Gumamit ng malinaw at naglalarawang mga pamagat na sumusunod sa format na ito:

```text
[Component] Brief description
```

Mga halimbawa:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Paglalarawan ng PR

Isama sa paglalarawan ng iyong PR ang:

- **Ano**: Anong mga pagbabago ang ginawa mo?
- **Bakit**: Bakit kailangan ang mga pagbabagong ito?
- **Paano**: Paano mo ipinatupad ang mga pagbabago?
- **Pagsubok**: Paano mo sinubukan ang mga pagbabago?
- **Mga Screenshot**: Magsama ng mga screenshot para sa mga pagbabagong nakikita
- **Mga Kaugnay na Isyu**: Mag-link sa mga kaugnay na isyu (hal., "Inaayos ang #123")

### Proseso ng Pagsusuri

1. **Awtomatikong tatakbo ang mga pagsusuri** sa iyong PR
2. **Susuriin ng mga tagapangasiwa** ang iyong kontribusyon
3. **Tugunan ang mga puna** sa pamamagitan ng paggawa ng mga karagdagang commit
4. Kapag naaprubahan na, isang **tagapangasiwa ang magsasama sa pangunahing sangay** ng iyong PR

### Pagkatapos Magsama sa Pangunahing Sangay ang Iyong PR

1. Burahin ang iyong branch:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. I-update ang iyong fork:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Mga Alituntunin sa Estilo

### Markdown

- Gumamit ng pare-parehong mga antas ng heading
- Mag-iwan ng mga blangkong linya sa pagitan ng mga seksyon
- Gumamit ng mga bloke ng code na may mga pantukoy ng wika:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Magdagdag ng alt text sa mga larawan: `![Alt text](image.png)`
- Panatilihing makatuwiran ang haba ng mga linya (humigit-kumulang 80–100 karakter)

### Python

- Sundin ang gabay sa estilo ng PEP 8
- Gumamit ng makahulugang mga pangalan ng variable
- Magdagdag ng mga docstring sa mga function
- Magsama ng mga type hint kung naaangkop:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Sundin ang mga kasalukuyang padron ng component sa Vue.js 3
- Gamitin ang ibinigay na konfigurasyon ng ESLint
- Sumulat ng mga modular at muling magagamit na component
- Magdagdag ng mga komento para sa masalimuot na lohika

### Pag-aayos ng mga File

- Pagsama-samahin ang magkakaugnay na mga file
- Gumamit ng mga mapaglarawang pangalan ng file
- Sundin ang kasalukuyang estruktura ng direktoryo
- Huwag mag-commit ng mga hindi kailangang file (.DS_Store, .pyc, node_modules, atbp.)

## Kasunduan sa Lisensya ng Kontributor

Tinatanggap ng proyektong ito ang mga kontribusyon at mungkahi. Karamihan sa mga kontribusyon ay nangangailangan na
sumang-ayon ka sa isang Kasunduan sa Lisensya ng Kontributor (CLA) na nagsasaad na may karapatan kang
at talagang ipinagkakaloob mo sa amin ang mga karapatang gamitin ang iyong kontribusyon. Para sa mga detalye, bisitahin ang
https://cla.microsoft.com.

Kapag nagsumite ka ng pull request, awtomatikong tutukuyin ng CLA-bot kung kailangan mong
magbigay ng CLA at lalagyan nito ng naaangkop na detalye ang PR (hal., label, komento). Sundin lamang ang
mga tagubiling ibibigay ng bot. Isang beses mo lang ito kailangang gawin para sa lahat ng repository na gumagamit ng aming CLA.

## May mga Tanong?

Para sa tulong tungkol sa kurso o pagse-set up, magtanong sa
[nakalaang channel sa Discord](https://aka.ms/foundry/discord).
Tingnan ang [SUPPORT.md](SUPPORT.md) para sa mga gabay sa pagse-set up at
mga tagubilin sa pag-uulat ng mga bug na maaaring ulitin o paghiling ng mga feature.

## Salamat!

Dahil sa mga kontribusyon mo, mas napapabuti ang kurikulum na ito para sa lahat. Salamat sa paglalaan ng oras para mag-ambag!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->