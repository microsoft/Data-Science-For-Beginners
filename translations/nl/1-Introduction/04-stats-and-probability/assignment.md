# Kleine diabetesstudie

In deze opdracht werken we met een kleine dataset van diabetespatiënten die afkomstig is van [hier](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | LEEFTIJD | GESLACHT | BMI | BLOEDDRUK | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instructies

* Open het [opdrachtennotebook](assignment.ipynb) in een Jupyter-notebookomgeving
* Voltooi alle taken in het notebook, namelijk:
   * [ ] Bereken de gemiddelden en varianties van alle waarden
   * [ ] Maak boxplots van BMI, BP en Y per geregistreerde SEX-categorie; leid geen genderidentiteit af uit deze code
   * [ ] Wat is de verdeling van de variabelen Age, Sex, BMI en Y?
   * [ ] Test de correlatie tussen verschillende variabelen en de ziekteprogressie (Y)
   * [ ] Gebruik een tweezijdige Welch-toets om de gemiddelde Y-waarde van de twee geregistreerde SEX-categorieën te vergelijken; rapporteer de toetsingsgrootheid, p-waarde en beperkingen

Voer dit uit vanuit de map van deze les met de Python-omgeving op hoofdniveau. De meegeleverde dataset bevat **442 rijen en 11 kolommen**. Y is een kwantitatieve maat voor ziekteprogressie na één jaar. SEX is categorisch, ondanks de numerieke codering, dus het rekenkundige gemiddelde ervan is geen betekenisvolle fysieke grootheid. S5 is het logaritme van serumtriglyceriden en S6 is de bloedsuikerspiegel.

## Uitkomst als referentie

Het [oplossingsnotebook](solution/assignment.ipynb) wordt uitgevoerd vanuit de `solution` map. BMI en S5 hebben van de kenmerken de sterkste positieve correlaties met Y. De Welch-toets geeft ongeveer `p = 0.3674`: bij een vooraf gekozen drempel van 0,05 is dit onvoldoende bewijs voor een verschil in gemiddelde Y; het bewijst niet dat de gemiddelden gelijk zijn en levert geen bewijs voor causaliteit. Histogrammen bewijzen op zichzelf geen specifieke verdelingsfamilie. Deze historische observationele oefening is geen medisch advies.
   
## Beoordelingsrubriek

Uitstekend | Voldoende | Verbetering nodig
--- | --- | -- |
Alle vereiste taken zijn voltooid, grafisch geïllustreerd en toegelicht | De meeste taken zijn voltooid; toelichtingen of conclusies uit grafieken en/of verkregen waarden ontbreken | Alleen basistaken, zoals het berekenen van het gemiddelde,/de variantie en het maken van basisgrafieken zijn voltooid; er worden geen conclusies uit de gegevens getrokken

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->