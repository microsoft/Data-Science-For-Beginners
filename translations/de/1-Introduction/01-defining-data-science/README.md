# Data Science definieren

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Data Science definieren - _Sketchnote von [@nitya](https://twitter.com/nitya)_               |

---

[![Video zur Definition von Data Science](../../../../translated_images/de/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Was sind Daten?

In unserem Alltag sind wir ständig von Daten umgeben. Der Text, den du gerade liest, sind Daten. Die Liste der Telefonnummern deiner Freunde auf deinem Smartphone sind Daten, ebenso wie die aktuelle Uhrzeit auf deiner Uhr. Als Menschen arbeiten wir ganz selbstverständlich mit Daten, indem wir unser Geld zählen oder Briefe an Freunde schreiben.

Mit der Entwicklung von Computern wurden Daten jedoch noch viel wichtiger. Die Hauptaufgabe von Computern besteht darin, Berechnungen durchzuführen, doch dafür benötigen sie Daten. Daher müssen wir verstehen, wie Computer Daten speichern und verarbeiten.

Mit dem Aufkommen des Internets nahm die Bedeutung von Computern als Geräte zur Datenverarbeitung zu. Wenn man darüber nachdenkt, nutzen wir Computer heute zunehmend zur Datenverarbeitung und Kommunikation statt für eigentliche Berechnungen. Wenn wir einem Freund eine E-Mail schreiben oder im Internet nach Informationen suchen, erstellen, speichern, übertragen und bearbeiten wir im Grunde Daten.
> Kannst du dich erinnern, wann du zuletzt einen Computer genutzt hast, um tatsächlich etwas zu berechnen? 

## Was ist Data Science?

In [Wikipedia](https://en.wikipedia.org/wiki/Data_science), **Data Science** wird definiert als *ein wissenschaftliches Gebiet, das wissenschaftliche Methoden nutzt, um Wissen und Erkenntnisse aus strukturierten und unstrukturierten Daten zu gewinnen und dieses Wissen sowie umsetzbare Erkenntnisse aus Daten in einer Vielzahl von Anwendungsbereichen einzusetzen*. 

Diese Definition hebt die folgenden wichtigen Aspekte von Data Science hervor:

* Das Hauptziel von Data Science besteht darin, **Wissen** aus Daten zu gewinnen, sie also zu **verstehen** verborgene Zusammenhänge zu finden und ein **Modell zu erstellen**.
* Data Science nutzt **wissenschaftliche Methoden**, wie Wahrscheinlichkeitsrechnung und Statistik. Als der Begriff *Data Science* eingeführt wurde, argumentierten manche tatsächlich, dass es sich dabei nur um eine neue, modische Bezeichnung für Statistik handle. Inzwischen ist deutlich geworden, dass das Gebiet viel breiter gefasst ist.    
* Gewonnenes Wissen sollte angewendet werden, um **umsetzbare Erkenntnisse zu gewinnen**, also praktische Erkenntnisse, die sich auf reale Geschäftssituationen anwenden lassen.
* Wir sollten sowohl mit **strukturierten** als auch mit **unstrukturierten** Daten arbeiten können. Auf die verschiedenen Arten von Daten kommen wir später im Kurs zurück.
* **Anwendungsbereich** ist ein wichtiges Konzept, und Data Scientists benötigen häufig zumindest ein gewisses Maß an Fachwissen im jeweiligen Problembereich, etwa in den Bereichen Finanzen, Medizin oder Marketing.

> Ein weiterer wichtiger Aspekt von Data Science ist die Untersuchung, wie Daten mithilfe von Computern erfasst, gespeichert und verarbeitet werden können. Während die Statistik die mathematischen Grundlagen liefert, wendet Data Science mathematische Konzepte an, um tatsächlich Erkenntnisse aus Daten zu gewinnen.

Eine Möglichkeit (zugeschrieben an [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) , Data Science zu betrachten, besteht darin, sie als eigenständiges wissenschaftliches Paradigma zu verstehen:

* **Empirisch**, wobei wir uns hauptsächlich auf Beobachtungen und Versuchsergebnisse stützen
* **Theoretisch**, wobei neue Konzepte aus bestehendem wissenschaftlichem Wissen entstehen
* **Rechnergestützt**, wobei wir neue Prinzipien anhand von rechnergestützten Experimenten entdecken
* **Datengetrieben**, basierend auf dem Aufdecken von Zusammenhängen und Mustern in den Daten  

## Weitere verwandte Gebiete

Da Daten allgegenwärtig sind, ist auch Data Science selbst ein breites Gebiet, das viele andere Disziplinen berührt.

<dl>
<dt>Datenbanken</dt>
<dd>
Ein wichtiger Aspekt ist <b>wie man</b> die Daten speichert, d. h. wie man sie so strukturiert, dass eine schnellere Verarbeitung möglich ist. Es gibt verschiedene Arten von Datenbanken, die strukturierte und unstrukturierte Daten speichern und die <a href="../../2-Working-With-Data/README.md">wir in unserem Kurs behandeln werden</a>.
</dd>
<dt>Big Data</dt>
<dd>
Oft müssen wir sehr große Datenmengen mit einer relativ einfachen Struktur speichern und verarbeiten. Es gibt spezielle Ansätze und Werkzeuge, um diese Daten verteilt auf einem Computercluster zu speichern und effizient zu verarbeiten.
</dd>
<dt>Maschinelles Lernen</dt>
<dd>
Eine Möglichkeit, Daten zu verstehen, besteht darin, <b>ein Modell zu erstellen</b> das ein gewünschtes Ergebnis vorhersagen kann. Die Entwicklung von Modellen anhand von Daten wird als <b>maschinelles Lernen</b>. Vielleicht möchten Sie sich unseren <a href="https://aka.ms/ml-beginners">Lehrplan „Maschinelles Lernen für Anfänger“</a> ansehen, um mehr darüber zu erfahren.
</dd>
<dt>Künstliche Intelligenz</dt>
<dd>
Künstliche Intelligenz (KI) entwickelt Systeme, die Aufgaben wie logisches Denken, Wahrnehmung und Sprachverarbeitung ausführen. Einige Ansätze verwenden gelernte Modelle, andere explizite Regeln. Maschinelles Lernen ist ein Teilgebiet der KI. Diese Systeme können dabei helfen, strukturierte Informationen aus Texten oder Bildern zu extrahieren, aber ihre Vorhersagen belegen kein menschenähnliches Verständnis.
</dd>
<dt>Visualisierung</dt>
<dd>
Riesige Datenmengen sind für Menschen unverständlich, aber sobald wir anhand dieser Daten aussagekräftige Visualisierungen erstellen, können wir die Daten besser verstehen und einige Schlussfolgerungen ziehen. Daher ist es wichtig, viele Möglichkeiten zur Visualisierung von Informationen zu kennen – etwas, das wir in <a href="../../3-Data-Visualization/README.md">Abschnitt 3</a> unseres Kurses behandeln werden. Zu den verwandten Fachgebieten gehören auch <b>Infografiken</b>und <b>Mensch-Computer-Interaktion</b> im Allgemeinen. 
</dd>
</dl>

## Datentypen

Wie bereits erwähnt, sind Daten überall zu finden. Es ist sinnvoll, zwischen **strukturierten** und **unstrukturierten** Darstellungen zu unterscheiden. Strukturierte Daten folgen einem festgelegten Schema, oft in Form einer Tabelle oder einer Sammlung von Tabellen. Unstrukturierte Inhalte wie Prosa oder ein Bild folgen nicht unmittelbar einem tabellarischen Schema. **Semi-strukturierte** Daten verwenden Merkmale wie benannte Felder oder Tags, ohne notwendigerweise einem einheitlichen Tabellenlayout zu folgen. Eine Datei kann beliebige dieser Darstellungsformen enthalten.

| Strukturiert                                                                   | Halbstrukturiert                                                                                | Unstrukturiert                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Liste von Personen mit ihren Telefonnummern                                      | Wikipedia-Seiten mit Links                                                                     | Text der Encyclopaedia Britannica        |
| Temperatur in allen Räumen eines Gebäudes, jede Minute während der letzten 20 Jahre | Sammlung wissenschaftlicher Arbeiten im JSON-Format mit Autoren, Veröffentlichungsdatum und Zusammenfassung | Dateifreigabe mit Unternehmensdokumenten     |
| Anzahl der Besucher, die ein Gebäude pro Stunde betreten                              | Internetseiten                                                                                 | Bilder, die mit Genehmigung verwendet werden             |

## Woher man Daten bekommt

Es gibt viele mögliche Datenquellen, und es ist unmöglich, sie alle aufzulisten! Nennen wir jedoch einige typische Quellen, aus denen du Daten beziehen kannst:

* **Strukturiert**
  - **Internet der Dinge** (IoT), einschließlich Daten von verschiedenen Sensoren wie Temperatur- oder Drucksensoren, liefert eine große Menge nützlicher Daten. Beispielsweise können wir, wenn ein Bürogebäude mit IoT-Sensoren ausgestattet ist, Heizung und Beleuchtung automatisch steuern, um Kosten zu minimieren. 
  - **Umfragen** die wir Nutzer nach einem Kauf oder nach dem Besuch einer Website ausfüllen lassen.
  - **Verhaltensanalyse** kann uns beispielsweise helfen zu verstehen, wie tief ein Nutzer in eine Website einsteigt und was der typische Grund dafür ist, die Website zu verlassen.
* **Unstrukturiert**
  - **Texte** können eine reichhaltige Quelle für Erkenntnisse sein, etwa ein allgemeiner **Stimmungswert**, oder das Extrahieren von Schlüsselwörtern und semantischer Bedeutung.
  - **Bilder** oder **Video**. Ein Video von einer Überwachungskamera kann verwendet werden, um das Verkehrsaufkommen auf der Straße einzuschätzen und Menschen über mögliche Staus zu informieren.
* **Semistrukturiert**
  - Webserver **Protokolle**, wie JSON-Datensätze können dabei helfen, Anfragen an verschiedene Seiten zu zählen. Ein Zeitstempel der Anfrage allein sagt uns nicht, wie lange jemand eine Seite gelesen hat.
  - **Datensätze aus sozialen Netzwerken** können Verbindungen und Interaktionen beschreiben. Sie belegen nicht die Persönlichkeit oder Absichten einer Person. Erfassen und analysieren Sie personenbezogene Daten nur zu einem angemessenen Zweck und mit entsprechender Genehmigung.

Wenn du verschiedene mögliche Datenquellen kennst, kannst du dir unterschiedliche Szenarien überlegen, in denen sich Data-Science-Techniken einsetzen lassen, um die Situation besser zu verstehen und Geschäftsprozesse zu verbessern. 

## Was man mit Daten tun kann

In Data Science konzentrieren wir uns auf die folgenden Schritte der Datenreise:

<dl>
<dt>1) Datenerfassung</dt>
<dd>
Der erste Schritt besteht darin, die Daten zu erfassen. In vielen Fällen ist das ein unkomplizierter Vorgang, etwa wenn Daten aus einer Webanwendung in einer Datenbank eingehen. Manchmal müssen wir jedoch spezielle Techniken einsetzen. Daten von IoT-Sensoren können beispielsweise überwältigend umfangreich sein. Daher empfiehlt es sich, Pufferendpunkte wie IoT Hub zu verwenden, um alle Daten vor der weiteren Verarbeitung zu erfassen.
</dd>
<dt>2) Datenspeicherung</dt>
<dd>
Die Speicherung von Daten kann eine Herausforderung sein, insbesondere wenn es um Big Data geht. Bei der Entscheidung, wie Daten gespeichert werden sollen, ist es sinnvoll, bereits zu berücksichtigen, wie Sie die Daten später abfragen möchten. Daten lassen sich auf verschiedene Arten speichern:
<ul>
<li>Eine relationale Datenbank speichert eine Sammlung von Tabellen und verwendet eine spezielle Sprache namens SQL, um diese abzufragen. Tabellen sind üblicherweise in verschiedenen Gruppen, sogenannten Schemata, organisiert. Oft müssen wir die Daten aus ihrer ursprünglichen Form umwandeln, damit sie dem Schema entsprechen.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> Systeme können Dokumente, Schlüssel-Wert-Paare, Graphen oder andere Modelle speichern. Azure Cosmos DB for NoSQL speichert beispielsweise JSON-Dokumente und unterstützt SQL-ähnliche Abfragen. Die Validierung von Schemata, Verknüpfungen und Beziehungseinschränkungen unterscheidet sich je nach Produkt; ein flexibles Schema macht die Datenvalidierung nicht überflüssig.</li>
<li>Ein <a href="https://en.wikipedia.org/wiki/Data_lake">Data Lake</a> kann strukturierte, semi-strukturierte und unstrukturierte Daten in ihrer ursprünglichen oder verarbeiteten Form aufnehmen. Für große Sammlungen kann verteilte Verarbeitung erforderlich sein. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>ist beispielsweise ein spaltenorientiertes Format für strukturierte Tabellendaten, das häufig in einem Data Lake gespeichert wird.</li>
</ul>
</dd>
<dt>3) Datenverarbeitung</dt>
<dd>
Dies ist der spannendste Teil der Datenreise, bei dem die Daten aus ihrer ursprünglichen Form in eine Form umgewandelt werden, die für die Visualisierung/Modelltraining geeignet ist. Beim Umgang mit unstrukturierten Daten wie Text oder Bildern müssen wir möglicherweise KI-Techniken einsetzen, um <b>Merkmale</b> aus den Daten zu extrahieren und sie so in eine strukturierte Form umzuwandeln.
</dd>
<dt>4) Visualisierung / Menschliche Erkenntnisse</dt>
<dd>
Oft müssen wir die Daten visualisieren, um sie zu verstehen. Verschiedene Visualisierungen können Muster, Lücken oder überraschende Werte sichtbar machen. Statistische Verfahren helfen dabei, Hypothesen zu beurteilen und Zusammenhänge zu quantifizieren. Eine beobachtete Korrelation belegt jedoch keinen ursächlichen Zusammenhang.
</dd>
<dt>5) Training eines Vorhersagemodells</dt>
<dd>
Da das letztendliche Ziel der Datenwissenschaft darin besteht, Entscheidungen auf Grundlage von Daten treffen zu können, möchten wir möglicherweise die Techniken des <a href="http://github.com/microsoft/ml-for-beginners">maschinellen Lernens</a> einsetzen, um ein Vorhersagemodell zu erstellen. Anschließend können wir dieses nutzen, um mithilfe neuer Datensätze mit ähnlichen Strukturen Vorhersagen zu treffen.
</dd>
</dl>

