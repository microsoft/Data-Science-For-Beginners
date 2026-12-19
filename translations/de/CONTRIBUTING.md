# Zum Data-Science-for-Beginners-Lehrplan beitragen

Vielen Dank für Ihr Interesse daran, zum Lehrplan „Data Science for Beginners“ beizutragen! Beiträge aus der Community sind willkommen.

## Inhaltsverzeichnis

- [Verhaltenskodex](#code-of-conduct)
- [Wie kann ich beitragen?](#how-can-i-contribute)
- [Erste Schritte](#getting-started)
- [Richtlinien für Beiträge](#contribution-guidelines)
- [Ablauf für Pull Requests](#pull-request-process)
- [Stilrichtlinien](#style-guidelines)
- [Contributor License Agreement](#contributor-license-agreement)

## Verhaltenskodex

Dieses Projekt hat den [Microsoft Open Source-Verhaltenskodex](https://opensource.microsoft.com/codeofconduct/).
Weitere Informationen finden Sie in den [FAQ zum Verhaltenskodex](https://opensource.microsoft.com/codeofconduct/faq/)
oder wenden Sie sich an [opencode@microsoft.com](mailto:opencode@microsoft.com) wenn Sie weitere Fragen oder Anmerkungen haben.

## Wie kann ich beitragen?

### Fehler melden

Bei Fragen zum Kurs oder zur Einrichtung stellen Sie Ihre Frage im
[dafür vorgesehenen Discord-Kanal](https://aka.ms/foundry/discord).
Bei reproduzierbaren Fehlern in Lektionen oder Beispielen prüfen Sie zunächst die vorhandenen
[Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues) und vermeiden Sie so Duplikate.
Wenn Sie nicht sicher sind, ob es sich um einen Fehler handelt, fragen Sie auf Discord und schildern Sie, was Sie bereits versucht haben.
Geben Sie in Ihrem Fehlerbericht möglichst viele Details an:

- **Verwenden Sie einen klaren und aussagekräftigen Titel**
- **Beschreiben Sie genau, wie sich das Problem reproduzieren lässt**
- **Geben Sie konkrete Beispiele an** (Codeausschnitte, Screenshots)
- **Beschreiben Sie das beobachtete Verhalten und was Sie erwartet haben**
- **Geben Sie Details zu Ihrer Umgebung an** (Betriebssystem, Python-Version, Browser)

Fügen Sie Berichten oder Screenshots keine Zugangsdaten oder privaten Daten hinzu. Melden Sie vermutete
Sicherheitslücken vertraulich, wie in [SECURITY.md](SECURITY.md).

### Verbesserungen vorschlagen

Vorschläge für Verbesserungen sind willkommen! Beachten Sie beim Vorschlagen von Verbesserungen Folgendes:

- **Verwenden Sie einen klaren und aussagekräftigen Titel**
- **Beschreiben Sie die vorgeschlagene Verbesserung ausführlich**
- **Erklären Sie, warum diese Verbesserung nützlich wäre**
- **Nennen Sie gegebenenfalls ähnliche Funktionen in anderen Projekten**

### Zur Dokumentation beitragen

Verbesserungen an der Dokumentation sind immer willkommen:

- **Korrigieren Sie Tipp- und Grammatikfehler**
- **Verbessern Sie die Verständlichkeit der Erläuterungen**
- **Ergänzen Sie fehlende Dokumentation**
- **Aktualisieren Sie veraltete Informationen**
- **Fügen Sie Beispiele oder Anwendungsfälle hinzu**

### Code beitragen

Codebeiträge sind willkommen, darunter:

- **Neue Lektionen oder Übungen**
- **Fehlerbehebungen**
- **Verbesserungen an bestehenden Notebooks**
- **Neue Datensätze oder Beispiele**
- **Verbesserungen an der Quiz-Anwendung**

## Erste Schritte

### Voraussetzungen

Stellen Sie vor Ihrem Beitrag sicher, dass Folgendes vorhanden ist:

1. Ein GitHub-Konto
2. Git ist auf Ihrem System installiert
3. Python 3.12 oder 3.13 sowie die Root- `requirements.txt` Umgebung für lokale Python-Lektionen
4. Node.js und npm (für Beiträge zur Quiz-Anwendung)
5. Vertrautheit mit der Struktur des Lehrplans

Siehe [INSTALLATION.md](INSTALLATION.md) für ausführliche Einrichtungsanweisungen.

### Fork erstellen und klonen

1. **Erstellen Sie einen Fork des Repositorys** auf GitHub
2. **Klonen Sie Ihren Fork** lokal:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Upstream-Remote hinzufügen**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Branch erstellen

Erstellen Sie einen neuen Branch für Ihre Arbeit:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Namenskonventionen für Branches:

- `feature/` - Neue Funktionen oder Lektionen
- `fix/` - Fehlerbehebungen
- `docs/` - Änderungen an der Dokumentation
- `refactor/` - Code-Refactoring

## Richtlinien für Beiträge

### Inhalte für Lektionen

Beachten Sie beim Erstellen von Lektionen oder Ändern bestehender Lektionen Folgendes:

1. **Halten Sie sich an die bestehende Struktur**:
   - README.md mit den Inhalten der Lektion
   - Jupyter-Notebook mit Übungen
   - Aufgabe (falls zutreffend)
   - Links zu Tests vor und nach der Lektion

2. **Fügen Sie folgende Elemente hinzu**:
   - Klare Lernziele
   - Schrittweise Erläuterungen
   - Kommentierte Codebeispiele
   - Übungen zum praktischen Lernen
   - Links zu zusätzlichen Ressourcen

3. **Achten Sie auf Barrierefreiheit**:
   - Verwenden Sie eine klare, einfache Sprache
   - Fügen Sie Bildern Alternativtexte hinzu
   - Kommentieren Sie den Code
   - Berücksichtigen Sie verschiedene Lernstile

### Jupyter-Notebooks

1. **Löschen Sie alle Ausgaben** bevor Sie Ihre Änderungen committen:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Fügen Sie Markdown-Zellen** mit Erläuterungen hinzu

3. **Sorgen Sie für eine einheitliche Formatierung**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Testen Sie Ihr Notebook** vor dem Einreichen vollständig

### Python-Code

Halten Sie sich an die [PEP 8](https://www.python.org/dev/peps/pep-0008/) Stilrichtlinien:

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

### Beiträge zur Quiz-Anwendung

Beachten Sie beim Ändern der Quiz-Anwendung Folgendes:

1. **Testen Sie lokal**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Führen Sie den Linter aus**:
   ```bash
   npm run lint
   ```

3. **Stellen Sie sicher, dass der Build erfolgreich ist**:
   ```bash
   npm run build
   ```

4. **Halten Sie sich an den Vue.js Style Guide** und die bestehenden Muster

### Übersetzungen

Beachten Sie beim Hinzufügen oder Aktualisieren von Übersetzungen Folgendes:

1. Halten Sie sich an die Struktur im `translations/` Ordner
2. Verwenden Sie den Sprachcode als Ordnernamen (z. B. `fr` für Französisch)
3. Behalten Sie dieselbe Dateistruktur wie in der englischen Version bei
4. Aktualisieren Sie Quiz-Links, sodass sie den Sprachparameter enthalten: `?loc=fr`
5. Testen Sie alle Links und die Formatierung

## Ablauf für Pull Requests

### Vor dem Einreichen

1. **Aktualisieren Sie Ihren Branch** mit den neuesten Änderungen:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Testen Sie Ihre Änderungen**:
   - Führen Sie alle geänderten Notebooks aus
   - Testen Sie die Quiz-Anwendung, falls Sie sie geändert haben
   - Prüfen Sie, ob alle Links funktionieren
   - Prüfen Sie auf Rechtschreib- und Grammatikfehler

3. **Committen Sie Ihre Änderungen**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Formulieren Sie klare Commit-Nachrichten:
   - Verwenden Sie die Gegenwartsform („Funktion hinzufügen“ statt „Funktion hinzugefügt“)
   - Verwenden Sie die Befehlsform („Cursor verschieben nach …“ statt „Cursor verschiebt sich nach …“)
   - Beschränken Sie die erste Zeile auf 72 Zeichen
   - Verweisen Sie gegebenenfalls auf Issues und Pull Requests

4. **Pushen Sie Ihre Änderungen in Ihren Fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Pull Request erstellen

1. Rufen Sie das [Repository](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klicken Sie auf „Pull requests“ → „New pull request“
3. Klicken Sie auf „compare across forks“
4. Wählen Sie Ihren Fork und Branch aus
5. Klicken Sie auf „Create pull request“

### Format des PR-Titels

Verwenden Sie klare, aussagekräftige Titel in folgendem Format:

```text
[Component] Brief description
```

Beispiele:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### PR-Beschreibung

Geben Sie in Ihrer PR-Beschreibung Folgendes an:

- **Was**: Welche Änderungen haben Sie vorgenommen?
- **Warum**: Warum sind diese Änderungen notwendig?
- **Wie**: Wie haben Sie die Änderungen umgesetzt?
- **Tests**: Wie haben Sie die Änderungen getestet?
- **Screenshots**: Fügen Sie bei visuellen Änderungen Screenshots hinzu
- **Zugehörige Issues**: Verweisen Sie auf zugehörige Issues (z. B. „Behebt #123")

### Überprüfungsprozess

1. **Automatisierte Prüfungen** werden für Ihren PR ausgeführt
2. **Maintainer prüfen** Ihren Beitrag
3. **Setzen Sie Feedback um,** indem Sie zusätzliche Commits erstellen
4. Nach der Genehmigung wird ein **Maintainer Ihren PR mergen** Ihren PR

### Nach dem Mergen Ihres PRs

1. Löschen Sie Ihren Branch:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Aktualisieren Sie Ihren Fork:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Stilrichtlinien

### Markdown

- Verwenden Sie einheitliche Überschriftenebenen
- Lassen Sie zwischen Abschnitten Leerzeilen
- Verwenden Sie Codeblöcke mit Sprachangabe:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Fügen Sie Bildern Alternativtexte hinzu: `![Alt text](image.png)`
- Halten Sie Zeilen auf angemessener Länge (etwa 80–100 Zeichen)

### Python

- Halten Sie sich an den PEP-8-Styleguide
- Verwenden Sie aussagekräftige Variablennamen
- Fügen Sie Funktionen Docstrings hinzu
- Fügen Sie gegebenenfalls Typannotationen hinzu:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Halten Sie sich an die bestehenden Vue.js-3-Komponentenmuster
- Verwenden Sie die bereitgestellte ESLint-Konfiguration
- Schreiben Sie modulare, wiederverwendbare Komponenten
- Kommentieren Sie komplexe Logik

### Dateiorganisation

- Bewahren Sie zusammengehörige Dateien am selben Ort auf
- Verwenden Sie aussagekräftige Dateinamen
- Halten Sie sich an die bestehende Verzeichnisstruktur
- Committen Sie keine unnötigen Dateien (.DS_Store, .pyc, node_modules, usw.)

## Contributor License Agreement

Dieses Projekt begrüßt Beiträge und Vorschläge. Für die meisten Beiträge müssen Sie
einem Contributor License Agreement zustimmen (CLA) und erklären, dass Sie das Recht haben,
uns die Rechte zur Nutzung Ihres Beitrags einzuräumen, und dies auch tatsächlich tun. Einzelheiten finden Sie unter
https://cla.microsoft.com.

Wenn Sie einen Pull Request einreichen, stellt ein CLA-Bot automatisch fest, ob Sie
ein CLA bereitstellen müssen, und kennzeichnet den PR entsprechend (z. B. mit einem Label oder Kommentar). Folgen Sie einfach den
Anweisungen des Bots. Dies müssen Sie nur einmal für alle Repositorys tun, die unser CLA verwenden.

## Fragen?

Bei Fragen zum Kurs oder zur Einrichtung stellen Sie Ihre Frage im
[dafür vorgesehenen Discord-Kanal](https://aka.ms/foundry/discord).
Siehe [SUPPORT.md](SUPPORT.md) für Einrichtungsanleitungen und
Anweisungen zum Melden reproduzierbarer Fehler oder zum Anfordern von Funktionen.

## Vielen Dank!

Ihre Beiträge verbessern diesen Lehrplan für alle. Vielen Dank, dass Sie sich die Zeit nehmen, einen Beitrag zu leisten!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->