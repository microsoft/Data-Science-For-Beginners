# Att definiera datavetenskap

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Att definiera datavetenskap – _Sketchnote av [@nitya](https://twitter.com/nitya)_               |

---

[![Video om att definiera datavetenskap](../../../../translated_images/sv/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Quiz inför lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Vad är data?
I vardagen omges vi ständigt av data. Texten du läser just nu är data. Listan med dina vänners telefonnummer i din smartphone är data, liksom den aktuella tiden som visas på din klocka. Som människor hanterar vi naturligt data genom att räkna pengarna vi har eller skriva brev till våra vänner.

Data blev dock mycket viktigare när datorerna skapades. Datorernas främsta uppgift är att utföra beräkningar, men de behöver data att arbeta med. Därför behöver vi förstå hur datorer lagrar och bearbetar data.

När internet växte fram ökade datorernas betydelse som enheter för datahantering. Om du tänker efter använder vi numera datorer allt mer för databehandling och kommunikation, snarare än för faktiska beräkningar. När vi skriver ett mejl till en vän eller söker efter information på internet skapar, lagrar, överför och manipulerar vi i själva verket data.
> Kommer du ihåg när du senast använde en dator för att faktiskt beräkna något? 

## Vad är datavetenskap?

På [Wikipedia](https://en.wikipedia.org/wiki/Data_science), **datavetenskap** definieras som *ett vetenskapligt område där vetenskapliga metoder används för att utvinna kunskap och insikter ur strukturerade och ostrukturerade data samt tillämpa kunskapen och de användbara insikterna från data inom en mängd olika tillämpningsområden*. 

Den här definitionen lyfter fram följande viktiga aspekter av datavetenskap:

* Datavetenskapens främsta mål är att **utvinna kunskap** ur data, med andra ord att **förstå** data, hitta dolda samband och skapa en **modell**.
* Datavetenskap använder **vetenskapliga metoder**, som sannolikhetslära och statistik. När begreppet *datavetenskap* först myntades hävdade faktiskt vissa att datavetenskap bara var ett nytt, trendigt namn på statistik. Numera har det blivit tydligt att området är mycket bredare.    
* Den kunskap man får fram bör tillämpas för att skapa **användbara insikter**, det vill säga praktiska insikter som du kan använda i verkliga affärssituationer.
* Vi bör kunna arbeta med både **strukturerade** och **ostrukturerade** data. Senare i kursen återkommer vi till olika datatyper.
* **Tillämpningsområde** är ett viktigt begrepp, och datavetare behöver ofta åtminstone viss sakkunskap inom problemområdet, till exempel finans, medicin eller marknadsföring.

> En annan viktig aspekt av datavetenskap är att området undersöker hur data kan samlas in, lagras och bearbetas med hjälp av datorer. Statistik ger oss matematiska grunder, medan datavetenskap tillämpar matematiska begrepp för att faktiskt dra insikter ur data.

Ett av sätten (som tillskrivs [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) att betrakta datavetenskapen är att se den som ett separat vetenskapligt paradigm:
* **Empirisk**, där vi främst förlitar oss på observationer och experimentresultat
* **Teoretisk**, där nya begrepp växer fram ur befintlig vetenskaplig kunskap
* **Beräkningsbaserad**, där vi upptäcker nya principer genom beräkningsexperiment
* **Datadriven**, baserad på att upptäcka samband och mönster i data  

## Andra närliggande områden

Eftersom data finns överallt är datavetenskapen i sig också ett brett område som berör många andra discipliner.

<dl>
<dt>Databaser</dt>
<dd>
En viktig fråga är <b>hur data ska lagras</b> det vill säga hur den ska struktureras så att den kan bearbetas snabbare. Det finns olika typer av databaser för lagring av strukturerade och ostrukturerade data, vilket <a href="../../2-Working-With-Data/README.md">vi går igenom i kursen</a>.
</dd>
<dt>Big data</dt>
<dd>
Ofta behöver vi lagra och bearbeta mycket stora datamängder med en relativt enkel struktur. Det finns särskilda metoder och verktyg för att lagra sådana data distribuerat i ett datorkluster och bearbeta dem effektivt.
</dd>
<dt>Maskininlärning</dt>
<dd>
Ett sätt att förstå data är att <b>bygga en modell</b> som kan förutsäga ett önskat utfall. Att utveckla modeller utifrån data kallas <b>maskininlärning</b>. Du kan läsa mer i vår kursplan <a href="https://aka.ms/ml-beginners">Maskininlärning för nybörjare</a> .
</dd>
<dt>Artificiell intelligens</dt>
<dd>
Artificiell intelligens (AI) bygger också på data och omfattar konstruktion av mycket komplexa modeller som efterliknar mänskliga tankeprocesser. Maskininlärning är ett område inom AI. AI-metoder gör det ofta möjligt att omvandla ostrukturerade data (till exempel naturligt språk) till strukturerade insikter.
</dd>
<dt>Visualisering</dt>
<dd>
Stora datamängder är svåra för en människa att överblicka, men när vi skapar användbara visualiseringar av data blir det lättare att förstå den och dra slutsatser. Därför är det viktigt att känna till många sätt att visualisera information – något vi går igenom i <a href="../../3-Data-Visualization/README.md">avsnitt 3</a> av kursen. Närliggande områden omfattar också <b>infografik</b>, och <b>människa–datorinteraktion</b> i allmänhet. 
</dd>
</dl>

## Datatyper

Som vi redan har nämnt finns data överallt. Det gäller bara att samla in den på rätt sätt!  Det är användbart att skilja mellan **strukturerade** och **ostrukturerade** data. De förstnämnda representeras vanligtvis i en välstrukturerad form, ofta som en eller flera tabeller, medan de sistnämnda bara är en samling filer. Ibland talar vi också om **semistrukturerade** data, som har någon form av struktur, men den kan variera kraftigt.

| Strukturerade                                                                   | Semistrukturerade                                                                                | Ostrukturerade                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lista över personer med deras telefonnummer                                      | Wikipedia-sidor med länkar                                                                     | Text från Encyclopædia Britannica        |
| Temperaturen i byggnadens alla rum varje minut under de senaste 20 åren | Samling vetenskapliga artiklar i JSON-format med författare, publiceringsdatum och sammanfattning | Filkatalog med företagsdokument     |
| Ålders- och könsuppgifter om alla personer som går in i byggnaden                  | Webbsidor                                                                                 | Oredigerad videoström från övervakningskamera |

## Var man hittar data

Det finns många möjliga datakällor, och det går inte att räkna upp dem alla! Men låt oss nämna några vanliga ställen där du kan hitta data:

* **Strukturerade**
  - **Sakernas internet** (IoT), inklusive data från olika sensorer, till exempel temperatur- eller trycksensorer, ger mängder av användbar data. Om en kontorsbyggnad till exempel är utrustad med IoT-sensorer kan vi automatiskt styra uppvärmning och belysning för att minimera kostnaderna. 
  - **Enkäter** som vi ber användare att fylla i efter ett köp eller efter ett besök på en webbplats.
  - **Beteendeanalys** kan till exempel hjälpa oss att förstå hur långt en användare tar sig på en webbplats och varför användare vanligtvis lämnar den.
* **Ostrukturerade**
  - **Texter** kan vara en rik källa till insikter, till exempel en övergripande **sentimentpoäng**, eller utvinning av nyckelord och semantisk innebörd.
  - **Bilder** eller **video**. En video från en övervakningskamera kan användas för att uppskatta trafikflödet på vägen och informera människor om möjliga trafikstockningar.
  - Webbserverns **loggar** kan användas för att ta reda på vilka sidor på vår webbplats som besöks oftast och hur länge.
* Semistrukturerade
  - **Sociala nätverks** grafer kan vara utmärkta datakällor om användarnas personligheter och hur effektiva de kan vara på att sprida information.
  - När vi har en samling foton från en fest kan vi försöka ta fram data om **gruppdynamik** genom att skapa en graf över vilka personer som fotograferar varandra.

När du känner till olika möjliga datakällor kan du fundera på olika situationer där datavetenskapliga metoder kan användas för att bättre förstå läget och förbättra affärsprocesser. 

## Vad du kan göra med data

Inom datavetenskap fokuserar vi på följande steg i dataresan:

<dl>
<dt>1) Datainsamling</dt>
<dd>
Det första steget är att samla in data. I många fall är det en enkel process, till exempel när data från en webbapplikation hamnar i en databas. Ibland behöver vi dock använda särskilda metoder. Data från IoT-sensorer kan till exempel vara överväldigande stora mängder, och det är god praxis att använda buffrande slutpunkter, såsom IoT Hub, för att samla in alla data innan de bearbetas vidare.
</dd>
<dt>2) Datalagring</dt>
<dd>
Det kan vara en utmaning att lagra data, särskilt när det handlar om big data. När du bestämmer hur data ska lagras är det klokt att tänka på hur du vill kunna söka i den i framtiden. Det finns flera sätt att lagra data:
<ul>
<li>En relationsdatabas lagrar en samling tabeller och använder ett särskilt språk, SQL, för att söka i dem. Tabellerna organiseras vanligtvis i olika grupper som kallas scheman. I många fall behöver vi omvandla data från ursprungsformatet så att den passar schemat.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">En NoSQL</a> -databas, till exempel <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, ställer inga krav på datascheman och tillåter lagring av mer komplexa data, till exempel hierarkiska JSON-dokument eller grafer. NoSQL-databaser har dock inte SQL:s omfattande sökfunktioner och kan inte upprätthålla referensintegritet, det vill säga regler för hur data struktureras i tabeller och hur relationerna mellan tabellerna hanteras.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Datalagring i datasjöar</a> används för stora samlingar data i rå, ostrukturerad form. Datasjöar används ofta med big data, där alla data inte ryms på en enda dator utan måste lagras och bearbetas av ett serverkluster. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> är ett dataformat som ofta används tillsammans med big data.</li> 
</ul>
</dd>
<dt>3) Databearbetning</dt>
<dd>
Det här är den mest spännande delen av dataresan och handlar om att omvandla data från dess ursprungliga form till en form som kan användas för visualisering/och modellträning. När vi hanterar ostrukturerade data, till exempel text eller bilder, kan vi behöva använda AI-metoder för att utvinna <b>egenskaper</b> ur data och därmed omvandla den till strukturerad form.
</dd>
<dt>4) Visualisering / Mänskliga insikter</dt>
<dd>
Ofta behöver vi visualisera data för att förstå den. Med många olika visualiseringsmetoder i vår verktygslåda kan vi hitta rätt vy för att få en insikt. En datavetare behöver ofta ”leka med data”, visualisera den många gånger och leta efter samband. Vi kan också använda statistiska metoder för att testa en hypotes eller påvisa en korrelation mellan olika datauppgifter.   
</dd>
<dt>5) Träning av en prediktiv modell</dt>
<dd>
Eftersom datavetenskapens yttersta mål är att kunna fatta beslut baserade på data kan vi vilja använda metoder inom <a href="http://github.com/microsoft/ml-for-beginners">maskininlärning</a> för att skapa en prediktiv modell. Sedan kan vi använda den för att göra förutsägelser utifrån nya datamängder med liknande struktur.
</dd>
</dl>