Je nach den konkreten Daten können natürlich manche Schritte entfallen (z. B. wenn die Daten bereits in der Datenbank vorliegen oder kein Modelltraining nötig ist)oder manche Schritte mehrfach wiederholt werden (wie etwa die Datenverarbeitung).

## Digitalisierung und digitale Transformation

Im letzten Jahrzehnt haben viele Unternehmen begonnen, die Bedeutung von Daten für Geschäftsentscheidungen zu erkennen. Um Data-Science-Prinzipien in der Unternehmensführung anzuwenden, müssen zunächst Daten gesammelt, also Geschäftsprozesse in digitale Form überführt werden. Dies wird als **Digitalisierung bezeichnet**.  Die Anwendung von Data-Science-Techniken auf diese Daten zur Unterstützung von Entscheidungen kann zu einer erheblichen Produktivitätssteigerung führen (oder sogar zu einer Neuausrichtung des Geschäfts)und wird als **digitale Transformation bezeichnet**.

Betrachten wir ein Beispiel. Angenommen, wir bieten einen Data-Science-Kurs (wie diesen) online für Studierende an und möchten ihn mithilfe von Data Science verbessern. Wie können wir vorgehen?

Wir können zunächst fragen: „Was lässt sich digitalisieren?“ Am einfachsten wäre es, die Zeit zu messen, die jeder Studierende für jedes Modul benötigt, und das erworbene Wissen durch einen Multiple-Choice-Test am Ende jedes Moduls zu prüfen. Indem wir die durchschnittliche Bearbeitungszeit über alle Studierenden hinweg berechnen, können wir herausfinden, welche Module ihnen die größten Schwierigkeiten bereiten, und daran arbeiten, sie zu vereinfachen.

