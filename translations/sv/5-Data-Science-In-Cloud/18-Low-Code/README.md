# Datavetenskap i molnet: vägen med lite kod/och utan kod

## Introduktion

Du har övat på att samla in, analysera och kommunicera data. Använd nu samma
beslut i **Azure Machine Learning Studio** för att konfigurera ett klassiskt
tabellbaserat AutoML-experiment. AutoML testar algoritmer och inställningar; du avgör fortfarande
om data, mål och utvärdering är lämpliga.

Den lokala förberedelsen kan slutföras utan ett Azure-konto. Träning och
valfri distribution använder betalda resurser och kräver uttryckligt godkännande.
Dataskapande, begränsad träning, granskning av resultat och modellregistrering har
kontrollerats i en fullständig webbläsare. Valfri driftsättning klarade SDK- och HTTPS-kontroller,
men webbläsarens testpanel rapporterade ett nätverksfel. Distributions- och
valideringsposten nedan förklarar den begränsningen. UI-etiketter kan variera; använd de
länkade officiella guiderna och dokumentera skillnader i stället för att gissa dig igenom en
betald åtgärd.

[Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Lärandemål

Du kommer att beskriva ett klassificeringsproblem, granska en versionshanterad datatillgång,
konfigurera en liten AutoML-sökning och tolka dess valideringsresultat. Dessa
färdigheter kan användas i lektion 19:s arbetsflöde med Python SDK v2 på samma plattform.

Du får också lära dig att skilja träning från valfri inferens och att föra en
städningslogg. En lyckad åtgärd i gränssnittet är inget bevis för att en modell är
säker eller användbar för den avsedda populationen.

## Begreppslig grund

Ett **experiment** grupperar relaterade träningsjobb. Ett **jobb** är en specifik körning,
och dess **underordnade jobb** är försöken som testar olika modeller. En **data
tillgång** namnger en datamängd och version så att du senare kan spåra indata.

Vårt exempel använder den historiska datamängden Heart Failure Clinical Records.
`DEATH_EVENT` är dödsfall under uppföljningen bland patienter som redan hade hjärtsvikt
– inte en hjärtinfarkt och inte insjuknande i hjärtsvikt. Detta är endast en
övning för lärande, inte en medicinsk prediktionstjänst. Uppföljningsperioderna varierar,
kohorten är liten och en binär klassificeringsövning ersätter inte överlevnadsanalys
eller klinisk validering.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Förstå och förbered data

Börja med att avgöra vilka uppgifter som skulle finnas tillgängliga när en prediktion görs. I den här
övningen använder vi baslinjemätningar och utesluter uppföljningstid `time`.
Att inkludera ett mätvärde som blir känt först senare är **läckage av information vid
prediktionstillfället**: det kan få valideringen att se bättre ut utan att hjälpa en verklig prediktion.

Den ursprungliga CSV-filen har dessa 13 kolumner. Behåll numeriska binära kolumner som 0/1;
ändra dem inte godtyckligt till strängar eller booleska JSON-värden mellan
träning och inferens.

| Kolumn | Betydelse / enheter |
| --- | --- |
| `age` | Ålder i år |
| `anaemia` | Minskning av röda blodkroppar eller hemoglobin, kodad som 0/1 |
| `creatinine_phosphokinase` | CPK-enzymnivå, mcg/L enligt källbeskrivningen |
| `diabetes` | Diabetesindikator, 0/1 |
| `ejection_fraction` | Andelen blod som lämnar hjärtat vid varje sammandragning |
| `high_blood_pressure` | Hypertoniindikator, 0/1 |
| `platelets` | Trombocyter, kilotrombocyter/mL enligt källbeskrivningen |
| `serum_creatinine` | Serumkreatinin, mg/dL |
| `serum_sodium` | Serumnatrium, mEq/L |
| `sex` | Källans binära könskodning; dra inte slutsatser om en heltäckande könsdefinition |
| `smoking` | Rökindikator, 0/1 |
| `time` | Uppföljningsperiod i dagar; uteslut från baslinjens prediktorer |
| `DEATH_EVENT` | Dödsfall under uppföljningen, 0/1; mål, aldrig en indatafunktion |

Använd [UCI-datamängden](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([nedladdnings-ZIP-filen](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
En [Kaggle-spegel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
är en alternativ källa endast om CSV-filen stämmer med kontrollsumman nedan.
Ange [CC BY 4.0-erkännandet](https://creativecommons.org/licenses/by/4.0/)
och ange källan: Chicco och Jurman (2020), *Maskininlärning kan förutsäga
överlevnad hos patienter med hjärtsvikt utifrån enbart serumkreatinin och ejektionsfraktion
ensamt*. Den ursprungliga kliniska kohorten beskrivs i den länkade
dokumentationen för datamängden. Artikelns titel är inte ett kliniskt godkännande.

Den kontrollerade källan innehåller **299 rader, 203 nollor och 96 ettor i målet**. Dess CSV-fils
SHA-256 är:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Använd [de lokala förberedelseanvisningarna i lektion 19](../19-Azure/README.md#acquire-and-prepare-the-data)
för att få den exakta uppdelningen med 239 rader för träning och/60 rader för test. Att köra den lilla lokala
hjälpfunktionen är en valfri förberedelse för den här lektionen med lite kod, inte Azure SDK-träning.
En lärare kan tillhandahålla de förberedda mapparna och manifestet till deltagare som
föredrar ett helt UI-baserat arbetsflöde. Byt inte i tysthet ut datamängden mot en overifierad
variant.

Ladda endast upp `artifacts/train` mappen. Den innehåller `records.csv`, med 11
baslinjeprediktorer och `DEATH_EVENT`, samt en `MLTable` fil. `MLTable` är en liten
textfil med läsanvisningar: den anger CSV-filen och dess avgränsare,
kodning, rubriker och heltalstyp för `DEATH_EVENT`. CSV-text innehåller inte
kolumntyper. Utan en uttrycklig konvertering till heltal kan Studio härleda decimaltal som
etiketter och avvisa dem för klassificering, även när alla värden är 0 eller 1.
Studios **Table (mltable)** arbetsflöde kräver den här filen tillsammans med data;
det räcker inte att bara ladda upp CSV-filen.

Kontrollera att den här mappen bara innehåller de två filerna och att `time` har
tagits bort från CSV-filen. Behåll `artifacts/test/records.csv` och `request.json` lokala
för den slutliga utvärderingen. Det finns 19 positiva testfall. Ladda inte upp hela
artefaktmappen, eftersom den skulle blanda tränings- och testrader.

## 2. Konfigurera ett litet Studio-experiment

Innan du går in i Studio ska ni komma överens om en befintlig arbetsyta, prenumeration,/resurs
grupp, region, administratörsgodkända behörigheter, CPU-kvot, kostnadsbudget
och ansvarig för rensning. Skapa inte en arbetsyta eller begär en bred Owner-roll
bara för att kringgå ett behörighetsfel. Ett prenumerationserbjudande eller en kredit
garanterar inte att experimentet är kostnadsfritt.

Logga in på [Azure Machine Learning Studio](https://ml.azure.com) först efter
godkännande. Den [officiella handledningen utan kod](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
beskriver skärmarna för att skapa jobb, men använder en **annan datamängd**. En del av
distributionsexemplen på den sidan beskriver fortfarande ACI/med inaktiverad autentisering
för driftsättning; **använd inte de inställningarna här**. Vår valfria distribution följer i stället
den aktuella guiden för hanterade MLflow-slutpunkter.

Använd en fullständig webbläsare för interaktiv inloggning och slutför eventuella Windows Hello-,
säkerhetsnyckel- eller multifaktoruppmaningar där. Kontrollera **Profil** och **Byt
katalog** så att webbläsaren använder det godkända kontot, katalogen och prenumerationen.
Autentisering med Azure CLI är separat: en fungerande CLI-session bekräftar inte
vilket konto Studio använder.

1. Välj den godkända arbetsytan. Gå till **Redigering → Automatiserad ML → Nytt
   Automatiserat ML-jobb**. Den kontrollerade guiden grupperar inställningarna under **Tränings
   metod**, **Grundläggande inställningar**, **Uppgiftstyp och data**, **Uppgiftsinställningar**,
   **Beräkning** och **Granska**. Välj automatiserad träning om du blir ombedd att välja metod.
2. Under **Grundläggande inställningar**, namnger du ett experiment, till exempel `heart-failure-education`
   och ger jobbet ett unikt namn som du dokumenterar.
3. Under **Uppgiftstyp och data**, väljer du **Klassificering**. För en ny tillgång
   väljer du **Skapa** och ger den namnet `heart-failure-baseline-studio`. Om namnet
   redan finns låter du jobbvägvisaren vara öppen och öppnar arbetsytans **Data**
   lista på en annan webbläsarflik. Välj den befintliga tillgången och välj
   **Ny version** i stället för att skapa en dubblett med samma namn. I båda arbetsflödena behåller du
   **Table (mltable)** som typ och väljer sedan **Från lokala filer**.
4. Välj det godkända datalagret och därefter **Ladda upp mapp** och välj endast
   `artifacts/train`. Dess `MLTable` måste referera till `./records.csv` med kommatecken som
   avgränsare, UTF-8-kodning, rubriker på första raden och heltalskonvertering för
   `DEATH_EVENT`; förberedelsehjälpen skriver dessa inställningar. Bekräfta att båda
   filerna har laddats upp och att
   **Skriv över om den redan finns** är avmarkerat. Detta arbetsflöde använder `MLTable`
   läsanvisningarna i stället för en separat skärm för CSV-format.
5. Granska och skapa tillgången. En ny tillgång börjar med version `1`; en korrigering
   skapar en ny version. Dokumentera dess typ, ID och version. Gå tillbaka till jobbvägvisaren,
   välj **Uppdatera** datalistan och välj uttryckligen tillgången igen:
   en uppdatering kan behålla det tidigare valet. Skriv inte över filer
   som ligger till grund för en tidigare version. Det separata namnet förhindrar förväxling med lektion 19:s
   `heart-failure-baseline-train:1` MLTable. Kontrollera att källfilen har 239 rader
   och 12 numeriska kolumner, med båda målkategorierna och utan `time`, och granska
   kolumnerna som Studio läser in innan träningen.
6. Välj `DEATH_EVENT` som mål och kontrollera att Studio anger typen heltal,
   inte **Decimal**. Välj **AUCWeighted** som primärt mått
   (SDK-stavning: `AUC_weighted`). Välj **k-faldig korsvalidering** och ange
   **Antal korsvalideringar** till **3**. Om du ändrar datavalet kan detta fält
   återställas, så kontrollera det igen före inskickning. Låt **Testdata** vara
   **None**; använd inte den undanhållna testfilen för modellval.
7. Öppna **Visa ytterligare konfigurationsinställningar**. Avmarkera **Förklara bästa
   modell** och **Aktivera stapling av ensembler**. Inaktivera **Använd alla modeller som stöds
   modeller**, och välj sedan **LogisticRegression** och **RandomForest** under
   **Tillåtna modeller**. Lämna det valfria fältet **Positiv klassetikett** tomt för
   automatiskt val. Det är en modellinställning, inte ett inloggningsfält: stäng
   förslag från lösenordshanteraren och ta bort eventuella automatiskt ifyllda kontouppgifter.
   Spara inställningarna. Dokumentera en motsvarande blocklista om gränssnittet
   erbjuder det i stället.
8. Fäll ut **Begränsningar**. Ange **Maximalt antal försök** till **3**, **Maximalt antal samtidiga försök**
   till **1**, **Maximalt antal noder** till **1**, **Tidsgräns för experiment (minuter)** till **20**
   och **Tidsgräns för iteration (minuter)** till **15**. Det kontrollerade Studio-gränssnittet
   avvisar iterationstidsgränser under 15 minuter; kopiera inte SDK-exemplets
   femminutersgräns till det här fältet. Kontrollera om det visas meddelanden om fältvalidering
   innan du fortsätter.
9. Välj ett godkänt CPU- **beräkningskluster**, med minst **0**, högst **1** nod,
   och **120 sekunder** innan nedskalning vid inaktivitet. Använd inte en beräkningsinstans som körs permanent
   eller ogranskade standardinställningar för serverlös beräkning. Välj faktisk SKU
   först efter att ha kontrollerat minne, pris, regional kapacitet och kvot.
10. Granska alla inställningar innan du **skickar in träningsjobbet**. Om det aktuella gränssnittet inte kan
    uttrycka begränsningarna ska du avbryta före inskickning och använda den uttryckliga SDK v2-
    konfigurationen i lektion 19 i stället för att godta obegränsade standardinställningar.

Det kontrollerade Studio-gränssnittet visar en omkopplare för stapling, men ingen separat omkopplare för röstning.
Båda metoderna kombinerar tränade modeller; att endast inaktivera stapling visar inte
att röstning är inaktiverad. Ett jobb med röstningsensemble kan lägga till arbete efter
sökförsöken. SDK-profilen i lektion 19 inaktiverar uttryckligen båda metoderna och
använder femminutersgränser för försöken. Välj den profil som passar din godkända
budget i stället för att behandla konfigurationerna som likvärdiga.

Övervaka jobbet och kostnaden. Om körningen inte är klar efter 30 minuter väggtid ska du avbryta
den i Studio, verifiera avbrytandet och sedan rensa upp. Sökningens tidsgränser är ingen
hård utgiftsgräns: etablering, förklaringar och andra åtgärder kan ta extra tid
och medföra extra kostnader. En liten budget kan helt rimligt ta slut utan att en modell blir färdig.

## 3. Granska resultatet, inte bara topplistan

När det överordnade jobbet har statusen **Slutfört**, öppnar du **Modeller + underordnade jobb** och granskar
det valda försöks **mått**. Dokumentera ID:n för det överordnade jobbet och det underordnade jobbet, träningsdata-
versionen, den lösta miljöversionen, måttet och valideringsmetoden.
Granska förväxlingsmatrisen och återkallelsen för varje klass, liksom AUC.

”Bäst” betyder bäst bland de försökta modellerna enligt det här måttet – inte bäst möjligt,
opartisk eller kliniskt giltig. Funktionsförklaringar beskriver den anpassade modellens
beteende, inte orsakssamband. Att skapa förklaringar är ett valfritt
jobb med separat budget.

I det valda underordnade jobbets **Utdata + loggar**, letar du upp MLflow-modellmappen
som innehåller `MLmodel`, dess signatur, `conda.yaml`, `python_env.yaml`,
`requirements.txt` och den sparade modellen. Läs körningens metadata tillsammans med
funktionsnamnen; träningskörningen är separat från din lokala Python-
miljö.

Öppna det underordnade jobbets verktygsfält och välj **Fler kommandon → Registrera modell**. Välj den namngivna
utdata som innehåller mappen, bekräfta **MLflow** som typ och ange ett modell-
namn och version. Granska innan du väljer **Registrera**. Följ länken för lyckad registrering och kontrollera
modellens typ, version och länken **Skapad av jobb** mot det valda underordnade jobbet.
Om artefakterna saknas ska du undersöka jobbet i stället för att välja en annan
slumpmässig pickle. Jämför med
[den officiella registreringsguiden](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Valfri HTTPS-distribution och rensning

Du kan slutföra utbildningslektionen utan att låta en webbtjänst fortsätta köras.
Distribution är valfri och har separata kvot-/behörighets-/och budgetkrav.
Hanterade onlinetjänster kan debiteras även när inga förfrågningar kommer in.

Om du vill prova inferens använder du **Endpoints → Real-time endpoints → Create** och väljer
den registrerade MLflow-modellen. Välj **More options** i stället för att direkt
skicka in panelen för snabbdistribution: standardinställningen var markerad för tre instanser.
Under **Endpoint**, väljer du ett unikt namn, **Managed** compute och **Microsoft Entra
tokenbaserad (Azure AD)** autentisering (`aad_token`). Kontrollera att den inloggade
identiteten har behörighet att poängsätta. Granska distributions- och beräkningsinställningarna,
inklusive exakt en godkänd tjänstinstans, innan du skickar in något.

MLflow-distribution utan kod kan skapa en poängsättningsmiljö utifrån modellen.
Granska dess beroenden och organisationens godkända paketkällor innan du
tillåter en version. Lektion 19 tillhandahåller i stället en matchad Microsoft-kurerad
miljö med en uttrycklig poängsättningsadapter och verifierar de nedladdade modell-
artefakterna.

I den avancerade guiden har steget **Code + environment** en växel för **Customize environment
och poängsättningsskript** . För den uttryckliga vägen väljer du
[poängsättningsadaptern från lektion 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) och den exakta kurerade
miljöversion som registrerats för modellen. Ersätt den inte med den senaste versionen i väljaren. I det granskade gränssnittet
visades `ai-ml-automl:65` , men
filtrering efter modellens matchade version `41` gav inga resultat. Den
versionshanterade registerwebbsidan och SDK-referensen fanns fortfarande tillgängliga. Om den version eller de autentiseringsinställningar som krävs inte är tillgängliga i guiden ska du avbryta innan
och i stället använda den uttryckliga SDK-konfigurationen från lektion 19 efter godkännande. Du ska inte
**Deploy** och använda den uttryckliga SDK-konfigurationen från lektion 19 efter godkännande. Du ska inte
inaktivera autentisering eller skapa en ersättningsmiljö som inte har granskats.

Anteckna om distributionen skapades via Studio eller SDK. Kontrollera sedan
den faktiska tjänstemiljön och modellsignaturen mot begäran med 11 egenskaper.
Vänta tills distributionen har statusen **Succeeded**; i det granskade gränssnittet
visades inte **Test** medan distributionen fortfarande skapades. Öppna **Test**,
välj uttryckligen den avsedda distributionen och klistra in den förberedda `request.json`.
Det här kortare exemplet visar samma struktur med en rad:

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

Raden ovan är syntetisk och visar endast strukturen. Ta aldrig med målvariabeln
eller uppföljningsperioden i begäran. Det här `input_data` formatet matchar MLflows distribution utan kod
och adaptern från lektion 19; andra anpassade skript kan kräva ett annat format. Kontrollera att
slutpunkts-URI:n börjar med
HTTPS **TLS-verifiering är aktiverad och**, klistra aldrig in autentiseringsuppgifter i en sparad notebook.
klistra aldrig in autentiseringsuppgifter i en sparad notebook.

Välj **Test** och granska det faktiska svaret. Om panelen visar
**Network Error**, ska du inte räkna meddelandet som en prediktion eller ändra
autentisering, TLS eller webbläsarskydd för att få det att försvinna. Dokumentera
webbläsarfelet separat från eventuella auktoriserade SDK-/HTTPS-kontroller. Under
valideringen lyckades en begäran med en rad från den reserverade testmängden via
autentiserad HTTPS, men samma begäran i Studio visade
**Failed to test model: Network Error**.

Förvänta dig en klassetikett per rad, inte en garanterad `[true, false]` sekvens. En nolla
betyder att den tränade modellen valde klassen ”ingen registrerad död under uppföljningsperioden”;
det intygar inte att en person är säker eller inte kommer att få en hjärtinfarkt. Använd
de faktiska etiketterna i den undanhållna testmängden en gång för att rapportera noggrannhet, recall och en baslinje baserad på majoritetsklassen. Dokumentera osäkerheten i stället för att justera modellen efter den slutliga testmängden.
Dokumentera osäkerheten i stället för att justera modellen efter den slutliga testmängden.

Efter testning – eller efter en misslyckad distribution – tar du bort **endast den här övningens**
slutpunkt och distributioner. Avbryt oavslutade jobb, ta bort det dedikerade träningsklustret och stoppa
ta bort beräkningsinstanser som skapats separat. Kontrollera att dessa/namn saknas och att inga noder körs. Spara ett kvitto på rensningen. Uppladdade
data, modellresurser, lagring, registeravbildningar och loggar kan fortfarande debiteras;
att arkivera resurser innebär inte att deras data har raderats. Radering av hela resursgruppen
kräver separat bekräftelse på att alla resurser tillhör den här övningen.
Radering med mjuk borttagning i Azure ML kan reservera ett borttaget arbetsytenamn. Använd ett
nytt namn för en ny tillfällig övning i stället för att återställa eller rensa en
arbetsyta vars ägarskap du inte har verifierat.
arbetsyta vars ägarskap du inte har verifierat.

## Sätta ihop helheten

Studio och SDK v2 uttrycker samma ML-beslut, även när deras guider för dataresurser
skiljer sig åt. Spara originalets datahash, manifestet för den förberedda uppdelningen och de exakta
resurs-ID:na/versionerna, jobb-/miljö-/och modell-ID:na, utvärderingen och rensningen tillsammans.

Den 11 december 2026 laddade genomgången i den fullständiga webbläsaren upp de förberedda tränings-
data, skapade en korrigerad version av en resurs med heltalsmål och skickade in ett begränsat
Studio-jobb. Det slutfördes på cirka 12 minuter. Resultattavlan innehöll två
RandomForest-försök och en vinnande VotingEnsemble, med korsvalideringsbaserad
viktad AUC **0.7644**. Vinnarens mätvärden, MLflow-filer och körningsmetadata
granskades innan modellen registrerades via Studio.

Den råa förväxlingsmatrisen slog samman de tre valideringsvecken. Raderna visar sanna
etiketter och kolumnerna förutsagda etiketter:

| Sann klass | Förutsagd 0 | Förutsagd 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

För klass 1 är **recall** andelen faktiska positiva fall som hittas:
`38 / (39 + 38)`, eller **49.35%**. Det är en användbar varning för att inte bedöma
modellen enbart utifrån AUC. Dessa antal beskriver raderna i korsvalideringen av träningsdata,
inte den undanhållna testmängden med 60 rader. Kvoter beräknade från sammanlagda antal kan också
skilja sig från Studios medelvärden av mätvärdena per veck.

Guiden för slutpunkter granskades separat: Entra-autentisering och ett anpassat
poängsättningsskript var tillgängliga, men den exakta kurerade körningsmiljön fanns inte med.
Den godkända SDK-reservlösningen distribuerade Studio-registrerade modellen med kursens
adapter och exakta körningsmiljö. Både SDK-anrop och autentiserad HTTPS gav
samma 60 prediktioner för den undanhållna testmängden. Förfrågningar med saknade kolumner och för stora heltalsvärden
avvisades med HTTP 424 och modellstatus 400 och räknades inte som prediktioner.

På den orörda testmängden var noggrannheten **71.67%**, jämfört med en **68.33%**
baslinje baserad på majoritetsklassen. Recall för dödsklassen var **26.32%** (5 av 19 fall);
recall för klassen utan dödsfall var **92.68%** (38 av 41). Detta är andra rader och
mätvärden än korsvalideringsresultaten ovan. Endast klassetiketter
samlades in, så ingen AUC för den undanhållna testmängden beräknades.

Den inbyggda fliken Test granskades efter distributionen. En begäran som användaren startade
visade **Failed to test model: Network Error**, så inferens i webbläsaren är fortfarande
overifierad trots att tjänstekontrollerna lyckades. Detta är inte ett påstående om
distribution enbart via gränssnittet eller om att gränssnittet fungerade från början till slut. Se lektion 19 för resultaten från den separat
SDK-tränade modellen. Du måste fortfarande verifiera din egen kvot, dina behörigheter, miljö-
kompatibilitet, distribution, kostnad och rensning; en
tidigare kontroll är ingen garanti och utgör ingen klinisk validering.

## Övningsdags

Slutför [uppgiften](assignment.md). Om molnåtkomst inte är tillgänglig skickar du in
ett datakontrakt och en kommenterad konfigurationsplan där de praktiska stegen uttryckligen
markeras som blockerade; hitta inte på skärmbilder eller mätvärden.

Mer bakgrund om klassisk ML finns i Microsofts
[klassificeringskurs ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Den kompletterar utvärderingsbegreppen utan att ändra plattformen i den här lektionen.

Om du vill utforska ett separat valfritt ämne kan du läsa Microsofts
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).
Lektionerna om generativa AI-program ersätter inte det här klassiska Azure ML-
Studio-experimentet och lägger inte till några krav i uppgiften.

## Genomgång av lösningen

Jämför din konfiguration med tabellen och de begränsade jobbinställningarna i
[lektion 19](../19-Azure/README.md). Referensen innehåller kontroller av lokala förfrågningar
och ett valfritt, skyddat Azure-arbetsflöde. En annan vinnande algoritm eller
prediktion är inte i sig ett fel.

Kontrollera i stället att målvariabeln/och egenskaperna är korrekta, att testmängden hölls undan,
att mätvärdena är ändliga, att härkomsten är dokumenterad och att rensningen är verifierad. Saknad kvot
eller en misslyckad träningskörning ska dokumenteras ärligt.

## Kunskapskontroll

1. Varför ska en uppföljningsmätning uteslutas från en baslinjeprediktion?
2. Varför visar inte ett högt validerings-AUC att modellen är kliniskt användbar?

## Sammanfattning av kapitlet

Du kopplade beslut om datauppsättningen till Studios AutoML-arbetsflöde och lärde dig att
skilja ett litet utbildningsexperiment från ett operativt system. I
nästa lektion uttrycker du samma beslut med det SDK v2 som stöds.

[Quiz efter föreläsningen](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Repetition och självstudier

Källor granskade 11 december 2026:

- [Konfigurera AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Hanterade MLflow-slutpunkter och indataformat](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Autentisera onlineslutpunkter](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI-datauppsättning och attribuering](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Äldre skärmbilder i databasen är historiska illustrationer, inte belägg
för hur det aktuella gränssnittet fungerar. Det antyds inte att Azure Container Instances ska tas ur bruk;
kursen använder nu autentiserade hanterade slutpunkter.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->