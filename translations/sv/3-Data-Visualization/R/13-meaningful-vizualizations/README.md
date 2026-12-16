# Meningsfulla visualiseringar

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sv/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Meningsfulla visualiseringar – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

> ”Om du torterar data tillräckligt länge kommer den att erkänna vad som helst” – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

En av de grundläggande färdigheterna hos en data scientist är förmågan att skapa en meningsfull datavisualisering som hjälper till att besvara frågor du kan ha. Innan du visualiserar dina data behöver du se till att de har rensats och förberetts, precis som du gjorde i tidigare lektioner. Därefter kan du börja avgöra hur data bäst presenteras.

I den här lektionen går du igenom:

1. Hur du väljer rätt diagramtyp
2. Hur du undviker vilseledande diagram
3. Hur du arbetar med färg
4. Hur du utformar diagram så att de blir lättlästa
5. När animering eller 3D hjälper och när det skymmer data
6. Hur du skapar en kreativ visualisering

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Välj rätt diagramtyp

I tidigare lektioner använde du ggplot2 och base R för att skapa diagram. Välj [rätt typ av diagram](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) för frågan du vill besvara med hjälp av den här tabellen:

| Du behöver:               | Du bör använda:                 |
| -------------------------- | ------------------------------- |
| Visa trender i data över tid | Linjediagram                            |
| Jämföra kategorier         | Stapeldiagram med noll som baslinje        |
| Jämföra totaler och delar   | Stapeldiagram, staplat stapeldiagram                |
| Visa samband         | Spridningsdiagram; använd facetter för att jämföra grupper |
| Visa fördelningar         | Histogram, lådagram, violindiagram          |
| Visa proportioner           | Stapeldiagram; cirkel-, munk- eller våffeldiagram för ett fåtal delar av en helhet |

> ✅ Omvandla numerisk text till tal innan du ritar diagram, och kontrollera enheter och saknade värden. Använd linjer endast när det är meningsfullt att koppla samman observationer, till exempel i en tidsserie; kategorinamn utgör inte automatiskt en kontinuerlig skala.

## Undvik vilseledning

Även om en data scientist är noga med att välja rätt diagram för rätt data finns det många sätt att visa data på för att bevisa en poäng, ofta på bekostnad av att själva datan undergrävs. Det finns många exempel på vilseledande diagram och infografik!

