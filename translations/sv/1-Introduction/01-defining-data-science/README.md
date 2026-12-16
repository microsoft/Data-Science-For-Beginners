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
En viktig faktor är <b>hur man lagrar</b> uppgifterna, det vill säga hur man strukturerar dem så att de kan bearbetas snabbare. Det finns olika typer av databaser som lagrar strukturerade och ostrukturerade data, som <a href="../../2-Working-With-Data/README.md">vi kommer att ta upp i vår kurs</a>.
</dd>
<dt>Big data</dt>
<dd>
Ofta behöver vi lagra och bearbeta mycket stora mängder data med en relativt enkel struktur. Det finns särskilda metoder och verktyg för att lagra dessa data distribuerat i ett datorkluster och bearbeta dem effektivt.
</dd>
<dt>Maskininlärning</dt>
<dd>
Ett sätt att förstå data är att <b>bygga en modell</b> som kan förutsäga ett önskat resultat. Att utveckla modeller utifrån data kallas <b>maskininlärning</b>. Du kanske vill ta en titt på vår <a href="https://aka.ms/ml-beginners">Kursplan i maskininlärning för nybörjare</a> för att lära dig mer om det.
</dd>
<dt>Artificiell intelligens</dt>
<dd>
Artificiell intelligens (AI) utvecklar system som utför uppgifter som resonemang, perception och språkbehandling. Vissa metoder använder inlärda modeller, andra använder explicita regler. Maskininlärning är ett område inom AI. Dessa system kan hjälpa till att extrahera strukturerad information från text eller bilder, men deras förutsägelser visar inte på mänsklig förståelse.
</dd>
<dt>Visualisering</dt>
<dd>
Enorma mängder data är obegripliga för en människa, men när vi skapar användbara visualiseringar med hjälp av dessa data kan vi lättare förstå dem och dra slutsatser. Därför är det viktigt att känna till många sätt att visualisera information – något som vi går igenom i <a href="../../3-Data-Visualization/README.md">avsnitt 3</a> av vår kurs. Närliggande områden omfattar även <b>infografik</b>, och <b>människa–datorinteraktion</b> i allmänhet. 
</dd>
</dl>

## Datatyper

Som vi redan har nämnt finns data överallt. Det är användbart att skilja mellan **strukturerade** och **ostrukturerade** representationer. Strukturerade data följer ett definierat schema, ofta i form av en tabell eller en samling tabeller. Ostrukturerat innehåll, såsom löptext eller en bild, följer inte direkt ett tabellschema. **Semistrukturerade** data använder funktioner som namngivna fält eller taggar utan att nödvändigtvis följa en enda fast tabellayout. En fil kan innehålla vilken som helst av dessa representationer.

| Strukturerad                                                                   | Semistrukturerad                                                                                | Ostrukturerad                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lista över personer med deras telefonnummer                                      | Wikipedia-sidor med länkar                                                                     | Text från Encyclopaedia Britannica        |
| Temperatur i alla rum i en byggnad varje minut under de senaste 20 åren | Samling vetenskapliga artiklar i JSON-format med författare, publiceringsdatum och sammanfattning | Fildelning med företagsdokument     |
| Antal besökare som går in i en byggnad per timme                              | Internetsidor                                                                                 | Bilder som används med tillstånd             |

## Var man hittar data

Det finns många möjliga datakällor, och det går inte att räkna upp dem alla! Men låt oss nämna några vanliga ställen där du kan hitta data:

* **Strukturerade**
  - **Sakernas internet** (IoT), inklusive data från olika sensorer, till exempel temperatur- eller trycksensorer, ger en mängd användbara data. Till exempel kan vi automatiskt styra uppvärmning och belysning för att minimera kostnaderna om en kontorsbyggnad är utrustad med IoT-sensorer. 
  - **Enkäter** som vi ber användare att fylla i efter ett köp eller efter att ha besökt en webbplats.
  - **Beteendeanalys** kan till exempel hjälpa oss att förstå hur långt en användare tar sig på en webbplats och vad som är den vanligaste anledningen till att lämna webbplatsen.
