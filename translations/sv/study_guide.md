# Studiehandledning: bygg upp självförtroendet med data

Välkommen! Du behöver inte förstå hela området datavetenskap innan
du börjar. Börja med en fråga du bryr dig om, arbeta igenom ett litet exempel,
och använd det du lär dig för att ställa en bättre fråga.

Den här handledningen hjälper dig att navigera i [kursplanen med 20 lektioner](README.md#lessons).
Den kompletterar lektionerna, men ersätter inte deras förklaringar,
datauppsättningar, quiz eller uppgifter. För egna anteckningar under tiden.

## Introduktion

Datavetenskap använder observationer för att undersöka frågor. En lista
över dagliga temperaturer kan till exempel hjälpa dig att beskriva en vecka, men den kan inte förklara alla
orsaker till att vädret förändrades. Att lära sig skilja mellan vad data visar och vad
den inte kan fastställa är lika viktigt som att lära sig skriva kod.

Du går från frågor och ansvarsfull dataanvändning vidare till förberedelser, diagram
och kommunikation. Senare lektioner introducerar molntjänster och maskin
inlärning, där ett program lär sig mönster från exempel. Börja med de lokala
aktiviteterna; du behöver inget Azure-konto för att komma igång.

## Lärandemål

Målet är att förklara dina val, inte bara återskapa ett resultat. Ett användbart
resultat omfattar frågan, de data som används, stegen du tog och begränsningarna
i din slutsats.

Använd följande mål för att följa dina framsteg. Om något fortfarande känns obekant,
gå tillbaka till lektionen och prova ett mindre exempel innan du fortsätter.

- **Ställ en användbar fråga**: Identifiera vad du vill ta reda på och om de
  tillgängliga observationerna kan hjälpa dig att besvara frågan.
- **Arbeta ansvarsfullt med data**: Kontrollera tillstånd, integritet och möjliga snedvridningar,
  det vill säga systematiska skevheter i data eller i hur du tolkar den.
- **Förbered och utforska observationer**: Hitta saknade värden, jämför grupper och
  välj beräkningar som passar frågan.
- **Förklara ett resultat tydligt**: Välj ett lämpligt diagram, beskriv dess enheter
  och hävda inte att ett samband bevisar orsak och verkan.
- **Gör ditt arbete reproducerbart**: Dokumentera tillräckligt mycket för att någon annan ska kunna
  upprepa stegen med samma data och programvara.

## Viktiga förkunskaper

Börja med [installationsguiden](INSTALLATION.md), och kör sedan ett av de
[inledande exemplen](examples/README.md). De här små programmen ger dig möjlighet att
kontrollera att allt är rätt inställt innan du öppnar en längre anteckningsbok.

En anteckningsbok kombinerar förklaringar med körbara kodceller. Dess *kärna* är
processen som kör koden och kommer ihåg värden mellan cellerna. Om du startar om
kärnan och kör cellerna i ordning blir det lättare att upptäcka steg som av misstag
är beroende av ett tidigare experiment.

- **Grunderna i Python**: Öva på att lagra värden, använda en lista med objekt och anropa
  en funktion, det vill säga en namngiven operation som kan ta emot indata och returnera ett
  resultat. Lektion 07 bygger vidare på de här idéerna i stället för att lära ut hela Python.
- **En separat miljö**: Använd kursens dokumenterade Python-miljö,
  en samling paket som hålls åtskild från dina andra projekt. Följ de
  versioner som stöds och säkerhetsanvisningen i installationsguiden i stället för att
  installera vilka versioner som än råkar finnas tillgängliga.
- **En plats för ditt arbete**: Håll dina anteckningar och kopior av övningar åtskilda från
  referenslösningarna. Checka inte in autentiseringsuppgifter, privata uppgifter eller genererade
  resultat när du delar en fork.

## Planera din väg

Kursen föreslår tio veckor med två lektioner per vecka. Se det som ett
planeringshjälpmedel snarare än en tidsfrist: statistik eller ett nytt programmeringsverktyg kan
kräva ett extra studietillfälle.

Tabellen ger dig ett litet mål att sikta på i varje steg. Gör också
lektionens egna aktiviteter; de här korta avstämningarna ersätter inte dess
uppgift eller vägledning om betygsättning.

| Vecka | Lektioner | Ett användbart delmål |
| --- | --- | --- |
| 1 | [01: Att definiera datavetenskap](1-Introduction/01-defining-data-science/README.md) och [02: Etik](1-Introduction/02-ethics/README.md) | Formulera en fråga och identifiera vem som kan påverkas av att data används. |
| 2 | [03: Att definiera data](1-Introduction/03-defining-data/README.md) och [04: Statistik och sannolikhet](1-Introduction/04-stats-and-probability/README.md) | Beskriv vilka typer av värden som finns i en datauppsättning och förklara ett sammanfattande mått utan att dra en kausal slutsats. |
| 3 | [05: Relationsdata](2-Working-With-Data/05-relational-databases/README.md) och [06: Icke-relationsdata](2-Working-With-Data/06-non-relational/README.md) | Förklara när relaterade tabeller eller dokumentliknande poster passar för en fråga. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) och [08: Förberedelser](2-Working-With-Data/08-data-preparation/README.md) | Läs in en tabell, granska saknade värden och förklara ett beslut om datarensning. |
| 5 | [09: Mängder](3-Data-Visualization/09-visualization-quantities/README.md) och [10: Fördelningar](3-Data-Visualization/10-visualization-distributions/README.md) | Jämför grupper och visa hur mätvärdena är fördelade. |
| 6 | [11: Andelar](3-Data-Visualization/11-visualization-proportions/README.md) och [12: Samband](3-Data-Visualization/12-visualization-relationships/README.md) | Märk ut en jämförelse mellan delar och helhet och förklara varför korrelation inte bevisar orsakssamband. |
| 7 | [13: Meningsfulla visualiseringar](3-Data-Visualization/13-meaningful-visualizations/README.md) och [14: Datavetenskapens livscykel](4-Data-Science-Lifecycle/14-Introduction/README.md) | Välj ett diagram för en målgrupp och dokumentera var data kommer ifrån. |
| 8 | [15: Analys](4-Data-Science-Lifecycle/15-analyzing/README.md) och [16: Kommunikation](4-Data-Science-Lifecycle/16-communication/README.md) | Presentera ett resultat med stödjande belägg och begränsningar. |
| 9 | [17: Molnbegrepp](5-Data-Science-In-Cloud/17-Introduction/README.md) och [18: Maskininlärning med lite kod](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Förklara när molnresurser är till hjälp och identifiera behörigheter, kostnader och behov av att städa upp. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) och [20: Exempel från verkligheten](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Skilj mellan träning (att lära sig mönster) och inferens (att använda en tränad modell för att göra förutsägelser), och utvärdera ett påstående från verkligheten. |

För ett alternativt språk för att skapa diagram
[visualiseringsspåret för R](3-Data-Visualization/R/README.md) behandlar lektionerna 09–12.
Följ dess egna installationsanvisningar; en fungerande Python-miljö installerar inte R.

## Skapa en lektionsrutin

Nu har du en väg genom kursen. En rutin som går att upprepa gör det lättare
att avgöra om en svårighet beror på en ny idé, data eller din konfiguration.

Prova samma sekvens för varje lektion. Quiz är tillfällen att upptäcka
vad du behöver gå igenom igen, inte en anledning att skynda eller jämföra ditt tempo med
någon annans.

1. **Gör quizet före lektionen** och anteckna eventuella obekanta termer.
2. **Läs lektionen i korta avsnitt**, och förklara varje ny idé med dina egna
   ord innan du kopierar dess kod.
3. **Kör exemplet i den dokumenterade miljön och arbetskatalogen**.
   Arbetskatalogen är den mapp som används för att hitta relativa filsökvägar.
4. **Ändra en indata och förutsäg resultatet**. Jämför din förutsägelse med
   det som faktiskt händer och prova sedan uppgiften innan du öppnar lösningen.
5. **Gör quizet efter lektionen och skriv en kort reflektion**: om vad som fungerade,
   vad som överraskade dig och vad du vill gå igenom igen.

En ofärdig övningscell är ibland avsiktlig. Använd lektionens
anvisningar och [valideringsguiden](VALIDATION.md) för att skilja en deltagares
TODO från ett referensexempel som ska köras utan ändringar.

## Öva på en liten beräkning

Prova en beräkning som du kan kontrollera för hand innan du arbetar med en större datauppsättning.
De tre fåglarnas massor nedan är **påhittade övningsvärden i gram**, inte
observationer från kursens fågeldatamängd eller ett urval från en verklig population.

Kör varje exempel i en egen Python-cell. Varje kodblock innehåller de indata som
behövs, så du kan också köra det fristående. Först räknar vi observationerna,
sedan beräknar vi deras medelvärde och till sist gör vi beräkningen återanvändbar.

### Steg 1: räkna observationerna

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

De hakparenteser som skapar en *lista*, är en ordnad samling värden.
`len` räknar dess element och `print` visar resultatet: `3`. Se det som att
kontrollera hur många mätningar som finns på ett registreringsblad innan du sammanfattar dem.

### Steg 2: beräkna medelvärdet

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Medelvärdet *är* summan av mätningarna dividerad med antalet mätningar.
Här är `20 + 35 + 45` lika med `100`, och `100 / 3` är ungefär `33.3` gram.
Du kan också tänka dig att den totala massan fördelas lika mellan tre observationer.

Programmet skriver ut `Mean mass: 33.3 g`. `f` före citationstecknen
gör att ett värde inom klammerparenteser visas i texten; `:.1f` visar en decimal
plats. Avrundning vid visning ändrar inte den lagrade beräkningen.

### Steg 3: återanvänd beräkningen

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` definierar en funktion, och `masses` anger namnet på listan som skickas in när den
anropas. `return` skickar tillbaka det beräknade medelvärdet till den som anropar funktionen. Resultatet är
fortfarande `Mean mass: 33.3 g`, men nu kan du återanvända samma operation med en annan
lista med numeriska mätningar i gram.

`if not masses` kontrollerar om listan är tom. I så fall
`raise ValueError(...)` avbryter med ett tydligt meddelande i stället för att dividera med noll.
En tom lista betyder inte att medelvärdet är noll; det betyder att inget medelvärde kan beräknas
utifrån de angivna observationerna.

## Sammanfattning

Det lilla exemplet följer samma mönster som en större analys: ställ en
fråga, granska observationerna, gör en lämplig beräkning och förklara
vad resultatet betyder. Ett diagram eller en tränad modell tillför verktyg till processen;
det eliminerar inte behovet av omdöme.

Använd den här cykeln för att knyta ihop kursavsnitten. Tillstånd, integritet och möjliga
snedvridningar spelar roll genom hela processen, och ett oväntat resultat kan leda dig tillbaka till din
ursprungliga fråga.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Diagrammet använder Mermaid, ett textbaserat diagramformat som stöds av GitHub.
Om din läsare visar källtexten i stället för en bild kan du läsa stegen så här:
fråga, data, förberedelser, analys, kommunikation och sedan en ny fråga.

## Guidad övning

Du har räknat observationer och beräknat ett medelvärde. Ändra nu indata
för att se vilka delar av resultatet som beror på data och vilka som beror på dess
ordning.

Gör en förutsägelse före varje ändring och kör sedan det tredje exemplet igen.
Behåll de ursprungliga värdena i dina anteckningar så att du kan jämföra resultaten i stället för
att försöka komma ihåg dem.

1. Lägg till `100` i övningslistan. Förutsäg om medelvärdet kommer att öka eller minska.
2. Återställ de ursprungliga värdena och ordna om dem som `[45, 20, 35]`. Förutsäg
   om omordningen påverkar medelvärdet.
3. Prova `mean_mass([])` efter att du har definierat funktionen. Läs felmeddelandet
   och förklara varför det skulle vara missvisande att returnera noll.
4. Skriv två meningar: en som beskriver det beräknade medelvärdet och en annan
   som förklarar varför de här påhittade observationerna inte kan beskriva alla fåglar.

Prova
[exemplen på inläsning och analys](examples/README.md)som nästa steg med faktiska kursdata. Kontrollera deras datakälla,
kolumnbeskrivningar och enheter innan du tolkar ett värde.

## Genomgång av lösningen

Jämför ditt resonemang med de här förklaringarna efter att du har provat övningen.
Ett oväntat resultat är användbar information: kontrollera indatavärdena och
operationen innan du antar att du behöver en mer komplicerad metod.

Samma funktion hanterar de två första ändringarna eftersom den tar emot en lista som
indata. Den tredje ändringen testar med avsikt kontrollen för tom indata; det
felet är förväntat, inte ett tecken på att installationen är trasig.

- **Lägga till en större observation**: Summan blir `200` och antalet
  blir `4`, så medelvärdet är `50.0 g`. Ett större värde kan påverka ett medelvärde
  avsevärt, vilket är ett av skälen till att även granska fördelningen.
- **Ändra ordningen**: Summan och antalet förblir `100` respektive `3`, så det
  visade medelvärdet förblir oförändrat. `33.3 g`.
- **Ta bort alla observationer**: Funktionen genererar `ValueError` med
  `Provide at least one mass in grams.` Samla in eller ange giltiga observationer
  innan du beräknar ett medelvärde.
- **Förklara begränsningen**: Du kan skriva: ”Medelvärdet av de här tre övnings-
  värdena är ungefär 33,3 g. De är påhittade för den här övningen, så de fastställer inte
  medelmassan för någon fågelpopulation.”

## Kunskapskontroll

Pausa och förklara de här idéerna utan att titta på koden. Att kunna ge
en förklaring med vanliga ord är ett bra sätt att kontrollera att beräkningen verkar
rimlig för dig.

Om ett svar är oklart kan du gå tillbaka till det lilla exemplet i stället för att lägga till fler
verktyg. Du kan jämföra ditt resonemang med de föreslagna svaren nedan.

1. Varför ska en tom lista inte ge ett medelvärde på noll?
2. Om två mätvärden tenderar att öka tillsammans, bevisar det då att det ena får det
   andra att förändras?

<details>
<summary>Jämför ditt resonemang</summary>

En tom lista innehåller inga observationer. Noll är ett möjligt uppmätt resultat,
inte en ersättning för saknade belägg.

Nej. Ett samband kan bero på andra faktorer, på hur observationerna har
valts ut eller på slumpen. För att fastställa orsakssamband krävs ytterligare belägg och
en lämplig studiedesign.

</details>

## Fira dina framsteg och välj nästa steg

Du har en studieväg, en återkommande lektionsrutin och en liten beräkning
som du kan förklara och anpassa. Behåll de vanorna när datamängderna blir större:
granska indata, kontrollera beräkningen och ange begränsningarna i resultatet.

Fortsätt med nästa lektion i kursplanen innan du lägger till ytterligare en plattform.
Molnaktiviteter kräver egna behörigheter och egen rensning, och en lyckad
lokal eller automatiserad kontroll visar inte att alla värdtjänster är
tillgängliga för ditt konto.

- **Fördjupa dig i klassisk maskininlärning**: Fortsätt med
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  när du vill öva mer på att välja och utvärdera modeller.
- **Utforska bredare AI-begrepp**: Använd
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) för att studera
  metoder utöver den här kursen i datavetenskap.
- **Utforska generativ AI separat**: Använd
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  för system som genererar innehåll. Det här valfria tillägget ersätter inte
  kursens spår i klassisk Azure Machine Learning.

Om ett steg inte fungerar kan du läsa [felsökningsavsnittet](TROUBLESHOOTING.md) och
[supportinformationen](SUPPORT.md)eller fråga i den
[särskilda Discord-kanalen](https://aka.ms/foundry/discord).
När du ber om hjälp ska du ange lektionen, kommandot,
programvaruversionerna och felmeddelandet, men ta bort autentiseringsuppgifter och personuppgifter.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->