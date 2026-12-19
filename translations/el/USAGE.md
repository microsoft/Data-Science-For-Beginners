# Οδηγός χρήσης

Αυτός ο οδηγός παρέχει παραδείγματα και συνηθισμένες ροές εργασίας για τη χρήση του προγράμματος σπουδών Επιστήμη Δεδομένων για Αρχάριους.

## Πίνακας περιεχομένων

- [Πώς να χρησιμοποιήσετε αυτό το πρόγραμμα σπουδών](#how-to-use-this-curriculum)
- [Εργασία με τα μαθήματα](#working-with-lessons)
- [Εργασία με τα Jupyter Notebooks](#working-with-jupyter-notebooks)
- [Χρήση της εφαρμογής κουίζ](#using-the-quiz-application)
- [Συνηθισμένες ροές εργασίας](#common-workflows)
- [Συμβουλές για αυτοδίδακτους](#tips-for-self-learners)
- [Συμβουλές για εκπαιδευτικούς](#tips-for-teachers)

## Πώς να χρησιμοποιήσετε αυτό το πρόγραμμα σπουδών

Αυτό το πρόγραμμα σπουδών έχει σχεδιαστεί ώστε να είναι ευέλικτο και να μπορεί να χρησιμοποιηθεί με πολλούς τρόπους:

- **Μάθηση με τον δικό σας ρυθμό**: Μελετήστε τα μαθήματα ανεξάρτητα, με τον δικό σας ρυθμό
- **Διδασκαλία στην τάξη**: Χρησιμοποιήστε το ως οργανωμένο μάθημα με καθοδηγούμενη διδασκαλία
- **Ομάδες μελέτης**: Μάθετε συνεργατικά με άλλους
- **Μορφή εργαστηρίου**: Εντατικές, σύντομες εκπαιδευτικές συνεδρίες

## Εργασία με τα μαθήματα

Κάθε μάθημα ακολουθεί μια σταθερή δομή για τη μεγιστοποίηση της μάθησης:

### Δομή μαθήματος

1. **Κουίζ πριν από το μάθημα**: Ελέγξτε τις υπάρχουσες γνώσεις σας
2. **Οπτικές σημειώσεις** (Προαιρετικό): Οπτική σύνοψη των βασικών εννοιών
3. **Βίντεο** (Προαιρετικό): Συμπληρωματικό βιντεοσκοπημένο υλικό
4. **Γραπτό μάθημα**: Βασικές έννοιες και επεξηγήσεις
5. **Jupyter Notebook**: Πρακτικές ασκήσεις προγραμματισμού
6. **Εργασία**: Εξασκηθείτε σε όσα μάθατε
7. **Κουίζ μετά το μάθημα**: Εμπεδώστε όσα μάθατε

### Παράδειγμα ροής εργασίας για ένα μάθημα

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

## Εργασία με τα Jupyter Notebooks

### Εκκίνηση του Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Εκτέλεση κελιών Notebook

1. **Εκτέλεση ενός κελιού**: Πατήστε `Shift + Enter` ή κάντε κλικ στο κουμπί «Run»
2. **Εκτέλεση όλων των κελιών**: Στο JupyterLab, επιλέξτε «Run» → «Run All Cells»
3. **Επανεκκίνηση του πυρήνα**: Επιλέξτε «Kernel» → «Restart» αν αντιμετωπίσετε προβλήματα

### Παράδειγμα: Εργασία με δεδομένα σε Notebook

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

### Αποθήκευση της εργασίας σας

- Το Jupyter αποθηκεύει αυτόματα περιοδικά
- Μη αυτόματη αποθήκευση: Πατήστε `Ctrl + S` (ή `Cmd + S` σε macOS)
- Η πρόοδός σας αποθηκεύεται στο `.ipynb` αρχείο

## Χρήση της εφαρμογής κουίζ

### Εκτέλεση της εφαρμογής κουίζ τοπικά

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Συμμετοχή σε κουίζ

1. Οι σύνδεσμοι για τα κουίζ πριν από το μάθημα βρίσκονται στην αρχή κάθε μαθήματος
2. Οι σύνδεσμοι για τα κουίζ μετά το μάθημα βρίσκονται στο τέλος κάθε μαθήματος
3. Κάθε κουίζ έχει 3 ερωτήσεις
4. Τα κουίζ έχουν σχεδιαστεί για να ενισχύουν τη μάθηση, όχι για να εξετάζουν εξαντλητικά

### Αρίθμηση κουίζ

- Τα κουίζ αριθμούνται από το 0 έως το 39 (40 κουίζ συνολικά)
- Κάθε μάθημα έχει συνήθως ένα κουίζ πριν και ένα μετά
- Οι διευθύνσεις URL των κουίζ περιλαμβάνουν τον αριθμό του κουίζ: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Συνηθισμένες ροές εργασίας

### Ροή εργασίας 1: Διαδρομή για εντελώς αρχάριους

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

### Ροή εργασίας 2: Μάθηση ανά θεματική ενότητα

Αν σας ενδιαφέρει κάποιο συγκεκριμένο θέμα:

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

### Ροή εργασίας 3: Μάθηση με βάση έργα

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Ροή εργασίας 4: Επιστήμη δεδομένων στο cloud

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Αυτή η διαδρομή χρησιμοποιεί κλασική μηχανική μάθηση στο Azure ML Studio και το Azure ML
SDK v2. Η Παραγωγική ΤΝ αποτελεί ξεχωριστό, προαιρετικό θέμα: χρησιμοποιήστε το
[Παραγωγική ΤΝ για αρχάριους](https://github.com/microsoft/generative-ai-for-beginners)
για μια εισαγωγή στην παραγωγική ΤΝ και το Microsoft Foundry. Δεν αποτελεί
προαπαιτούμενο για την ολοκλήρωση αυτών των μαθημάτων.

## Συμβουλές για αυτοδίδακτους

### Οργανωθείτε

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Εξασκηθείτε τακτικά

- Αφιερώστε συγκεκριμένο χρόνο κάθε μέρα ή εβδομάδα
- Ολοκληρώστε τουλάχιστον ένα μάθημα την εβδομάδα
- Επαναλαμβάνετε τα προηγούμενα μαθήματα ανά τακτά διαστήματα

### Συμμετέχετε στην κοινότητα

- Εγγραφείτε στο [ειδικό κανάλι Discord](https://aka.ms/foundry/discord)
- Μοιραστείτε την πρόοδό σας και κάντε ερωτήσεις

### Δημιουργήστε δικά σας έργα

Αφού ολοκληρώσετε τα μαθήματα, εφαρμόστε τις έννοιες σε προσωπικά έργα:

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

## Συμβουλές για εκπαιδευτικούς

### Προετοιμασία τάξης

1. Δείτε το [for-teachers.md](for-teachers.md) για αναλυτικές οδηγίες
2. Επιλέξτε ένα κοινόχρηστο περιβάλλον, όπως το Codespaces, και ένα υποστηριζόμενο εργαλείο διαχείρισης εργασιών. Το GitHub Classroom αποσύρθηκε τον Αύγουστο του 2026· δείτε το [for-teachers.md](for-teachers.md).
3. Δημιουργήστε ένα κανάλι επικοινωνίας (Discord, Slack ή Teams)

### Σχεδιασμός μαθημάτων

**Προτεινόμενο πρόγραμμα 10 εβδομάδων:**

- **Εβδομάδες 1-2**: Εισαγωγή (Μαθήματα 1-4)
- **Εβδομάδες 3-4**: Εργασία με δεδομένα (Μαθήματα 5-8)
- **Εβδομάδες 5-6**: Οπτικοποίηση δεδομένων (Μαθήματα 9-13)
- **Εβδομάδες 7-8**: Κύκλος ζωής της επιστήμης δεδομένων (Μαθήματα 14-16)
- **Εβδομάδα 9**: Επιστήμη δεδομένων στο cloud (Μαθήματα 17-19)
- **Εβδομάδα 10**: Εφαρμογές στον πραγματικό κόσμο και τελικές εργασίες (Μάθημα 20)

### Εκτέλεση του Docsify για πρόσβαση εκτός σύνδεσης

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Βαθμολόγηση εργασιών

- Ελέγξτε τα Notebook των μαθητών για να δείτε αν ολοκληρώθηκαν οι ασκήσεις
- Ελέγξτε την κατανόηση μέσω των βαθμολογιών των κουίζ
- Αξιολογήστε τις τελικές εργασίες με βάση τις αρχές του κύκλου ζωής της επιστήμης δεδομένων

### Δημιουργία εργασιών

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

## Εργασία εκτός σύνδεσης

### Λήψη πόρων

Τα τοπικά σύνολα δεδομένων που περιλαμβάνονται και οι εγκατεστημένες βιβλιοθήκες Python μπορούν να χρησιμοποιηθούν χωρίς σύνδεση δικτύου. Ο ιστότοπος τεκμηρίωσης εξακολουθεί να φορτώνει στοιχεία από CDN, ενώ τα απομακρυσμένα Notebook, τα βίντεο, τα κουίζ που φιλοξενούνται αλλού και οι ασκήσεις Azure έχουν ξεχωριστές απαιτήσεις σύνδεσης δικτύου. Δοκιμάστε εκ των προτέρων τις προγραμματισμένες δραστηριότητες της τάξης εκτός σύνδεσης, αντί να θεωρείτε ότι ένα κλωνοποιημένο αποθετήριο περιλαμβάνει όλους τους πόρους.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Τοπική εκτέλεση της τεκμηρίωσης

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Τοπική εκτέλεση της εφαρμογής κουίζ

```bash
cd quiz-app
npm run serve
```

## Πρόσβαση σε μεταφρασμένο περιεχόμενο

Οι μεταφράσεις είναι διαθέσιμες σε περισσότερες από 40 γλώσσες:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Κάθε μετάφραση διατηρεί την ίδια δομή με την αγγλική έκδοση.

## Πρόσθετοι πόροι

### Συνεχίστε με τα προγράμματα σπουδών της Microsoft

- [Μηχανική μάθηση για αρχάριους](https://github.com/microsoft/ML-For-Beginners): εμβαθύνετε στην κλασική παλινδρόμηση, ταξινόμηση, ομαδοποίηση και αξιολόγηση μοντέλων μετά τα μαθήματα προετοιμασίας δεδομένων.
- [ΤΝ για αρχάριους](https://github.com/microsoft/AI-For-Beginners): εξερευνήστε νευρωνικά δίκτυα, όραση υπολογιστών και επεξεργασία γλώσσας αφού κατανοήσετε τη βασική ροή εργασίας δεδομένων.
- [Ανάπτυξη ιστού για αρχάριους](https://github.com/microsoft/Web-Dev-For-Beginners): αποκτήστε δεξιότητες HTML, CSS και JavaScript προτού επεκτείνετε τη διαδραστική οπτικοποίηση του μαθήματος 13.

Αυτά είναι προαιρετικά επόμενα βήματα, όχι προαπαιτούμενα για κάθε μάθημα. Η διαδρομή cloud αυτού του προγράμματος παραμένει στο **Azure Machine Learning** για κλασική μηχανική μάθηση σε πινακοειδή δεδομένα, με τις τρέχουσες ροές εργασίας του Studio και το SDK v2· δεν μεταβαίνει σε διαφορετική πλατφόρμα ΤΝ.

### Συνεχίστε τη μάθηση

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Πρόσθετες μαθησιακές διαδρομές
- [Κόμβος μαθητών](https://docs.microsoft.com/learn/student-hub) - Πόροι για μαθητές
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Προαιρετικό φόρουμ κοινότητας ΤΝ, ξεχωριστό από τη διαδρομή κλασικού Azure ML αυτού του μαθήματος

### Σχετικά προγράμματα σπουδών

- [ΤΝ για αρχάριους](https://aka.ms/ai-beginners)
- [Μηχανική μάθηση για αρχάριους](https://aka.ms/ml-beginners)
- [Ανάπτυξη ιστού για αρχάριους](https://aka.ms/webdev-beginners)
- [Παραγωγική ΤΝ για αρχάριους](https://aka.ms/genai-beginners)

## Λήψη βοήθειας

- Δείτε το [TROUBLESHOOTING.md](TROUBLESHOOTING.md) για συνηθισμένα προβλήματα
- Αναζητήστε στα [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Γίνετε μέλος στο [Discord](https://aka.ms/ds4beginners/discord)
- Δείτε το [CONTRIBUTING.md](CONTRIBUTING.md) για να αναφέρετε προβλήματα ή να συνεισφέρετε

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->