# Arbeiten mit Daten: Python und die Pandas-Bibliothek

| ![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Arbeiten mit Python – _Sketchnote von [@nitya](https://twitter.com/nitya)_                 |

[![Intro-Video](../../../../translated_images/de/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Während Datenbanken sehr effiziente Möglichkeiten bieten, Daten zu speichern und mit Abfragesprachen abzufragen, ist die flexibelste Art der Datenverarbeitung das Schreiben eines eigenen Programms zur Manipulation von Daten. In vielen Fällen wäre eine Datenbankabfrage jedoch der effektivere Weg. Doch in einigen Fällen, wenn komplexere Datenverarbeitung notwendig ist, lässt sich dies nicht einfach mit SQL erledigen.
Datenverarbeitung kann in jeder Programmiersprache programmiert werden, aber es gibt bestimmte Sprachen, die im Hinblick auf die Arbeit mit Daten höherwertig sind. Datenwissenschaftler bevorzugen typischerweise eine der folgenden Sprachen:

* **[Python](https://www.python.org/)**, eine universelle Programmiersprache, die aufgrund ihrer Einfachheit oft als eine der besten Optionen für Einsteiger gilt. Python bietet viele zusätzliche Bibliotheken, mit denen sich zahlreiche praktische Aufgaben lösen lassen, etwa das Extrahieren von Daten aus ZIP-Archiven oder das Umwandeln von Bildern in Graustufen. Neben der Datenwissenschaft wird Python auch häufig für die Webentwicklung verwendet. 
* **[R](https://www.r-project.org/)** ist eine Programmiersprache und -umgebung, die für statistische Berechnungen und Grafiken entwickelt wurde. Das CRAN-Paketrepository bietet viele Werkzeuge für Analysen.
* **[Julia](https://julialang.org/)** ist eine universelle Programmiersprache, die für numerische Berechnungen mit hoher Leistung entwickelt wurde. Die Leistung hängt von der Implementierung und der Arbeitslast ab, nicht nur von der Sprache.

In dieser Lektion konzentrieren wir uns auf die Verwendung von Python für einfache Datenverarbeitung. Wir setzen grundlegende Vertrautheit mit der Sprache voraus. Wenn Sie einen tieferen Einblick in Python wünschen, können Sie auf eine der folgenden Ressourcen zurückgreifen:

* [Lerne Python auf unterhaltsame Weise mit Turtle Graphics und Fraktalen](https://github.com/shwars/pycourse) – GitHub-basierter Schnellkurs in Python-Programmierung
* [Mach deine ersten Schritte mit Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Lernpfad auf [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Daten können in vielen Formen vorliegen. In dieser Lektion betrachten wir drei Formen von Daten – **tabellarische Daten**, **Text** und **Bilder**.

Wir konzentrieren uns auf einige wenige Beispiele der Datenverarbeitung, statt Ihnen eine vollständige Übersicht aller verwandten Bibliotheken zu geben. Das ermöglicht es Ihnen, die Hauptidee zu erfassen und gibt Ihnen ein Verständnis darüber, wo Sie Lösungen für Ihre Probleme finden können, wenn Sie sie benötigen.

> **Der nützlichste Rat:** Wenn Sie eine bestimmte Operation auf Daten durchführen müssen und nicht wissen, wie, versuchen Sie, online danach zu suchen. [Stackoverflow](https://stackoverflow.com/) enthält meist viele nützliche Python-Codebeispiele für viele typische Aufgaben.



## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Lernziele und Voraussetzungen

Sie werden Series nach Index ausrichten, DataFrames filtern und gruppieren, zeitindizierte Zählungen verarbeiten und einfache gemeinsame Vorkommen von Begriffen extrahieren. Grundkenntnisse in Python und die Anforderungen im Stammverzeichnis werden vorausgesetzt. Führen Sie die Notebooks aus diesem Unterrichtsverzeichnis aus; verwenden Sie die lokalen historischen/synthetischen Eingaben, bevor Sie optionale externe Daten ausprobieren.

## Tabellarische Daten und DataFrames

Sie sind tabellarische Daten bereits begegnet, als wir über relationale Datenbanken gesprochen haben. Wenn Sie viele Daten haben, die in vielen verschiedenen verknüpften Tabellen enthalten sind, macht es definitiv Sinn, SQL zur Arbeit damit zu nutzen. Es gibt aber viele Fälle, in denen wir eine Tabelle mit Daten haben und Einblick oder Verständnis über diese Daten gewinnen müssen, z. B. die Verteilung, Korrelationen zwischen Werten etc. In der Datenwissenschaft gibt es viele Fälle, in denen wir Daten transformieren und dann visualisieren möchten. Beide Schritte lassen sich leicht mit Python ausführen.

Es gibt zwei am häufigsten genutzte Bibliotheken in Python, die Ihnen bei der Arbeit mit tabellarischen Daten helfen:

* **[Pandas](https://pandas.pydata.org/)** ermöglicht die Manipulation sogenannter **DataFrames**, die analog zu relationalen Tabellen sind. Sie können benannte Spalten haben und verschiedene Operationen auf Zeilen, Spalten und DataFrames im Allgemeinen ausführen.
* **[Numpy](https://numpy.org/)** ist eine Bibliothek zum Arbeiten mit **Tensoren**, das heißt mehrdimensionalen **Arrays**. Ein Array hat Werte gleichen Typs und ist einfacher als ein DataFrame, bietet aber mehr mathematische Operationen und erzeugt weniger Overhead.

Es gibt auch ein paar andere Bibliotheken, die Sie kennen sollten:

* **[Matplotlib](https://matplotlib.org/)** ist eine Bibliothek für Datenvisualisierung und das Erstellen von Diagrammen
* **[SciPy](https://www.scipy.org/)** ist eine Bibliothek mit einigen zusätzlichen wissenschaftlichen Funktionen. Wir sind dieser Bibliothek bereits begegnet, als wir über Wahrscheinlichkeit und Statistik gesprochen haben

Hier ist ein Codeabschnitt, den Sie typischerweise verwenden würden, um diese Bibliotheken am Anfang Ihres Python-Programms zu importieren:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas dreht sich um einige Grundkonzepte.

### Series

**Series** ist eine Folge von Werten, ähnlich einer Liste oder einem Numpy-Array. Der Hauptunterschied ist, dass eine Series auch einen **Index** hat und wenn wir Operationen auf Series ausführen (z. B. Addieren), wird der Index berücksichtigt. Der Index kann so einfach sein wie eine ganzzahlige Zeilennummer (das ist der Standardindex beim Erstellen einer Series aus einer Liste oder einem Array) oder er kann eine komplexere Struktur haben, z.B. ein Datumsintervall.

> **Hinweis**: Im begleitenden Notebook [`notebook.ipynb`](notebook.ipynb) finden Sie einige einführende Pandas-Beispiele. Wir erläutern hier nur einige Beispiele und Sie sind herzlich eingeladen, sich das vollständige Notebook anzusehen.

Betrachten wir ein Beispiel: Wir wollen die Verkäufe unseres Eisspezialitätenverkaufs analysieren. Generieren wir eine Series mit Verkaufszahlen (Anzahl verkaufter Artikel pro Tag) für einen bestimmten Zeitraum:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Zeitreihendiagramm](../../../../translated_images/de/timeseries-1.80de678ab1cf727e.webp)

Angenommen, wir organisieren jede Woche eine Party für Freunde und nehmen zusätzlich 10 Packungen Eis für die Party mit. Wir können eine weitere Series erstellen, die nach Woche indiziert ist, um das zu demonstrieren:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Wenn wir zwei Series addieren, erhalten wir die Gesamtzahl:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Zeitreihendiagramm](../../../../translated_images/de/timeseries-2.aae51d575c55181c.webp)

> **Beachten Sie** dass `items_sold + additional_items` würde zu `NaN` (*keine Zahl*) bei Datumsangaben, die in `additional_items`. pandas richtet die beiden Series anhand ihrer Datumslabels aus. Hier `fill_value=0` ist sinnvoll, weil kein wöchentlicher Eintrag null zusätzliche Packungen bedeutet und nicht eine unbekannte Anzahl von Verkäufen.

Bei Zeitreihen können wir außerdem die Series mit unterschiedlichen Zeitintervallen **neu abtasten** (resample). Wenn wir zum Beispiel den durchschnittlichen Verkaufsvolumen monatlich berechnen wollen, können wir folgenden Code verwenden:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Monatliche Zeitreihenmittelwerte](../../../../translated_images/de/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

Ein DataFrame ist im Wesentlichen eine Sammlung von Series mit demselben Index. Wir können mehrere Series zu einem DataFrame zusammenführen:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Das erzeugt eine horizontale Tabelle wie diese:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | mag  | es  | zu  | benutzen | und | Pandas | sehr | gern |

Wir können auch Series als Spalten verwenden und Spaltennamen mit einem Wörterbuch angeben:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Das ergibt eine Tabelle wie diese:

|     | A   | B        |
| --- | --- | -------- |
| 0   | 1   | I        |
| 1   | 2   | mag      |
| 2   | 3   | es       |
| 3   | 4   | benutzen |
| 4   | 5   | Python   |
| 5   | 6   | und      |
| 6   | 7   | Pandas   |
| 7   | 8   | sehr     |
| 8   | 9   | gern     |

**Hinweis**: Wir können dieses Tabellenlayout auch erhalten, indem wir die vorherige Tabelle transponieren, z.B. durch Schreiben von

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Hier bedeutet `.T` die Operation des Transponierens des DataFrames, d.h. Reihen und Spalten werden vertauscht, und die Funktion `rename` erlaubt uns, Spalten umzubenennen, um das vorherige Beispiel zu entsprechen.

Hier sind einige der wichtigsten Operationen, die wir an DataFrames durchführen können:

**Auswahl von Spalten**. Wir können einzelne Spalten auswählen, indem wir `df['A']` schreiben – diese Operation gibt eine Series zurück. Wir können auch eine Teilmenge von Spalten in einen anderen DataFrame auswählen, indem wir `df[['B','A']]` schreiben – dies gibt einen weiteren DataFrame zurück.

**Filtern** bestimmter Zeilen nach Kriterien. Um zum Beispiel nur Zeilen mit der Spalte `A` größer als 5 zu behalten, schreiben wir `df[df['A']>5]`.

> **Hinweis**: Die Funktionsweise des Filterings ist folgende. Der Ausdruck `df['A']<5` liefert eine boolesche Series, die angibt, ob der Ausdruck für jedes Element der ursprünglichen Series `df['A']` `True` oder `False` ist. Wenn eine boolesche Series als Index verwendete wird, liefert sie eine Teilmenge der Zeilen im DataFrame. Deshalb ist es nicht möglich, beliebige Python-Boolsche Ausdrücke zu verwenden, z.B. wäre `df[df['A']>5 and df['A']<7]` falsch. Stattdessen sollten Sie die spezielle Operation `&` auf booleschen Series verwenden, also `df[(df['A']>5) & (df['A']<7)]` schreiben (*Klammern sind hier wichtig*).

**Erstellen neuer berechenbarer Spalten**. Wir können einfach neue berechenbare Spalten für unseren DataFrame mit intuitiven Ausdrücken erstellen wie diesem:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Dieses Beispiel berechnet die Divergenz von A zu ihrem Mittelwert. Tatsächlich wird hier eine Series berechnet und dann dieser Series auf der linken Seite zugewiesen, wodurch eine weitere Spalte entsteht. Deshalb dürfen wir keine Operationen verwenden, die mit Series nicht kompatibel sind. Das folgende Beispiel ist falsch:

```python
# Falscher Code -> df['ADescr'] = "Niedrig" wenn df['A'] < 5 sonst "Hoch"
df['LenB'] = len(df['B']) # <- Falsches Ergebnis
``` 

Das letztgenannte Beispiel, obwohl syntaktisch korrekt, ergibt ein falsches Resultat, weil es die Länge der Series `B` allen Werten der Spalte zuweist, nicht jedoch die Länge der einzelnen Elemente, wie von uns beabsichtigt.

Wenn wir komplexe Ausdrücke berechnen müssen, können wir die Funktion `apply` verwenden. Das letzte Beispiel kann wie folgt geschrieben werden:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# oder
df['LenB'] = df['B'].apply(len)
```

Nach den obigen Operationen erhalten wir folgenden DataFrame:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | mag    | -3.0 | 4    |
| 2   | 3   | es     | -2.0 | 2    |
| 3   | 4   | benutzen | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | und    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | sehr   | 3.0  | 4    |
| 8   | 9   | gern   | 4.0  | 4    |

**Auswahl von Zeilen basierend auf Zahlen** kann mit dem Konstrukt `iloc` erfolgen. Zum Beispiel, um die ersten 5 Zeilen eines DataFrames auszuwählen:

```python
df.iloc[:5]
```

**Gruppieren** wird oft verwendet, um ein Ergebnis ähnlich wie *Pivot-Tabellen* in Excel zu erhalten. Angenommen, wir wollen den Mittelwert der Spalte `A` für jede gegebene Anzahl von `LenB` berechnen. Dann können wir unseren DataFrame nach `LenB` gruppieren und `mean` aufrufen:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Falls wir den Mittelwert und die Anzahl der Elemente in jeder Gruppe benötigen, können wir eine komplexere Funktion `aggregate` verwenden:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Dies ergibt folgende Tabelle:

| LenB | Anzahl | Mittelwert |
| ---- | ------ | ---------- |
| 1    | 1      | 1.000000   |
| 2    | 1      | 3.000000   |
| 3    | 2      | 5.000000   |
| 4    | 3      | 6.333333   |
| 6    | 2      | 6.000000   |

### Daten erhalten

Wir haben gesehen, wie man Series und DataFrames aus Python-Objekten erstellt. Daten können auch aus einer CSV-Datei stammen. Führe aus diesem Unterrichtsverzeichnis den folgenden Befehl aus, um den mitgelieferten Honig-Datensatz zu laden:

```python
df = pd.read_csv('../../data/honey.csv')
```

Wir werden im Abschnitt „Challenge“ weitere Beispiele zum Laden von Daten sehen, einschließlich des Abrufs von externen Websites


### Drucken und Plotten

Ein Data Scientist muss Daten oft erkunden, daher ist es wichtig, in der Lage zu sein, sie zu visualisieren. Wenn das DataFrame groß ist, wollen wir oft nur sicherstellen, dass alles korrekt läuft, indem wir die ersten paar Zeilen ausdrucken. Das kann man durch Aufruf von `df.head()` machen. Wenn Sie es aus dem Jupyter Notebook ausführen, wird das DataFrame in einer schönen tabellarischen Form ausgegeben.

Wir haben auch die Nutzung der Funktion `plot` gesehen, um einige Spalten zu visualisieren. Während `plot` für viele Aufgaben sehr nützlich ist und viele verschiedene Diagrammtypen über den Parameter `kind=` unterstützt, können Sie immer die reine `matplotlib`-Bibliothek verwenden, um etwas Komplexeres zu plotten. Die Datenvisualisierung werden wir in separaten Kurslektionen detailliert behandeln.

Dieser Überblick deckt die wichtigsten Konzepte von Pandas ab, jedoch ist die Bibliothek sehr umfangreich und es gibt keine Grenze für das, was Sie damit machen können! Wenden wir dieses Wissen nun an, um ein konkretes Problem zu lösen.

## 🚀 Herausforderung 1: Analyse der COVID-Ausbreitung

Untersuche zunächst **historisch gemeldete COVID-19-Fälle**, anhand des mitgelieferten Johns-Hopkins-CSSE-Snapshots für den Zeitraum vom **22. Januar bis 15. Juni 2020**. Das [Upstream-Repository](https://github.com/CSSEGISandData/COVID-19) stellte am 10. März 2023 die täglichen Aktualisierungen ein. Dabei handelt es sich um gemeldete Zahlen, nicht um sämtliche Infektionen oder eine aktuelle Überwachung. Das Notebook gibt seinen Datumsbereich aus und liest die lokale Bevölkerungszuordnung ein, sodass die Standardanalyse offline funktioniert.

Da wir zeigen wollen, wie man mit Daten umgeht, laden wir Sie ein, [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) zu öffnen und es von oben bis unten durchzulesen. Sie können auch Zellen ausführen und einige Herausforderungen bearbeiten, die wir für Sie am Ende hinterlassen haben.

![COVID Spread](../../../../translated_images/de/covidspread.f3d131c4f1d260ab.webp)

> Wenn Sie nicht wissen, wie man Code in Jupyter Notebook ausführt, schauen Sie sich [diesen Artikel](https://soshnikov.com/education/how-to-execute-notebooks-from-github/) an.

## Arbeiten mit unstrukturierten Daten

Obwohl Daten sehr oft tabellarisch vorliegen, müssen wir in manchen Fällen mit weniger strukturierten Daten umgehen, zum Beispiel Text oder Bildern. Um in diesem Fall die oben gesehenen Datenverarbeitungstechniken anwenden zu können, müssen wir irgendwie strukturierte Daten **extrahieren**. Hier sind ein paar Beispiele:

* Schlüsselwörter aus Texten extrahieren und prüfen, wie häufig sie vorkommen
* Neuronale Netze verwenden, um Informationen über Objekte im Bild zu extrahieren
* Bildabmessungen oder Objektbezeichnungen extrahieren und dabei Berechtigungen und Unsicherheit prüfen

## 🚀 Herausforderung 2: Analyse von COVID-Forschungsarbeiten

Üben Sie die Textverarbeitung anhand von acht **fiktiven Abstracts** , die im Notebook eingebettet sind. Diese kleine, repository-lizenzierte Testdatenbasis macht die Standardübung ohne großen Download reproduzierbar. Es handelt sich nicht um ein echtes biomedizinisches Korpus und es eignet sich nicht für Behandlungsempfehlungen.

Der optionale Pfad mit realen Daten verwendet den historischen [CORD-19-Datensatz](https://github.com/allenai/cord19). Die letzte Veröffentlichung erfolgte am **2. Juni 2022**, , mit über einer Million indexierter wissenschaftlicher Arbeiten laut den Betreuern. Beziehen Sie `metadata.csv` aus den offiziellen Release-Anweisungen oder von Kaggle ((möglicherweise ist eine Registrierung erforderlich)), prüfen Sie den Datensatz und die Lizenzen der einzelnen wissenschaftlichen Arbeiten und setzen Sie `CORD19_METADATA` auf einen lokalen CSV-Pfad. Dokumentieren Sie die Quell-URL, das Veröffentlichungsdatum, die Dateigröße und den SHA-256-Hash. Das letzte vollständige Archiv ist mit **18,7 GB**; ; vermeiden Sie das Herunterladen vollständiger Texte nur, um Metadaten zu erhalten. Es erfolgt kein automatischer externer Download.

Beide Pfade erfordern `abstract` und `publish_time` Spalten. Fehlende Abstracts werden zu leerem Text; nicht parsebare Datumsangaben werden gemeldet und aus datierten Analysen ausgeschlossen, nicht jedoch aus sämtlichen Termzählungen. Das Notebook zählt Erwähnungen ganzer Wörter und erzeugt eine **nichtnegative 11 × 7-Kookkurrenzmatrix**. Eine gemeinsame Erwähnung ist kein Beleg dafür, dass ein Medikament eine Erkrankung behandelt; Negation, Publikationsbias und sich ändernde Publikationsvolumina sind relevant. Januar-Zählungen werden nicht gelöscht, damit Diagramme glatter wirken.

Öffnen Sie [`notebook-papers.ipynb`](notebook-papers.ipynb) und lesen Sie es von oben bis unten durch. Sie können auch Zellen ausführen und einige Herausforderungen bearbeiten, die wir für Sie am Ende hinterlassen haben.

![Covid Medical Treatment](../../../../translated_images/de/covidtreat.b2ba59f57ca45fbc.webp)

## Verarbeitung von Bilddaten

Kürzlich wurden sehr leistungsfähige KI-Modelle entwickelt, die uns erlauben, Bilder zu verstehen. Es gibt viele Aufgaben, die mit vortrainierten neuronalen Netzwerken oder Cloud-Diensten gelöst werden können. Einige Beispiele sind:

* **Bildklassifizierung** ordnet ein Bild einer vordefinierten Kategorie zu.
* **Objekterkennung** lokalisiert Objekte und sagt ihre Kategorien voraus.
* **Gesichtserkennung** lokalisiert Gesichter; sie ist nicht mit der Identifizierung einer Person gleichzusetzen und stellt weder deren Emotionen noch Geschlechtsidentität oder Alter fest.

Dies sind optionale Konzepte und keine Voraussetzung für die Bereitstellung eines Clouddienstes. Die [Computer-Vision-Lektionen von AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) bieten einen ergänzenden konzeptionellen Lernpfad. Dieser Kurs behält für seine späteren Cloud-Übungen die klassische Data Science und Azure Machine Learning bei.

**Servicehinweis (im Dezember 2026 überprüft):** Die Face-API- [Attributdokumentation](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) gibt an, dass Emotions- und Geschlechtsfunktionen eingestellt wurden und altersbezogene Funktionen eingeschränkt sind. Folgen Sie keinen älteren Workshops, die uneingeschränkte Rückschlüsse versprechen. Prüfen Sie die [aktuelle Übersicht](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) und [Richtlinie für eingeschränkten Zugriff](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) bevor Sie einen biometrischen Dienst in Betracht ziehen. Für Erkennungsfunktionen gelten Zulassungs- und Genehmigungsanforderungen. Holen Sie eine angemessene Einwilligung ein, beschränken Sie die Aufbewahrungsdauer und vermeiden Sie es, aus dem Aussehen auf den inneren Zustand von Personen zu schließen.

## Fazit

Egal, ob Sie bereits strukturierte oder unstrukturierte Daten haben, mit Python können Sie alle Schritte zur Datenverarbeitung und -analyse durchführen. Es ist wahrscheinlich die flexibelste Art der Datenverarbeitung, und deshalb verwenden die meisten Data Scientists Python als ihr Hauptwerkzeug. Es ist wahrscheinlich eine gute Idee, Python gründlich zu lernen, wenn Sie es mit Ihrer Data-Science-Reise ernst meinen!

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Rückblick & Selbststudium

**Bücher**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Online-Ressourcen**

* Offizielles [10 Minuten für Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) Tutorial
* [Dokumentation zur Pandas-Visualisierung](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [ML für Anfänger: Daten für die Regression vorbereiten](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) verknüpft diese Tabellen und Diagramme mit der klassischen Vorhersage; es ist eine Ergänzung, kein Ersatz für diese Lektion.

### Einrichtung und Referenzergebnisse

Verwenden Sie die im Stammverzeichnis befindliche [Installationsanleitung](../../INSTALLATION.md) und Anforderungen. Führen Sie dann Python-Notebooks aus diesem Kursverzeichnis aus. Kein Notebook installiert Pakete. Das grundlegende Gruppierungsbeispiel wählt numerische `A` und `DivA` Spalten ausdrücklich aus; die Gruppenzahlen ergeben neun. `ME` ist die Resampling-Frequenz zum Monatsende. Die COVID- und Synthetic-Papers-Pfade benötigen keine Netzwerkverbindung.

Das optionale [R-Notebook](R/notebook.ipynb) verwendet einen R-Kernel und die `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, und `repr` Pakete. Starten Sie es von `R`aus; es verwendet generierte Daten und wird nicht durch einen Python-Lauf validiert. Installieren Sie die R-Abhängigkeiten außerhalb des Notebooks gemäß den Anweisungen für Ihre R-Umgebung.

Mit `Rscript` und diesen sechs bereits verfügbaren Paketen führen Sie die Validierung ohne Installation vom Stammverzeichnis des Repositorys aus:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Der Runner verwendet ausschließlich die Python-Standardbibliothek, um jede R-Codezelle unverändert zu extrahieren, und ruft `Rscript --vanilla` mit dem zu diesem Notizbuch gehörenden `R` Verzeichnis als Arbeitsverzeichnis. Es prüft Schaltjahresdaten, 52 Sonntagszugaben, den Umgang mit fehlenden Werten, Monatsmittelwerte, Gruppenmittelwerte/Häufigkeiten und fünf einseitige PDF-Diagramme. Sichtbare ggplot-Ausdrücke werden explizit ausgegeben, entsprechend dem Anzeigeverhalten des Notizbuchs. Es füllt niemals Übungen aus, installiert keine Pakete und bearbeitet das Notizbuch nicht.

Artefakte werden in einem eindeutigen Verzeichnis unterhalb von `2-Working-With-Data/tests/artifacts`; verwende `--output-dir <directory>` um ein anderes Artefakt-Stammverzeichnis auszuwählen. Bei fehlendem R oder fehlenden Paketen wird **BLOCKED** mit einem Status ungleich null gemeldet, nicht als bestanden. Die Ausführung hat ein Zeitlimit von 180 Sekunden. Die Strukturtests können ohne R mit `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, belegen jedoch **nicht** dass die R-Beispiele ausgeführt werden.

**Python lernen**

* [Lernen Sie Python auf spielerische Weise mit Turtle-Grafiken und Fraktalen](https://github.com/shwars/pycourse)
* [Machen Sie Ihre ersten Schritte mit Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Lernpfad auf [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Aufgabenstellung

[Führen Sie eine detailliertere Datenstudie für die obigen Herausforderungen durch](assignment.md)

## Danksagungen

Diese Lektion wurde mit ♥️ erstellt von [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->