# Eine kurze Einführung in Statistik und Wahrscheinlichkeit

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistik und Wahrscheinlichkeit – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

Statistik und Wahrscheinlichkeitstheorie sind zwei eng miteinander verbundene Bereiche der Mathematik, die für Data Science sehr relevant sind. Es ist möglich, mit Daten zu arbeiten, ohne über tiefgehende mathematische Kenntnisse zu verfügen, doch es ist dennoch besser, zumindest einige grundlegende Konzepte zu kennen. Hier geben wir eine kurze Einführung, die dir den Einstieg erleichtert.

[![Einführungsvideo](../../../../translated_images/de/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Lernziele und Voraussetzungen

Verwende Mittelwerte und Diagramme, um Daten zusammenzufassen, interpretiere Konfidenzintervalle und p-Werte sorgfältig und unterscheide lineare Korrelation von Kausalität. Für die Lektüre reichen Kenntnisse aus Lektion 03 und grundlegende Rechenfertigkeiten aus. Für Übungen mit Python folge der Installationsanleitung im Stammverzeichnis [Installationsanleitung](../../INSTALLATION.md) und führe das Haupt-Notebook aus diesem Verzeichnis aus (die Referenzaufgabe aus `solution`).

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Wahrscheinlichkeit und Zufallsvariablen

**Wahrscheinlichkeit** ist eine Zahl zwischen 0 und 1, die angibt, wie wahrscheinlich ein **Ereignis** ist. Sie ist definiert als die Anzahl der günstigen Ergebnisse (die zum Ereignis führen), geteilt durch die Gesamtzahl der Ergebnisse, sofern alle Ergebnisse gleich wahrscheinlich sind. Wenn wir beispielsweise einen Würfel werfen, beträgt die Wahrscheinlichkeit, eine gerade Zahl zu erhalten, 3/6 = 0.5.

Wenn wir über Ereignisse sprechen, verwenden wir **Zufallsvariablen**. Zum Beispiel nimmt die Zufallsvariable, die die beim Würfeln erhaltene Zahl darstellt, Werte von 1 bis 6 an. Die Menge der Zahlen von 1 bis 6 wird **Stichprobenraum**. Wir können über die Wahrscheinlichkeit sprechen, dass eine Zufallsvariable einen bestimmten Wert annimmt, zum Beispiel P(X=3)=1/6.

Die Zufallsvariable im vorherigen Beispiel heißt **diskret**, da sie einen abzählbaren Stichprobenraum hat, d. h. es gibt einzelne Werte, die sich aufzählen lassen. Manchmal ist der Stichprobenraum ein Bereich reeller Zahlen oder die Menge aller reellen Zahlen. Solche Variablen heißen **stetig**. Ein gutes Beispiel ist die Ankunftszeit des Busses.

## Wahrscheinlichkeitsverteilung

Bei diskreten Zufallsvariablen lässt sich die Wahrscheinlichkeit jedes Ereignisses leicht durch eine Funktion P(X). Für jeden Wert *s* aus dem Stichprobenraum *S* liefert sie eine Zahl zwischen 0 und 1, sodass die Summe aller Werte von P(X=s) für alle Ereignisse 1 ergibt.

Die bekannteste diskrete Verteilung ist die **Gleichverteilung**, bei der der Stichprobenraum N Elemente umfasst, die jeweils mit gleicher Wahrscheinlichkeit 1/N auftreten. 

Schwieriger ist es, die Wahrscheinlichkeitsverteilung einer stetigen Variable zu beschreiben, deren Werte aus einem Intervall [a,b]oder der gesamten Menge der reellen Zahlen stammen &Ropf;. Betrachten wir den Fall der Ankunftszeit eines Busses. Tatsächlich ist für jede exakte Ankunftszeit *t*, die Wahrscheinlichkeit, dass ein Bus genau zu diesem Zeitpunkt ankommt, 0!

> Jetzt weißt du, dass Ereignisse mit Wahrscheinlichkeit 0 eintreten können, und zwar sehr oft! Zumindest jedes Mal, wenn der Bus ankommt!

Wir können nur über die Wahrscheinlichkeit sprechen, dass eine Variable in ein bestimmtes Werteintervall fällt, z. B. P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). In diesem Fall wird die Wahrscheinlichkeitsverteilung durch eine **Wahrscheinlichkeitsdichtefunktion** p(x)beschrieben, sodass

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/de/probability-density.a8aad29f17a14afb.webp)
  