* **Ostrukturerade**
  - **Texter** kan vara en rik källa till insikter, till exempel en övergripande **sentimentpoäng**, eller utvinning av nyckelord och semantisk betydelse.
  - **Bilder** eller **video**. En video från en övervakningskamera kan användas för att uppskatta trafiken på vägen och informera människor om eventuella trafikstockningar.
* **Semistrukturerade**
  - Webbserver **loggar**, såsom JSON-poster, kan hjälpa till att räkna förfrågningar till olika sidor. Enbart tidsstämpeln för en förfrågan säger oss inte hur länge någon läste en sida.
  - **Poster från sociala nätverk** kan beskriva kontakter och interaktioner. De fastställer inte någons personlighet eller avsikter. Samla in och analysera personuppgifter endast när det finns ett lämpligt syfte och tillstånd.

När du känner till olika möjliga datakällor kan du fundera på olika situationer där datavetenskapliga metoder kan användas för att bättre förstå läget och förbättra affärsprocesser. 

## Vad du kan göra med data

Inom datavetenskap fokuserar vi på följande steg i dataresan:

<dl>
<dt>1) Datainsamling</dt>
<dd>
Det första steget är att samla in data. I många fall kan det vara en enkel process, till exempel när data skickas från en webbapplikation till en databas, men ibland behöver vi använda särskilda tekniker. Data från IoT-sensorer kan till exempel vara överväldigande stora mängder, och det är god praxis att använda bufferttjänster som IoT Hub för att samla in all data innan den bearbetas vidare.
</dd>
<dt>2) Datalagring</dt>
<dd>
Det kan vara en utmaning att lagra data, särskilt när det handlar om stordata. När vi bestämmer hur data ska lagras är det klokt att tänka på hur vi vill kunna söka i data i framtiden. Det finns flera sätt att lagra data:
<ul>
<li>En relationsdatabas lagrar en samling tabeller och använder ett särskilt språk som kallas SQL för att söka i dem. Tabeller organiseras vanligtvis i olika grupper som kallas scheman. I många fall behöver vi omvandla data från dess ursprungliga format så att den passar schemat.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> system kan lagra dokument, nyckel-värde-par, grafer eller andra modeller. Azure Cosmos DB for NoSQL lagrar till exempel JSON-dokument och stöder SQL-liknande frågor. Validering av schema, kopplingar och begränsningar för relationer varierar mellan produkter; ett flexibelt schema eliminerar inte behovet av att validera data.</li>
<li>En <a href="https://en.wikipedia.org/wiki/Data_lake">datasjö</a> kan innehålla strukturerade, semistrukturerade och ostrukturerade data i ursprunglig eller bearbetad form. Stora datamängder kan kräva distribuerad bearbetning. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, till exempel, är ett kolumnorienterat format för strukturerade tabelldata som ofta lagras i en datasjö.</li>
</ul>
</dd>
<dt>3) Databearbetning</dt>
<dd>
Det här är den mest spännande delen av dataresan och innebär att data omvandlas från sitt ursprungliga format till ett format som kan användas för visualisering/modellträning. När vi arbetar med ostrukturerade data, till exempel text eller bilder, kan vi behöva använda AI-tekniker för att extrahera <b>egenskaper</b> från data och därmed omvandla dem till strukturerad form.
</dd>
<dt>4) Visualisering / Mänskliga insikter</dt>
<dd>
Ofta behöver vi visualisera data för att förstå den. Olika visualiseringar kan avslöja mönster, luckor eller överraskande värden. Statistiska tekniker hjälper till att bedöma hypoteser och kvantifiera samband, men en observerad korrelation visar inte att det finns ett orsakssamband.
</dd>
<dt>5) Träna en prediktiv modell</dt>
<dd>
Eftersom det yttersta målet med datavetenskap är att kunna fatta beslut baserade på data, kan vi vilja använda tekniker inom <a href="http://github.com/microsoft/ml-for-beginners">maskininlärning</a> för att bygga en prediktiv modell. Vi kan sedan använda den för att göra förutsägelser med nya datamängder med liknande struktur.
</dd>
</dl>

