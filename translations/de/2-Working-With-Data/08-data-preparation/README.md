# Arbeiten mit Daten: Datenaufbereitung

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Datenaufbereitung – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Je nach Quelle können Rohdaten Inkonsistenzen enthalten, die Analysen und die Modellierung erschweren. Mit anderen Worten: Diese Daten können als „unsauber“ eingestuft werden und müssen bereinigt werden. In dieser Lektion geht es um Techniken zum Bereinigen und Umwandeln von Daten, mit denen sich Probleme durch fehlende, ungenaue oder unvollständige Daten beheben lassen. Die in dieser Lektion behandelten Themen verwenden Python und die Pandas-Bibliothek und werden [im Notebook](notebook.ipynb) in diesem Verzeichnis vorgeführt.

Verwende die Python-Anforderungen aus dem Stammverzeichnis und führe die Lektion aus diesem Verzeichnis aus. Das Notebook löst absichtlich einen Fehler aus `TypeError` beim Summieren eines Arrays, das `None`enthält. Lies die Erklärung und fahre dann mit der nächsten Zelle fort. Diese einzelne Zelle ist mit `raises-exception` für eine begrenzte Validierung gekennzeichnet. Übungszellen, die nur Kommentare enthalten, und das abschließende TODO bleiben Aufgabe der Lernenden und sind keine ausgefüllten Lösungen.

Weise ausgefüllte Spalten explizit zu, zum Beispiel mit `df['age'] = df['age'].fillna(df['age'].median())`. Verwende nicht `df['age'].fillna(..., inplace=True)`: Das Ändern einer ausgewählten Series aktualisiert das übergeordnete Objekt nicht zuverlässig, insbesondere bei pandas Copy-on-Write. Vorwärts- und/Rückwärtsauffüllen verwenden `.ffill()` und `.bfill()`; nutze sie nur, wenn die Zeilenreihenfolge einen sinnvollen Zusammenhang aufweist.

Bei nahezu identischen Einträgen `.str.strip()` werden nur die äußeren Leerzeichen entfernt; `.str.replace(r'\s+', ' ', regex=True).str.strip()` entfernt auch mehrfache Leerzeichen innerhalb des Textes. Übereinstimmende Namen sollten überprüft werden, sie sind **keine eindeutigen Personen-IDs**. Das Notebook kennzeichnet mögliche Treffer und bewahrt unterschiedliche IDs und Kaufdatensätze, anstatt Personen stillschweigend zu löschen.

## Lernziele und Voraussetzungen

Nach Lektion 07 kannst du fehlende Werte untersuchen, eine Bereinigungsstrategie auswählen und begründen sowie einen doppelten Datensatz von einem möglicherweise gemeinsam genutzten Namen unterscheiden. Die Python-Umgebung im Stammverzeichnis stellt die Bibliotheken bereit; ein Dienstkonto ist nicht erforderlich. Bewahre die ursprünglichen Werte auf und erläutere jede Transformation, damit andere deine Entscheidungen nachvollziehen können.

## Die Bedeutung der Datenbereinigung

- **Einfache Nutzung und Wiederverwendung**: Wenn Daten richtig organisiert und normalisiert sind, lassen sie sich leichter durchsuchen, verwenden und mit anderen teilen.

- **Konsistenz**: In der Datenwissenschaft muss man häufig mit mehreren Datensätzen arbeiten, die aus verschiedenen Quellen stammen und miteinander verknüpft werden müssen. Eine einheitliche Standardisierung der einzelnen Datensätze stellt sicher, dass die Daten auch nach dem Zusammenführen zu einem Datensatz weiterhin brauchbar sind.

- **Modellqualität**: Eine angemessene Bereinigung kann die Modellqualität verbessern; nicht begründetes Imputieren oder Löschen kann jedoch ebenfalls Verzerrungen verursachen. Passe gelernte Vorverarbeitungsschritte nur an Trainingsdaten an und bewerte ihre Auswirkungen, statt davon auszugehen, dass jeder Bereinigungsschritt hilfreich ist.

## Gängige Bereinigungsziele und -strategien

- **Untersuchen eines Datensatzes**: Die Datenexploration, die in einer [späteren Lektion](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) behandelt wird, kann dir dabei helfen, Daten zu finden, die bereinigt werden müssen. Die visuelle Untersuchung der Werte in einem Datensatz kann Erwartungen darüber wecken, wie die übrigen Daten aussehen, oder Hinweise auf lösbare Probleme geben. Zur Exploration können einfache Abfragen, Visualisierungen und Stichproben gehören.