> Man könnte einwenden, dass dieser Ansatz nicht ideal ist, weil Module unterschiedlich lang sein können. Wahrscheinlich ist es fairer, die Zeit durch die Länge des Moduls zu teilen (gemessen an der Anzahl der Zeichen)und stattdessen diese Werte zu vergleichen.

Wenn wir beginnen, die Ergebnisse von Multiple-Choice-Tests zu analysieren, können wir versuchen herauszufinden, welche Konzepte den Studierenden Schwierigkeiten bereiten, und diese Informationen nutzen, um die Inhalte zu verbessern. Dazu müssen wir Tests so gestalten, dass jede Frage einem bestimmten Konzept oder Wissensbaustein zugeordnet ist.

Wir könnten Abschlussmuster auch zwischen Lernbedingungen vergleichen, etwa hinsichtlich des Gerätetyps oder des Zugangs zu einem ruhigen Lernbereich, sofern diese Informationen auf angemessene Weise erhoben werden können. Die Bearbeitungszeit allein ist kein Maß für die Fähigkeiten: Vorerfahrung, Barrierefreiheit, Unterbrechungen und Internetverbindung können sie alle beeinflussen. Beziehen Sie freiwilliges Feedback der Lernenden ein, bevor Sie den Kurs ändern, anstatt Lernende aufgrund ihres Alters oder einer anderen demografischen Kategorie auszuschließen.

