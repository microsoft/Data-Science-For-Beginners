# Data Science in der Cloud

![Cloud-Bild](../../../translated_images/de/cloud-picture.f5526de3c6c6387b.webp)

> Foto von [Jelleke Vanooteghem](https://unsplash.com/@ilumire) auf [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Wenn Daten oder Trainingsworkloads die Kapazität eines Laptops übersteigen, können Cloud-Ressourcen helfen.
Diese drei Lektionen führen in die Cloud ein und behandeln anschließend die klassische tabellarische
Klassifikation mit Azure Machine Learning Studio und dem unterstützten Python-SDK
v2 (`azure-ai-ml`). Der historische Datensatz zu Herzinsuffizienz erfasst **Todesfälle während der
Nachbeobachtung von Patienten mit Herzinsuffizienz**, nicht Herzinfarkte oder das Auftreten einer
Herzinsuffizienz. Dies ist ein Lernbeispiel und kein klinisches Entscheidungstool.

Beide Pfade verwenden denselben Daten-/Schema-Vertrag und bieten eine optionale verwaltete HTTPS-Bereitstellung.
Für die lokale Vorbereitung und SDK-Objektprüfungen ist kein Azure-Konto erforderlich. Für das Live-Training
und die Bereitstellung sind eine ausdrückliche Genehmigung für den Arbeitsbereich, entsprechende Berechtigungen, Kontingent und Budgetfreigabe erforderlich; sie wurden
nicht **durch** die Offline-Prüfungen validiert.

![Projekt-Schema](../../../translated_images/de/project-schema.420e56d495624541.webp)

## Themen

1. [Warum Cloud für Data Science nutzen?](17-Introduction/README.md)
2. [Data Science in der Cloud: Der „Low-Code-/No-Code“-Weg ](18-Low-Code/README.md)
3. [Data Science in der Cloud: Der „Azure-ML-SDK“-Weg ](19-Azure/README.md)

## Optionales weiterführendes Lernen

Microsofts [Generative KI für Anfänger](https://github.com/microsoft/generative-ai-for-beginners)
beschäftigt sich mit der Entwicklung generativer KI-Anwendungen. Es handelt sich um einen separaten, optionalen Lern-
pfad – keine Voraussetzung und kein Ersatz für das klassische tabellarische ML dieses Moduls
mit Azure Machine Learning Studio und SDK v2.

## Danksagungen

Diese Lektionen wurden mit ☁️ und 💕 von [Maud Levy](https://twitter.com/maudstweets) und [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Die Cloud-Beispiele verwenden den [UCI-Datensatz klinischer Aufzeichnungen zu Herzinsuffizienz](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
mit der Lizenz [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Lektion 19 nennt die genaue Quelldatei und Prüfsumme, die in beiden Cloud-Lektionen verwendet werden. Der Datensatz ist außerdem als
Spiegelung auf Kaggle verfügbar, geteilt von [Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
ersetzen Sie die geprüften Quelldaten nicht stillschweigend durch die Bytes einer Spiegelung.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->