-  **Formatierung**: Je nach Quelle können Daten uneinheitlich dargestellt sein. Das kann die Suche nach Werten und ihre Darstellung erschweren: Ein Wert ist zwar im Datensatz vorhanden, wird aber in Visualisierungen oder Abfrageergebnissen nicht korrekt dargestellt. Häufige Formatierungsprobleme betreffen Leerzeichen, Datumsangaben und Datentypen. Die Behebung von Formatierungsproblemen liegt in der Regel bei den Personen, die die Daten verwenden. Zum Beispiel können die Standards für die Darstellung von Datumsangaben und Zahlen von Land zu Land unterschiedlich sein. 

- **Duplikate**: Wiederholte Zeilen können durch einen versehentlichen erneuten Import, ein legitimerweise wiederholtes Ereignis oder eine Eins-zu-viele-Verknüpfung entstehen. Lege fest, wofür ein Datensatz steht, bevor du etwas entfernst. Prüfe Kennungen und Summen, um doppelte Datensätze von wiederholten Werten zu unterscheiden.

- **Fehlende Daten**: Fehlende Daten können zu Ungenauigkeiten sowie zu schwachen oder verzerrten Ergebnissen führen. Manchmal lassen sie sich durch erneutes Laden der Daten, das Auffüllen fehlender Werte mithilfe von Berechnungen und Code wie Python oder schlicht durch Entfernen des Werts und der zugehörigen Daten beheben. Es gibt viele Gründe, warum Daten fehlen können. Welche Maßnahmen zur Behebung ergriffen werden, hängt möglicherweise davon ab, wie und warum sie ursprünglich fehlten. 

## Informationen zu DataFrames erkunden
>
> **Lernziel:** Am Ende dieses Abschnitts solltest du dich damit auskennen, allgemeine Informationen über die in pandas-DataFrames gespeicherten Daten zu finden.