## Lernziele und Voraussetzungen

Sie beschreiben den Data-Science-Prozess, unterscheiden eine Beobachtung von einer fundierten Schlussfolgerung und verfolgen ein Textbeispiel vom Erfassen bis zur Visualisierung. Statistische Vorkenntnisse sind nicht erforderlich; grundlegende Python-Kenntnisse sind für das optionale Notebook hilfreich. Nutzen Sie die [Installationsanleitung](../../INSTALLATION.md).

Legen Sie vor der Datenerhebung einen Zweck, Berechtigungen und eine Aufbewahrungsfrist fest. Eine nützliche Analyse kann mit einer klaren Visualisierung oder einer Entscheidung enden; das Training eines Vorhersagemodells ist nicht immer notwendig.

## 🚀 Herausforderung

### Einrichtung und erwartetes Ergebnis

Befolge die [Installationsanleitung](../../INSTALLATION.md) im Stammverzeichnis und installiere die erforderlichen Abhängigkeiten, bevor du den Kernel für dein Notebook auswählst. Führe jedes Notebook aus seinem eigenen Verzeichnis aus. Standardmäßig ist der Live-Zugriff auf Wikipedia erforderlich; das Notebook erklärt, wie du offline einen gespeicherten HTML-Artikel mit `WIKIPEDIA_HTML` bereitstellst. Ein nicht verfügbarer Artikel ist ein blockierter Erfassungsschritt und keine erfolgreich abgeschlossene Analyse ohne Daten.

