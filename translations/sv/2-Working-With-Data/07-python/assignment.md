# Uppgift i databehandling med Python

I den här uppgiften ber vi dig vidareutveckla koden som vi har börjat utveckla i våra utmaningar. Uppgiften består av två delar:

## Modellering av spridningen av covid-19

 - [ ] Rita notebookens fyradagarskvot för tillväxten av rapporterade fall för 5–6 länder under matchande datum; märk den som en proxy, inte som en validerad uppskattning av Rₜ
 - [ ] Se hur antalet dödsfall och tillfrisknanden korrelerar med antalet smittade fall.
 - [ ] Jämför förskjutna fallkurvor/dödskurvor och diskutera rapporteringsfördröjningar och avvikelser. Förklara varför aggregerade kurvor inte kan fastställa hur länge en enskild person är sjuk.
 - [ ] Beräkna en beskrivande kvot mellan rapporterade dödsfall/rapporterade fall/med uttrycklig hantering av nollvärden och saknade värden. Förklara varför detta inte är en infektionsdödlighet och hur ofullständig upptäckt av fall och uppföljning påverkar den.

## Analys av covid-19-artiklar

- [ ] Skapa en samförekomstmatris för olika läkemedel och se vilka läkemedel som ofta förekommer tillsammans (dvs. omnämns i samma sammanfattning). Du kan ändra koden för att skapa samförekomstmatriser för läkemedel och diagnoser.
- [ ] Visualisera matrisen med ett värmekartediagram.
- [ ] Som ett extra mål kan du visualisera samförekomsten av läkemedel med hjälp av ett [korddiagram](https://en.wikipedia.org/wiki/Chord_diagram). [Det här biblioteket](https://pypi.org/project/chord/) kan hjälpa dig att rita ett korddiagram.
- [ ] Som ytterligare ett extra mål kan du extrahera doser av olika läkemedel (som **400 mg** i uttrycket *ta 400 mg klorokin dagligen*) med reguljära uttryck och skapa en dataframe som visar olika doser för olika läkemedel. **Obs!**: ta hänsyn till numeriska värden som förekommer nära läkemedlets namn i texten.

## Bedömningsmatris

Utmärkt | Godkänd | Behöver förbättras
--- | --- | -- |
Genomför de fyra tidsserieuppgifterna och värmekartan över läkemedelssamförekomst/redovisar indataursprung och begränsningar samt kontrollerar meningsfulla invarianter | Genomför minst fyra kärnuppgifter med läsbara diagram och redovisar vissa begränsningar | Färre än fyra kärnuppgifter eller medicinska/kausala slutsatser som inte stöds av dessa data |

De extra målen är valfria och behövs inte för full poäng. Arbeta med standardsammanfattningarna som är syntetiska eller med en uttryckligen identifierad verklig CORD-19-version; presentera aldrig syntetiska resultat som biomedicinska fynd.

## Referenskontroller

För läkemedels/samförekomst, skapa en binär närvaromatris `present = df[medications].gt(0).to_numpy(dtype=int)` och beräkna `present.T @ present`. Resultatet är 11 × 11, symmetriskt och icke-negativt, och diagonalen motsvarar antalet sammanfattningar som nämner varje läkemedel. Upprepade omnämnanden i en sammanfattning räknas bara en gång.

För covid måste varje lands/datumaggregat vara lika med summan av dess provinsrader. Låt fönster med saknade tillväxtkvoter förbli saknade när nämnarna är noll eller rapporteringskorrigeringarna är negativa. Ange de faktiska ögonblicksbildsdatumen och skilj historiska rapporterade antal från nuvarande förhållanden. En bra förklaring av osäkerheten är viktigare än en visuellt jämn kurva.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->