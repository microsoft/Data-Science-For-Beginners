# Einführung in Data Science in der Cloud

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Data Science in der Cloud: Einführung – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |


In dieser Lektion lernen Sie die grundlegenden Prinzipien der Cloud kennen. Anschließend erfahren Sie, warum Cloud-Dienste für Ihre Data-Science-Projekte interessant sein können. Außerdem sehen wir uns einige Beispiele für Data-Science-Projekte in der Cloud an. 


## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Was ist die Cloud?

Die Cloud bzw. Cloud Computing bezeichnet die Bereitstellung einer Vielzahl von Computing-Diensten, die auf einer Infrastruktur im Internet gehostet werden und nach tatsächlicher Nutzung abgerechnet werden. Zu diesen Diensten gehören Lösungen für Speicher, Datenbanken, Netzwerke, Software, Analysen und intelligente Dienste. 

Üblicherweise unterscheiden wir folgende Arten von Clouds: Public, Private und Hybrid: 

* Public Cloud: Eine Public Cloud gehört einem Cloud-Drittanbieter, der die Computing-Ressourcen über das Internet für die Öffentlichkeit bereitstellt und betreibt. 
* Private Cloud: Bezeichnet Cloud-Computing-Ressourcen, die ausschließlich von einem einzelnen Unternehmen oder einer Organisation genutzt werden. Die Dienste und die Infrastruktur werden in einem privaten Netzwerk bereitgestellt und verwaltet. 
* Hybrid Cloud: Verbindet eine Private Cloud oder eine lokale Infrastruktur mit Public-Cloud-Diensten. So können Organisationen entscheiden, wo die verschiedenen Workloads und Daten angesiedelt sein sollen.

Die meisten Cloud-Computing-Dienste fallen in drei Kategorien: Infrastructure as a Service (IaaS), Platform as a Service (PaaS) und Software as a Service (SaaS).

* Infrastructure as a Service (IaaS): Nutzer mieten eine IT-Infrastruktur wie Server und virtuelle Maschinen (VMs), Speicher, Netzwerke und Betriebssysteme 
* Platform as a Service (PaaS): Nutzer mieten eine Umgebung zum Entwickeln, Testen, Bereitstellen und Verwalten von Softwareanwendungen. Sie müssen sich nicht um die Einrichtung oder Verwaltung der zugrunde liegenden Infrastruktur aus Servern, Speicher, Netzwerken und Datenbanken kümmern, die für die Entwicklung benötigt wird. 
* Software as a Service (SaaS): Nutzer erhalten bei Bedarf und in der Regel im Abonnement Zugriff auf Softwareanwendungen über das Internet. Sie müssen sich weder um das Hosting und die Verwaltung der Softwareanwendung noch um die zugrunde liegende Infrastruktur oder Wartungsarbeiten wie Softwareupdates und Sicherheitspatches kümmern. 

Zu den größten Cloud-Anbietern gehören Amazon Web Services, Google Cloud Platform und Microsoft Azure.

Die Verantwortung wird geteilt: Auch wenn ein Anbieter Server und Software
aktualisierungen verwaltet, müssen Sie sich weiterhin um geeignete Datenberechtigungen, Zugriffskontrollen,
Konfiguration und Aufbewahrungsentscheidungen kümmern. Die Abrechnung nach tatsächlicher Nutzung begrenzt die Ausgaben nicht.
Speicher und ein bereitgestellter Inferenzendpunkt können weiterhin Kosten verursachen, wenn kein Trainings-
auftrag ausgeführt wird.

## Warum die Cloud für Data Science nutzen? 

Entwickler und IT-Fachleute entscheiden sich aus vielen Gründen für die Arbeit mit der Cloud, darunter die folgenden:

