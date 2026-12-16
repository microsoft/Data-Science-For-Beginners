# Planera och utvärdera ett lågkodsexperiment med klassificering

## Instruktioner

Använd lektionsdatauppsättningen eller föreslå en licensierad, icke-privat tabulär datauppsättning.
Beskriv målvariabeln, tidpunkten för prediktionen, källan/och licensen, kolumntyperna och risken för dataläckage
riskerna. Förbered separata träningsdata och slutliga testdata och motivera ett utvärderingsmått
och en enkel baslinje.

Konfigurera (eller dokumentera, om du saknar åtkomst,) ett avgränsat AutoML-jobb i Azure ML Studio:
versionshanterade data, minst noll/och högst en träningsnod, ett samtidigt försök och
uttryckliga gränser för/tid och antal försök. Livekörning kräver en godkänd arbetsyta, roller,
kvot och budget. Anteckna faktiska ID:n för data,/modell,/miljö/och jobb samt mätvärden endast
om du körde jobbet; markera annars de stegen som **blockerade**.

En hanterad HTTPS-distribution är valfri och har en separat budget. Om du genomför den,
kontrollera formen på det autentiserade anropets/svar och hanteringen av felaktigt formaterade indata, utvärdera
det slutliga holdout-datasetet utan att justera om modellen och verifiera att resurserna har rensats upp med rätt avgränsning. Förklara varför
modellen inte är ett kliniskt verktyg. Påstå inte att en viss algoritm eller etikett är
garanterad.

## Bedömningsmatris

| Kriterium | Utmärkt | Tillräckligt | Behöver förbättras |
| --- | --- | --- | --- |
| Datakontrakt | Anger licens/och källa, kontrollerar schema och versioner, förklarar tidpunkten för prediktionen och utesluten dataläckage. | Definierar målvariabeln och kontrollerar de flesta kolumnerna. | Saknar information om ursprung eller inkluderar framtida/målläckage. |
| Experiment | Reproducerbara, avgränsade inställningar, motiverad validering,/holdout och baslinje; dokumenterar livekörningens belägg eller uttryckliga hinder. | Beskriver de viktigaste inställningarna men missar vissa begränsningar eller belägg. | Använder okontrollerade standardinställningar eller hittar på att körningen lyckades. |
| Tolkning | Förklarar mått, obalans, osäkerhet och icke-kausala förklaringar. | Redovisar resultat med en begränsning. | Behandlar vinnaren på en resultattavla som bevis på säkerhet i verkligheten. |
| Drift | Valfri driftsättning är godkänd; upprensning med rätt avgränsning och kvarvarande kostnader dokumenteras, eller planeras ärligt men genomförs inte. | Inkluderar upprensning men förbiser vissa resurser. | Lämnar körande resurser utan redovisning eller föreslår omfattande borttagning. |

## Valfritt fördjupat lärande

Läs Microsofts [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
för att jämföra innehållsgenerering med att förutsäga ett klassificeringsmål i tabulär data.
Detta separata ämne betygsätts inte här och kräver ingen ytterligare driftsättning;
håll den här uppgiften inriktad på klassiska Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->