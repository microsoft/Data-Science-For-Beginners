# Einführung in die Datenethik

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Ethik in der Data Science – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

---

Wir alle sind Datenbürgerinnen und -bürger in einer datenbasierten Welt.

Datenmarktplätze ermöglichen es Organisationen, Datensätze auszutauschen. Als **App-Entwicklerinnen und -Entwickler**, können wir datengestützte Erkenntnisse und algorithmische Automatisierung in Nutzererlebnisse integrieren. Die Verfügbarkeit begründet jedoch weder eine Berechtigung noch garantiert sie Qualität oder Eignung. Wir müssen auch mögliche Schäden berücksichtigen, wenn Algorithmen in großem Maßstab eingesetzt werden.

Für **Data Scientists**, ermöglichen umfangreiche Sammlungen personenbezogener Daten und Verhaltensdaten detaillierte Profilierungen. Solche Profile können Entscheidungen beeinflussen, ohne dass die Betroffenen verstehen, wie. Das wirft Fragen zu Datenschutz, Autonomie, informierter Einwilligung und dazu auf, ob die Datenerhebung überhaupt notwendig ist. Die hier vorgestellten Grundsätze hängen nicht von einer bestimmten Prognose zum weltweiten Datenvolumen ab.

Datenethik ist eine _notwendige Leitplanke_ für Data Science und Data Engineering, die uns dabei hilft, mögliche Schäden und unbeabsichtigte Folgen zu minimieren. Die folgende Gartner-Illustration aus dem Jahr 2020 ist ein historisches Beispiel für das Interesse der Branche an diesen Themen und keine aktuelle Prognose.