[![Så ljuger diagram av Alberto Cairo](../../../../../translated_images/sv/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klicka på bilden ovan för att se ett föredrag om vilseledande diagram

Det här diagrammet vänder på X-axeln för att visa motsatsen till sanningen utifrån datum:

![dåligt diagram 1](../../../../../translated_images/sv/bad-chart-1.596bc93425a8ac30.webp)

[Det här diagrammet](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) är ännu mer vilseledande, eftersom blicken dras åt höger och får en att dra slutsatsen att covidfallen i de olika länen har minskat över tid. Om du tittar noga på datumen ser du faktiskt att de har ordnats om för att skapa den här vilseledande nedåtgående trenden.

![dåligt diagram 2](../../../../../translated_images/sv/bad-chart-2.62edf4d2f30f4e51.webp)

Det här exemplet använder färg och en omvänd vertikal axel: högre dödstal visas längre ned på sidan. Det kan få en ökning att se ut som en minskning. Att en lag infördes vid en viss tidpunkt i diagrammet visar inte i sig att lagen orsakade en förändring:

![dåligt diagram 3](../../../../../translated_images/sv/bad-chart-3.e201e2e915a230bc.webp)

Det här märkliga diagrammet visar hur proportioner kan manipuleras, med komiskt resultat:

![dåligt diagram 4](../../../../../translated_images/sv/bad-chart-4.8872b2b881ffa96c.webp)

En **skenbar korrelation** är ett skenbart statistiskt samband som inte visar att det finns ett meningsfullt orsakssamband. [Skenbara korrelationer](https://tylervigen.com/spurious-correlations) illustrerar detta med orelaterade tidsserier, till exempel skilsmässofrekvens och margarinkonsumtion. En Reddit-grupp samlar också [vilseledande eller förvirrande diagram](https://www.reddit.com/r/dataisugly/top/?t=all).

Det är viktigt att förstå hur lätt blicken kan luras av vilseledande diagram. Även om data scientistens avsikt är god kan valet av en olämplig diagramtyp, till exempel ett cirkeldiagram med för många kategorier, vara vilseledande.

## Färg

I diagrammet om ”våld med skjutvapen i Florida” ovan såg du hur färg kan ge diagram ytterligare ett betydelselager, särskilt diagram som inte skapats med bibliotek som ggplot2 och RColorBrewer, vilka innehåller olika granskade färgbibliotek och paletter. Om du skapar ett diagram för hand bör du läsa lite om [färglära](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Förlita dig inte enbart på färg. Lägg till direkta etiketter, tydligt åtskiljbara markörformer eller linjestilar, tillräcklig kontrast och en textsammanfattning eller datatabell. Verktygstips ska komplettera informationen, inte ersätta information som går att ta del av utan att hålla pekaren över något.

Färgers betydelse varierar mellan kulturer och sammanhang; rött betyder inte alltid fara och grönt betyder inte alltid framgång. Förklara vad färgerna står för med etiketter i stället för att förvänta dig att läsarna ska förstå det själva.

Välj en palett som passar den typ av variabel du har:

| Variabel | Palett | Exempel |
| --- | --- | --- |
| Oordnade kategorier | Åtskiljbara färger utan antydan om rangordning | Fågelarter |
| Ordnade numeriska värden | Sekventiell: en tydlig övergång från ljust till mörkt | Produktion från låg till hög |
| Värden kring en meningsfull mittpunkt | Divergerande: två riktningar från en neutral mittpunkt | Förändring under eller över noll |

## Utforma diagram så att de blir lättlästa

Diagram är inte meningsfulla om de inte går att läsa. Välj en storlek som gör etiketterna tydliga. Om en kategorisk variabel har många långa etiketter, till exempel delstatsnamn, kan du använda vågräta staplar eller dela upp diagrammet i mindre paneler.

Märk ut axlarna, lägg till en teckenförklaring om det behövs och erbjud verktygstips för att göra data lättare att förstå.

Om etiketterna är långa kan du prova att radbryta dem innan du roterar dem. Det valfria [plot3D-paketet](https://cran.r-project.org/web/packages/plot3D/index.html) kan visa tredimensionella data, men perspektivet kan dölja punkter och förvränga jämförelser. Föredra en tvådimensionell vy eller små paneler om inte den tredje dimensionen hjälper dig att besvara frågan. Den här lektionen kräver inte att du installerar plot3D.

![3D-diagram](../../../../../translated_images/sv/3d.db1734c151eee87d.webp)

## Animerade och tredimensionella diagram

Animering kan hjälpa läsarna att följa en förändring, men den kan också distrahera eller göra jämförelser svårare att komma ihåg. Erbjud pausknappar, respektera inställningar för minskad rörelse och tillhandahåll en statisk sammanfattning när du utformar ett animerat diagram.

Ett historiskt exempel är The Guardians *Bussed Out*, som kombinerar interaktiva kartor och diagram med en artikel som man skrollar igenom för att undersöka program som flyttar människor som upplever hemlöshet runt om i USA. Se detta som ett exempel på berättande, inte som en aktuell guide till hur ett bibliotek konfigureras.

![bussning](../../../../../translated_images/sv/busing.8157cf1bc89a3f65.webp)

> ”Bussed Out: How America Moves its Homeless” från [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualiseringar av Nadieh Bremer och Shirley Wu

Den här lektionen räcker inte till för att gå på djupet och lära ut dessa kraftfulla visualiseringsbibliotek, men prova gärna D3 i en Vue.js-app med hjälp av ett bibliotek för att visa en visualisering av boken ”Farliga förbindelser” som ett animerat socialt nätverk.

> *Les Liaisons Dangereuses* (1782), av Choderlos de Laclos, är en **brevroman**: en berättelse som förmedlas genom brev. Bland karaktärerna finns vicomte de Valmont och markisinnan de Merteuil. Genom att kartlägga avsändare och mottagare kan du undersöka vem som kommunicerar med vem utan att behandla grafen som en fullständig återgivning av berättelsen.

Du ska färdigställa en webbapp med hjälp av [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 och Vues kompatibilitetsbygge. En **nod** representerar en karaktär; en **länk**, eller kant representerar ett brev. En kraftsimulering flyttar noderna för att skapa en lättläst layout. Om du drar i noderna ändras deras positioner, inte de underliggande korrespondensdata. Avstånden är val som styr layouten, inte mått på vänskap eller betydelse.

Den äldre grafkomponenten finns kvar för den här övningen, men presenteras inte som en inbyggd Vue 3-implementation. Använd projektets incheckade beroenden i stället för att byta ut dem mot versioner från en extern handledning. Den animerade vyn erbjuder inte ett fullständigt tillgängligt alternativ: lägg till en tabell över avsändare och mottagare samt en textsammanfattning om du anpassar den för andra.

![förbindelser](../../../../../translated_images/sv/liaisons.90ce7360bcf84765.webp)

## Projekt: Skapa ett diagram som visar ett nätverk med D3.js

> Det här R-spåret delar JavaScript-spårets [startmall](../../13-meaningful-visualizations/starter/README.md) och [lösning](../../13-meaningful-visualizations/solution/README.md) med Python-spåret; det finns inga separata lokala webbappar.

1. Följ instruktionerna i den gemensamma README-filen för startmallen som länkas ovan. Se till att du har npm och en version av Node.js som stöds innan du installerar projektets beroenden.

2. Öppna `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Mappen innehåller breven, numrerade och försedda med märkningarna ”till” och ”från”. `assets` Mappen innehåller breven, numrerade och försedda med märkningarna ”till” och ”från”.

3. Fyll i `createLinks()` i `components/Nodes.vue` med hjälp av uppslagstabellen nedan. Namnen måste överensstämma exakt; båda datauppsättningarna använder konsekvent `Cécile Volanges` (inklusive brev 1, som ursprungligen stavades `Cécile de Volanges`).

Skapa en uppslagstabell från karaktärsnamn till nod-ID:n och skapa sedan en post i `links` matrisen för varje brev. Avvisa namn som inte känns igen i stället för att i tysthet koppla ett brev till fel karaktär:

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Kontrollera medlemskap med `Map.has`: nod-ID `0` är giltigt, men ett okänt namn måste leda till ett fel i stället för att återanvända det föregående brevets ändpunkter. När matrisen byggs om ska den ersättas, inte få dubblerade kanter. Se den [gemensamma lektionen](../../13-meaningful-visualizations/README.md) för kommandot som testar grafen och förväntat antal länkar: 176 över 15 noder.

Kör `npm run serve` från den gemensamma startmappen och granska grafen. Jämför flera länkar med brevposterna innan du tolkar nätverket.

## 🚀 Utmaning

Ge dig ut på internet och upptäck vilseledande visualiseringar. Hur lurar upphovspersonen användaren, och är det avsiktligt? Försök korrigera visualiseringarna så att de visar hur de borde se ut.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Repetition och självstudier

Här är några artiklar om vilseledande datavisualiseringar:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Utforska dessa visualiseringar av historiska tillgångar och föremål:

https://handbook.pubpub.org/

Läs den här artikeln om hur animering kan förbättra dina visualiseringar:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Uppgift

[Skapa en egen anpassad visualisering](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->