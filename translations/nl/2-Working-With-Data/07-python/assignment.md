# Opdracht voor gegevensverwerking in Python

In deze opdracht vragen we je verder te werken aan de code die we in onze challenges zijn begonnen te ontwikkelen. De opdracht bestaat uit twee delen:

## COVID-19-verspreidingsmodellering

 - [ ] Breng voor 5 à 6 landen de verhouding tussen gemelde gevallen over vier dagen in de notebook in kaart voor dezelfde datums; duid deze aan als proxy, niet als een gevalideerde Rₜ-schatting
 - [ ] Bekijk hoe het aantal sterfgevallen en herstelde personen samenhangt met het aantal besmette gevallen.
 - [ ] Vergelijk verschoven gevallen/sterftecurven en bespreek vertragingen in de rapportage en afwijkingen. Leg uit waarom geaggregeerde curven niet kunnen bepalen hoe lang een individu ziek is.
 - [ ] Bereken een beschrijvende verhouding tussen gemelde sterfgevallen/gemelde gevallen, met expliciete afhandeling van nulwaarden/ontbrekende waarden. Leg uit waarom dit geen infectiesterftecijfer is en hoe onvolledige detectie van gevallen en follow-up dit beïnvloeden.

## Analyse van COVID-19-artikelen

- [ ] Maak een co-occurrencematrix van verschillende medicijnen en kijk welke medicijnen vaak samen voorkomen (d.w.z. vermeld in één abstract). Je kunt de code voor het maken van een co-occurrencematrix van medicijnen aanpassen.
- [ ] Visualiseer deze matrix met een heatmap.
- [ ] Als extra uitdaging kun je de co-occurrence van medicijnen visualiseren met een [koorddiagram](https://en.wikipedia.org/wiki/Chord_diagram). [Deze bibliotheek](https://pypi.org/project/chord/) kan je helpen een koorddiagram te maken.
- [ ] Als een andere extra uitdaging kun je doseringen van verschillende medicijnen extraheren (zoals **400 mg** in *neem dagelijks 400 mg chloroquine in*) met behulp van reguliere expressies, en een dataframe maken met verschillende doseringen voor verschillende medicijnen. **Let op:**: houd rekening met numerieke waarden die in de tekst dicht bij de naam van het medicijn staan.

## Beoordelingsrubriek

Uitstekend | Voldoende | Verbetering nodig
--- | --- | -- |
Voltooit de vier tijdreeksopdrachten en de co-occurrence van medicijnen/heatmap, vermeldt de herkomst en beperkingen van de invoer en controleert betekenisvolle invarianten | Voltooit ten minste vier kerntaken met leesbare grafieken en enige bespreking van beperkingen | Minder dan vier kerntaken of medische/causale conclusies die niet door deze gegevens worden ondersteund |

Extra uitdagingen zijn optioneel en zijn niet nodig voor de volledige beoordeling. Werk met de standaard synthetische abstracts of een expliciet geïdentificeerde echte CORD-19-release; presenteer synthetische resultaten nooit als biomedische bevindingen.

## Referentiecontroles

Voor medicatie/co-occurrence van medicijnen: maak een binaire aanwezigheidsmatrix `present = df[medications].gt(0).to_numpy(dtype=int)` en bereken `present.T @ present`. Het resultaat is 11 × 11, symmetrisch en niet-negatief, en de diagonaal bevat het aantal abstracts waarin elk medicijn wordt vermeld. Herhaalde vermeldingen in één abstract tellen slechts één keer mee.

Voor COVID-19 moet elke land/datumaggregatie gelijk zijn aan de som van de rijen voor de provincies. Laat vensters met ontbrekende groeiverhoudingen ontbreken wanneer de noemers nul zijn of correcties in de rapportage negatief zijn. Vermeld de exacte datums van de momentopname en maak onderscheid tussen historische gerapporteerde aantallen en de huidige situatie. Een goede uitleg van onzekerheid is belangrijker dan een visueel vloeiende curve.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->