* Innovation: Sie können Ihre Anwendungen um innovative Dienste von Cloud-Anbietern erweitern und diese direkt in Ihre Apps integrieren.
* Flexibilität: Sie zahlen nur für die Dienste, die Sie benötigen, und können aus einer Vielzahl von Diensten wählen. In der Regel zahlen Sie nach tatsächlicher Nutzung und passen Ihre Dienste an Ihren sich wandelnden Bedarf an. 
* Budget: Sie müssen nicht zu Beginn in Hardware und Software investieren oder lokale Rechenzentren einrichten und betreiben. Stattdessen zahlen Sie einfach für das, was Sie nutzen. 
* Skalierbarkeit: Ihre Ressourcen lassen sich an den Bedarf Ihres Projekts anpassen. Das bedeutet, dass Ihre Apps ihre Rechenleistung, ihren Speicher und ihre Bandbreite jederzeit an äußere Faktoren anpassen und mehr oder weniger davon nutzen können. 
* Produktivität: Sie können sich auf Ihr Geschäft konzentrieren, statt Zeit für Aufgaben aufzuwenden, die andere übernehmen können, etwa die Verwaltung von Rechenzentren. 
* Zuverlässigkeit: Cloud Computing bietet verschiedene Möglichkeiten, Ihre Daten kontinuierlich zu sichern. Sie können Notfallwiederherstellungspläne einrichten, damit Ihr Unternehmen und Ihre Dienste auch in Krisenzeiten weiterlaufen.
* Sicherheit: Sie können von Richtlinien, Technologien und Kontrollen profitieren, die die Sicherheit Ihres Projekts erhöhen. 

 Dies sind einige der häufigsten Gründe, warum sich Menschen für Cloud-Dienste entscheiden. Nachdem wir nun besser verstehen, was die Cloud ist und welche Vorteile sie bietet, sehen wir uns genauer an, welche Aufgaben Data Scientists und Entwickler haben, die mit Daten arbeiten, und wie die Cloud sie bei verschiedenen Herausforderungen unterstützen kann: 

* Große Datenmengen speichern: Statt große Server zu kaufen, zu verwalten und zu schützen, können Sie Ihre Daten direkt in der Cloud speichern – beispielsweise mit Azure Cosmos DB, Azure SQL Database und Azure Data Lake Storage.
* Datenintegration durchführen: Die Datenintegration ist ein wesentlicher Bestandteil der Data Science und ermöglicht den Übergang von der Datenerfassung zur Umsetzung von Maßnahmen. Mit den in der Cloud angebotenen Datenintegrationsdiensten können Sie Daten aus verschiedenen Quellen erfassen, transformieren und mithilfe von Data Factory in einem einzigen Data Warehouse zusammenführen. 
* Daten verarbeiten: Die Verarbeitung riesiger Datenmengen erfordert viel Rechenleistung, und nicht jeder hat Zugang zu ausreichend leistungsstarken Maschinen. Deshalb nutzen viele Menschen direkt die enorme Rechenleistung der Cloud, um ihre Lösungen auszuführen und bereitzustellen. 
* Datenanalysedienste nutzen: Mit Cloud-Diensten wie Azure Synapse Analytics, Azure Stream Analytics und Azure Databricks können Sie aus Ihren Daten umsetzbare Erkenntnisse gewinnen. 
* Dienste für maschinelles Lernen und Datenintelligenz nutzen: Statt von Grund auf neu anzufangen, können Sie Algorithmen für maschinelles Lernen des Cloud-Anbieters verwenden, etwa mit Diensten wie AzureML. Außerdem können Sie kognitive Dienste wie Sprache-zu-Text, Text-zu-Sprache, Computer Vision und weitere nutzen.

## Lernziele und Voraussetzungen

Auf Grundlage des Datenlebenszyklus erläutern, wann Remote-Computing/und -Speicher sinnvoll sind,
Verantwortlichkeiten und Kosten von Cloud-Diensten vergleichen und erkennen, wann lokale
Analysen ausreichen. Es handelt sich um eine Lektüre-/und Recherchelektion: Weder ein Konto noch eine Bereitstellung
oder kostenpflichtige Ressourcen sind erforderlich. Die nächsten beiden Lektionen behandeln weiterhin Azure Machine
Learning für klassisches tabellarisches ML.

