# Przewodnik użytkownika

Ten przewodnik zawiera przykłady i typowe sposoby pracy z programem nauczania Data Science for Beginners.

## Spis treści

- [Jak korzystać z tego programu nauczania](#how-to-use-this-curriculum)
- [Praca z lekcjami](#working-with-lessons)
- [Praca z notatnikami Jupyter](#working-with-jupyter-notebooks)
- [Korzystanie z aplikacji quizowej](#using-the-quiz-application)
- [Typowe sposoby pracy](#common-workflows)
- [Wskazówki dla osób uczących się samodzielnie](#tips-for-self-learners)
- [Wskazówki dla nauczycieli](#tips-for-teachers)

## Jak korzystać z tego programu nauczania

Ten program nauczania jest elastyczny i można z niego korzystać na wiele sposobów:

- **Nauka we własnym tempie**: Przerabiaj lekcje samodzielnie, we własnym tempie
- **Zajęcia w klasie**: Korzystaj z niego jako z ustrukturyzowanego kursu z instruktażem
- **Grupy studyjne**: Ucz się wspólnie z innymi
- **Warsztaty**: Intensywne, krótkoterminowe sesje nauki

## Praca z lekcjami

Każda lekcja ma spójną strukturę, która maksymalizuje efekty nauki:

### Struktura lekcji

1. **Quiz przed lekcją**: Sprawdź swoją dotychczasową wiedzę
2. **Notatka wizualna** (Opcjonalnie): wizualne podsumowanie najważniejszych zagadnień
3. **Film** (Opcjonalnie): dodatkowe materiały wideo
4. **Lekcja pisemna**: Podstawowe zagadnienia i objaśnienia
5. **Notatnik Jupyter**: Praktyczne ćwiczenia z kodowania
6. **Zadanie**: Przećwicz zdobytą wiedzę
7. **Quiz po lekcji**: Utrwal swoją wiedzę

### Przykładowy przebieg lekcji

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

## Praca z notatnikami Jupyter

### Uruchamianie Jupytera

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Uruchamianie komórek notatnika

1. **Uruchom komórkę**: Naciśnij `Shift + Enter` lub kliknij przycisk „Uruchom”
2. **Uruchom wszystkie komórki**: W JupyterLab wybierz „Run” → „Run All Cells”
3. **Uruchom ponownie jądro**: Jeśli napotkasz problemy, wybierz „Kernel” → „Restart”

### Przykład: praca z danymi w notatniku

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

### Zapisywanie pracy

- Jupyter zapisuje automatycznie co pewien czas
- Zapisz ręcznie: naciśnij `Ctrl + S` (lub `Cmd + S` w systemie macOS)
- Twoje postępy są zapisywane w pliku `.ipynb` plik

## Korzystanie z aplikacji quizowej

### Lokalne uruchamianie aplikacji quizowej

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Rozwiązywanie quizów

1. Linki do quizów przed lekcją znajdują się na początku każdej lekcji
2. Linki do quizów po lekcji znajdują się na końcu każdej lekcji
3. Każdy quiz zawiera 3 pytania
4. Quizy mają utrwalać wiedzę, a nie sprawdzać ją wyczerpująco

### Numeracja quizów

- Quizy są ponumerowane od 0 do 39 (Łącznie 40 quizów)
- Każda lekcja ma zazwyczaj quiz przed lekcją i po niej
- Adresy URL quizów zawierają numer quizu: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Typowe sposoby pracy

### Sposób pracy 1: ścieżka dla zupełnie początkujących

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

### Sposób pracy 2: nauka wybranego zagadnienia

Jeśli interesuje Cię konkretne zagadnienie:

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

### Sposób pracy 3: nauka oparta na projektach

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Sposób pracy 4: nauka o danych w chmurze

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Ta ścieżka wykorzystuje klasyczne uczenie maszynowe w Azure ML Studio i zestaw SDK Azure ML
w wersji 2. Generatywna AI to osobny, opcjonalny temat: skorzystaj z materiału
[Generatywna AI dla początkujących](https://github.com/microsoft/generative-ai-for-beginners)
aby poznać generatywną AI i Microsoft Foundry. Nie jest to
wymagane do ukończenia tych lekcji.

## Wskazówki dla osób uczących się samodzielnie

### Zachowaj porządek

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Ćwicz regularnie

- Zarezerwuj czas na naukę każdego dnia lub tygodnia
- Ukończ co najmniej jedną lekcję tygodniowo
- Regularnie powtarzaj wcześniejsze lekcje

### Zaangażuj się w społeczność

- Dołącz do [dedykowanego kanału na Discordzie](https://aka.ms/foundry/discord)
- Dziel się postępami i zadawaj pytania

### Twórz własne projekty

Po ukończeniu lekcji wykorzystaj poznane zagadnienia we własnych projektach:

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

## Wskazówki dla nauczycieli

### Przygotowanie zajęć

1. Zapoznaj się z plikiem [for-teachers.md](for-teachers.md) — znajdziesz w nim szczegółowe wskazówki
2. Wybierz wspólne środowisko, na przykład Codespaces, oraz obsługiwane narzędzie do zarządzania zadaniami. GitHub Classroom został wycofany w sierpniu 2026 r.; zobacz [for-teachers.md](for-teachers.md).
3. Ustal kanał komunikacji (Discord, Slack lub Teams)

### Planowanie lekcji

**Proponowany harmonogram na 10 tygodni:**

- **Tydzień 1–2**: Wprowadzenie (Lekcje 1–4)
- **Tydzień 3–4**: Praca z danymi (Lekcje 5–8)
- **Tydzień 5–6**: Wizualizacja danych (Lekcje 9–13)
- **Tydzień 7–8**: Cykl życia nauki o danych (Lekcje 14–16)
- **Tydzień 9**: Nauka o danych w chmurze (Lekcje 17–19)
- **Tydzień 10**: Zastosowania w praktyce i projekty końcowe (Lekcja 20)

### Uruchamianie Docsify bez dostępu do internetu

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Ocenianie zadań

- Sprawdź, czy ćwiczenia w notatnikach uczniów zostały wykonane
- Sprawdź stopień zrozumienia materiału na podstawie wyników quizów
- Oceń projekty końcowe, korzystając z zasad cyklu życia nauki o danych

### Tworzenie zadań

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

## Praca bez dostępu do internetu

### Pobieranie zasobów

Dołączone lokalne zbiory danych i zainstalowane biblioteki Pythona można wykorzystywać bez połączenia z siecią. Witryna dokumentacji nadal ładuje zasoby z CDN, a zdalne notatniki, filmy, quizy hostowane w innych miejscach i ćwiczenia z Azure mają odrębne wymagania dotyczące sieci. Zanim założysz, że klon repozytorium zawiera wszystkie zasoby, przetestuj wcześniej planowane zajęcia w trybie offline.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Lokalne uruchamianie dokumentacji

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Lokalne uruchamianie aplikacji quizowej

```bash
cd quiz-app
npm run serve
```

## Dostęp do przetłumaczonych materiałów

Tłumaczenia są dostępne w ponad 40 językach:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Każde tłumaczenie zachowuje taką samą strukturę jak wersja angielska.

## Dodatkowe zasoby

### Kontynuuj naukę z programami Microsoft

- [Uczenie maszynowe dla początkujących](https://github.com/microsoft/ML-For-Beginners): pogłęb wiedzę o klasycznej regresji, klasyfikacji, grupowaniu i ocenie modeli po lekcjach poświęconych przygotowywaniu danych.
- [AI dla początkujących](https://github.com/microsoft/AI-For-Beginners): poznaj sieci neuronowe, widzenie komputerowe i przetwarzanie języka po zapoznaniu się z podstawowym przepływem pracy z danymi.
- [Tworzenie stron internetowych dla początkujących](https://github.com/microsoft/Web-Dev-For-Beginners): rozwiń umiejętności z zakresu HTML, CSS i JavaScript, zanim rozszerzysz interaktywną wizualizację z lekcji 13.

To opcjonalne kolejne kroki, a nie wymagania wstępne do każdej lekcji. Ścieżka chmurowa w tym kursie nadal wykorzystuje **Azure Machine Learning** do klasycznego uczenia maszynowego na danych tabelarycznych, z aktualnymi przepływami pracy w Studio i zestawem SDK w wersji 2; nie przechodzi na inną platformę AI.

### Kontynuuj naukę

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Dodatkowe ścieżki nauki
- [Centrum uczniowskie](https://docs.microsoft.com/learn/student-hub) - Zasoby dla uczniów
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Opcjonalne forum społeczności AI, niezwiązane z klasyczną ścieżką Azure ML tego kursu

### Powiązane programy nauczania

- [AI dla początkujących](https://aka.ms/ai-beginners)
- [Uczenie maszynowe dla początkujących](https://aka.ms/ml-beginners)
- [Tworzenie stron internetowych dla początkujących](https://aka.ms/webdev-beginners)
- [Generatywna AI dla początkujących](https://aka.ms/genai-beginners)

## Uzyskiwanie pomocy

- Sprawdź plik [TROUBLESHOOTING.md](TROUBLESHOOTING.md) — znajdziesz w nim rozwiązania typowych problemów
- Wyszukaj [zgłoszenia w GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Dołącz do nas na [Discordzie](https://aka.ms/ds4beginners/discord)
- Zapoznaj się z plikiem [CONTRIBUTING.md](CONTRIBUTING.md) aby zgłaszać problemy lub współtworzyć projekt

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->