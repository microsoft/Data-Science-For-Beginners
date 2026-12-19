# Der Data-Science-Lebenszyklus: Analyse

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Data-Science-Lebenszyklus: Analyse – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Lernziele und Voraussetzungen

Verwende die Python-Umgebung des Kurses und starte das Notebook in diesem Lektionenverzeichnis.
Aufbauend auf Lektion 7 und Lektion 14 fasst du Daten zusammen, ziehst Stichproben und
fragst Daten ab, erkennst Inkonsistenzen und erklärst, warum Muster für sich allein weder Kausalität
noch Repräsentativität belegen.

Bei der Analyse im Datenlebenszyklus wird untersucht, ob die verfügbaren Daten eine Antwort auf eine Frage ermöglichen. Dabei kann sich herausstellen, dass weitere oder andere Belege benötigt werden. In diesem Schritt kann auch bewertet werden, ob ein Modell das beabsichtigte Problem adressiert. Diese Lektion konzentriert sich auf die explorative Datenanalyse (EDA): Techniken, mit denen sich Merkmale, Zusammenhänge und Einschränkungen vor der Modellierung entdecken lassen.

 Wir verwenden einen Beispieldatensatz von [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) um zu zeigen, wie sich dies mit Python und der Pandas-Bibliothek umsetzen lässt. Dieser Datensatz enthält Häufigkeitszählungen einiger gängiger Wörter in E-Mails; die Quellen dieser E-Mails sind anonym. Verwende das [Notebook](notebook.ipynb) in diesem Verzeichnis, um mitzumachen.

## Explorative Datenanalyse

In der Erfassungsphase des Lebenszyklus werden die Daten erhoben und die Probleme sowie Fragen bestimmt. Doch woher wissen wir, ob die Daten das gewünschte Ergebnis unterstützen können? 
Denk daran, dass sich Datenwissenschaftlerinnen und Datenwissenschaftler bei der Datenerhebung folgende Fragen stellen können:

-   Habe ich genügend Daten, um dieses Problem zu lösen?
-   Ist die Datenqualität für dieses Problem ausreichend?
-   Sollten wir die Ziele ändern oder neu definieren, wenn ich durch diese Daten zusätzliche Informationen entdecke?
Bei der explorativen Datenanalyse geht es darum, die Daten kennenzulernen. Sie kann helfen, diese Fragen zu beantworten und Herausforderungen bei der Arbeit mit dem Datensatz zu erkennen. Sehen wir uns einige der dafür verwendeten Techniken an.

## Datenprofilierung, deskriptive Statistik und Pandas

Wie beurteilen wir, ob wir genügend Daten haben, um dieses Problem zu lösen? Mit der Datenprofilierung lassen sich anhand deskriptiver statistischer Verfahren allgemeine Informationen über unseren Datensatz zusammenfassen und zusammentragen. Die Datenprofilierung hilft uns zu verstehen, was verfügbar ist, während uns die deskriptive Statistik zeigt, wie viel davon verfügbar ist. 

In früheren Lektionen haben wir [`describe()` Methode](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) von pandas verwendet, um numerische Spalten zusammenzufassen. Sie gibt die Anzahl nicht fehlender Werte, Minimal- und Maximalwerte, Mittelwerte, Standardabweichungen und Quantile aus. Diese Zusammenfassungen helfen dir, die Datenabdeckung und ungewöhnliche Werte zu prüfen, belegen für sich allein jedoch nicht, dass die Daten ausreichend oder repräsentativ sind.

## Stichproben ziehen und Daten abfragen

Es kann zeitaufwendig sein, einen großen Datensatz vollständig zu untersuchen. Eine Stichprobe ist eine kleinere Auswahl, mit der wir die Daten prüfen können. Eine größere, gut geplante Stichprobe kann die zufällige Unsicherheit verringern, doch allein eine größere Stichprobengröße behebt keine Verzerrung durch die Auswahl. Um Rückschlüsse auf eine Grundgesamtheit zu ziehen, muss man verstehen, wie die Beobachtungen ausgewählt wurden. Das Notebook verwendet `random_state=42` damit seine Prüfung von zehn Zeilen wiederholbar ist; dadurch wird die zugrunde liegende E-Mail-Quelle jedoch nicht repräsentativ.
Pandas bietet die [`sample()` Funktion in seiner Bibliothek](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) an. Dabei kannst du angeben, wie viele zufällige Stichproben du erhalten und verwenden möchtest. 

Allgemeine Abfragen der Daten können dir helfen, einige allgemeine Fragen und Theorien zu beantworten. Anders als beim Ziehen von Stichproben kannst du mit Abfragen bestimmte Teile der Daten gezielt untersuchen, zu denen du Fragen hast. 
Die [`query()` Methode](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtert **Zeilen** mithilfe einer Bedingung. Im Notebook `email_df.query("the < to")` wählt E-Mails aus, die „to“ häufiger als „the“ enthalten. Die Auswahl von Spalten ist ein separater Vorgang, zum Beispiel `email_df[["the", "to"]]`.

## Untersuchen mit Visualisierungen

Du musst nicht warten, bis die Daten vollständig bereinigt und analysiert sind, bevor du mit der Erstellung von Visualisierungen beginnst. Eine visuelle Darstellung kann während der Untersuchung sogar dabei helfen, Muster, Zusammenhänge und Probleme in den Daten zu erkennen. Außerdem bieten Visualisierungen eine Möglichkeit, Informationen mit Personen zu teilen, die nicht an der Datenverwaltung beteiligt sind. So lassen sich auch zusätzliche Fragen besprechen und klären, die während der Erfassungsphase nicht aufgekommen sind. Weitere Informationen findest du im [Abschnitt zu Visualisierungen](../../3-Data-Visualization/README.md) mit einigen gängigen Methoden zur visuellen Untersuchung.

## Unstimmigkeiten untersuchen

Alle Themen in dieser Lektion können dabei helfen, fehlende oder widersprüchliche Werte zu erkennen. Pandas bietet außerdem Funktionen, mit denen sich einige davon überprüfen lassen. [isna() oder isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) können fehlende Werte überprüfen. Ein wichtiger Teil der Untersuchung solcher Werte in deinen Daten besteht darin, herauszufinden, warum sie überhaupt so geworden sind. Das kann dir bei der Entscheidung helfen, welche [Maßnahmen zu ihrer Behebung ergriffen werden sollen](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Aufgabe

[Nach Antworten suchen](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->