# Kleine Diabetes-Studie

Bei dieser Aufgabe arbeiten wir mit einem kleinen Datensatz von Diabetespatienten, der entnommen wurde aus [hier](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Anweisungen

* Öffnen Sie das [Aufgaben-Notebook](assignment.ipynb) in einer Jupyter-Notebook-Umgebung
* Erledigen Sie alle im Notebook aufgeführten Aufgaben, nämlich:
   * [ ] Berechnen Sie Mittelwerte und Varianzen aller Werte
   * [ ] Erstellen Sie Boxplots für BMI, BP und Y nach der erfassten SEX-Kategorie; leiten Sie aus diesem Code keine Geschlechtsidentität ab
   * [ ] Wie sind die Variablen AGE, SEX, BMI und Y verteilt?
   * [ ] Testen Sie die Korrelation zwischen verschiedenen Variablen und dem Krankheitsverlauf (Y)
   * [ ] Verwenden Sie einen zweiseitigen Welch-Test, um die Mittelwerte von Y zwischen den beiden erfassten SEX-Kategorien zu vergleichen; geben Sie die Teststatistik, den p-Wert und die Einschränkungen an

Führen Sie den Befehl aus diesem Unterrichtsverzeichnis mit der Python-Umgebung im Stammverzeichnis aus. Der mitgelieferte Datensatz hat **442 Zeilen und 11 Spalten**. Y ist ein quantitatives Maß für den Krankheitsverlauf nach einem Jahr. SEX ist trotz der numerischen Kodierung kategorial, daher ist sein arithmetischer Mittelwert keine sinnvolle physikalische Größe. S5 steht für log Serumtriglyzeride und S6 für Blutzucker.

## Referenzergebnis

Das [Lösungs-Notebook](solution/assignment.ipynb) läuft aus seinem `solution` Verzeichnis. BMI und S5 weisen unter den Merkmalen die stärksten positiven Korrelationen mit Y auf. Der Welch-Test ergibt ungefähr `p = 0.3674`: Bei einem vorab festgelegten Schwellenwert von 0,05 ist dies kein ausreichender Beleg für unterschiedliche Y-Mittelwerte, aber kein Beweis für gleiche Mittelwerte und kein Beleg für einen Kausalzusammenhang. Histogramme allein beweisen keine bestimmte Verteilungsfamilie. Diese historische Beobachtungsübung ist keine medizinische Beratung.
   
## Bewertungskriterien

Hervorragend | Ausreichend | Verbesserungsbedarf
--- | --- | -- |
Alle erforderlichen Aufgaben sind abgeschlossen, grafisch dargestellt und erläutert | Die meisten Aufgaben sind abgeschlossen, Erläuterungen oder Schlussfolgerungen aus Grafiken und/oder ermittelten Werten fehlen | Nur grundlegende Aufgaben wie die Berechnung des Mittelwerts/Varianz und einfache Grafiken sind abgeschlossen; aus den Daten werden keine Schlussfolgerungen gezogen

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->