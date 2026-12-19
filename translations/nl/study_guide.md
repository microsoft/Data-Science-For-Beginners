# Studiegids: bouw vertrouwen op met data

Welkom! Je hoeft niet het hele vakgebied datawetenschap te begrijpen voordat
je begint. Begin met een vraag die je belangrijk vindt, werk één klein voorbeeld uit
en gebruik wat je leert om een betere vraag te stellen.

Deze gids helpt je bij het doorlopen van het [curriculum van 20 lessen](README.md#lessons).
Het is een aanvulling op de lessen, geen vervanging van de uitleg,
datasets, quizzen of opdrachten. Maak tijdens het werken je eigen aantekeningen.

## Inleiding

Datawetenschap gebruikt waarnemingen om vragen te onderzoeken. Zo kan een lijst
met dagelijkse temperaturen je helpen een week te beschrijven, maar niet elke
reden verklaren waarom het weer veranderde. Leren onderscheiden wat data laat zien en wat
je er niet mee kunt vaststellen, is net zo belangrijk als leren programmeren.

Je gaat van vragen en verantwoord datagebruik naar voorbereiding, grafieken
en communicatie. In latere lessen maak je kennis met clouddiensten en machine-
learning, waarbij een programma patronen leert uit voorbeelden. Doe eerst de lokale
activiteiten; je hebt geen Azure-account nodig om te beginnen.

## Leerdoelen

Het doel is je keuzes uit te leggen, niet alleen een resultaat na te maken. Een bruikbaar
resultaat bevat de vraag, de gebruikte data, de stappen die je hebt gezet en de beperkingen
van je conclusie.

Gebruik de volgende doelen om je voortgang te controleren. Voelt iets nog onbekend,
ga dan terug naar de les en probeer een kleiner voorbeeld voordat je verdergaat.

- **Stel een bruikbare vraag**: Bepaal wat je wilt leren en of de
  beschikbare waarnemingen kunnen helpen die vraag te beantwoorden.
- **Werk verantwoord met data**: Controleer toestemming, privacy en mogelijke vertekening,
  dat wil zeggen een systematische vervorming in de data of in de manier waarop je die interpreteert.
- **Bereid waarnemingen voor en verken ze**: Zoek ontbrekende waarden, vergelijk groepen en
  kies berekeningen die bij de vraag passen.
- **Leg een resultaat duidelijk uit**: Kies een geschikte grafiek, beschrijf de eenheden
  en beweer niet dat een verband oorzaak en gevolg bewijst.
- **Zorg dat je werk reproduceerbaar is**: Leg genoeg informatie vast zodat iemand anders
  je stappen met dezelfde data en software kan herhalen.

## Essentiële voorkennis

Begin met de [installatiehandleiding](INSTALLATION.md), en voer daarna een van de
[inleidende voorbeelden](examples/README.md)uit. Deze kleine programma's geven je de
gelegenheid je configuratie te controleren voordat je een langer notebook opent.

Een notebook combineert uitleg met uitvoerbare codecellen. De *kernel* is
het proces dat de code uitvoert en waarden tussen cellen onthoudt. Door
de kernel opnieuw te starten en de cellen op volgorde uit te voeren, kun je ontdekken welke stappen per ongeluk
afhankelijk zijn van een eerder experiment.

- **Basisbeginselen van Python**: Oefen met het opslaan van waarden, het gebruiken van een lijst met items en het aanroepen van
  een functie: een bewerking met een naam die invoer kan accepteren en een
  resultaat kan teruggeven. Les 07 bouwt op deze ideeën voort en leert niet heel Python.
- **Een aparte omgeving**: Gebruik de gedocumenteerde Python-omgeving van de cursus,
  een verzameling pakketten die gescheiden wordt gehouden van je andere projecten. Volg de
  ondersteunde versies en de beveiligingsopmerking in de installatiehandleiding, in plaats van
  zomaar versies te installeren die toevallig beschikbaar zijn.
- **Een plek voor je werk**: Bewaar je aantekeningen en kopieën van oefeningen gescheiden van
  referentieoplossingen. Neem geen inloggegevens, privégegevens of gegenereerde
  uitvoer op wanneer je een fork deelt.

## Plan je route

De cursus stelt tien weken voor, met twee lessen per week. Zie dit als
een hulpmiddel bij het plannen, niet als een deadline: statistiek of een nieuwe programmeertool kan
een extra studiesessie waard zijn.

De tabel geeft je voor elke fase een klein doel om naartoe te werken. Voltooi ook de
eigen activiteiten van de les; deze korte controlepunten vervangen de
opdracht of beoordelingsrichtlijnen niet.

| Week | Lessen | Een nuttig controlepunt |
| --- | --- | --- |
| 1 | [01: Datawetenschap definiëren](1-Introduction/01-defining-data-science/README.md) en [02: Ethiek](1-Introduction/02-ethics/README.md) | Formuleer een vraag en bepaal wie gevolgen kan ondervinden van het gebruik van de data. |
| 2 | [03: Data definiëren](1-Introduction/03-defining-data/README.md) en [04: Statistiek en waarschijnlijkheid](1-Introduction/04-stats-and-probability/README.md) | Beschrijf de soorten waarden in een dataset en leg één samenvattende maat uit zonder een oorzakelijk verband te claimen. |
| 3 | [05: Relationele data](2-Working-With-Data/05-relational-databases/README.md) en [06: Niet-relationele data](2-Working-With-Data/06-non-relational/README.md) | Leg uit wanneer gekoppelde tabellen of documentachtige gegevens bij een vraag passen. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) en [08: Voorbereiding](2-Working-With-Data/08-data-preparation/README.md) | Laad een tabel, bekijk ontbrekende waarden en leg een opschoningsbeslissing uit. |
| 5 | [09: Hoeveelheden](3-Data-Visualization/09-visualization-quantities/README.md) en [10: Verdelingen](3-Data-Visualization/10-visualization-distributions/README.md) | Vergelijk groepen en laat zien hoe metingen verspreid zijn. |
| 6 | [11: Verhoudingen](3-Data-Visualization/11-visualization-proportions/README.md) en [12: Verbanden](3-Data-Visualization/12-visualization-relationships/README.md) | Label een vergelijking van delen van een geheel en leg uit waarom correlatie geen bewijs is voor causaliteit. |
| 7 | [13: Betekenisvolle visualisaties](3-Data-Visualization/13-meaningful-visualizations/README.md) en [14: De levenscyclus van datawetenschap](4-Data-Science-Lifecycle/14-Introduction/README.md) | Kies een grafiek voor een doelgroep en leg vast waar de data vandaan komt. |
| 8 | [15: Analyse](4-Data-Science-Lifecycle/15-analyzing/README.md) en [16: Communicatie](4-Data-Science-Lifecycle/16-communication/README.md) | Presenteer één bevinding met het ondersteunende bewijs en de beperkingen ervan. |
| 9 | [17: Cloudconcepten](5-Data-Science-In-Cloud/17-Introduction/README.md) en [18: Machinelearning met weinig code](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Leg uit wanneer cloudresources nuttig zijn en benoem de vereiste machtigingen, kosten en opruimwerkzaamheden. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) en [20: Voorbeelden uit de praktijk](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Onderscheid training (het leren van patronen) van inferentie (voorspellingen doen met een getraind model), en beoordeel een claim uit de praktijk. |

Als alternatieve taal voor het maken van grafieken behandelt het
[R-traject voor visualisatie](3-Data-Visualization/R/README.md) de lessen 09-12.
Volg de eigen installatie-instructies; een werkende Python-omgeving installeert R niet.

## Ontwikkel een lesroutine

Je hebt nu een route door de cursus. Een herhaalbare routine maakt het makkelijker
om te bepalen of een moeilijkheid komt door een nieuw idee, de data of je configuratie.

Probeer voor elke les dezelfde volgorde. Quizzen zijn een kans om op te merken
wat je nog eens moet bekijken, geen reden om je te haasten of je tempo met
dat van iemand anders te vergelijken.

1. **Maak de quiz voorafgaand aan de les** en noteer onbekende termen.
2. **Lees de les in kleine gedeelten**, en leg elk nieuw idee in je eigen
   woorden uit voordat je de code kopieert.
3. **Voer het voorbeeld uit in de gedocumenteerde omgeving en werkmap**.
   De werkmap is de map die wordt gebruikt om relatieve bestandspaden op te lossen.
4. **Verander één invoer en voorspel het resultaat**. Vergelijk je voorspelling met
   wat er daadwerkelijk gebeurt en probeer daarna de opdracht voordat je de oplossing opent.
5. **Maak de quiz na de les en schrijf een korte terugblik**: wat goed ging,
   wat je verraste en wat je opnieuw wilt bekijken.

Een onafgemaakte oefencel is soms opzettelijk. Gebruik de
instructies en de [validatiehandleiding](VALIDATION.md) van de les om onderscheid te maken tussen een
TODO voor cursisten en een referentievoorbeeld dat zonder wijzigingen moet werken.

## Oefen met een kleine berekening

Probeer een berekening die je met de hand kunt controleren voordat je met een grotere dataset werkt.
De drie vogelgewichten hieronder zijn **verzonnen oefenwaarden in gram**, en geen
waarnemingen uit de vogeldataset van de cursus of een steekproef uit een echte populatie.

Voer elk voorbeeld uit in een eigen Python-cel. Elk blok bevat de benodigde
invoer, dus je kunt het ook afzonderlijk uitvoeren. We tellen eerst de waarnemingen,
berekenen daarna het gemiddelde en maken de berekening ten slotte herbruikbaar.

### Stap 1: tel de waarnemingen

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

De vierkante haken maken een *lijst*, een geordende verzameling waarden.
`len` telt de items en `print` toont het resultaat: `3`. Zie dit als
controleren hoeveel metingen er op een registratieformulier staan voordat je ze samenvat.

### Stap 2: bereken het gemiddelde

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Het *gemiddelde* is de som van de metingen gedeeld door het aantal metingen.
Hier is `20 + 35 + 45` gelijk aan `100`, en `100 / 3` is ongeveer `33.3` gram.
Je kunt je ook voorstellen dat de totale massa gelijk wordt verdeeld over drie waarnemingen.

Het programma toont `Mean mass: 33.3 g`. De `f` voor de aanhalingstekens
zorgt ervoor dat een waarde tussen accolades in de tekst verschijnt; `:.1f` toont één decimaal
achter de komma. Afronding bij weergave verandert de opgeslagen berekening niet.

### Stap 3: hergebruik de berekening

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` definieert een functie, en `masses` geeft een naam aan de lijst die wordt meegegeven wanneer de functie
wordt aangeroepen. `return` geeft het berekende gemiddelde terug aan de aanroeper. Het resultaat is
nog steeds `Mean mass: 33.3 g`, maar je kunt dezelfde bewerking nu opnieuw gebruiken met een andere
lijst met numerieke metingen in gram.

`if not masses` controleert of de lijst leeg is. In dat geval
`raise ValueError(...)` stopt de functie met een duidelijke melding in plaats van door nul te delen.
Een lege lijst betekent niet dat het gemiddelde nul is; er kan geen gemiddelde worden berekend
op basis van de opgegeven waarnemingen.

## Alles samenbrengen

Het kleine voorbeeld volgt hetzelfde patroon als een grotere analyse: stel een
vraag, bekijk de waarnemingen, voer een geschikte berekening uit en leg uit
wat het resultaat betekent. Een grafiek of een getraind model voegt hulpmiddelen toe aan dit proces;
het neemt de noodzaak van een goed oordeel niet weg.

Gebruik deze cyclus om de cursusonderdelen met elkaar te verbinden. Toestemming, privacy en mogelijke
vertekening spelen gedurende de hele cyclus een rol, en een onverwacht resultaat kan je terugbrengen naar je
oorspronkelijke vraag.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Het diagram gebruikt Mermaid, een op tekst gebaseerd diagramformaat dat door GitHub wordt ondersteund.
Als je viewer de broncode toont in plaats van een afbeelding, lees de stappen dan als volgt:
vraag, data, voorbereiding, analyse, communicatie en daarna een nieuwe vraag.

## Begeleide oefening

Je hebt waarnemingen geteld en een gemiddelde berekend. Verander nu de invoer
om te zien welke delen van het resultaat afhangen van de data en welke van de
volgorde.

Doe voor elke wijziging een voorspelling en voer daarna het derde voorbeeld opnieuw uit.
Bewaar de oorspronkelijke waarden in je aantekeningen, zodat je resultaten kunt vergelijken
in plaats van ze uit je hoofd te moeten herinneren.

1. Voeg `100` toe aan de oefenlijst. Voorspel of het gemiddelde stijgt of daalt.
2. Zet de oorspronkelijke waarden terug en rangschik ze opnieuw als `[45, 20, 35]`. Voorspel
   of de volgorde veranderen invloed heeft op het gemiddelde.
3. Probeer `mean_mass([])` nadat je de functie hebt gedefinieerd. Lees de foutmelding
   en leg uit waarom nul teruggeven misleidend zou zijn.
4. Schrijf twee zinnen: één waarin je het berekende gemiddelde beschrijft en één
   waarin je uitlegt waarom deze verzonnen waarnemingen niet voor alle vogels kunnen gelden.

Probeer voor een volgende stap met echte cursusdata de
[voorbeelden voor laden en analyseren](examples/README.md). Controleer de gegevensbron,
kolombeschrijvingen en eenheden voordat je een waarde interpreteert.

## Uitleg van de oplossingen

Vergelijk je redenering met deze uitleg nadat je de oefening hebt geprobeerd.
Een onverwacht resultaat is nuttig bewijs: controleer de invoerwaarden en de
bewerking voordat je aanneemt dat je een ingewikkeldere methode nodig hebt.

Dezelfde functie verwerkt de eerste twee wijzigingen omdat deze een lijst als
invoer accepteert. De derde wijziging test bewust de controle op lege invoer; die
fout is verwacht en betekent niet dat je installatie kapot is.

- **Een grotere waarneming toevoegen**: Het totaal wordt `200` en het aantal
  wordt `4`, dus het gemiddelde is `50.0 g`. Een grotere waarde kan een gemiddelde
  aanzienlijk verschuiven; daarom is het ook belangrijk de verdeling te bekijken.
- **De volgorde veranderen**: Het totaal en het aantal blijven `100` en `3`, dus het
  weergegeven gemiddelde blijft `33.3 g`.
- **Alle waarnemingen verwijderen**: De functie veroorzaakt een `ValueError` met
  `Provide at least one mass in grams.` Verzamel of geef geldige waarnemingen op
  voordat je een gemiddelde berekent.
- **De beperking uitleggen**: Je zou kunnen schrijven: "Het gemiddelde van deze drie oefen-
  waarden is ongeveer 33,3 g. Ze zijn voor deze oefening verzonnen en stellen dus niet
  het gemiddelde gewicht van een vogelpopulatie vast."

## Kennistoets

Neem even de tijd om deze ideeën uit te leggen zonder naar de code te kijken. Een
uitleg in gewone taal kunnen geven, is een nuttige manier om te controleren of de berekening
voor jou logisch is.

Is een antwoord onduidelijk, ga dan terug naar het kleine voorbeeld in plaats van meer
hulpmiddelen toe te voegen. Je kunt je redenering hieronder vergelijken met de voorgestelde antwoorden.

1. Waarom mag een lege lijst geen gemiddelde van nul opleveren?
2. Als twee metingen de neiging hebben samen te stijgen, bewijst dat dan dat de ene
   de verandering van de andere veroorzaakt?

<details>
<summary>Vergelijk je redenering</summary>

Een lege lijst bevat geen waarnemingen. Nul is een mogelijke gemeten uitkomst,
geen vervanging voor ontbrekend bewijs.

Nee. Een verband kan het gevolg zijn van andere invloeden, de manier waarop waarnemingen zijn
geselecteerd of toeval. Om causaliteit vast te stellen, is aanvullend bewijs en
een passend onderzoeksontwerp nodig.

</details>

## Vier je vooruitgang en kies een volgende stap

Je hebt een studieroute, een herhaalbare lesroutine en een kleine berekening
die je kunt uitleggen en aanpassen. Blijf die gewoonten aanhouden wanneer de datasets groter worden:
inspecteer de invoer, controleer de bewerking en geef de beperkingen van het resultaat aan.

Ga verder met de volgende les in het curriculum voordat je een ander platform toevoegt.
Cloudactiviteiten vereisen eigen machtigingen en opschoning, en een geslaagde
lokale of geautomatiseerde controle bewijst niet dat elke gehoste service
beschikbaar is voor je account.

- **Verdiep je in klassieke machine learning**: Ga verder met
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  als je meer wilt oefenen met het kiezen en evalueren van modellen.
- **Verken bredere AI-concepten**: Gebruik
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) om
  benaderingen te bestuderen die verder gaan dan deze cursus datawetenschap.
- **Verken generatieve AI afzonderlijk**: Gebruik
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  voor systemen die content genereren. Deze optionele uitbreiding vervangt niet
  het klassieke Azure Machine Learning-traject van de cursus.

Als een stap niet werkt, raadpleeg dan [probleemoplossing](TROUBLESHOOTING.md) en
[ondersteuning](SUPPORT.md), of stel je vraag in het
[specifieke Discord-kanaal](https://aka.ms/foundry/discord).
Vermeld bij je hulpvraag de les, opdracht,
softwareversies en foutmelding, maar verwijder inloggegevens en persoonsgegevens.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->