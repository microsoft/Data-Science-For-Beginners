# Ett reproducerbart Azure ML SDK v2-experiment

## Instruktioner

Använd lektionens data om hjärtsvikt eller föreslå en annan licensierad tabellbaserad
klassificeringsdatamängd med ett uttryckligt mål och en angiven prediktionstid. Använd inte
privata patientjournaler. Förbered en dataordlista, källans/licens/kontrollsumma,
tränings/testuppdelning och en motivering till att utesluta dataläckage.

Kör de lokala schema-/och nyttolasttesterna och skapa ett AutoML-jobb med SDK v2 och
uttryckliga dataversioner, valideringsmått och begränsade beräknings-/tidsinställningar.
Förklara hur du skulle jämföra med en enkel baslinje. Håll den slutliga testuppsättningen
utanför modellurvalet.

Kör endast träning och
registrera den valda modellen med godkänd arbetsyta, behörigheter, kvot och budget. Anteckna källans/uppdelningens hashvärden, dataversion, överordnade
och underordnade jobb-ID:n, löst miljöversion, mått och modellversion.
En valfri hanterad HTTPS-distribution kräver separat budgetgodkännande, giltiga
förfrågnings-/och svarskontroller samt dokumentation av avgränsad rensning. Förklara modellens begränsningar;
påstå inte att det är ett kliniskt prediktionssystem eller att etiketterna är garanterade.

Om du saknar åtkomst lämnar du in de lokala beläggen och markerar varje aktivt steg som **blockerat**.
En ärlig offline-inlämning kan uppfylla bedömningskriterierna; den innebär inte att molnet har
godkänts. Jämför ditt arbete med [referensen](solution/notebook.ipynb).

## Bedömningsmatris

| Kriterium | Utmärkt | Tillräckligt | Behöver förbättras |
| --- | --- | --- | --- |
| Data/utvärderingsdesign | Anger licens och kontrollsumma; motiverar egenskaper, prediktionstid, uppdelning, mått och baslinje. | Definierar mål och uppdelning och anger vissa begränsningar. | Läcker målet/framtida information eller saknar proveniens. |
| SDK/reproducerbarhet | Använder SDK v2, uttryckliga versioner och godkända offlinekontroller av schema-/och API:er; dokumenterar aktiv härkomst eller tydligt blockerade steg. | Skapar ett giltigt jobb och dokumenterar de flesta indata. | Använder föråldrade API:er eller påstår att steg som inte körts har godkänts. |
| Tolkning | Förklarar osäkerhet, klassobalans och användning av testdata utan att utlova resultat. | Redovisar resultat med en begränsning. | Tolkar rangordningsmått som klinisk validitet eller orsakssamband. |
| Kostnad/drift | Använder träning med minsta antal instanser satt till noll, begränsad sökning, valfri driftsättning och kvitto på avgränsad rensning (eller en uttrycklig plan för rensning som inte har genomförts). | Beskriver beräkning och rensning men missar kvarstående kostnader. | Lämnar betalda resurser utan redovisning eller föreslår omfattande radering. |

## Valfritt vidare lärande

Microsofts [Generativ AI för nybörjare](https://github.com/microsoft/generative-ai-for-beginners)
erbjuder en separat väg för att bygga appar. Som en olönad läsövning kan du
jämföra dess utvärderingsfrågor med måtten i den här klassificeringsuppgiften och dess
avskilda testuppsättning. Ersätt inte Azure ML SDK v2-arbetsflödet och distribuera inte
ytterligare resurser för den här jämförelsen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->