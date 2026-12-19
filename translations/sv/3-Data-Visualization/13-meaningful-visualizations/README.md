# Skapa meningsfulla visualiseringar

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Meningsfulla visualiseringar – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

> ”Om du torterar data tillräckligt länge erkänner den vad som helst” – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

En av de grundläggande färdigheterna för en data scientist är förmågan att skapa en meningsfull datavisualisering som hjälper dig att besvara frågor du kan ha. Innan du visualiserar dina data måste du se till att de har rensats och förberetts, precis som du gjorde i tidigare lektioner. Därefter kan du börja avgöra hur data bäst ska presenteras.

I den här lektionen går du igenom:

1. Hur du väljer rätt diagramtyp
2. Hur du undviker vilseledande diagram
3. Hur du arbetar med färg
4. Hur du formger diagram så att de blir lättlästa
5. När animering eller 3D hjälper, och när det döljer data
6. Hur du skapar en kreativ visualisering

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Välj rätt diagramtyp

I tidigare lektioner har du experimenterat med att skapa alla möjliga intressanta datavisualiseringar med Matplotlib och Seaborn för att rita diagram. I allmänhet kan du välja [rätt sorts diagram](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) för frågan du ställer med hjälp av den här tabellen:

| Du behöver:               | Du bör använda:                 |
| -------------------------- | ------------------------------- |
| Visa trender i data över tid | Linjediagram                            |
| Jämföra kategorier         | Stapeldiagram med noll som baslinje        |
| Jämföra totaler och delar   | Stapeldiagram, staplat stapeldiagram                |
| Visa samband         | Spridningsdiagram; använd småmultiplar för att jämföra grupper |
| Visa fördelningar         | Histogram, lådagram, violindiagram          |
| Visa andelar           | Stapeldiagram; cirkel-, munk- eller våffeldiagram för några få delar av en helhet |

> ✅ Omvandla numerisk text till tal innan du ritar diagram och kontrollera enheter och saknade värden. Använd linjer bara när det finns en mening med att koppla samman observationer, till exempel i en tidsserie; kategorinamn bildar inte automatiskt en kontinuerlig skala.

## Undvik att vilseleda

Även om en data scientist är noga med att välja rätt diagram för rätt data finns det många sätt att presentera data på som bevisar en poäng, ofta på bekostnad av själva datan. Det finns många exempel på vilseledande diagram och infografik!

