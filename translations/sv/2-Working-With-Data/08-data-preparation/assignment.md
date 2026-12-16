# Utvärdera data från ett formulär

En klient har testat ett [litet formulär](../../../../2-Working-With-Data/08-data-preparation/index.html) för att samla in grundläggande uppgifter om sin kundkrets. Klienten har tagit med sina resultat till dig för att du ska validera de insamlade uppgifterna. Du kan öppna `index.html` sidan i webbläsaren och ta en titt på formuläret.

Du har fått en [datauppsättning med CSV-poster](../../../../data/form.csv) som innehåller formulärsvar samt några grundläggande visualiseringar. Klienten påpekade att vissa visualiseringar verkar felaktiga, men är osäker på hur de ska åtgärdas. Du kan utforska den i [uppgiftsanteckningsboken](assignment.ipynb).

## Instruktioner

Använd metoderna i den här lektionen för att rekommendera ändringar av formuläret så att det samlar in korrekta och enhetliga uppgifter. 

## Bedömningsmatris

Utmärkt | Tillräckligt | Behöver förbättras
--- | --- | -- |
Identifierar inkonsekventa delstatsvärden/och problem med månads- och formulärvalidering, föreslår tillgängliga lösningar, bevarar råvärden och förklarar poster som saknas eller är/tvetydiga | Hittar minst två problem och föreslår rimliga lösningar, men saknar belägg eller hantering av tvetydigheter | Behandlar varje avvikande stavning som en ny kategori eller raderar i tysthet/gissade värden |

## Referenslösning

HTML-koden är ett **medvetet bristfälligt exempel**, inte ett formulär som ska användas i produktion. Kör uppgiftsanteckningsboken från den här katalogen med rotmiljön för Python; den läser in 10 rader och 3 kolumner från `data/form.csv`.

Granska unika `state` och `birth_month` värden innan du rensar data. Mappa verifierade förkortningar och fullständiga delstatsnamn till ett kanoniskt värde, normalisera blanksteg/skiftläge och validera månader mot en känd lista. Bevara råkolumnerna, markera olösta värden och jämför före/och efter antal; summan av kategorierna och saknade värden måste fortfarande motsvara alla tio rader. Hitta inte på en persons delstat eller födelsemånad.

Rekommendera tydliga fältetiketter, lättbegripliga format, lämpliga listrutor, tangentbordsåtkomst och användbara felmeddelanden. Validering i webbläsaren ger bättre återkoppling, men måste även göras på servern i en riktig applikation. Samla bara in uppgifter som behövs för ett angivet syfte. Skicka in din mappning, dina reviderade diagram och tre välmotiverade formulärrekommendationer; skicka inte in riktiga kunduppgifter.

## Referens för utmaningen i huvudanteckningsboken

För den separata slutliga TODO-punkten i `notebook.ipynb`, bör rad 13 behålla `customer_id=13` och `purchase_amount=150.00`, normalisera namnet till `Diana Prince`, mappa `U.S.A.` till `USA`, och markera ålder 250 som saknad i väntan på förtydligande. Lägg till den med `pd.concat` och flagga båda matchningarna med normaliserade namn för granskning; kassera inte det nya köpet och utgå inte från att de två posterna gäller samma person. Ett fullständigt svar förklarar varje omvandling och behåller alla 13 ID:n.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->