Beroende på vilka data det handlar om kan förstås vissa steg saknas (till exempel om vi redan har data i databasen eller inte behöver träna någon modell), och vissa steg kan upprepas flera gånger (till exempel databearbetning).

## Digitalisering och digital omvandling

Under det senaste decenniet har många företag börjat förstå hur viktiga data är när affärsbeslut ska fattas. För att tillämpa datavetenskapliga principer i en verksamhet behöver man först samla in data, det vill säga omvandla affärsprocesser till digital form. Detta kallas **digitalisering**.  Att tillämpa datavetenskapliga metoder på dessa data för att vägleda beslut kan leda till betydande produktivitetsökningar (eller till och med en förändring av verksamhetens inriktning), vilket kallas **digital omvandling**.

Låt oss ta ett exempel. Anta att vi har en kurs i datavetenskap (som den här) som vi ger online till studenter och vill använda datavetenskap för att förbättra. Hur kan vi göra det?

Vi kan börja med att fråga: ”Vad kan digitaliseras?” Det enklaste vore att mäta hur lång tid varje student behöver för att slutföra varje modul och mäta vilka kunskaper de fått genom att ge ett flervalsprov i slutet av varje modul. Genom att beräkna den genomsnittliga tiden för alla studenter kan vi ta reda på vilka moduler som orsakar störst svårigheter och arbeta med att förenkla dem.

> Du kan invända att den här metoden inte är idealisk eftersom modulerna kan vara olika långa. Det är förmodligen mer rättvist att dela tiden med modulens längd (mätt i antal tecken)och jämföra de värdena i stället.

När vi börjar analysera resultaten från flervalsprov kan vi försöka ta reda på vilka begrepp eleverna har svårt att förstå och använda den informationen för att förbättra innehållet. För att göra det behöver vi utforma proven så att varje fråga kopplas till ett visst begrepp eller kunskapsområde.

Vi skulle också kunna jämföra mönster för slutförande under olika lärandeförhållanden, till exempel enhetstyp eller tillgång till en lugn studieplats, när den informationen kan samlas in på ett lämpligt sätt. Enbart tiden det tar att slutföra kursen mäter inte förmåga: tidigare erfarenhet, tillgänglighet, avbrott och uppkoppling kan alla påverka den. Kombinera mätningarna med frivillig återkoppling från deltagarna innan kursen ändras, i stället för att utesluta deltagare på grund av ålder eller någon annan demografisk kategori.

## Lärandemål och förkunskaper

Du kommer att beskriva datavetenskapsprocessen, skilja en observation från en välgrundad slutsats och följa ett texteexempel från insamling till visualisering. Inga förkunskaper i statistik krävs; grundläggande Python är till hjälp för den valfria notebooken. Använd den huvudsakliga [installationsguiden](../../INSTALLATION.md).

Innan du samlar in data bör du fastställa syftet, behörigheterna och lagringstiden. En användbar analys kan stanna vid en tydlig visualisering eller ett beslut; det är inte alltid nödvändigt att träna en prediktiv modell.

## 🚀 Utmaning

### Konfiguration och förväntat resultat

Följ rotens [installationsguide](../../INSTALLATION.md) och installera dess beroenden innan du väljer kärna för din notebook. Kör varje notebook från sin egen katalog. Åtkomst till Wikipedia i realtid krävs som standard; notebooken förklarar hur du anger en sparad HTML-artikel med `WIKIPEDIA_HTML` när du är offline. En artikel som inte är tillgänglig innebär ett blockerat insamlingssteg, inte en tom analys som slutförts utan fel.

Anteckningsboken skapar icke-tom artikeltext, nyckelordspoäng, ett stapeldiagram och ett ordmoln i `outputs` (eller `COURSE_OUTPUT_DIR`). Den skriver aldrig över den versionshanterade illustrationen. Den [referensanteckningsboken](solution/notebook.ipynb) analyserar maskininlärning; rangordningarna beror på den hämtade artikeln. Jämför minst tre fraser och förklara varför en nyckelordspoäng inte är en vetenskaplig slutsats.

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