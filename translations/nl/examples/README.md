# Voorbeelden van datawetenschap voor beginners

Welkom in de map met voorbeelden! Deze verzameling eenvoudige, goed becommentarieerde voorbeelden is bedoeld om je op weg te helpen met datawetenschap, zelfs als je een complete beginner bent.

## 📚 Wat je hier vindt

Elk voorbeeld staat op zichzelf en bevat:

- **Duidelijke opmerkingen** waarin elke stap wordt uitgelegd
- **Eenvoudige, leesbare code** die telkens één concept demonstreert
- **Praktijkvoorbeelden** zodat je begrijpt wanneer en waarom je deze technieken gebruikt
- **Verwachte uitvoer** zodat je weet waar je op moet letten

## 🚀 Aan de slag

### Vereisten

Zorg voordat je deze voorbeelden uitvoert dat je het volgende hebt:

- De omgeving uit de [Installatiehandleiding](../INSTALLATION.md): CPython 3.13.5 is de reproduceerbare basisversie voor het lesmateriaal; ook Python 3.12 en onderhouden patches van 3.13 worden ondersteund. Lees de beveiligingswaarschuwing in de handleiding voordat je de oudere, specifieke patchversie kiest.
- Een basiskennis van het uitvoeren van Python-scripts

### Vereiste bibliotheken installeren

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### De voorbeelden uitvoeren

De scripts zoeken meegeleverde datasets op basis van hun eigen bestandslocatie, zodat ze werken vanuit de hoofdmap van de repository en ook vanuit `examples`. Bijvoorbeeld:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Voorbeeld 05 pauzeert nadat de vragen zijn geïntroduceerd. Gebruik `--no-pause` voor een uitvoering zonder toezicht. Voorbeelden 04 en 05 schrijven respectievelijk vier honinggrafieken en twee vogeldiagrammen weg; zonder `--output-dir`worden afbeeldingen opgeslagen in je huidige map. Commit gegenereerde diagrammen niet. Stel op een computer zonder beeldscherm `MPLBACKEND=Agg` in je shell in voordat je het script uitvoert.

Verwachte controlepunten: voorbeeld 01 geeft een gemiddelde van **87.60** en Diana's hoogste score van **95**; voorbeeld 02 laadt **443 rijen en 13 kolommen**; voorbeeld 03 identificeert **ND** met **33,120,000 pond** in 2012. Voorbeeld 05 identificeert de knobbelzwaan als de zwaarste vogel en de Amerikaanse zeearend als de vogel met de grootste spanwijdte in de meegeleverde gegevens. Dit zijn resultaten op basis van historische datasets, geen actuele schattingen van populaties of productie.

Voer `python -m unittest discover -s scripts -p "test_examples.py"` uit vanuit de hoofdmap van de repository om de scripts, werkmappen, omgeleide uitvoer en gegenereerde PNG-bestanden te controleren.

## 📖 Overzicht van de voorbeelden

### 1. Hallo wereld - in de stijl van datawetenschap

**Bestand:** `01_hello_world_data_science.py`

Je eerste datawetenschapsprogramma! Leer hoe je:

- Een eenvoudige dataset laadt
- Basisinformatie over je gegevens weergeeft
- Je eerste datawetenschapsuitvoer afdrukt

Perfect voor absolute beginners die hun eerste datawetenschapsprogramma in actie willen zien.

---

### 2. Gegevens laden en verkennen

**Bestand:** `02_loading_data.py`

Leer de basis van het werken met gegevens:

- Gegevens uit CSV-bestanden lezen
- De eerste paar rijen van je dataset bekijken
- Basisstatistieken over je gegevens opvragen
- Gegevenstypen begrijpen

Dit is vaak de eerste stap in elk datawetenschapsproject!

---

### 3. Eenvoudige data-analyse

**Bestand:** `03_simple_analysis.py`

Voer je eerste data-analyse uit:

- Basisstatistieken berekenen (gemiddelde, mediaan, modus)
- Maximum- en minimumwaarden vinden
- Het aantal voorkomens van waarden tellen
- Gegevens filteren op basis van voorwaarden

Ontdek hoe je eenvoudige vragen over je gegevens kunt beantwoorden.

---

### 4. Basisprincipes van datavisualisatie

**Bestand:** `04_basic_visualization.py`

Maak je eerste visualisaties:

- Een eenvoudig staafdiagram maken
- Een lijngrafiek maken
- Een cirkeldiagram maken
- Je visualisaties opslaan als afbeeldingen

Leer je bevindingen visueel over te brengen!

---

### 5. Werken met echte gegevens

**Bestand:** `05_real_world_example.py`

Breng alles samen in een compleet voorbeeld:

- Echte gegevens uit de repository laden
- Ontbrekende gegevens onderzoeken en geschikte keuzes voor het opschonen toelichten
- Een analyse uitvoeren
- Betekenisvolle visualisaties maken
- Conclusies trekken

Dit voorbeeld laat je een volledige workflow van begin tot eind zien.

---

## 🎯 Deze voorbeelden gebruiken

1. **Begin bij het begin**: De voorbeelden zijn genummerd op moeilijkheidsgraad. Begin met `01_hello_world_data_science.py` en werk ze op volgorde door.

2. **Lees de opmerkingen**: Elk bestand bevat uitgebreide opmerkingen waarin wordt uitgelegd wat de code doet en waarom. Lees ze aandachtig door!

3. **Experimenteer**: Probeer de code aan te passen. Wat gebeurt er als je een waarde verandert? Maak dingen stuk en herstel ze — zo leer je!

4. **Voer de code uit**: Voer elk voorbeeld uit en bekijk de uitvoer. Vergelijk die met wat je verwachtte.

5. **Bouw erop voort**: Probeer een voorbeeld uit te breiden met je eigen ideeën zodra je het begrijpt.

## 💡 Tips voor beginners

- **Neem de tijd**: Neem de tijd om elk voorbeeld te begrijpen voordat je naar het volgende gaat
- **Typ de code zelf**: Kopieer en plak niet zomaar. Door zelf te typen leer en onthoud je de code beter
- **Zoek onbekende concepten op**: Zoek iets wat je niet begrijpt online op of in de hoofdlessen
- **Stel vragen**: Word lid van het [speciale Discord-kanaal](https://aka.ms/foundry/discord) als je hulp nodig hebt
- **Oefen regelmatig**: Probeer elke dag een beetje te programmeren in plaats van één keer per week lange sessies te houden

## 🔗 Volgende stappen

Na het voltooien van deze voorbeelden ben je klaar om:

- De lessen van het hoofdprogramma te doorlopen
- De opdrachten in elke lesmap te maken
- De Jupyter-notebooks te verkennen voor meer diepgaande lessen
- Je eigen datawetenschapsprojecten te maken

## 📚 Aanvullende bronnen

- [Hoofdprogramma](../README.md) - De volledige cursus van 20 lessen
- [Voor docenten](../for-teachers.md) - Dit lesprogramma in je klas gebruiken
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Gratis online leermateriaal
- [Python-documentatie](https://docs.python.org/3/) - De officiële Python-referentie

## 🤝 Bijdragen

Een bug gevonden of een idee voor een nieuw voorbeeld? Bijdragen zijn welkom! Bekijk onze [handleiding voor bijdragen](../CONTRIBUTING.md).

---

**Veel leerplezier! 🎉**

Onthoud: elke expert was ooit een beginner. Neem het stap voor stap en wees niet bang om fouten te maken — die horen bij het leerproces!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->