Beroende på vilka data det handlar om kan förstås vissa steg saknas (till exempel om vi redan har data i databasen eller inte behöver träna någon modell), och vissa steg kan upprepas flera gånger (till exempel databearbetning).

## Digitalisering och digital omvandling

Under det senaste decenniet har många företag börjat förstå hur viktiga data är när affärsbeslut ska fattas. För att tillämpa datavetenskapliga principer i en verksamhet behöver man först samla in data, det vill säga omvandla affärsprocesser till digital form. Detta kallas **digitalisering**.  Att tillämpa datavetenskapliga metoder på dessa data för att vägleda beslut kan leda till betydande produktivitetsökningar (eller till och med en förändring av verksamhetens inriktning), vilket kallas **digital omvandling**.

Låt oss ta ett exempel. Anta att vi har en kurs i datavetenskap (som den här) som vi ger online till studenter och vill använda datavetenskap för att förbättra. Hur kan vi göra det?

Vi kan börja med att fråga: ”Vad kan digitaliseras?” Det enklaste vore att mäta hur lång tid varje student behöver för att slutföra varje modul och mäta vilka kunskaper de fått genom att ge ett flervalsprov i slutet av varje modul. Genom att beräkna den genomsnittliga tiden för alla studenter kan vi ta reda på vilka moduler som orsakar störst svårigheter och arbeta med att förenkla dem.

