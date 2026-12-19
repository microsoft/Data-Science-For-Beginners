# Einführung in den Lebenszyklus der Data Science

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Einführung in den Lebenszyklus der Data Science – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Lernziele und Voraussetzungen

Aufbauend auf den Lektionen 1–8: Entscheidungen zu Erfassung, Verarbeitung und Wartung unterscheiden;
messbare Fragen an Stakeholder stellen und beurteilen, ob ein Datensatz diese beantworten kann.
Die Aufgabe verwendet die mitgelieferte Taxi-CSV-Datei und die grundlegenden pandas-Kenntnisse aus Lektion 7
(oder eine Tabellenkalkulationsanwendung). Ein Cloud-Konto ist nicht erforderlich.

An diesem Punkt ist Ihnen wahrscheinlich klar geworden, dass Data Science ein Prozess ist. Dieser Prozess lässt sich in fünf Phasen unterteilen:

- Erfassung
- Verarbeitung
- Analyse
- Kommunikation
- Wartung


Diese Lektion konzentriert sich auf drei Teile des Lebenszyklus: Erfassung, Verarbeitung und Wartung.

![Diagramm des Data-Science-Lebenszyklus](../../../../translated_images/de/data-science-lifecycle.a1e362637503c4fb.webp)
> Foto von [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Erfassung

Bevor Sie mit der Aufgabe beginnen, verwenden Sie die Python-Umgebung des Kurses und öffnen Sie
`notebook.ipynb` mit dem Verzeichnis dieser Lektion als Arbeitsverzeichnis. Ein Azure-
Konto ist nicht erforderlich: Das Taxi-Beispiel ist bereits im Repository enthalten.

Die erste Phase des Lebenszyklus ist sehr wichtig, da die folgenden Phasen von ihr abhängen. Sie vereint praktisch zwei Phasen: die Beschaffung der Daten und die Festlegung des Zwecks sowie der zu lösenden Probleme. 
Die Projektziele festzulegen, erfordert einen tieferen Einblick in das Problem oder die Fragestellung. Zunächst müssen wir herausfinden, wer eine Lösung für sein Problem benötigt, und diese Personen einbeziehen. Dabei kann es sich um Stakeholder eines Unternehmens oder um Projektförderer handeln, die dabei helfen können, festzustellen, wem oder was dieses Projekt zugutekommt und was benötigt wird und warum. Ein gut definiertes Ziel sollte messbar und quantifizierbar sein, damit sich ein akzeptables Ergebnis bestimmen lässt. 

Fragen, die sich Data Scientists stellen können:

-	Wurde dieses Problem bereits angegangen? Was wurde dabei herausgefunden?
-	Sind Zweck und Ziel allen Beteiligten klar?
-	Gibt es Unklarheiten, und wie lassen sie sich verringern?
-	Welche Einschränkungen gibt es?
-	Wie könnte das Endergebnis aussehen?
-	Wie viele Ressourcen ((Zeit, Personal, Rechenleistung)) stehen zur Verfügung?

Als Nächstes müssen die Daten identifiziert, erfasst und schließlich untersucht werden, die zum Erreichen der festgelegten Ziele benötigt werden. In diesem Erfassungsschritt müssen Data Scientists außerdem die Quantität und Qualität der Daten bewerten. Dazu gehört eine Untersuchung der Daten, um zu bestätigen, dass die erfassten Daten das gewünschte Ergebnis ermöglichen.  

Fragen, die sich Data Scientists zu den Daten stellen können:

-	Welche Daten stehen mir bereits zur Verfügung?
-	Wem gehören diese Daten?
-	Welche Datenschutzbedenken gibt es? 
-	Habe ich genügend Daten, um dieses Problem zu lösen?
-	Ist die Qualität der Daten für dieses Problem ausreichend?
-	Sollten wir erwägen, die Ziele zu ändern oder neu zu definieren, wenn ich anhand dieser Daten zusätzliche Informationen entdecke?

## Verarbeitung

In der Verarbeitungsphase des Lebenszyklus geht es darum, Muster in den Daten zu entdecken und Modelle zu erstellen. Für einige der in dieser Phase verwendeten Techniken sind statistische Verfahren erforderlich, um die Muster aufzudecken. Bei großen Datensätzen wäre dies für einen Menschen in der Regel eine mühsame Aufgabe. Daher kommen Computer zum Einsatz, die den größten Teil der Arbeit übernehmen und den Prozess beschleunigen. In dieser Phase treffen auch Data Science und maschinelles Lernen aufeinander. Wie Sie in der ersten Lektion gelernt haben, ist maschinelles Lernen der Prozess, Modelle zu erstellen, um die Daten zu verstehen. Modelle stellen die Beziehungen zwischen Variablen in den Daten dar und helfen dabei, Ergebnisse vorherzusagen.

Gängige Techniken, die in dieser Phase zum Einsatz kommen, werden im Lehrplan „ML for Beginners“ behandelt. Folgen Sie den Links, um mehr darüber zu erfahren:

- [Klassifizierung](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Daten in Kategorien einteilen, um sie effizienter zu nutzen.
- [Clustering](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Daten in ähnliche Gruppen einteilen.
- [Regression](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Beziehungen zwischen Variablen bestimmen, um Werte vorherzusagen oder zu prognostizieren.

## Wartung

Vielleicht ist Ihnen im Lebenszyklusdiagramm aufgefallen, dass die Wartung zwischen Erfassung und Verarbeitung liegt. Die Wartung ist ein fortlaufender Prozess zur Verwaltung, Speicherung und Sicherung der Daten während eines Projekts und sollte während des gesamten Projekts berücksichtigt werden. 

### Daten speichern

Überlegungen dazu, wie und wo Daten gespeichert werden, können sich auf die Speicherkosten und die Zugriffsgeschwindigkeit auswirken. Solche Entscheidungen werden wahrscheinlich nicht allein von Data Scientists getroffen, doch sie müssen unter Umständen entscheiden, wie sie mit den Daten arbeiten, je nachdem, wie diese gespeichert sind.

Hier sind einige Aspekte moderner Datenspeichersysteme, die diese Entscheidungen beeinflussen können: 

**Vor Ort vs. extern vs. öffentliche oder private Cloud**

**On-Premises** bedeutet, Daten auf einer Infrastruktur am Standort Ihrer Organisation zu hosten und zu verwalten; **Off-Premises** bedeutet, sie an einem anderen Ort zu hosten. Anbieter öffentlicher Clouds teilen die zugrunde liegende Infrastruktur zwischen Kunden auf und trennen deren Ressourcen logisch voneinander. Sie müssen dennoch geeignete Regionen, Zugriffskontrollen, Aufbewahrungseinstellungen und Datenschutzmaßnahmen auswählen; die Nutzung der Cloud entbindet Sie nicht von diesen Verantwortlichkeiten. Eine private Cloud dient einer einzelnen Organisation und kann vor Ort oder extern gehostet werden. Mit diesen Möglichkeiten beschäftigen Sie sich in den [Cloud-Lektionen](../../5-Data-Science-In-Cloud/README.md).

**Kalte vs. heiße Daten**

Beim Trainieren Ihrer Modelle benötigen Sie möglicherweise mehr Trainingsdaten. Wenn Sie mit Ihrem Modell zufrieden sind, werden weitere Daten hinzukommen, die dem Modell dabei helfen, seinen Zweck zu erfüllen. In jedem Fall steigen die Kosten für die Speicherung und den Zugriff auf Daten, wenn sich die Datenmenge erhöht. Werden selten verwendete Daten, sogenannte kalte Daten, von häufig abgerufenen heißen Daten getrennt, kann dies mithilfe von Hardware- oder Softwarediensten eine kostengünstigere Möglichkeit der Datenspeicherung sein. Wenn auf kalte Daten zugegriffen werden muss, kann ihr Abruf im Vergleich zu heißen Daten etwas länger dauern.

### Daten verwalten

Bei der Arbeit mit Daten stellen Sie möglicherweise fest, dass einige davon mithilfe bestimmter Techniken bereinigt werden müssen, die in der Lektion zu [Datenvorbereitung](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) behandelt werden, damit genaue Modelle erstellt werden können. Wenn neue Daten eintreffen, müssen einige derselben Verfahren angewendet werden, um eine gleichbleibende Qualität sicherzustellen. Bei manchen Projekten kommt ein automatisiertes Tool zum Bereinigen, Aggregieren und Komprimieren zum Einsatz, bevor die Daten an ihren endgültigen Speicherort verschoben werden. Azure Data Factory ist ein Beispiel für ein solches Tool.

### Daten sichern

Eines der Hauptziele der Datensicherung ist, sicherzustellen, dass diejenigen, die mit den Daten arbeiten, kontrollieren können, was erfasst wird und in welchem Zusammenhang die Daten verwendet werden. Zur Datensicherung gehört, den Zugriff auf diejenigen zu beschränken, die ihn benötigen, lokale Gesetze und Vorschriften einzuhalten und ethische Standards zu wahren, wie in der [Lektion zu Ethik](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Hier sind einige Maßnahmen, die ein Team im Hinblick auf die Sicherheit ergreifen kann:

- Sicherstellen, dass alle Daten verschlüsselt sind
- Kunden darüber informieren, wie ihre Daten verwendet werden
- Personen, die das Projekt verlassen haben, den Datenzugriff entziehen 
- Nur bestimmten Projektmitgliedern erlauben, die Daten zu ändern


## 🚀 Herausforderung

Es gibt viele Varianten des Data-Science-Lebenszyklus. Die einzelnen Schritte können unterschiedlich benannt sein und es kann eine unterschiedliche Anzahl von Phasen geben, doch sie umfassen dieselben in dieser Lektion beschriebenen Prozesse.

Sehen Sie sich den Lebenszyklus des [Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) und den [branchenübergreifenden Standardprozess für Data Mining](https://www.datascience-pm.com/crisp-dm-2/)an. Nennen Sie drei Gemeinsamkeiten und Unterschiede zwischen den beiden.

|Team Data Science Process (TDSP)|Branchenübergreifender Standardprozess für Data Mining (CRISP-DM)|
|--|--|
|![Lebenszyklus des Team Data Science Process](../../../../translated_images/de/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Abbildung der Data Science Process Alliance](../../../../translated_images/de/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Bild von [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Bild von [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Wiederholung und Selbststudium

Die Anwendung des Data-Science-Lebenszyklus umfasst mehrere Rollen und Aufgaben, wobei sich manche auf bestimmte Teile der einzelnen Phasen konzentrieren. Der Team Data Science Process stellt einige Ressourcen bereit, die die Arten von Rollen und Aufgaben erläutern, die eine Person in einem Projekt übernehmen kann.

* [Rollen und Aufgaben im Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Data-Science-Aufgaben ausführen: Untersuchung, Modellierung und Bereitstellung](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Aufgabe

[Einen Datensatz bewerten](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->