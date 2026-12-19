# Käyttöopas

Tässä oppaassa on esimerkkejä ja yleisiä työnkulkuja Data Science for Beginners -opetussuunnitelman käyttöön.

## Sisällysluettelo

- [Opetussuunnitelman käyttäminen](#how-to-use-this-curriculum)
- [Oppituntien parissa työskentely](#working-with-lessons)
- [Jupyter-muistikirjojen käyttäminen](#working-with-jupyter-notebooks)
- [Tietovis sovelluksen käyttäminen](#using-the-quiz-application)
- [Yleisiä työnkulkuja](#common-workflows)
- [Vinkkejä itsenäiseen opiskeluun](#tips-for-self-learners)
- [Vinkkejä opettajille](#tips-for-teachers)

## Opetussuunnitelman käyttäminen

Tämä opetussuunnitelma on suunniteltu joustavaksi, ja sitä voi käyttää monella eri tavalla:

- **Itsenäinen opiskelu**: Opiskele oppitunnit itsenäisesti omaan tahtiisi
- **Opetus luokassa**: Käytä jäsenneltynä kurssina, jota ohjataan opetuksella
- **Opintoryhmät**: Opiskele yhdessä muiden kanssa
- **Työpajat**: Intensiiviset lyhytkestoiset opiskelujaksot

## Oppituntien parissa työskentely

Jokainen oppitunti noudattaa yhtenäistä rakennetta oppimisen tehostamiseksi:

### Oppitunnin rakenne

1. **Alkutietovisa**: Testaa aiemmat tietosi
2. **Visuaalinen muistiinpano** (Valinnainen): keskeisten käsitteiden visuaalinen yhteenveto
3. **Video** (Valinnainen): täydentävää videosisältöä
4. **Kirjallinen oppitunti**: Keskeiset käsitteet ja selitykset
5. **Jupyter-muistikirja**: Käytännön koodiharjoituksia
6. **Tehtävä**: Harjoittele oppimaasi
7. **Lopputietovisa**: Vahvista osaamistasi

### Esimerkki oppitunnin työnkulusta

```bash
# 1. Navigate to the lesson directory
cd 1-Introduction/01-defining-data-science

# 2. Read the README.md
# Open README.md in your browser or editor

# 3. Take the pre-lesson quiz
# Click the quiz link in the README

# 4. Open the Jupyter notebook (if available)
jupyter lab

# 5. Complete the exercises in the notebook

# 6. Work on the assignment

# 7. Take the post-lesson quiz
```

## Jupyter-muistikirjojen parissa työskentely

### Jupyterin käynnistäminen

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Muistikirjan solujen suorittaminen

1. **Suorita solu**: Paina `Shift + Enter` tai napsauta ”Suorita”-painiketta
2. **Suorita kaikki solut**: Valitse JupyterLabissa ”Run” → ”Run All Cells”
3. **Käynnistä ydin uudelleen**: Valitse ”Kernel” → ”Restart”, jos kohtaat ongelmia

### Esimerkki: tietojen käsittely muistikirjassa

```python
# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Run this example from the repository root.
df = pd.read_csv('data/birds.csv')

# Explore the data
df.head()
df.info()
df.describe()

# Create a visualization
plt.figure(figsize=(10, 6))
df['Category'].value_counts().head(10).sort_values().plot.barh()
plt.title('Ten Most Common Bird Categories in the Dataset')
plt.xlabel('Number of species')
plt.ylabel('Category')
plt.tight_layout()
plt.show()
```

### Työn tallentaminen

- Jupyter tallentaa työn automaattisesti säännöllisin väliajoin
- Tallenna manuaalisesti painamalla `Ctrl + S` (tai `Cmd + S` macOS:ssä)
- Edistymisesi tallentuu `.ipynb` tiedostoon

## Tietovisasovelluksen käyttäminen

### Tietovisasovelluksen suorittaminen paikallisesti

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Tietovisojen tekeminen

1. Alkutietovisat ovat linkitettyinä kunkin oppitunnin yläosaan
2. Lopputietovisat ovat linkitettyinä kunkin oppitunnin alaosaan
3. Jokaisessa tietovisassa on 3 kysymystä
4. Tietovisojen tarkoitus on vahvistaa oppimista, ei testata kaikkea kattavasti

### Tietovisojen numerointi

- Tietovisat on numeroitu 0–39 (Yhteensä 40 tietovisaa)
- Jokaisella oppitunnilla on yleensä alku- ja lopputietovisa
- Tietovisojen URL-osoitteissa on tietovisan numero: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Yleisiä työnkulkuja

### Työnkulku 1: aloittelijan oppimispolku

```bash
# 1. Set up your environment (see INSTALLATION.md)

# 2. Start with Lesson 1
cd 1-Introduction/01-defining-data-science

# 3. For each lesson:
#    - Take pre-lesson quiz
#    - Read the lesson content
#    - Work through the notebook
#    - Complete the assignment
#    - Take post-lesson quiz

# 4. Progress through all 20 lessons sequentially
```

### Työnkulku 2: tiettyyn aiheeseen keskittyvä opiskelu

Jos olet kiinnostunut tietystä aiheesta:

```bash
# Example: Focus on Data Visualization
cd 3-Data-Visualization

# Explore lessons 9-13:
# - Lesson 9: Visualizing Quantities
# - Lesson 10: Visualizing Distributions
# - Lesson 11: Visualizing Proportions
# - Lesson 12: Visualizing Relationships
# - Lesson 13: Meaningful Visualizations
```

### Työnkulku 3: projektipohjainen oppiminen

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Työnkulku 4: pilvipohjainen datatiede

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Tässä polussa käytetään perinteistä koneoppimista Azure ML Studiossa ja Azure ML:n
SDK v2:ssa. Generatiivinen tekoäly on erillinen, valinnainen aihe: käytä
[Generatiivinen tekoäly aloittelijoille](https://github.com/microsoft/generative-ai-for-beginners)
saadaksesi johdannon generatiiviseen tekoälyyn ja Microsoft Foundryyn. Se ei ole
edellytys näiden oppituntien suorittamiselle.

## Vinkkejä itsenäiseen opiskeluun

### Pidä asiat järjestyksessä

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Harjoittele säännöllisesti

- Varaa opiskelulle aikaa joka päivä tai viikko
- Suorita vähintään yksi oppitunti viikossa
- Kertaa aiempia oppitunteja säännöllisesti

### Osallistu yhteisön toimintaan

- Liity [aihekohtaiseen Discord-kanavaan](https://aka.ms/foundry/discord)
- Kerro edistymisestäsi ja esitä kysymyksiä

### Tee omia projekteja

Sovella oppituntien suorittamisen jälkeen käsitteitä omiin projekteihisi:

```python
# Example: Analyze your own dataset
import pandas as pd

# Load your own data
my_data = pd.read_csv('my-project/data.csv')

# Apply techniques learned
# - Data cleaning (Lesson 8)
# - Exploratory data analysis (Lesson 7)
# - Visualization (Lessons 9-13)
# - Analysis (Lesson 15)
```

## Vinkkejä opettajille

### Luokan valmistelu

1. Tutustu tiedostoon [for-teachers.md](for-teachers.md) yksityiskohtaisia ohjeita varten
2. Valitse yhteinen työympäristö, kuten Codespaces, ja tuettu tehtävienhallintatyökalu. GitHub Classroom poistui käytöstä elokuussa 2026; katso [for-teachers.md](for-teachers.md).
3. Luo viestintäkanava (Discord, Slack tai Teams)

### Oppituntien suunnittelu

**Ehdotettu 10 viikon aikataulu:**

- **Viikot 1–2**: Johdanto (Oppitunnit 1–4)
- **Viikot 3–4**: Tietojen käsittely (Oppitunnit 5–8)
- **Viikot 5–6**: Tietojen visualisointi (Oppitunnit 9–13)
- **Viikot 7–8**: Datatieteen elinkaari (Oppitunnit 14–16)
- **Viikko 9**: Pilvipohjainen datatiede (Oppitunnit 17–19)
- **Viikko 10**: Todellisen maailman sovellukset ja lopputyöt (Oppitunti 20)

### Docsifyn suorittaminen offline-käyttöä varten

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Tehtävien arviointi

- Tarkista opiskelijoiden muistikirjoista, että harjoitukset on tehty
- Arvioi osaamista tietovisojen tulosten avulla
- Arvioi lopputyöt datatieteen elinkaaren periaatteiden avulla

### Tehtävien laatiminen

```python
# Example custom assignment template
"""
Assignment: [Topic]

Objective: [Learning goal]

Dataset: [Provide or have students find one]

Tasks:
1. Load and explore the dataset
2. Clean and prepare the data
3. Create at least 3 visualizations
4. Perform analysis
5. Communicate findings

Deliverables:
- Jupyter notebook with code and explanations
- Written summary of findings
"""
```

## Työskentely offline-tilassa

### Resurssien lataaminen

Paketoituja paikallisia tietojoukkoja ja asennettuja Python-kirjastoja voi käyttää ilman verkkoyhteyttä. Dokumentaatiosivusto lataa silti sisältöä CDN-palveluista, ja etämuistikirjat, videot, muualla ylläpidetyt tietovisat sekä Azure-harjoitukset edellyttävät verkkoyhteyttä erikseen. Testaa suunnitellut luokkahuonetehtävät etukäteen offline-tilassa sen sijaan, että olettaisit kloonin sisältävän kaikki resurssit.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Dokumentaation suorittaminen paikallisesti

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Tietovisasovelluksen suorittaminen paikallisesti

```bash
cd quiz-app
npm run serve
```

## Käännetyn sisällön käyttäminen

Käännöksiä on saatavilla yli 40 kielellä:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Jokaisen käännöksen rakenne vastaa englanninkielistä versiota.

## Lisäresurssit

### Jatka Microsoftin opetussuunnitelmien parissa

- [Koneoppimista aloittelijoille](https://github.com/microsoft/ML-For-Beginners): syvennä osaamistasi perinteisestä regressiosta, luokittelusta, ryhmittelystä ja mallien arvioinnista tietojen valmistelua käsittelevien oppituntien jälkeen.
- [Tekoälyä aloittelijoille](https://github.com/microsoft/AI-For-Beginners): tutustu neuroverkkoihin, konenäköön ja kielenkäsittelyyn, kun olet oppinut tietotyönkulun perusteet.
- [Verkkokehitystä aloittelijoille](https://github.com/microsoft/Web-Dev-For-Beginners): kehitä HTML-, CSS- ja JavaScript-taitojasi ennen oppitunnin 13 vuorovaikutteisen visualisoinnin laajentamista.

Nämä ovat valinnaisia jatkoaskeleita, eivät kaikkien oppituntien edellytyksiä. Tämän kurssin pilvipolulla käytetään edelleen **Azure Machine Learningia** perinteiseen taulukkomuotoiseen koneoppimiseen, ja siinä hyödynnetään Studio-työnkulkujen nykyistä versiota sekä SDK v2:ta; polku ei siirry toiselle tekoälyalustalle.

### Jatka oppimista

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Lisää oppimispolkuja
- [Opiskelijakeskus](https://docs.microsoft.com/learn/student-hub) - Resursseja opiskelijoille
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Valinnainen tekoälyyhteisön keskustelufoorumi, erillinen tämän kurssin perinteisestä Azure ML -polusta

### Aiheeseen liittyvät opetussuunnitelmat

- [Tekoälyä aloittelijoille](https://aka.ms/ai-beginners)
- [Koneoppimista aloittelijoille](https://aka.ms/ml-beginners)
- [Verkkokehitystä aloittelijoille](https://aka.ms/webdev-beginners)
- [Generatiivista tekoälyä aloittelijoille](https://aka.ms/genai-beginners)

## Ohjeiden saaminen

- Katso [TROUBLESHOOTING.md](TROUBLESHOOTING.md) yleisten ongelmien ratkaisemiseksi
- Hae [GitHub-ongelmat](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Liity [Discordiin](https://aka.ms/ds4beginners/discord)
- Tutustu tiedostoon [CONTRIBUTING.md](CONTRIBUTING.md) ongelmien ilmoittamista tai osallistumista varten

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->