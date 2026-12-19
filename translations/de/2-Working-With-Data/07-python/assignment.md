# Aufgabe zur Datenverarbeitung mit Python

In dieser Aufgabe bitten wir Sie, den Code weiterzuentwickeln, mit dessen Erstellung wir in unseren Challenges begonnen haben. Die Aufgabe besteht aus zwei Teilen:

## Modellierung der Ausbreitung von COVID-19

 - [ ] Stellen Sie für 5–6 Länder das Wachstum der gemeldeten Fälle über vier Tage für übereinstimmende Zeiträume dar; kennzeichnen Sie es als Näherungswert und nicht als validierte Rₜ-Schätzung
 - [ ] Untersuchen Sie, wie die Anzahl der Todesfälle und Genesungen mit der Anzahl der infizierten Fälle korreliert.
 - [ ] Vergleichen Sie verschobene Fall-/Sterbekurven und erörtern Sie Meldeverzögerungen und Anomalien. Erklären Sie, warum aggregierte Kurven keine Rückschlüsse auf die Krankheitsdauer einer einzelnen Person zulassen.
 - [ ] Berechnen Sie ein deskriptives Verhältnis von gemeldeten Todesfällen/zu gemeldeten Fällen/mit expliziter Behandlung von Nullwerten und fehlenden Werten. Erklären Sie, warum es sich dabei nicht um eine Infektionssterblichkeitsrate handelt und wie sich eine unvollständige Fallerkennung und Nachverfolgung darauf auswirken.

## Analyse von COVID-19-Publikationen

- [ ] Erstellen Sie eine Kookkurrenzmatrix für verschiedene Medikamente und ermitteln Sie, welche Medikamente häufig zusammen auftreten (d. h. in einem Abstract erwähnt werden). Sie können den Code zur Erstellung der Kookkurrenzmatrix für Medikamente und Diagnosen anpassen.
- [ ] Visualisieren Sie diese Matrix mithilfe einer Heatmap.
- [ ] Als anspruchsvolleres Zusatziel können Sie die Kookkurrenz von Medikamenten mithilfe eines [Chord-Diagramms](https://en.wikipedia.org/wiki/Chord_diagram). [Diese Bibliothek](https://pypi.org/project/chord/) kann Ihnen beim Zeichnen eines Chord-Diagramms helfen.
- [ ] Als weiteres anspruchsvolleres Zusatziel können Sie Dosierungen verschiedener Medikamente extrahieren (wie zum Beispiel **400 mg** in *täglich 400 mg Chloroquin einnehmen*) mithilfe regulärer Ausdrücke und einen Dataframe erstellen, der die verschiedenen Dosierungen der verschiedenen Medikamente zeigt. **Hinweis**: Berücksichtigen Sie numerische Werte, die sich in unmittelbarer textlicher Nähe zum Namen des Medikaments befinden.

## Bewertungskriterien

Hervorragend | Ausreichend | Verbesserungsbedarf
--- | --- | -- |
Erledigt die vier Zeitreihenaufgaben und die Kookkurrenz-/Heatmap für Medikamente, dokumentiert Herkunft und Einschränkungen der Eingabedaten und überprüft sinnvolle Invarianten | Erledigt mindestens vier Kernaufgaben mit gut lesbaren Diagrammen und einigen Erläuterungen zu Einschränkungen | Weniger als vier Kernaufgaben oder medizinische/kausale Schlussfolgerungen, die durch diese Daten nicht gestützt werden |

Die anspruchsvolleren Zusatzaufgaben sind optional und für die volle Punktzahl nicht erforderlich. Arbeiten Sie mit den standardmäßigen synthetischen Abstracts oder einer ausdrücklich benannten realen CORD-19-Version; stellen Sie synthetische Ergebnisse niemals als biomedizinische Erkenntnisse dar.

## Referenzprüfungen

Bei Medikamenten/Kookkurrenzen bilden Sie eine binäre Präsenzmatrix `present = df[medications].gt(0).to_numpy(dtype=int)` und berechnen `present.T @ present`. Das Ergebnis ist 11 × 11, symmetrisch und nichtnegativ; die Diagonale entspricht der Anzahl der Abstracts, in denen das jeweilige Medikament erwähnt wird. Mehrfache Erwähnungen in einem Abstract werden nur einmal gezählt.

Für COVID muss jedes Länder-/Datumsaggregat der Summe seiner Provinzzeilen entsprechen. Lassen Sie Zeitfenster mit fehlendem Wachstumsverhältnis als fehlend stehen, wenn die Nenner null oder aufgrund von Meldekorrekturen negativ sind. Geben Sie die tatsächlichen Stichtage an und unterscheiden Sie zwischen historischen gemeldeten Zahlen und den aktuellen Gegebenheiten. Eine gute Erläuterung der Unsicherheit ist wichtiger als eine visuell geglättete Kurve.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->