[![How Charts Lie av Alberto Cairo](../../../../translated_images/sv/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klicka på bilden ovan för att se ett föredrag om vilseledande diagram

Det här diagrammet vänder på X-axeln för att visa motsatsen till sanningen utifrån datum:

![dåligt diagram 1](../../../../translated_images/sv/bad-chart-1.93130f495b748bed.webp)

[Det här diagrammet](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) är ännu mer vilseledande, eftersom blicken dras åt höger och får en att dra slutsatsen att antalet covidfall i de olika länen har minskat över tid. Om du tittar noga på datumen ser du faktiskt att de har ordnats om för att skapa den vilseledande nedåtgående trenden.

![dåligt diagram 2](../../../../translated_images/sv/bad-chart-2.c20e36dd4e6f617c.webp)

I det här exemplet används färg och en inverterad lodrät axel: högre dödstal visas längre ned på sidan. Det kan få en ökning att se ut som en minskning. Att en lag anges i diagrammet visar inte i sig att lagen orsakade en förändring:

![dåligt diagram 3](../../../../translated_images/sv/bad-chart-3.6865d0afac4108d7.webp)

Det här märkliga diagrammet visar hur andelar kan manipuleras, med komiskt resultat:

![dåligt diagram 4](../../../../translated_images/sv/bad-chart-4.68cfdf4011b45447.webp)

En **skenbar korrelation** är ett skenbart statistiskt samband som inte visar att det finns ett meningsfullt orsakssamband. [Spurious Correlations](https://tylervigen.com/spurious-correlations) visar detta med orelaterade tidsserier, till exempel skilsmässofrekvens och konsumtion av margarin. En Reddit-grupp samlar också [vilseledande eller förvirrande diagram](https://www.reddit.com/r/dataisugly/top/?t=all).

Det är viktigt att förstå hur lätt blicken kan luras av vilseledande diagram. Även om data scientistens avsikt är god kan valet av en olämplig diagramtyp, till exempel ett cirkeldiagram med för många kategorier, vara vilseledande.

## Färg

I diagrammet ”Våld med skjutvapen i Florida” ovan såg du hur färg kan ge diagram ytterligare ett lager av betydelse, särskilt diagram som inte skapats med bibliotek som Matplotlib och Seaborn, vilka innehåller olika granskade färgbibliotek och paletter. Om du skapar ett diagram för hand kan du läsa lite om [färgteori](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Förlita dig inte enbart på färg. Lägg till direkta etiketter, tydligt åtskiljbara markörformer eller linjestilar, tillräcklig kontrast och en textsammanfattning eller datatabell. Verktygstips ska komplettera informationen, inte ersätta information som är tillgänglig utan att hålla pekaren över något.

Färgers betydelse varierar mellan kulturer och sammanhang; rött betyder inte alltid fara och grönt betyder inte alltid framgång. Förklara färgkodningen med etiketter i stället för att förvänta dig att läsarna ska lista ut den.

Välj en palett som passar den typ av variabel du har:

| Variabel | Palett | Exempel |
| --- | --- | --- |
| Oordnade kategorier | Olika färger utan antydan om rangordning | Fågelarter |
| Ordnade numeriska värden | Sekventiell: en tydlig övergång från ljust till mörkt | Produktion från låg till hög |
| Värden kring en meningsfull mittpunkt | Divergerande: två riktningar ut från en neutral mittpunkt | Förändring under eller över noll |

## Formge diagram så att de blir lättlästa

Diagram är inte meningsfulla om de inte går att läsa. Välj en storlek där etiketterna är tydliga. Om en kategorisk variabel har många långa etiketter, till exempel namn på delstater, kan du använda vågräta staplar eller dela upp diagrammet i mindre paneler.

Märk ut axlarna, lägg till en teckenförklaring vid behov och erbjud verktygstips så att data blir lättare att förstå.

Om etiketterna är långa kan du prova att radbryta dem innan du roterar dem. [Matplotlibs 3D-verktygslåda](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) kan rita tredimensionella data, men perspektivet kan dölja punkter och förvränga jämförelser. Föredra en tvådimensionell vy eller små paneler, såvida den tredje dimensionen inte hjälper dig att besvara frågan.

![3D-diagram](../../../../translated_images/sv/3d.0cec12bcc60f0ce7.webp)

## Animering och visning av 3D-diagram

Animering kan hjälpa läsarna att följa en övergång, men den kan också distrahera eller göra jämförelser svårare att minnas. Lägg till kontroller för att pausa, respektera inställningar för minskad rörelse och tillhandahåll en statisk sammanfattning när du utformar ett animerat diagram.

Ett historiskt exempel är The Guardians *Bussed Out*, som kombinerar interaktiva kartor och diagram med en rullande artikel för att undersöka program som flyttar personer som upplever hemlöshet runt om i USA. Se det som ett exempel på berättande, inte som en aktuell guide till hur ett bibliotek konfigureras.

![busstransporter](../../../../translated_images/sv/busing.7b9e3b41cd4b981c.webp)

> ”Bussed Out: How America Moves its Homeless” från [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualiseringar av Nadieh Bremer och Shirley Wu

Den här lektionen går inte tillräckligt djupt för att lära ut dessa kraftfulla visualiseringsbibliotek, men prova gärna D3 i en Vue.js-app med hjälp av ett bibliotek för att visa boken ”Dangerous Liaisons” som ett animerat socialt nätverk.

> *Les Liaisons Dangereuses* (1782), av Choderlos de Laclos, är en **brevroman**: en berättelse som återges genom brev. Bland karaktärerna finns Vicomte de Valmont och Marquise de Merteuil. Genom att kartlägga avsändare och mottagare kan du utforska vem som kommunicerar med vem utan att behandla grafen som en fullständig återgivning av berättelsen.

Du ska färdigställa en webbapp med [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 och Vues kompatibilitetsbygge. En **nod** representerar en karaktär; en **länk**, eller kant representerar ett brev. En kraftsimulering flyttar noderna för att skapa en lättläst layout. När du drar noder ändras deras positioner, inte de underliggande korrespondensdata. Avstånden är val som gjorts för layouten, inte mått på vänskap eller betydelse.

Den äldre grafkomponenten används i den här övningen, men presenteras inte som en inbyggd Vue 3-implementation. Använd projektets incheckade beroenden i stället för att byta ut dem mot versioner från en extern handledning. Den animerade vyn erbjuder inte ett fullständigt tillgängligt alternativ: lägg till en tabell över avsändare och mottagare samt en textsammanfattning om du anpassar den för andra.

![liaisons](../../../../translated_images/sv/liaisons.7b440b28f6d07ea4.webp)

## Projekt: Skapa ett diagram som visar ett nätverk med D3.js

> Den här lektionsmappen innehåller en `solution` mapp där du hittar det färdiga projektet som referens.

1. Följ instruktionerna i filen README.md i startmappens rot. Se till att NPM och Node.js finns på din dator innan du installerar projektets beroenden.

2. Öppna `starter/src` mappen. Där hittar du en `assets` mapp med en .json-fil som innehåller alla brev från romanen, numrerade och märkta med ”to” och ”from”.

3. Färdigställ koden i `components/Nodes.vue` för att aktivera visualiseringen. Leta reda på metoden som heter `createLinks()` och lägg till följande kod.

Skapa en uppslagning från varje karaktärs namn till dess nod-ID och skapa sedan en länk per brev. Namnen måste matcha exakt: datasetet använder konsekvent `Cécile Volanges`, inklusive i brev 1 (vars stavning i källan var `Cécile de Volanges`). Kontrollera båda ändpunkterna innan du skapar en kant; ersätt aldrig ett okänt namn med nod noll och återanvänd inte ändpunkterna från föregående brev när ett namn är okänt.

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

`Map.has` skiljer ett okänt namn från ett giltigt ID `0`. Genom att ersätta `this.links` undviker du också dubbla kanter om du bygger om grafen. Referenslösningen bryter ut den här algoritmen i `src/graph.mjs` så att den kan testas utan en webbläsare. Kör från den här lektionsmappen `node --test tests/graph.test.mjs`: båda dataseten ska ge 176 korrekt identifierade länkar mellan 15 karaktärer. Upprepade brev mellan samma karaktärer förblir separata kanter.

För valfri bakgrundsinformation om JavaScript-arrayer och webbläsarhändelser kan du läsa Microsofts [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). Det här är ett komplement till visualiseringsövningen, inte en ersättning för den.

Kör `npm run serve` från startmappen och granska grafen. Jämför flera länkar med brevposterna innan du tolkar nätverket.

## 🚀 Utmaning

Ta en tur på internet och leta efter vilseledande visualiseringar. Hur lurar upphovspersonen användaren, och är det avsiktligt? Försök att korrigera visualiseringarna så att de visar hur de borde se ut.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Repetition och självstudier

Här är några artiklar att läsa om vilseledande datavisualisering:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Utforska de här visualiseringarna av historiska tillgångar och föremål:

https://handbook.pubpub.org/

Läs den här artikeln om hur animering kan förbättra dina visualiseringar:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Uppgift

[Skapa en egen anpassad visualisering](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->