Das Notebook erzeugt nicht leeren Artikeltext, Keyword-Scores, ein Balkendiagramm und eine Wortwolke unter `outputs` (oder `COURSE_OUTPUT_DIR`). Es überschreibt niemals die versionierte Illustration. Das [Referenz-Notebook](solution/notebook.ipynb) analysiert Machine Learning; die Rangfolge hängt vom abgerufenen Artikel ab. Vergleichen Sie mindestens drei Begriffe und erläutern Sie, warum ein Keyword-Score keine wissenschaftliche Schlussfolgerung ist.

In dieser Herausforderung versuchen wir, Konzepte zu finden, die für den Bereich Data Science relevant sind, indem wir Texte untersuchen. Wir laden einen Wikipedia-Artikel über Data Science herunter, verarbeiten den Text und erstellen dann eine Wortwolke wie diese:

![Wortwolke zu Data Science](../../../../translated_images/de/ds_wordcloud.664a7c07dca57de0.webp)

Besuche [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore'), um den Code durchzugehen. Du kannst den Code auch ausführen und in Echtzeit sehen, wie er alle Datentransformationen durchführt. 

> Wenn du nicht weißt, wie man Code in einem Jupyter Notebook ausführt, wirf einen Blick auf [diesen Artikel](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Aufgaben

* **Aufgabe 1**: Ändere den obigen Code, um verwandte Konzepte in den Bereichen **Big Data** und **Maschinelles Lernen** zu finden
* **Aufgabe 2**: [Überlegungen zu Data-Science-Szenarien](assignment.md)

## Danksagungen

Diese Lektion wurde mit ♥️ von [Dmitry Soshnikov](http://soshnikov.com) verfasst

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->