# Sodagewinne

## Anweisungen

Die [Coca-Cola-Co-Tabelle](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) enthält einige fehlende Berechnungen. Öffnen Sie zunächst eine separate Kopie in Excel oder LibreOffice Calc. Einfache Subtraktionen und `AVERAGE` werden von beiden Programmen unterstützt, auch wenn die Formatierung unterschiedlich sein kann. Lassen Sie Makros deaktiviert; für diese Übung werden keine benötigt.

Ihre Aufgabe:

1. Berechnen Sie die Bruttogewinne für die Geschäftsjahre '15, '16, '17 und '18
    - Bruttogewinn = Netto-Betriebserlöse - Umsatzkosten
1. Berechnen Sie den Durchschnitt aller Bruttogewinne. Verwenden Sie dafür möglichst eine Funktion.
    - Durchschnitt = Summe der Bruttogewinne geteilt durch die Anzahl der Geschäftsjahre (10)
    - Dokumentation zur [AVERAGE-Funktion](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Datenquelle: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Bewertungsraster

Hervorragend | Ausreichend | Verbesserungsbedarf
--- | --- | -- |
Für alle vier fehlenden Gewinne werden Formeln verwendet, der Zehnjahresdurchschnitt bezieht sich auf zehn numerische Gewinne, und ein Ergebnis wird unabhängig überprüft | Gewinne und Durchschnitt sind korrekt, aber Formeln oder eine unabhängige Überprüfung fehlen | Fehlende Jahre, falsche Subtraktion oder Durchschnitt über den falschen Bereich |

## Referenzmethode

Geben Sie für jede Geschäftsjahresspalte `=<revenue cell>-<cost cell>` in der Zeile „Bruttogewinn“ ein und ziehen Sie die Formel dann über die vier fehlenden Jahre. Verwenden Sie `=AVERAGE(<ten gross-profit cells>)` für die Zusammenfassung und prüfen Sie, ob der Bereich zehn Zahlen statt Beschriftungen oder leerer Zellen enthält. Wählen Sie eine ausgefüllte Zelle aus, um zu überprüfen, ob die Zellbezüge auf **dasselbe Jahr**. `SUM` der zehn Gewinne geteilt durch 10 sollte `AVERAGE`.

Geben Sie in der mitgelieferten Arbeitsmappe `=I4-I5` in `I6` ein und ziehen Sie die Formel bis `L6`hinüber. Die erwarteten Gewinne (Millionen USD) betragen **26,812**, **25,398**, **22,155**, und **20,086**. In `C8`, `=AVERAGE(C6:L6)` ergibt **25,061.2 Millionen USD**. Überprüfen Sie `=SUM(C6:L6)/10` unabhängig. Diese Werte beziehen sich auf die Geschäftsjahre 2009–2018 und nicht auf die aktuellen Finanzen des Unternehmens.

Speichern Sie eine separate, fertiggestellte Arbeitsmappe und reichen Sie die vier Gewinne, den Zehnjahresdurchschnitt, die Formelverweise sowie einen Screenshot oder einen barrierefrei zugänglichen Textexport ein. Das erfolgreiche Öffnen des ZIP-Containers bestätigt nicht, dass die Formeln neu berechnet wurden.

Führen Sie für wiederholbare Prüfungen durch Maintainer `python 2-Working-With-Data/tests/validate_spreadsheets.py` im Stammverzeichnis des Repositorys mit LibreOffice Calc und Poppler (`pdftotext` sowie `pdftoppm`) installiert aus. Dabei werden temporäre Kopien fertiggestellt und neu berechnet, ein Umsatzwert wird geändert, um zu prüfen, ob abhängige Ergebnisse aktualisiert werden, und das Diagrammbeispiel aus Lektion 16 wird separat überprüft. Berichte und gerenderte Artefakte werden gespeichert unter `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Diese headless Calc-Prüfung beansprucht weder Kompatibilität mit der Excel-Benutzeroberfläche noch füllt sie die ursprüngliche Arbeitsmappe der Lernenden aus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->