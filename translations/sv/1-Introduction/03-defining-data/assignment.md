# Klassificera dataset

## Instruktioner

Följ anvisningarna i den här uppgiften för att identifiera och klassificera data med en av varje av följande datatyper:

**Strukturtyper**: Strukturerad, halvstrukturerad eller ostrukturerad

**Värdetyper**: Kvalitativ eller kvantitativ 

**Källtyper**: Primär eller sekundär

Ange vems perspektiv du använder och vilka fält du klassificerar. Ge en mening som motivering till varje val; blandade fält och välgrundade alternativ är välkomna. Enbart filändelsen avgör inte svaret.

1. Ett företag har förvärvats och har nu ett moderbolag. Dataforskarna har fått ett kalkylblad med kundernas telefonnummer från moderbolaget. 

Strukturtyp:

Värdetyp: 

Källtyp: 

---

2. En smartklocka har samlat in pulsdata från sin bärare, och rådata finns i JSON-format.

Strukturtyp:

Värdetyp: 

Källtyp: 

---

3. En arbetsplatsenkät om medarbetarnas arbetsmoral som lagras i en CSV-fil. 

Strukturtyp:

Värdetyp: 

Källtyp: 

---

4. Astrofysiker använder en databas över galaxer som har samlats in av en rymdsond. Data innehåller antalet planeter i varje galax.

Strukturtyp:

Värdetyp: 

Källtyp: 

---

5. En privatekonomiapp använder API:er för att ansluta till en användares finansiella konton för att beräkna användarens nettoförmögenhet. Användaren kan se alla sina transaktioner i rader och kolumner, i ett format som liknar ett kalkylblad.

Strukturtyp:

Värdetyp: 

Källtyp: 

## Bedömningsmatris

Utmärkt | Tillräckligt | Behöver förbättras
--- | --- | -- |
Klassificerar alla fem scenarier, förklarar fälttyper och undersökarens perspektiv samt motiverar tvetydigheter | Ger välgrundade klassificeringar och motiveringar för minst tre scenarier | Ger omotiverade etiketter eller behandlar färre än tre scenarier |

## Resonemang som referens

1. **Kundernas telefonnummer**: strukturerat kalkylblad; kvalitativa identifierare; sekundärdata för de mottagande analytikerna. Aritmetik på telefonnummer är inte meningsfull.
2. **Mätvärden från klockan**: halvstrukturerad JSON (eller strukturerad om ett fast schema tillämpas); kvantitativ puls samt tidsstämplar; primärdata för en bärare som samlar in mätvärden för den här studien, sekundärdata för en forskare som återanvänder dem.
3. **Arbetsmoralenkäten**: strukturerad CSV; ordinala kategorier för betygsskalor och kvalitativ fritext. Poäng kräver en välgrundad analys i stället för att man antar att avstånden mellan kategorierna är lika stora. Primärdata för teamet som genomför enkäten; sekundärdata när den återanvänds.
4. **Galaxdatabasen**: strukturerad tabell; kvantitativa antal samt kategoriska galaxidentifierare; primärdata för den insamlande expeditionens studie, sekundärdata för andra analytiker. Om mätningarna faktiskt ger stöd för de angivna planetantalen är en separat fråga om datakvalitet.
5. **Ekonomiappen**: strukturerad transaktionstabell med kvantitativa belopp, kvalitativa kontoidentifierare och tidsangivelser i form av datum. Vanligtvis sekundärdata för appens analys eftersom banken samlade in transaktionerna.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->