Wenn du deine Daten in pandas geladen hast, liegen sie höchstwahrscheinlich in einem DataFrame vor(siehe die vorherige [Lektion](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) für eine ausführliche Übersicht). Wenn der Datensatz in deinem DataFrame jedoch 60.000 Zeilen und 400 Spalten umfasst, wie kannst du dir dann überhaupt einen Überblick über die Daten verschaffen? Zum Glück bietet [pandas](https://pandas.pydata.org/) praktische Tools, mit denen du dir schnell einen Überblick über einen DataFrame verschaffen kannst – zusätzlich zu den ersten und letzten Zeilen.

Um diese Funktionalität zu erkunden, importieren wir die Python-Bibliothek scikit-learn und verwenden einen bekannten Datensatz: den **Iris-Datensatz**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |Kelchblattlänge (cm)|Kelchblattbreite (cm)|Blütenblattlänge (cm)|Blütenblattbreite (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Zunächst wird die `info()` Methode verwendet, um eine Zusammenfassung der in einem `DataFrame`enthaltenen Daten auszugeben. Schauen wir uns diesen Datensatz an:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Daraus wissen wir, dass der *Iris-* Datensatz 150 Einträge in vier Spalten enthält und keine Nullwerte aufweist. Alle Daten sind als 64-Bit-Gleitkommazahlen gespeichert.

- **DataFrame.head()**: Als Nächstes verwenden wir die `DataFrame`, um den tatsächlichen Inhalt des `head()` zu überprüfen. Sehen wir uns an, wie die ersten Zeilen unseres `iris_df` aussehen:

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Umgekehrt verwenden wir die `DataFrame`, um die letzten Zeilen des `tail()` zu überprüfen:

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Fazit:** Schon ein Blick auf die Metadaten eines DataFrames oder auf dessen erste und letzte Werte vermittelt dir unmittelbar einen Eindruck von Größe, Form und Inhalt der Daten, mit denen du arbeitest.

## Umgang mit fehlenden Daten
>
> **Lernziel:** Am Ende dieses Abschnitts solltest du wissen, wie du Nullwerte in DataFrames ersetzen oder entfernen kannst.

Viele Datensätze enthalten fehlende Werte. Wie du damit umgehst, kann sich sowohl auf deine Analyse als auch auf die darauf basierenden Entscheidungen auswirken.

Ein bereits vorgesehener Platzhalter ist `NaN`, also Not a Number (keine Zahl). Es handelt sich um einen speziellen Gleitkommawert, den pandas häufig zur Darstellung einer fehlenden numerischen Beobachtung verwendet.

Der Platzhalter für fehlende Werte hängt vom Datentyp ab: Gleitkommaspalten verwenden häufig `NaN`, Datumsspalten verwenden `NaT`, und nullable pandas-Typen können `pd.NA`verwenden. Python `None` kann auch in Object-Spalten vorkommen oder in den Platzhalter für fehlende Werte der Spalte umgewandelt werden. Verwende `isna()`/`notna()` anstatt Werte direkt mit diesen Platzhaltern zu vergleichen, und prüfe den Datentyp, bevor du eine Operation auswählst.

Untersuche `NaN` und `None` im [Notebook](notebook.ipynb)dieser Lektion. Der absichtliche `TypeError` zeigt ein NumPy-Object-Array und nicht das Verhalten jeder pandas-Reduktion.

- **Fehlende Werte erkennen**: In `pandas`sind die Methoden `isnull()` und `notnull()` die wichtigsten Methoden, um fehlende Daten zu erkennen. Beide liefern boolesche Masken für deine Daten. Für `numpy` werden wir `NaN` verwenden:

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Sieh dir die Ausgabe genau an. Null ist eine gültige Zahl und kein fehlender Wert. Auch die leere Zeichenfolge `''` wird hier als vorhandener Wert behandelt. Wenn deine Quelle eine leere Zeichenfolge als „unbekannt“ verwendet, halte diese Konvention fest und wandle sie vor der Analyse explizit in einen Platzhalter für fehlende Werte um.

Sehen wir uns nun die Sache aus einer anderen Perspektive an und verwenden diese Methoden praxisnäher. Boolesche Masken kannst du direkt als ``Series`` oder ``DataFrame`` Index verwenden. Das kann nützlich sein, wenn du nur mit fehlenden (oder vorhandenen) Werten arbeiten möchtest.

> **Fazit**: Sowohl die Methoden `isnull()` als auch `notnull()` liefern ähnliche Ergebnisse, wenn du sie in `DataFrame`s verwendest: Sie zeigen die Ergebnisse und den Index dieser Ergebnisse an. Das hilft dir sehr dabei, deine Daten zu untersuchen.

- **Fehlende Werte entfernen**: pandas kann fehlende Einträge aus einem `Series` oder Zeilen und Spalten aus einem `DataFrame`entfernen. Die Größe des Datensatzes allein ist kein ausreichender Grund zum Löschen: Überlege zuerst, warum Werte fehlen und ob das Entfernen deine Ergebnisse verzerren würde. Um den Vorgang zu sehen, kehre zurück zu `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Bevor du das Ergebnis wieder zuweist, `example1.dropna()` wählt dieselben Werte aus wie `example1[example1.notnull()]`. Durch die Zuweisung des Ergebnisses wird unsere Variable durch die gefilterte Series ersetzt; die verbleibenden Indexbezeichnungen sind weiterhin 0 und 2.

Da `DataFrame`s zwei Dimensionen haben, bieten sie mehr Möglichkeiten zum Entfernen von Daten.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Ist dir aufgefallen, dass pandas zwei der Spalten in Gleitkommaspalten umgewandelt hat, um die `NaN`s aufzunehmen?)

Du kannst nicht nur einen einzelnen Wert aus einem `DataFrame`entfernen, sondern musst ganze Zeilen oder Spalten löschen. Je nach Aufgabe möchtest du möglicherweise das eine oder das andere tun, und pandas bietet deshalb Optionen für beides. Da in der Datenwissenschaft Spalten in der Regel Variablen und Zeilen Beobachtungen darstellen, werden häufiger Datenzeilen entfernt. Die Standardeinstellung für `dropna()` entfernt alle Zeilen, die mindestens einen Nullwert enthalten:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Bei Bedarf kannst du NA-Werte aus Spalten entfernen. Verwende dazu `axis=1` :

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Beachte, dass dabei viele Daten verloren gehen können, die du vielleicht behalten möchtest, insbesondere bei kleineren Datensätzen. Was ist, wenn du nur Zeilen oder Spalten entfernen möchtest, die mehrere oder sogar ausschließlich Nullwerte enthalten? Diese Einstellungen gibst du in `dropna` mit den Parametern `how` und `thresh` an.

Standardmäßig `how='any'`. Mit `help(example2.dropna)` kannst du die verfügbaren Optionen anzeigen. Wenn du `how='all'` einstellst, werden nur Zeilen oder Spalten entfernt, deren Werte alle fehlen. Fügen wir unserem Beispiel eine vollständig fehlende Spalte hinzu:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Der `thresh` Parameter ermöglicht eine genauere Steuerung: Du legst die Anzahl der *nicht fehlenden* Werte fest, die eine Zeile oder Spalte aufweisen muss, damit sie beibehalten wird:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Hier wurden die erste und die letzte Zeile entfernt, da sie nur zwei nicht fehlende Werte enthalten.

- **Nullwerte auffüllen**: Je nach Datensatz kann es manchmal sinnvoller sein, Nullwerte durch gültige Werte zu ersetzen, statt sie zu entfernen. Dazu könntest du `isnull` verwenden, um dies direkt zu tun, aber das kann mühsam sein, besonders wenn viele Werte aufgefüllt werden müssen. Da dies eine sehr häufige Aufgabe in der Datenwissenschaft ist, bietet pandas `fillna`, das eine Kopie des `Series` oder `DataFrame` mit den fehlenden Werten ersetzt durch einen von dir gewählten Wert zurückgibt. Erstellen wir ein weiteres Beispiel `Series` um zu sehen, wie das in der Praxis funktioniert.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Du kannst alle Nullwerte mit einem einzelnen Wert auffüllen, etwa `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Du kannst **vorwärts auffüllen** von Nullwerten, indem der letzte gültige Wert zum Auffüllen eines Nullwerts verwendet wird:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Du kannst auch **rückwärts auffüllen** um den nächsten gültigen Wert rückwärts zu übertragen und einen Nullwert aufzufüllen:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

Bei einem `DataFrame`, kannst du eine `axis` angeben, entlang derer fehlende Werte aufgefüllt werden. Verwenden wir `example2` noch einmal:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Beachte, dass ein Nullwert bestehen bleibt, wenn beim Vorwärtsauffüllen kein vorheriger Wert verfügbar ist.

Dies ist eine rein mechanische Demonstration und keine Empfehlung, Werte aus nicht zusammenhängenden Spalten zu übernehmen. Eine fehlende Temperatur mit einem benachbarten Bevölkerungswert aufzufüllen, wäre bedeutungslos. Verwende das Vorwärtsauffüllen nur, wenn die Reihenfolge und Bedeutung der Beobachtungen dies rechtfertigen.

> **Wichtigste Erkenntnis:** Es gibt verschiedene Möglichkeiten, mit fehlenden Werten in deinen Datensätzen umzugehen. Welche Strategie du konkret anwendest, (ob du sie entfernst, ersetzt oder auch wie du sie ersetzt,) sollte von den Besonderheiten der jeweiligen Daten abhängen. Je mehr du mit Datensätzen arbeitest und dich mit ihnen auseinandersetzt, desto besser wirst du den Umgang mit fehlenden Werten einschätzen können.

## Doppelte Daten entfernen

> **Lernziel:** Am Ende dieses Unterabschnitts solltest du Duplikate in DataFrames sicher erkennen und entfernen können.

Neben fehlenden Daten wirst du in realen Datensätzen häufig auch auf doppelte Daten stoßen. Glücklicherweise `pandas` bietet eine einfache Möglichkeit, doppelte Einträge zu erkennen und zu entfernen.

- **Duplikate erkennen: `duplicated`**: Doppelte Werte lassen sich ganz einfach mit der `duplicated` Methode in pandas erkennen. Sie gibt eine boolesche Maske zurück, die anzeigt, ob ein Eintrag in einem `DataFrame` ein Duplikat eines früheren Eintrags ist. Erstellen wir ein weiteres Beispiel `DataFrame` um dies in Aktion zu sehen.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |Buchstaben|Zahlen|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Duplikate entfernen: `drop_duplicates`:** gibt einfach eine Kopie der Daten zurück, bei der alle `duplicated` Werte als Duplikate markiert sind `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Sowohl `duplicated` als auch `drop_duplicates` berücksichtigen standardmäßig alle Spalten, aber du kannst festlegen, dass sie nur eine Teilmenge der Spalten in deinem `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Wichtigste Erkenntnis:** Untersuche doppelte Datensätze, bevor du sie entfernst. Wiederholte Transaktionen, Messungen oder gleiche Namen können durchaus berechtigt sein. Lege den Schlüssel des Datensatzes fest und prüfe die Auswirkungen auf Summen. Dokumentiere alle entfernten Zeilen.


## 🚀 Herausforderung

Alle besprochenen Materialien werden als [Jupyter-Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb)bereitgestellt. Außerdem gibt es nach jedem Abschnitt Übungen; probiere sie aus!

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Wiederholung und Selbststudium

Es gibt viele Möglichkeiten, deine Daten für Analysen und Modellierung zu untersuchen und aufzubereiten. Die Bereinigung der Daten ist ein wichtiger Schritt, bei dem praktische Erfahrung gefragt ist. Probiere diese Kaggle-Herausforderungen aus, um Techniken kennenzulernen, die in dieser Lektion nicht behandelt wurden.

- [Herausforderung zur Datenbereinigung: Datumsangaben analysieren](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Herausforderung zur Datenbereinigung: Skalieren und normalisieren](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Aufgabe

[Daten aus einem Formular auswerten](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->