> Du kan invända att den här metoden inte är idealisk eftersom modulerna kan vara olika långa. Det är förmodligen mer rättvist att dela tiden med modulens längd (mätt i antal tecken)och jämföra de värdena i stället.

När vi börjar analysera resultaten från flervalsprov kan vi försöka ta reda på vilka begrepp eleverna har svårt att förstå och använda den informationen för att förbättra innehållet. För att göra det behöver vi utforma proven så att varje fråga kopplas till ett visst begrepp eller kunskapsområde.

Om vi vill göra analysen ännu mer avancerad kan vi jämföra tiden det tar att genomföra varje modul med elevernas ålderskategori. Vi kanske upptäcker att det tar orimligt lång tid att genomföra modulen för vissa ålderskategorier, eller att eleverna avbryter innan de har slutfört den. Det kan hjälpa oss att ge åldersrekommendationer för modulen och minska människors missnöje till följd av felaktiga förväntningar.

## 🚀 Utmaning

I den här utmaningen ska vi försöka hitta begrepp som är relevanta för datavetenskap genom att titta på texter. Vi hämtar en Wikipedia-artikel om datavetenskap, laddar ned och bearbetar texten och skapar sedan ett ordmoln som det här:

![Ordmoln för datavetenskap](../../../../translated_images/sv/ds_wordcloud.664a7c07dca57de0.webp)

Besök [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') för att gå igenom koden. Du kan också köra koden och se hur den utför alla datatransformeringar i realtid. 

> Om du inte vet hur man kör kod i en Jupyter Notebook kan du läsa [den här artikeln](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Uppgifter

* **Uppgift 1**: Ändra koden ovan för att hitta relaterade begrepp inom områdena **Big Data** och **maskininlärning**
* **Uppgift 2**: [Fundera över scenarier inom datavetenskap](assignment.md)

## Tack

Den här lektionen har skapats med ♥️ av [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->