![Gartners Hype Cycle für KI – 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

In dieser Lektion erkunden wir das faszinierende Gebiet der Datenethik – von grundlegenden Konzepten und Herausforderungen bis hin zu Fallstudien und angewandten KI-Konzepten wie Governance –, die dazu beitragen, eine Ethikkultur in Teams und Organisationen zu etablieren, die mit Daten und KI arbeiten.




## Lernziele und Voraussetzungen

Aufbauend auf dem Data-Science-Prozess aus Lektion 01 identifizieren wir betroffene Personen, unterscheiden ethische Bedenken von rechtlichen Feststellungen und schlagen praktische Schutzmaßnahmen vor. Programmierkenntnisse oder ein Konto sind nicht erforderlich. Historische Beispiele veranschaulichen Grundsätze; sie stellen keine aktuelle Rechtsberatung dar.

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Grundlegende Definitionen

Beginnen wir mit den grundlegenden Begriffen.

Das Wort „Ethik“ stammt vom [griechischen Wort „ethikos“](https://en.wikipedia.org/wiki/Ethics) (und seiner Wurzel „ethos“) mit der Bedeutung _Charakter oder moralisches Wesen_. 

**Bei Ethik** geht es um die gemeinsamen Werte und moralischen Grundsätze, die unser Verhalten in der Gesellschaft bestimmen. Ethik beruht nicht auf Gesetzen, sondern auf
weitgehend anerkannten Vorstellungen davon, was „richtig und falsch“ ist. Ethische Überlegungen können jedoch Initiativen zur Unternehmensführung und staatliche Vorschriften beeinflussen, die stärkere Anreize zur Einhaltung schaffen.

**Datenethik** ist ein [neuer Zweig der Ethik](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) der „moralische Probleme im Zusammenhang mit _Daten, Algorithmen und entsprechenden Praktiken_". Hier bezieht sich **"Daten"** auf Handlungen im Zusammenhang mit Erzeugung, Erfassung, Kuratierung, Verarbeitung, Verbreitung, Weitergabe und Nutzung, **"Algorithmen"** auf KI, Agenten, maschinelles Lernen und Roboter und **"Praktiken"** auf Themen wie verantwortungsvolle Innovation, Programmierung, Hacking und Ethikkodizes.

**Angewandte Ethik** ist die [praktische Anwendung moralischer Überlegungen](https://en.wikipedia.org/wiki/Applied_ethics). Dabei geht es darum, ethische Fragen bei _Handlungen, Produkten und Prozessen in der realen Welt_, zu untersuchen und anschließend Korrekturmaßnahmen zu ergreifen, damit sie mit unseren ethischen Werten im Einklang stehen.

**Ethikkultur** bedeutet, [_angewandte Ethik_ zu operationalisieren,](https://hbr.org/2019/05/how-to-design-an-ethical-organization) um sicherzustellen, dass unsere ethischen Grundsätze und Praktiken in der gesamten Organisation konsequent und skalierbar umgesetzt werden. Erfolgreiche Ethikkulturen legen organisationsweit geltende ethische Grundsätze fest, schaffen sinnvolle Anreize zu deren Einhaltung und stärken ethische Normen, indem sie gewünschtes Verhalten auf allen Ebenen der Organisation fördern und verstärken.


## Ethische Konzepte

In diesem Abschnitt behandeln wir Konzepte wie **gemeinsame Werte** (Grundsätze) und **ethische Herausforderungen** (und Probleme) der Datenethik und untersuchen **Fallstudien,** die Ihnen helfen, diese Konzepte in realen Zusammenhängen zu verstehen.

### 1. Ethische Grundsätze

Jede Strategie für Datenethik beginnt damit, _ethische Grundsätze_ festzulegen – die „gemeinsamen Werte“, die akzeptables Verhalten beschreiben und regelkonformes Handeln in unseren Daten- und KI-Projekten leiten. Sie können diese auf individueller oder Teamebene definieren. Die meisten großen Organisationen halten sie jedoch in einer _Ethik für KI_ Missionserklärung oder einem Rahmenwerk fest, das auf Unternehmensebene definiert und in allen Teams konsequent umgesetzt wird.

**Beispiel:** Die Missionserklärung von Microsoft zu [verantwortungsvoller KI](https://www.microsoft.com/en-us/ai/responsible-ai) lautet: _"Wir setzen uns für die Weiterentwicklung KI-gestützter Technologien ein, die von ethischen Grundsätzen geleitet werden und den Menschen in den Mittelpunkt stellen"_ – im nachstehenden Rahmenwerk werden sechs ethische Grundsätze aufgeführt:

![Verantwortungsvolle KI bei Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Sehen wir uns diese Grundsätze kurz an. _Transparenz_ und _Rechenschaftspflicht_ sind grundlegende Werte, auf denen die anderen Grundsätze aufbauen – beginnen wir also damit:

* [**Rechenschaftspflicht**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) macht Fachleute _verantwortlich_ für ihre Daten- und KI-Aktivitäten und die Einhaltung dieser ethischen Grundsätze.
* [**Transparenz**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) stellt sicher, dass Daten- und KI-Aktivitäten für Nutzerinnen und Nutzer _verständlich_ (und nachvollziehbar) sind, indem sie das Was und Warum hinter Entscheidungen erläutert.
* [**Fairness**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) konzentriert sich darauf, sicherzustellen, dass KI alle Menschen _fair_ behandelt und systemische oder implizite soziotechnische Verzerrungen in Daten und Systemen berücksichtigt.
* [**Zuverlässigkeit und Sicherheit**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) stellen sicher, dass sich KI _konsistent_ im Einklang mit den festgelegten Werten verhält und mögliche Schäden oder unbeabsichtigte Folgen minimiert.
* [**Datenschutz und Sicherheit**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) umfassen das Verständnis der Datenherkunft sowie die Bereitstellung von _Datenschutz und damit verbundenen Schutzmaßnahmen_ für Nutzerinnen und Nutzer.
* [**Inklusivität**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) bedeutet, KI-Lösungen mit Bedacht zu gestalten und sie an eine _breite Palette menschlicher Bedürfnisse_ und Fähigkeiten anzupassen.

> 🚨 Überlegen Sie, wie Ihre Missionserklärung zur Datenethik aussehen könnte. Sehen Sie sich Ethikrahmenwerke für KI anderer Organisationen an – hier sind Beispiele von [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), und [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Welche gemeinsamen Werte haben sie? Wie hängen diese Grundsätze mit dem KI-Produkt oder der Branche zusammen, in der sie tätig sind?

### 2. Ethische Herausforderungen

Sobald wir ethische Grundsätze festgelegt haben, besteht der nächste Schritt darin, unsere Daten- und KI-Aktivitäten daraufhin zu prüfen, ob sie mit diesen gemeinsamen Werten übereinstimmen. Denken Sie über Ihre Aktivitäten in zwei Kategorien nach: _Datenerhebung_ und _Algorithmusentwicklung_. 

Bei der Datenerhebung geht es wahrscheinlich um **personenbezogene Daten** oder persönlich identifizierbare Informationen ((PII)) über identifizierbare lebende Personen. Dazu zählen [verschiedene nicht personenbezogene Daten](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) die _zusammengenommen_ eine Person identifizieren. Ethische Herausforderungen können sich auf _Datenschutz_, _Dateneigentum_, und verwandte Themen beziehen, etwa _informierte Einwilligung_ und _Rechte an geistigem Eigentum_ der Nutzerinnen und Nutzer.

Bei der Algorithmusentwicklung geht es um das Sammeln und Kuratieren von **Datensätzen**, und deren anschließende Verwendung zum Trainieren und Bereitstellen von **Datenmodellen,** die in realen Zusammenhängen Ergebnisse vorhersagen oder Entscheidungen automatisieren. Ethische Herausforderungen können durch _Verzerrungen im Datensatz_, _Datenqualitäts_ probleme, _Unfairness_ und _Fehldarstellungen_ in Algorithmen entstehen – darunter auch Probleme mit systemischem Charakter.

In beiden Fällen weisen ethische Herausforderungen auf Bereiche hin, in denen unsere Handlungen mit gemeinsamen Werten in Konflikt geraten können. Um diese Bedenken zu erkennen, zu entschärfen, zu minimieren oder zu beseitigen, müssen wir moralische Fragen mit der Antwort „Ja/oder Nein“ zu unseren Handlungen stellen und anschließend bei Bedarf Korrekturmaßnahmen ergreifen. Sehen wir uns einige ethische Herausforderungen und die moralischen Fragen an, die sie aufwerfen:


#### 2.1 Dateneigentum

Bei der Datenerhebung werden häufig personenbezogene Daten erfasst, anhand derer sich die betroffenen Personen identifizieren lassen. [Bei Dateneigentum](https://permission.io/blog/data-ownership) geht es um _Kontrolle_ und [_Nutzerrechte_](https://permission.io/blog/data-ownership) im Zusammenhang mit der Erstellung, Verarbeitung und Verbreitung von Daten. 

Diese moralischen Fragen sollten wir uns stellen: 

 * Wem gehören die Daten? (der nutzenden Person oder der Organisation)
 * Welche Rechte haben betroffene Personen? (z. B. Auskunft, Löschung, Datenübertragbarkeit)
 * Welche Rechte haben Organisationen? (z. B. schädliche Nutzerbewertungen berichtigen)

#### 2.2 Informierte Einwilligung

[Informierte Einwilligung](https://legaldictionary.net/informed-consent/) bezeichnet die Zustimmung von Nutzerinnen und Nutzern zu einer Handlung, (etwa zur Datenerhebung,) bei _umfassendem Verständnis_ der relevanten Fakten, darunter Zweck, mögliche Risiken und Alternativen. 

Hier sollten wir folgende Fragen untersuchen:

 * Hat die nutzende Person, (also die betroffene Person,) der Erfassung und Nutzung der Daten zugestimmt?
 * Hat die nutzende Person den Zweck verstanden, zu dem die Daten erfasst wurden?
 * Hat die nutzende Person die möglichen Risiken ihrer Teilnahme verstanden?

#### 2.3 Geistiges Eigentum

[Geistiges Eigentum](https://en.wikipedia.org/wiki/Intellectual_property) bezieht sich auf immaterielle Schöpfungen, die durch menschliches Schaffen entstehen und _einen wirtschaftlichen Wert haben können_ – für Einzelpersonen oder Unternehmen. 

Hier sollten wir folgende Fragen untersuchen:

 * Hatten die erhobenen Daten für eine nutzende Person oder ein Unternehmen einen wirtschaftlichen Wert?
 * Hat die **nutzende Person** hier Rechte an geistigem Eigentum?
 * Hat die **Organisation** hier Rechte an geistigem Eigentum?
 * Wie schützen wir diese Rechte, falls sie bestehen?

#### 2.4 Datenschutz

[Datenschutz](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) oder Informationsschutz bezeichnet die Wahrung der Privatsphäre und den Schutz der Identität von Nutzerinnen und Nutzern im Hinblick auf persönlich identifizierbare Informationen. 

Hier sollten wir folgende Fragen untersuchen:

 * Sind die (personenbezogenen) Daten der Nutzerinnen und Nutzer vor Hackerangriffen und Datenlecks geschützt?
 * Sind die Daten der Nutzerinnen und Nutzer nur für autorisierte Personen und in zulässigen Kontexten zugänglich?
 * Bleibt die Anonymität der Nutzerinnen und Nutzer gewahrt, wenn Daten weitergegeben oder verbreitet werden?
 * Könnte jemand durch Verknüpfung dieses Datensatzes mit anderen Informationen erneut identifiziert werden?


#### 2.5 Recht auf Vergessenwerden

Das [Recht auf Vergessenwerden](https://en.wikipedia.org/wiki/Right_to_be_forgotten) oder [Recht auf Löschung](https://www.gdpreu.org/right-to-be-forgotten/) bietet Nutzerinnen und Nutzern zusätzlichen Schutz ihrer personenbezogenen Daten. Insbesondere gibt es ihnen das Recht, unter bestimmten Umständen die Löschung oder Entfernung personenbezogener Daten aus Internetsuchen und anderen Fundorten zu verlangen, _unter bestimmten Umständen_ – und ermöglicht ihnen so einen Neuanfang im Internet, ohne dass ihnen frühere Handlungen weiterhin angelastet werden.

Hier sollten wir folgende Fragen untersuchen:

 * Ermöglicht das System betroffenen Personen, die Löschung ihrer Daten zu beantragen?
 * Sollte der Widerruf der Einwilligung durch Nutzerinnen und Nutzer eine automatische Löschung auslösen?
 * Wurden Daten ohne Einwilligung oder auf unrechtmäßige Weise erhoben?
 * Halten wir die staatlichen Datenschutzvorschriften ein?


#### 2.6 Verzerrungen im Datensatz

Verzerrungen bei Datensätzen oder [bei der Datenerhebung](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) entstehen, wenn eine _nicht repräsentative_ Teilmenge der Daten für die Algorithmusentwicklung ausgewählt wird. Dadurch kann es bei den Ergebnissen zu Unfairness gegenüber verschiedenen Gruppen kommen. Zu den Verzerrungsarten zählen Auswahl- oder Stichprobenverzerrungen, Verzerrungen durch freiwillige Teilnahme und Instrumentenverzerrungen. 

Hier sollten wir folgende Fragen untersuchen:

 * Haben wir eine repräsentative Gruppe betroffener Personen rekrutiert?
 * Haben wir unseren erhobenen oder kuratierten Datensatz auf verschiedene Verzerrungen geprüft?
 * Können wir entdeckte Verzerrungen abschwächen oder beseitigen?

#### 2.7 Datenqualität

[Bei der Datenqualität](https://lakefs.io/data-quality-testing/) wird die Gültigkeit des kuratierten Datensatzes geprüft, der zur Entwicklung unserer Algorithmen verwendet wird. Dabei wird untersucht, ob Merkmale und Datensätze die Anforderungen an Genauigkeit und Konsistenz erfüllen, die für den jeweiligen KI-Zweck erforderlich sind.

Hier sollten wir folgende Fragen untersuchen:

 * Haben wir gültige _Merkmale_ für unseren Anwendungsfall erfasst?
 * Wurden die Daten _konsistent_ aus verschiedenen Datenquellen erfasst?
 * Ist der Datensatz für verschiedene Bedingungen oder Szenarien _vollständig_ ?
 * Spiegeln die erfassten Informationen die Realität _korrekt_ wider?

#### 2.8 Fairness von Algorithmen

[Bei der Fairness von Algorithmen](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) wird geprüft, ob das Algorithmusdesign bestimmte Untergruppen betroffener Personen systematisch benachteiligt und dadurch [potenzielle Schäden](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) bei der _Zuteilung_ (verursacht, wenn einer Gruppe Ressourcen verweigert oder vorenthalten werden,) sowie bei der _Servicequalität,_ (wenn KI für manche Untergruppen weniger genau ist als für andere.). 

Hier sollten wir folgende Fragen untersuchen:

 * Haben wir die Modellgenauigkeit für verschiedene Untergruppen und Bedingungen bewertet?
 * Haben wir das System auf mögliche Schäden geprüft, (z. B. auf Stereotypisierung?)?
 * Können wir Daten überarbeiten oder Modelle neu trainieren, um erkannte Schäden zu mindern?

Weitere Informationen finden Sie in Ressourcen wie den [Checklisten zu KI-Fairness,](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) die mehr dazu vermitteln.

#### 2.9 Fehldarstellung

[Bei der Fehldarstellung von Daten](https://www.sciencedirect.com/topics/computer-science/misrepresentation) geht es um die Frage, ob wir Erkenntnisse aus wahrheitsgemäß berichteten Daten irreführend vermitteln, um eine gewünschte Erzählung zu stützen. 

Hier sollten wir folgende Fragen untersuchen:

 * Berichten wir unvollständige oder ungenaue Daten?
 * Visualisieren wir Daten so, dass dadurch irreführende Schlussfolgerungen nahegelegt werden?
 * Verwenden wir selektive statistische Verfahren, um Ergebnisse zu manipulieren?
 * Gibt es alternative Erklärungen, die zu einer anderen Schlussfolgerung führen könnten?

#### 2.10 Freie Wahl

Die [Illusion der freien Wahl](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) entsteht, wenn „Wahlarchitekturen“ von Systemen Entscheidungsalgorithmen nutzen, um Menschen zu einem bevorzugten Ergebnis zu bewegen, während sie ihnen scheinbar Wahlmöglichkeiten und Kontrolle lassen. Diese [Dark Patterns](https://www.darkpatterns.org/) können Nutzerinnen und Nutzern sozialen und wirtschaftlichen Schaden zufügen. Da Entscheidungen von Nutzerinnen und Nutzern Verhaltensprofile beeinflussen, können diese Maßnahmen auch zukünftige Entscheidungen prägen und die Auswirkungen solcher Schäden verstärken oder ausweiten.

Hier sollten wir folgende Fragen untersuchen:

 * Hat die nutzende Person die Folgen ihrer Entscheidung verstanden?
 * War sich die nutzende Person der (alternativen) Wahlmöglichkeiten sowie ihrer jeweiligen Vor- und Nachteile bewusst?
 * Kann die nutzende Person eine automatisierte oder beeinflusste Entscheidung später rückgängig machen?

### 3. Fallstudien

Um diese ethischen Herausforderungen in einen realen Kontext zu stellen, lohnt es sich, Fallstudien zu betrachten, die die möglichen Schäden und Folgen für Einzelpersonen und die Gesellschaft veranschaulichen, wenn solche Ethikverstöße übersehen werden. 

Hier sind einige Beispiele:

| Ethische Herausforderung | Fallstudie  | 
|--- |--- |
| **Informierte Einwilligung** | 1972 - [Tuskegee-Syphilis-Studie](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) Den afroamerikanischen Männern, die an der Studie teilnahmen, wurde kostenlose medizinische Versorgung versprochen, _sie wurden jedoch getäuscht_ von Forschern, die die Teilnehmer weder über ihre Diagnose noch über die Verfügbarkeit einer Behandlung informierten. Viele Teilnehmer starben, und ihre Partner oder Kinder waren ebenfalls betroffen; die Studie dauerte 40 Jahre. | 
| **Datenschutz** |  2007 – Der [Netflix-Datenpreis](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) stellte Forschern _10 Millionen anonymisierte Filmbewertungen von 50.000 Kunden_ zur Verfügung, um Empfehlungsalgorithmen zu verbessern. Allerdings konnten Forscher anonymisierte Daten mit personenbezogenen Daten in _externen Datensätzen_ (z. B. IMDb-Kommentaren) abgleichen und so einige Netflix-Abonnenten effektiv „de-anonymisieren“.|
| **Verzerrungen bei der Datenerhebung**  | 2013 entwickelte die Stadt Boston [Street Bump](https://www.boston.gov/transportation/street-bump), eine App, mit der Bürger Schlaglöcher melden konnten, sodass die Stadt bessere Straßendaten erhielt, um Probleme zu finden und zu beheben. Allerdings [hatten Menschen mit geringerem Einkommen weniger Zugang zu Autos und Telefonen](https://hbr.org/2013/04/the-hidden-biases-in-big-data), wodurch Probleme auf ihren Straßen in dieser App unsichtbar blieben. Die Entwickler arbeiteten mit Wissenschaftlern daran, _einen gleichberechtigten Zugang zu ermöglichen und die digitale Kluft zu verringern_ und so für Fairness zu sorgen. |
| **Algorithmische Fairness** | 2018 untersuchte die [Gender Shades-Studie](http://gendershades.org/overview.html) Unterschiede bei den Fehlerraten kommerzieller Klassifikatoren zwischen ausgewerteten Gruppen nach Hautton und binärem Geschlecht. Separate Beschwerden über die Apple Card aus dem Jahr 2019 warfen Fragen zur Fairness auf; die [Untersuchung der New Yorker Aufsichtsbehörde von 2021](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) ergab **keine** Belege für rechtswidrige Diskriminierung, stellte jedoch Mängel bei Transparenz und Kundenservice fest. Unterscheide zwischen einer Anschuldigung, einer gemessenen Abweichung und einer rechtlichen Feststellung. |
| **Falsche Darstellung von Daten** | 2020 veröffentlichte das [Gesundheitsministerium von Georgia COVID-19-Diagramme](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) die mit einer nicht chronologischen Reihenfolge auf der x-Achse offenbar die Bürger über die Trends bei bestätigten Fällen in die Irre führten. Dies veranschaulicht eine falsche Darstellung durch manipulative Visualisierung. |
| **Illusion der freien Wahl** | 2020 zahlte die Lern-App [ABCmouse $10 Millionen Dollar, um eine FTC-Beschwerde beizulegen,](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) in der es darum ging, dass Eltern in kostenpflichtige Abonnements gelockt wurden, die sie nicht kündigen konnten. Dies veranschaulicht Dark Patterns in Entscheidungsarchitekturen, durch die Nutzer zu potenziell schädlichen Entscheidungen gedrängt werden. |
| **Datenschutz und Nutzerrechte** | 2021 warfen Berichte über [Facebook-Daten, die von mehr als 530 Millionen Nutzern offengelegt wurden,](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) Fragen zu Benachrichtigung und Transparenz auf. Dies war nicht die Ursache für die separate [2019 $Datenschutzvereinbarung der FTC über 5 Milliarden Dollar](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Unterscheide zwischen dokumentierten Ereignissen, rechtlichen Feststellungen und deiner ethischen Bewertung. |

Möchtest du weitere Fallstudien erkunden? Diese Ressourcen helfen dir dabei:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – ethische Dilemmata aus verschiedenen Branchen. 
* [Kurs zu Datenethik](https://www.coursera.org/learn/data-science-ethics#syllabus) – wegweisende Fallstudien im Überblick.
* [Wo etwas schiefgelaufen ist](https://deon.drivendata.org/examples/) – Deon-Checkliste mit Beispielen

> 🚨 Denk über die Fallstudien nach, die du kennengelernt hast: Hast du eine ähnliche ethische Herausforderung in deinem Leben erlebt oder warst du davon betroffen? Fällt dir mindestens eine weitere Fallstudie ein, die eine der ethischen Herausforderungen veranschaulicht, die wir in diesem Abschnitt besprochen haben?

## Angewandte Ethik

Wir haben über ethische Konzepte und Herausforderungen sowie über Fallstudien aus der realen Welt gesprochen. Doch wie beginnen wir damit, _ethische Grundsätze und Praktiken_ in unseren Projekten anzuwenden? Und wie können wir diese Praktiken für eine bessere Governance _operationalisieren_ ? Sehen wir uns einige Lösungen aus der Praxis an: 

### 1. Berufskodizes

Berufskodizes bieten Organisationen eine Möglichkeit, ihre Mitglieder dazu zu „motivieren“, ihre ethischen Grundsätze und ihr Leitbild zu unterstützen. Kodizes sind _moralische Leitlinien_ für berufliches Verhalten, die Beschäftigten oder Mitgliedern helfen, Entscheidungen im Einklang mit den Grundsätzen ihrer Organisation zu treffen. Ihre Wirksamkeit hängt von der freiwilligen Einhaltung durch die Mitglieder ab; viele Organisationen bieten jedoch zusätzliche Belohnungen und Sanktionen, um die Einhaltung zu fördern.

Beispiele sind:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Ethikkodex
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Verhaltenskodex (erstellt 2013)
 * [ACM-Ethikkodex und Verhaltenskodex für Fachleute](https://www.acm.org/code-of-ethics) (seit 1993)

> 🚨 Gehörst du einer Organisation für Ingenieurwesen oder Data Science an? Sieh auf ihrer Website nach, ob sie einen Berufskodex für Ethik definiert. Was sagt dieser über ihre ethischen Grundsätze aus? Wie „motiviert“ die Organisation ihre Mitglieder, den Kodex einzuhalten?

### 2. Ethik-Checklisten

Berufskodizes legen zwar das erforderliche _ethische Verhalten_ von Fachleuten fest, doch sie [haben bekannte Grenzen](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) bei der Durchsetzung, insbesondere bei umfangreichen Projekten. Viele Experten für Data Science [sprechen sich stattdessen für Checklisten aus](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), die **Grundsätze mit konkreten Praktiken verknüpfen** und dies auf eine eindeutigere und umsetzbare Weise tun können. 

Checklisten verwandeln Fragen in „Ja-/Nein“-Aufgaben, die operationalisiert und als Teil standardmäßiger Produktfreigabeabläufe nachverfolgt werden können. 

Beispiele sind:

 * [Deon](https://deon.drivendata.org/) – eine allgemeine Checkliste für Datenethik, erstellt auf Grundlage von [Empfehlungen aus der Branche](https://deon.drivendata.org/#checklist-citations) und mit einem Befehlszeilen-Tool zur einfachen Integration.
 * [Checkliste für Datenschutzaudits](https://cyber.harvard.edu/ecommerce/privacyaudit.html) – bietet allgemeine Orientierung zum Umgang mit Informationen aus rechtlicher und gesellschaftlicher Perspektive.
 * [Checkliste für KI-Fairness](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) – von KI-Fachleuten erstellt, um die Einführung und Integration von Fairnessprüfungen in KI-Entwicklungszyklen zu unterstützen.
 * [22 Fragen zu Ethik in Daten und KI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) – ein offenerer Rahmen, der zur ersten Untersuchung ethischer Fragen bei Gestaltung, Umsetzung und in organisatorischen Zusammenhängen strukturiert ist.

### 3. Ethikregulierung

Bei Ethik geht es darum, gemeinsame Werte festzulegen und freiwillig das Richtige zu tun _– aus eigenem Antrieb._. **Bei der Einhaltung** geht es darum, _das Gesetz zu befolgen,_ sofern und soweit dies gesetzlich festgelegt ist. **Governance** umfasst allgemein alle Maßnahmen, mit denen Organisationen ethische Grundsätze durchsetzen und geltende Gesetze einhalten.

Governance hat heute in Organisationen zwei Formen. Erstens geht es darum, **Grundsätze für ethische KI** festzulegen und Praktiken einzurichten, um ihre Übernahme in allen KI-bezogenen Projekten der Organisation umzusetzen. Zweitens geht es darum, sämtliche staatlich vorgeschriebenen **Datenschutzbestimmungen** in den Regionen einzuhalten, in denen die Organisation tätig ist.

Beispiele für Datenschutzbestimmungen:

 * `1974`, [US Privacy Act](https://www.justice.gov/opcl/privacy-act-1974) – regelt die _Erhebung, Nutzung und Offenlegung durch Bundesbehörden._ von personenbezogenen Informationen.
 * `1996`, [US Health Insurance Portability & Accountability Act (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) – schützt Gesundheitsdaten.
 * `1998`, [US Children's Online Privacy Protection Act (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) – schützt die Daten von Kindern unter 13 Jahren.
 * `2018`, [Datenschutz-Grundverordnung (DSGVO)](https://gdpr-info.eu/) – gewährt Nutzerrechte und schützt Daten sowie Privatsphäre.
 * `2018`, [California Consumer Privacy Act (CCPA)](https://www.oag.ca.gov/privacy/ccpa) räumt Verbrauchern mehr _Rechte_ in Bezug auf ihre (personenbezogenen) Daten ein.
 * `2021`, Chinas [Gesetz zum Schutz personenbezogener Informationen](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) wurde verabschiedet und trat am 1. November 2021 in Kraft. Dies ist ein historischer Meilenstein und keine Zusammenfassung aller derzeit geltenden Pflichten. Prüfe die Gesetze und Hinweise der Aufsichtsbehörden, die für deinen Zuständigkeitsbereich und den jeweiligen Zeitpunkt gelten.

> 🚨 Die Europäische Union hat die DSGVO definiert (Datenschutz-Grundverordnung) gehört heute zu den einflussreichsten Datenschutzbestimmungen. Wusstest du, dass sie auch [8 Nutzerrechte](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) zum Schutz der digitalen Privatsphäre und personenbezogenen Daten der Bürger festlegt? Erfahre, worum es dabei geht und warum diese Rechte wichtig sind.


### 4. Ethische Unternehmenskultur

Beachte, dass weiterhin eine schwer fassbare Lücke besteht zwischen _der Einhaltung von Vorschriften_ (– also genug zu tun, um „dem Buchstaben des Gesetzes“ zu genügen –) und dem Angehen [systemischer Probleme](https://www.coursera.org/learn/data-science-ethics/home/week/4) (wie Verkrustung, Informationsasymmetrie und Verteilungsungerechtigkeit,) die die Instrumentalisierung von KI beschleunigen können. 

Letzteres erfordert [kollaborative Ansätze zur Gestaltung ethischer Unternehmenskulturen,](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) die emotionale Verbundenheit und beständige gemeinsame Werte schaffen _über Organisationsgrenzen hinweg_ in der Branche. Dies erfordert mehr [formalisierte Datenethikkulturen](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) in Organisationen, die es _jeder Person_ ermöglichen, [die Andon-Schnur zu ziehen,](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (um frühzeitig im Prozess ethische Bedenken zu äußern,) und _ethische Bewertungen_ (z. B. bei Einstellungen) zu einem zentralen Kriterium für die Zusammenstellung von Teams in KI-Projekten zu machen.

---

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Wiederholung und Selbststudium 

Kurse und Bücher helfen dabei, grundlegende ethische Konzepte und Herausforderungen zu verstehen, während Fallstudien und Tools die Anwendung ethischer Praktiken in realen Kontexten veranschaulichen. Hier sind einige Ressourcen für den Einstieg.

* [Machine Learning For Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) – eine Lektion zu Fairness von Microsoft.
* [Principles of Responsible AI](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) – ein kostenloser Lernpfad von Microsoft Learn.
* [Ethics and Data Science](https://resources.oreilly.com/examples/0636920203964) – E-Book von O'Reilly (M. Loukides, H. Mason u. a.)
* [Data Science Ethics](https://www.coursera.org/learn/data-science-ethics#syllabus) – Onlinekurs der University of Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – Fallstudien der University of Texas.

## Aufgabe

[Verfasse eine Fallstudie zur Datenethik](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->