## Beispiele für Data Science in der Cloud 

Machen wir das anhand einiger Szenarien anschaulicher. 
 
### Echtzeitanalyse der Stimmung in sozialen Medien

Dies ist eine historische Architekturillustration und keine ausführbare Übung. Stand der
Überprüfung dieses Kurses (11. Dezember 2026), für Live-Daten von X/Twitter-Daten ist separat
verifizierter API-Zugriff sowie die Klärung von Nutzungsbedingungen, Datenschutz,/Einwilligung und Kosten erforderlich. Azure-Streaming-
Ressourcen können ebenfalls Kosten verursachen. Stellen Sie sie nicht für die Rechercheaufgabe dieser Lektion
bereit. Verwenden Sie zur Besprechung des Designs ein entsprechend lizenziertes statisches Beispiel.

Wir beginnen mit einem Szenario, das häufig von Menschen untersucht wird, die sich mit maschinellem Lernen beschäftigen: der Echtzeitanalyse der Stimmung in sozialen Medien. 

Nehmen wir an, Sie betreiben eine Nachrichtenwebsite und möchten Live-Daten nutzen, um herauszufinden, welche Inhalte Ihre Leser interessieren könnten. Dazu können Sie ein Programm erstellen, das Beiträge auf Twitter zu Themen analysiert, die für Ihre Leser relevant sind, und in Echtzeit deren Stimmung ermittelt. 

Die wichtigsten Kennzahlen, die Sie betrachten, sind die Anzahl der Tweets zu bestimmten Themen (Hashtags) und die Stimmung, die mithilfe von Analysetools ermittelt wird, welche die Stimmung zu den angegebenen Themen analysieren. 

Für die Umsetzung dieses Projekts sind folgende Schritte erforderlich: 

* Erstellen Sie einen Event Hub für eingehende Streaming-Daten, der Daten von Twitter sammelt. 
* Konfigurieren und starten Sie eine Twitter-Clientanwendung, die die Twitter-Streaming-APIs aufruft. 
* Erstellen Sie einen Stream-Analytics-Auftrag. 
* Geben Sie die Auftragseingabe und die Abfrage an. 
* Erstellen Sie ein Ausgabeziel und geben Sie die Auftragsausgabe an. 
* Starten Sie den Auftrag. 

Den vollständigen Ablauf finden Sie in der [Dokumentation](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analyse wissenschaftlicher Arbeiten

Sehen wir uns ein weiteres Beispiel für ein Projekt von [Dmitry Soshnikov](http://soshnikov.com), einem der Autoren dieses Lehrplans, an. 

Dmitry hat ein Tool zur Analyse von COVID-Fachartikeln entwickelt. Anhand dieses Projekts sehen Sie, wie Sie ein Tool erstellen können, das Erkenntnisse aus wissenschaftlichen Arbeiten extrahiert, Einblicke ermöglicht und Forschenden hilft, große Sammlungen von Arbeiten effizient zu durchsuchen.

Sehen wir uns die einzelnen Schritte an: 

* Informationen extrahieren und vorverarbeiten mit [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Verarbeitung parallelisieren mit [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) und so die Verarbeitung parallelisieren
* Informationen speichern und abfragen mit [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Erstellen Sie mit Power BI ein interaktives Dashboard zur Datenerkundung und -visualisierung.

Den vollständigen Ablauf finden Sie im [Blog von Dmitry](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Wie Sie sehen, können wir Cloud-Dienste auf vielfältige Weise für Data Science nutzen. 

## Fußnote

Quellen:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Quiz nach der Lektion

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Aufgabe

[Marktforschung](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->