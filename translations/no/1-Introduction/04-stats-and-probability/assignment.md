# Liten diabetesstudie

I denne oppgaven skal vi arbeide med et lite datasett med diabetespasienter hentet fra [her](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instruksjoner

* Åpne [oppgavenotatboken](assignment.ipynb) i et Jupyter Notebook-miljø
* Fullfør alle oppgavene i notatboken, nemlig:
   * [ ] Beregn gjennomsnitt og varians for alle verdiene
   * [ ] Lag boksplott for BMI, BP og Y etter den registrerte SEX-kategorien; ikke utled kjønnsidentitet fra denne koden
   * [ ] Hvordan er fordelingen til variablene Age, Sex, BMI og Y?
   * [ ] Test korrelasjonen mellom ulike variabler og sykdomsutvikling (Y)
   * [ ] Bruk en tosidig Welch-test for å sammenligne gjennomsnittlig Y på tvers av de to registrerte SEX-kategoriene; oppgi teststatistikken, p-verdien og begrensningene

Kjør fra denne leksjonskatalogen ved hjelp av rot-Python-miljøet. Det medfølgende datasettet har **442 rader og 11 kolonner**. Y er et kvantitativt mål på sykdomsutvikling etter ett år. SEX er kategorisk til tross for den numeriske kodingen, så det aritmetiske gjennomsnittet er ikke en meningsfull fysisk størrelse. S5 er logaritmen av serumtriglyserider, og S6 er blodsukker.

## Referanseutfall

Den [løsningsnotatboken](solution/assignment.ipynb) kjører fra sin `solution` katalog. BMI og S5 har de sterkeste positive korrelasjonene med Y blant egenskapene. Welch-testen gir omtrent `p = 0.3674`: ved en forhåndsvalgt terskel på 0,05 er dette ikke tilstrekkelig dokumentasjon på forskjellig gjennomsnittlig Y, men det beviser ikke at gjennomsnittene er like og sier ikke noe om årsakssammenhenger. Histogrammer alene beviser ikke at dataene følger en bestemt fordelingsfamilie. Denne historiske observasjonsoppgaven er ikke medisinsk rådgivning.
   
## Vurderingskriterier

Fremragende | Tilfredsstillende | Må forbedres
--- | --- | -- |
Alle påkrevde oppgaver er fullført, illustrert grafisk og forklart | De fleste oppgavene er fullført, men forklaringer eller lærdommer fra grafer og/eller beregnede verdier mangler | Bare grunnleggende oppgaver, som beregning av gjennomsnitt/varians og enkle diagrammer er fullført; det trekkes ingen konklusjoner fra dataene

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->