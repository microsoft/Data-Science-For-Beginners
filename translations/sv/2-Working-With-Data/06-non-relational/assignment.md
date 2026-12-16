# Läskedrycksvinster

## Instruktioner

Kalkylarket för [Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) saknar vissa beräkningar. Öppna först en separat kopia i Excel eller LibreOffice Calc. Grundläggande subtraktion och `AVERAGE` stöds i båda, även om formateringen kan skilja sig. Låt makron vara inaktiverade; den här övningen behöver inga.

Din uppgift är att:

1. Beräkna bruttovinsterna för räkenskapsåren '15, '16, '17 och '18
    - Bruttovinst = nettoomsättning från den löpande verksamheten - kostnad för sålda varor
1. Beräkna genomsnittet av alla bruttovinster. Försök göra det med en funktion.
    - Genomsnitt = summan av bruttovinsterna dividerad med antalet räkenskapsår (10)
    - Dokumentation om funktionen [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Källdata har tillhandahållits av Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Bedömningsmatris

Utmärkt | Tillräckligt | Behöver förbättras
--- | --- | -- |
Alla fyra saknade vinster beräknas med formler, tioårsgenomsnittet hänvisar till tio numeriska vinstvärden och ett resultat kontrolleras oberoende | Korrekt vinst och genomsnitt, men formler eller en oberoende kontroll saknas | Saknade år, felaktig subtraktion eller genomsnitt beräknat över fel intervall |

## Referensmetod

För varje kolumn för räkenskapsår anger du `=<revenue cell>-<cost cell>` i raden Bruttovinst och fyller sedan åt höger för de fyra saknade åren. Använd `=AVERAGE(<ten gross-profit cells>)` för sammanfattningen och kontrollera att intervallet innehåller tio tal i stället för etiketter eller tomma celler. Markera en ifylld cell för att verifiera att referenserna pekar på **samma år**. `SUM` av dessa tio vinster dividerat med 10 ska motsvara `AVERAGE`.

I den medföljande arbetsboken anger du `=I4-I5` i `I6` och fyller i ända till `L6`. Förväntade vinster (miljoner USD) är **26,812**, **25,398**, **22,155**, och **20,086**. I `C8`, `=AVERAGE(C6:L6)` ger **25,061.2 miljoner USD**. Kontrollera `=SUM(C6:L6)/10` detta oberoende. Dessa värden gäller räkenskapsåren 2009–2018, inte företagets aktuella finanser.

Spara en separat ifylld arbetsbok och lämna in de fyra vinsterna, tioårsgenomsnittet, formelreferenserna samt en skärmbild eller en tillgänglig textexport. Att ZIP-arkivet öppnas utan problem bekräftar inte att formlerna har räknats om.

För att kunna upprepa underhållskontroller kör du `python 2-Working-With-Data/tests/validate_spreadsheets.py` från arkivets rotkatalog med LibreOffice Calc och Poppler (`pdftotext` och `pdftoppm`) installerade. Det slutför och räknar om tillfälliga kopior, ändrar ett intäktsvärde för att kontrollera att beroende resultat uppdateras och verifierar separat diagramexemplet i lektion 16. Rapporter och renderade artefakter sparas under `2-Working-With-Data/tests/artifacts/spreadsheets-*`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->