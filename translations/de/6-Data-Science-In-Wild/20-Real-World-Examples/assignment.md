# Einen Datensatz des Planetary Computer erkunden

## Anleitung

Verwende den öffentlichen [Catalog](https://planetarycomputer.microsoft.com/catalog) und den
[Explorer](https://planetarycomputer.microsoft.com/explore) um ein
kleines, reproduzierbares Nachhaltigkeitsbeispiel zu untersuchen. Für diese Kernaktivität sind weder ein Azure-Abonnement noch ein Konto,
eine Anwendung oder ein verwalteter Hub erforderlich.

1. Lies den [Explorer-Leitfaden](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   sowie die Beschreibung, Lizenz, Anbieter, Einheiten und Auflösung einer Sammlung.
2. Wähle [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   oder eine andere dokumentierte Sammlung aus. Verwende für ein abgegrenztes Beispiel das Gebiet von Seattle
   mit (Längengrad -122.4 bis -122.2; Breitengrad 47.5 bis 47.7) und Juli 2023.
3. Stelle eine einzelne Szene dar, bevor du die Abfrage erweiterst. Notiere die Sammlung/sowie die Element-ID,
   den Begrenzungsrahmen, die Daten, die ausgewählten Bänder,/die Farbskala und das Zugriffsdatum. Lade nicht
   eine gesamte Sammlung herunter.
4. Füge einen Screenshot und eine Textbeschreibung derselben sichtbaren Informationen bei.
   Unterscheide deine Beobachtungen von Hypothesen, für die weitere Daten erforderlich sind.

### Alternative mit öffentlichen Metadaten

Das folgende Python-Beispiel aus der Standardbibliothek liest höchstens eine Seite mit einem
Element aus. Es benötigt eine Internetverbindung, aber weder Anmeldung noch kostenpflichtige Rechenleistung. Es lädt keine
Satellitenraster herunter und belegt nicht, dass der Explorer sie dargestellt hat.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

Diese Abfrage lieferte `LC08_L2SP_046027_20230731_02_T1` bei der Überprüfung am 11. Dezember 2026
zurück. Die Reihenfolge und der Inhalt des Catalog können sich ändern. Notiere das tatsächlich erhaltene Element,
anstatt diese ID zu erzwingen. Die Abdeckung einer Szene kann über den angeforderten Begrenzungsrahmen hinausreichen.
Metadaten beschreiben eine Beobachtung, aber keine umweltbezogene
Schlussfolgerung.

Öffne den zurückgegebenen HTTPS-Vorschaulink, um die einzelne Szene anzusehen, ohne ihre Rasterbänder in voller Auflösung herunterzuladen.
Das 1,24 MB große PNG des Beispiels wurde während der Überprüfung abgerufen und
visuell geprüft: Es zeigt Wasser, bebaute Gebiete, Vegetation,
Berge und vereinzelte helle Wolken/sowie Schnee. Diese Beobachtungen belegen weder
eine Änderung der Landnutzung noch einen Klimatrend. Notiere die ausgewählten roten/grünen/und blauen Bänder sowie die
Farbeinstellungen im zurückgegebenen Link. Die Überprüfung der interaktiven Darstellung im Explorer ist eine
separate Prüfung.

### Offline-Alternative

Falls der Dienst, der Browser oder das Netzwerk nicht verfügbar ist, verwende diese beigefügte historische
Explorer-Abbildung. Kennzeichne sie als **historische Abbildung, nicht als Ergebnis einer neuen Abfrage.**.
Beschreibe nur Sichtbares; kennzeichne unbekannte Angaben zur Sammlung, zum/Datum/und zu den Bändern als
unbekannt und erkläre, was du überprüfen müsstest. Du kannst dieselben fünf
Fragen beantworten, darfst aber weder eine neue Umweltmessung noch eine Überprüfung der aktuellen Benutzeroberfläche
behaupten.

![Historische Benutzeroberfläche des Planetary Computer Explorers für die Offline-Kritik](../../../../translated_images/de/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Deine Aufgabe

Beantworte alle fünf Fragen:

1. Über welche Merkmale, Einheiten sowie räumliche und/zeitliche Abdeckung verfügt der Datensatz?
2. Welche Beobachtungen stützt die Visualisierung, und was bleibt eine Hypothese?
3. Wie könnten diese Beobachtungen einer Nachhaltigkeitsfrage dienen?
4. Welche Einschränkungen ergeben sich durch Auflösung, Wolken, Stichproben, Datumsbereich oder Darstellung?
5. Welche alternative Visualisierung wäre hilfreich, und welche zusätzlichen Daten wären dafür erforderlich?

## Optionale Erweiterung

Verwende das dokumentierte Beispielnotebook der Sammlung auf **deinem lokalen Rechner,** um
eine kleine Teilmenge zu erkunden und die alternative Visualisierung zu erstellen. Lies zuerst die Anforderungen an
Abhängigkeiten, Downloadgröße und Lizenzierung. Signierte Asset-URLs
laufen möglicherweise ab; verwende den dokumentierten Signierungsablauf des Planetary Computer, statt
Tokens zu veröffentlichen. Cloud-Verarbeitung ist weder erforderlich noch durch
diese Aufgabe genehmigt.

## Bewertungsraster

| Hervorragend | Ausreichend | Verbesserungsbedarf |
| --- | --- | --- |
| Beantwortet alle fünf Fragen; dokumentiert reproduzierbare Abfrage- und/Darstellungsentscheidungen oder kennzeichnet die Offline-Alternative eindeutig; nennt Lizenz und/Anbieter; unterscheidet Beobachtungen, Unsicherheit und Nachhaltigkeitshypothesen; bietet eine Textalternative. | Beantwortet alle fünf Fragen mit einer Quelle und einigen Einschränkungen, aber die Reproduzierbarkeit oder Interpretation bedarf weiterer Details. | Lässt Fragen oder Quellenangaben aus, stellt das historische Bild als aktuellen Beleg dar oder zieht Schlussfolgerungen, die durch die Visualisierung nicht gestützt werden. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->