Ein stetiges Analogon der Gleichverteilung heißt **stetige Gleichverteilung**, und ist auf einem endlichen Intervall definiert. Die Wahrscheinlichkeit, dass der Wert X in ein Intervall der Länge l fällt, ist proportional zu l und steigt bis auf 1.

Eine weitere wichtige Verteilung ist die **Normalverteilung**, über die wir weiter unten ausführlicher sprechen.

## Mittelwert, Varianz und Standardabweichung

Angenommen, wir beobachten n Werte einer Zufallsvariablen X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Ihr **Mittelwert** (oder **arithmetisches Mittel**) ist (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Der Populationsmittelwert wird auch **Erwartungswert**, genannt und mit **E**(X)bezeichnet. Unter geeigneten Stichprobenannahmen nähert sich der Stichprobenmittelwert bei wachsender Stichprobe diesem Erwartungswert; auf diese Annahmen kommen wir beim Gesetz der großen Zahlen zurück.

> Es lässt sich zeigen, dass für jede diskrete Verteilung mit den Werten {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} und den zugehörigen Wahrscheinlichkeiten p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>der Erwartungswert gleich E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Um festzustellen, wie stark die Werte streuen, können wir die Varianz &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n berechnen, wobei &mu; der Mittelwert der Folge ist. Der Wert &sigma; heißt **Standardabweichung**, und &sigma;<sup>2</sup> heißt **Varianz**.

Diese Formel beschreibt die Varianz der beobachteten Werte (NumPy-Standard). Bei der Schätzung der Populationsvarianz anhand einer Stichprobe verwende die Stichprobenvarianz mit dem Nenner `n - 1`; pandas `var()` und `std()` verwenden standardmäßig diese Konvention. Die Varianz hat quadrierte Einheiten, die Standardabweichung die ursprünglichen Einheiten.

## Modus, Median und Quartile

Manchmal stellt der Mittelwert einen „typischen“ Wert nicht angemessen dar: Einige extreme Beobachtungen können ihn erheblich verschieben. Der **Median** ist der mittlere Wert nach dem Sortieren; bei einer geraden Anzahl von Beobachtungen bilden wir üblicherweise den Durchschnitt der beiden mittleren Werte. Mindestens die Hälfte der Beobachtungen liegt bei ihm oder darunter und mindestens die Hälfte bei ihm oder darüber, Gleichstände eingeschlossen.

Um die Datenverteilung besser zu verstehen, ist es hilfreich, über **Quartile**:

* Das erste Quartil oder Q1 ist ein Wert, unterhalb dessen 25 % der Daten liegen
* Das dritte Quartil oder Q3 ist ein Wert, unterhalb dessen 75 % der Daten liegen

Grafisch können wir die Beziehung zwischen Median und Quartilen in einem Diagramm darstellen, das **Boxplot**:

<img src="../../../../translated_images/de/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Hier berechnen wir außerdem den **Interquartilsabstand** IQR=Q3-Q1 und die sogenannten **Ausreißer** – Werte, die außerhalb der Grenzen liegen [Q1-1.5*IQR,Q3+1.5*IQR].

Der **Modus** ist der am häufigsten beobachtete Wert und bei kategorialen Daten wie Lieblingsfarben nützlich. Wenn Rot als 1 und Blau als 2 codiert wird, beschreibt der Mittelwert dieser Codes keine sinnvolle Lieblingsfarbe; die Codes sind beliebige Bezeichnungen. Der Modus ist die beliebteste Farbe. Haben zwei oder mehr Farben die höchste Häufigkeit, gibt es mehrere Modi.

## Reale Daten

Bei der Analyse realer Daten handelt es sich oft nicht um Zufallsvariablen im eigentlichen Sinne, da wir keine Experimente mit unbekanntem Ergebnis durchführen. Betrachten wir zum Beispiel ein Baseballteam und die Körperdaten seiner Spieler, etwa Größe, Gewicht und Alter. Diese Zahlen sind nicht wirklich zufällig, aber wir können trotzdem dieselben mathematischen Konzepte anwenden. So lässt sich eine Folge von Körpergewichten als Folge von Werten auffassen, die von einer Zufallsvariablen stammen. Unten sehen wir die Gewichte tatsächlicher Baseballspieler aus [Major League Baseball](http://mlb.mlb.com/index.jsp), entnommen aus [diesem Datensatz](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) ((der Einfachheit halber werden nur die ersten 20 Werte angezeigt)):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Hinweis**: Ein Beispiel für die Arbeit mit diesem Datensatz findest du im [begleitenden Notebook](notebook.ipynb). In dieser Lektion gibt es außerdem mehrere Aufgaben, die du lösen kannst, indem du dem Notebook Code hinzufügst. Wenn du nicht sicher bist, wie du mit Daten arbeitest, keine Sorge – später werden wir uns erneut mit der Datenverarbeitung in Python beschäftigen. Falls du nicht weißt, wie man Code in Jupyter Notebook ausführt, sieh dir [diesen Artikel](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Hier ist der Boxplot mit Mittelwert, Median und Quartilen unserer Daten:

![Boxplot der Gewichte](../../../../translated_images/de/weight-boxplot.1dbab1c03af26f8a.webp)

Da unsere Daten Informationen über die verschiedenen Spieler **Positionen**, enthalten, können wir den Boxplot auch nach Position erstellen – so erhalten wir einen Eindruck davon, wie sich die Parameterwerte zwischen den Positionen unterscheiden. Diesmal betrachten wir die Körpergröße:

![Boxplot nach Position](../../../../translated_images/de/boxplot_byrole.036b27a1c3f52d42.webp)

Dieses Diagramm deutet darauf hin, dass die First Basemen in dieser Stichprobe im Durchschnitt größer sind als die Second Basemen. Später werden wir den Unterschied formeller untersuchen und dabei die Annahmen und Grenzen dieses Vergleichs benennen.

> Ein Wahrscheinlichkeitsmodell kann uns helfen, Beobachtungen zu interpretieren, aber wir müssen berücksichtigen, wie die Daten erhoben wurden. Datensätze können abhängig oder nicht repräsentativ sein. Die Anwendung einer statistischen Methode allein macht eine Vorhersage nicht zuverlässig.

Um die Verteilung unserer Daten zu erkennen, können wir ein Diagramm namens **Histogramm**. Die x-Achse würde verschiedene Gewichtsintervalle enthalten, die (sogenannten **Klassen**)und die vertikale Achse würde zeigen, wie oft unsere Stichprobe der Zufallsvariablen in ein bestimmtes Intervall fällt. 

![Histogramm realer Daten](../../../../translated_images/de/weight-histogram.bfd00caf7fc30b14.webp)

An diesem Histogramm kannst du sehen, dass sich alle Werte um ein bestimmtes Durchschnittsgewicht gruppieren. Je weiter wir uns von diesem Gewicht entfernen, desto seltener treten Gewichte dieser Größenordnung auf. Das heißt, es ist sehr unwahrscheinlich, dass das Gewicht eines Baseballspielers stark vom Durchschnittsgewicht abweicht. Die Varianz der Gewichte zeigt, wie stark sie wahrscheinlich vom Mittelwert abweichen.

> Eine andere Population, etwa Studierende, kann einen anderen Mittelwert, eine andere Varianz **und eine andere Form haben**. Ein Modell, das mit Baseballspielern trainiert wurde, eignet sich nicht automatisch für diese Population. Das ist ein Grund, zu prüfen, wer in einem Datensatz vertreten ist.
>
## Normalverteilung

Die Gewichtsverteilung, die wir oben gesehen haben, ist sehr typisch, und viele Messwerte aus der realen Welt folgen derselben Verteilungsart, jedoch mit unterschiedlichen Mittelwerten und Varianzen. Diese Verteilung heißt **Normalverteilung**, und spielt in der Statistik eine sehr wichtige Rolle.

Die Normalverteilung ist für manche Messwerte eine nützliche Näherung, aber keine Regel, der alle Messwerte folgen. Nachdem wir diese Näherung überprüft haben, können wir anhand des beobachteten Mittelwerts und der Standardabweichung Gewichte simulieren:

```python
samples = np.random.normal(mean,std,1000)
``` 

Wenn wir das Histogramm der erzeugten Stichproben darstellen, sehen wir ein Bild, das dem oben gezeigten sehr ähnlich ist. Erhöhen wir die Anzahl der Stichproben und der Klassen, können wir ein Bild einer Normalverteilung erzeugen, das der idealen Verteilung näherkommt:

![Normalverteilung mit Mittelwert=0 und Standardabweichung=1](../../../../translated_images/de/normal-histogram.dfae0d67c202137d.webp)

*Normalverteilung mit Mittelwert=0 und Standardabweichung=1*

## Konfidenzintervalle

Wenn wir über die Gewichte von Baseballspielern sprechen, nehmen wir an, dass es eine bestimmte **Zufallsvariable W** gibt, die der idealen Wahrscheinlichkeitsverteilung der Gewichte aller Baseballspieler entspricht (sogenannten **Population**). Unsere Gewichtsfolge entspricht einer Teilmenge aller Baseballspieler, die wir **Stichprobe**. nennen. Eine interessante Frage ist: Können wir die Verteilungsparameter von W kennen, also Mittelwert und Varianz der Population?

Die einfachste Antwort wäre, Mittelwert und Varianz unserer Stichprobe zu berechnen. Es könnte jedoch sein, dass unsere Zufallsstichprobe die gesamte Population nicht genau repräsentiert. Daher ist es sinnvoll, von einem **Konfidenzintervall**.

> Ein **95%-Konfidenzintervall** wird durch ein Verfahren erzeugt, das unter seinen Annahmen bei etwa 95 % wiederholter unabhängiger Stichproben den festen Populationsmittelwert einschließt. Es bedeutet weder, dass 95 % der Spieler innerhalb des Intervalls liegen, noch, dass ein bereits berechnetes Intervall mit 95 % Wahrscheinlichkeit den Mittelwert enthält.

Bei wiederholten Stichproben variieren der Stichprobenmittelwert und die Intervallgrenzen; der Populationsmittelwert &mu; dagegen nicht. Wir benötigen ein repräsentatives Stichprobenverfahren und geeignete Unabhängigkeitsannahmen. Ein schmales Intervall kann eine verzerrte Stichprobe nicht ausgleichen.

Das Notebook verwendet ein **Student-t-Konfidenzintervall**. Bei unabhängigen, normalverteilten Beobachtungen folgt der standardisierte Stichprobenmittelwert unter Verwendung der geschätzten Standardabweichung einer Student-t-Verteilung. Für andere Populationen kann dies eine Näherung sein; prüfe Stichprobengröße, Schiefe und Abhängigkeiten.

> **Interessante Tatsache**: Die Student-Verteilung ist nach dem Mathematiker William Sealy Gosset benannt, der seine Arbeit unter dem Pseudonym „Student“ veröffentlichte. Er arbeitete in der Guinness-Brauerei und wollte sein Arbeitgeber laut einer Version nicht, dass die Öffentlichkeit erfährt, dass statistische Tests zur Bestimmung der Qualität der Rohstoffe eingesetzt wurden.

Für das Konfidenzniveau p wählen Sie das positive `(1+p)/2` Quantil A der Student-t-Verteilung mit `n-1` Freiheitsgraden. Das Intervall ist X&pm;A*D/&radic;n, wobei X der Stichprobenmittelwert und D die Stichprobenstandardabweichung ist.

> **Hinweis**: Wir lassen auch die Erläuterung des wichtigen Konzepts der [Freiheitsgrade](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics))aus, das für die Student-Verteilung wichtig ist. In ausführlicheren Statistikbüchern finden Sie eine vertiefte Erklärung dieses Konzepts.

Ein Beispiel für die Berechnung von Konfidenzintervallen für Gewicht und Größe finden Sie in den [zugehörigen Notebooks](notebook.ipynb).

| p | Mittleres Gewicht |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Gewichte werden in Pfund und Größen in Zoll angegeben. In der mitgelieferten TSV-Datei steht die **Größe vor dem Gewicht**. Das eine fehlende Gewicht lassen wir aus, anstatt einen Wert anhand des vorherigen Spielers zu erfinden; in diese Intervalle fließen 1.033 beobachtete Gewichte ein.

Beachten Sie, dass das Konfidenzintervall umso breiter ist, je höher die Konfidenzwahrscheinlichkeit ist. 

## Hypothesentests 

In unserem Datensatz zu Baseballspielern gibt es verschiedene Spielerpositionen, die sich wie folgt zusammenfassen lassen (Sehen Sie sich das [zugehörige Notebook](notebook.ipynb) an, um zu sehen, wie diese Tabelle berechnet werden kann):

| Position | Größe | Gewicht | Anzahl |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Wir stellen fest, dass die durchschnittliche Größe von First Basemen höher ist als die von Second Basemen. Daher könnten wir versucht sein, zu folgern, dass **First Basemen größer sind als Second Basemen**.

> Diese Aussage nennt man **eine Hypothese**, weil wir nicht wissen, ob sie tatsächlich zutrifft.

Es ist jedoch nicht immer offensichtlich, ob wir diese Schlussfolgerung ziehen können. Wie oben besprochen, ist jedem Mittelwert ein Konfidenzintervall zugeordnet, sodass dieser Unterschied auch nur ein statistischer Fehler sein könnte. Wir benötigen eine formalere Methode, um unsere Hypothese zu testen.

Berechnen wir die Konfidenzintervalle für die Größen von First und Second Basemen getrennt:

| Konfidenz | First Basemen | Second Basemen |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Die dargestellten Intervalle überlappen sich nicht, was auf einen Unterschied hindeutet. Der Vergleich einzelner Intervalle ist jedoch nicht dasselbe wie ein Test auf einen Unterschied, und keine der beiden Methoden beweist eine Aussage über alle Spieler oder die gesamte Population.

Formal ausgedrückt besteht das zu lösende Problem darin festzustellen, ob **zwei Wahrscheinlichkeitsverteilungen identisch sind**, oder zumindest dieselben Parameter haben. Je nach Verteilung müssen wir dafür unterschiedliche Tests verwenden. Wenn wir wissen, dass unsere Verteilungen normalverteilt sind, können wir den **[Student-t-Test](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

verwenden wir hier den **Welch-t-Test für zwei Stichproben**, der keine gleichen Populationsvarianzen voraussetzt. Seine Nullhypothese besagt, dass die mittleren Körpergrößen der beiden Populationen gleich sind. Die t-Statistik gibt die beobachtete Mittelwertdifferenz relativ zu ihrem geschätzten Standardfehler an.

Die Funktion `ttest_ind(..., equal_var=False)` von SciPy gibt eine t-Statistik und einen zweiseitigen p-Wert zurück. Der p-Wert ist die Wahrscheinlichkeit, **unter Annahme der Nullhypothese und der Testannahmen**, ein mindestens so extremes Ergebnis wie das beobachtete zu erhalten. Er ist nicht die Wahrscheinlichkeit, dass die Nullhypothese wahr ist. Legen Sie vor dem Test ein Signifikanzniveau fest und geben Sie neben dem p-Wert auch die Differenz in Zoll an.

Zum Beispiel liefert unser Vergleich der Körpergrößen von First und Second Basemen folgende Ergebnisse: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Der kleine p-Wert ist unter den Testannahmen ein Hinweis gegen gleiche mittlere Körpergrößen. Die First Basemen dieser Stichprobe sind im Durchschnitt etwa 2,64 Zoll größer. Dieser Beobachtungsvergleich belegt nicht, dass das Spielen auf einer bestimmten Position einen Größenunterschied verursacht.

Es gibt auch verschiedene andere Arten von Hypothesen, die wir testen möchten, zum Beispiel:

* Zu prüfen, ob beobachtete Daten mit einer bestimmten Verteilung vereinbar sind; die Nullhypothese nicht zu verwerfen, beweist nicht, dass diese Verteilung vorliegt.
* Den Mittelwert einer Population mit einem vorgegebenen Wert vergleichen
* Die Mittelwerte mehrerer Stichproben vergleichen (z. B. den Unterschied im Glücksempfinden verschiedener Altersgruppen)

## Gesetz der großen Zahlen und zentraler Grenzwertsatz

Der **zentrale Grenzwertsatz** erklärt, warum für Mittelwerte Normalverteilungsnäherungen auftreten. Für unabhängige, identisch verteilte Beobachtungen mit endlichem Erwartungswert &mu; und endlicher positiver Varianz &sigma;<sup>2</sup>nähert sich der standardisierte Stichprobenmittelwert bei wachsendem N einer Normalverteilung an. Für hinreichend großes N ist der Stichprobenmittelwert `(X₁ + ... + Xₙ)/N` annähernd normalverteilt mit dem Mittelwert &mu; und der Varianz &sigma;<sup>2</sup>/N.

> Dies betrifft die Verteilung wiederholter Stichprobenmittelwerte, nicht die Verteilung der ursprünglichen Beobachtungen. Ohne zusätzliche Bedingungen gilt es nicht für beliebige abhängige Beobachtungen oder Verteilungen mit unendlicher Varianz.

Das **Gesetz der großen Zahlen** ist ein eigenständiges Ergebnis: Unter geeigneten Voraussetzungen nähert sich der Stichprobenmittelwert beliebig stark &mu; an, wenn der Stichprobenumfang wächst. Es garantiert keine exakte Gleichheit bei einer endlichen Stichprobe.

## Kovarianz und Korrelation

Eine der Aufgaben der Data Science ist es, Beziehungen zwischen Daten zu finden. Wir sagen, dass zwei Folgen **korrelieren** wenn sie gleichzeitig ein ähnliches Verhalten aufweisen, d. h. sie steigen entweder/oder fallen gleichzeitig, oder eine Folge steigt, während die andere fällt, und umgekehrt. Mit anderen Worten scheint es eine Beziehung zwischen den beiden Folgen zu geben.

> Eine Korrelation allein belegt keinen kausalen Zusammenhang. Störvariablen, Selektionseffekte und Zufall können eine Assoziation hervorrufen. Stellen Sie die Daten grafisch dar und untersuchen Sie, wie sie erhoben wurden, bevor Sie eine Korrelation interpretieren.

 Mathematisch ist das zentrale Konzept, das die Beziehung zwischen zwei Zufallsvariablen beschreibt, die **Kovarianz**, die wie folgt berechnet wird: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Wir berechnen die Abweichungen beider Variablen von ihren jeweiligen Mittelwerten und bilden anschließend das Produkt dieser Abweichungen. Wenn beide Variablen gemeinsam abweichen, ist das Produkt immer positiv und trägt somit zu einer positiven Kovarianz bei. Wenn beide Variablen nicht synchron abweichen (d. h. eine fällt unter den Durchschnitt, während die andere über den Durchschnitt steigt), erhalten wir immer negative Zahlen, die sich zu einer negativen Kovarianz summieren. Sind die Abweichungen unabhängig, summieren sie sich ungefähr zu null.

Die Kovarianz hängt von den Maßeinheiten ab. Wenn wir durch beide Standardabweichungen dividieren, erhalten wir die **Pearson-Korrelation**, zwischen -1 und 1, sofern beide Variablen eine von null verschiedene Varianz haben. Die Werte 1 und -1 stehen für perfekte positive und negative lineare Beziehungen; 0 bedeutet, dass keine lineare Beziehung besteht, **nicht jedoch Unabhängigkeit**. Beispielsweise können X und X² bei einer symmetrischen Verteilung von X eine Korrelation von null aufweisen und dennoch abhängig sein.

**Beispiel**: Wir können die Korrelation zwischen Gewicht und Größe der Baseballspieler aus dem oben erwähnten Datensatz berechnen:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Als Ergebnis erhalten wir eine **Korrelationsmatrix** wie diese:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> In einer Korrelationsmatrix C ist C<sub>ij</sub> die Korrelation zwischen den Variablen S<sub>i</sub> und S<sub>j</sub>. Diagonaleinträge sind 1, wenn die Variable eine von null verschiedene Varianz und genügend gültige Beobachtungen aufweist. Bei konstanten Spalten oder zu wenigen Beobachtungen können die Werte undefiniert sein; in solchen Fällen (`NaN`) ergeben sich entsprechende Einträge.

In unserem Fall weist der Wert 0,53 auf eine gewisse Korrelation zwischen Gewicht und Körpergröße hin. Wir können auch ein Streudiagramm erstellen, in dem wir einen Wert gegen den anderen auftragen, um den Zusammenhang visuell darzustellen:

![Zusammenhang zwischen Gewicht und Körpergröße](../../../../translated_images/de/weight-height-relationship.3f06bde4ca2aba99.webp)

> Weitere Beispiele für Korrelation und Kovarianz finden Sie im [zugehörigen Notebook](notebook.ipynb).

## Fazit

In diesem Abschnitt haben wir Folgendes gelernt:

* grundlegende statistische Eigenschaften von Daten, wie Mittelwert, Varianz, Modus und Quartile
* verschiedene Verteilungen von Zufallsvariablen, einschließlich der Normalverteilung
* wie man Korrelationen zwischen verschiedenen Eigenschaften ermittelt
* wie man statistische Tests einsetzt, um Evidenz für Hypothesen zu bewerten, ohne einen Beweis zu behaupten,
* wie man anhand einer Datenstichprobe Konfidenzintervalle für Zufallsvariablen berechnet

Dies ist keineswegs eine vollständige Liste der Themen aus dem Bereich Wahrscheinlichkeit und Statistik, sollte Ihnen aber einen guten Einstieg in diesen Kurs ermöglichen.

## 🚀 Herausforderung

Verwenden Sie den Beispielcode im Notebook, um auch die folgenden Hypothesen zu testen: 

1. First Basemen sind älter als Second Basemen
2. First Basemen sind größer als Third Basemen
3. Shortstops sind größer als Second Basemen

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Wiederholung und Selbststudium

Wahrscheinlichkeit und Statistik sind ein so umfassendes Thema, dass sie einen eigenen Kurs verdienen. Wenn Sie tiefer in die Theorie einsteigen möchten, können Sie einige der folgenden Bücher lesen:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) von der New York University hat hervorragende Vorlesungsunterlagen [Wahrscheinlichkeit und Statistik für Data Science](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (online verfügbar)
1. [Peter und Andrew Bruce. Praktische Statistik für Data Scientists.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[Beispielcode in R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistik für Data Science](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[Beispielcode in R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Aufgabe

[Kleine Diabetesstudie](assignment.md)

## Danksagung

Diese Lektion wurde mit ♥️ verfasst von [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->