# Datavetenskap i molnet: Azure Machine Learning SDK v2

## Introduktion

I lektion 18 använde du Azure Machine Learning Studio för att beskriva ett tränings
experiment. Här beskriver du samma klassiska tabulära klassificeringsuppgift i
Python. Plattformen är fortfarande **Azure Machine Learning**, inte en annan AI
tjänst.

Börja lokalt: du kan validera data och skapa SDK-objekt utan att logga
in eller spendera pengar. Träning och valfri distribution är separata, uttryckligen
auktoriserade steg. **Offlinekontroller bevisar inte att ett molnjobb eller en slutpunkt
fungerar.**

[Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Lärandemål

Du kopplar livscykelns steg för insamling, analys och underhåll till
versionshanterade Azure ML-tillgångar. En version är en namngiven ögonblicksbild som gör det möjligt
att identifiera vilka indata som gav ett resultat.

När lektionen är slut kan du förbereda en uppdelning som förebygger dataläckage, beskriva ett avgränsat AutoML-
jobb, spåra data/jobb/miljö/och modellens härkomst samt förklara hur man testar och
tar bort en valfri autentiserad hanterad slutpunkt.

## Konceptuell grund

Målet `DEATH_EVENT` betyder **död under uppföljningsperioden bland patienter med hjärt
svikt**. Det betyder inte en hjärtinfarkt eller att hjärtsvikt har uppstått. Den här
lilla historiska datamängden är avsedd för utbildning, inte för diagnos, triage eller behandling.
De varierande uppföljningsperioderna och det utvalda urvalet begränsar generaliserbarheten.

Vi utelämnar `time` (uppföljningstidens längd) från prediktorerna eftersom den inte är känd vid den
föreslagna tidpunkten för baslinjeprediktionen. Att ta bort den gör inte den här övningen
till en validerad klinisk modell. Se [lektion 18](../18-Low-Code/README.md) för
betydelserna hos funktionerna, källhänvisning och motsvarande Studio-inställningar.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Förbered din lokala miljö

Använd kursens Python-miljö för anteckningsböcker. Installera den ytterligare
[molnprofilen](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) i en isolerad miljö, inte i den
miljö som kör ett produktionsprogram. Python 3.10–3.13 uppfyller dessa
krav för klientpaketet; den fjärrhanterade AutoML-träningsmiljön
är en annan miljö.

De stabila offentliga versionerna som kontrollerades den **11 december 2026** är
`azure-ai-ml==1.35.2` och `azure-identity==1.27.1`. ”SDK v2” är API-generationen;
paketets `1.x` version gör **inte** att det blir SDK v1. Den utfasade
`azureml.core`/`azureml-sdk` sökvägen används inte. Kopiera inte dess `AutoMLConfig`,
`AciWebservice` eller `Model.deploy` exempel till den här anteckningsboken.

Från `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Dessa tester skapar och serialiserar faktiska SDK-entiteter med nätverk blockerat.
De avvisar även felaktigt formaterade indata för poängsättning. De autentiserar inte, skickar inte
jobb och validerar inte tjänstebehörigheter.

### Hämta och förbered data

Hämta [ZIP-filen UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
och packa upp den till `heart_failure_clinical_records_dataset.csv` i `artifacts/source`.
Alternativt kan du hämta samma byteföljd från [kursens Kaggle-spegel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Ladda inte upp personuppgifter om patienter. Källans byteföljd kontrollerades mot denna SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Skriptet [för databeredning](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) kontrollerar denna kontrollsumma, de 13 käll
kolumnerna, ändliga numeriska värden, 299 rader och målvärdenas antal (203 nollor, 96 ettor).
En annan nedladdning måste undersökas, inte tyst accepteras som version 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Det skriver 239 träningsrader och 60 reserverade testrader, en `MLTable` fil bredvid varje CSV-fil,
`request.json` och `data-manifest.json`. En MLTable beskriver hur en tabell ska läsas.
Varje fil konverterar uttryckligen `DEATH_EVENT` till ett heltal: CSV-text deklarerar inte
kolumntyper, och Studio avvisar härledda decimala målvärden för
klassificering. Den här läsanvisningen skriver inte om CSV-värdena.
SDK:t laddar upp mappen endast när du uttryckligen registrerar data.

Uppdelningen använder startvärdet 42 inom varje målkategori, med 19 positiva testfall.
Håll den testuppsättningen utanför modellvalet. De förberedda CSV-filerna innehåller 11 prediktorer för baslinjen
plus målvärdet; ingen av dem innehåller `time`.

### Öppna anteckningsböckerna

Kör [den vägledda anteckningsboken](notebook.ipynb) från den här lektionskatalogen. Den börjar
med syntetiska indata enbart för att testa begärandeformatet, inte för att simulera kliniska
belägg. Kör [referensanteckningsboken](solution/notebook.ipynb) från `solution`;
den hittar den överordnade hjälpfunktionen och artefakterna uttryckligen.

Alla molnväxlar i referensen är som standard inställda på `False`. Låt dem vara inaktiverade tills följande
villkor är uppfyllt. Använd inte ”Kör alla” efter att du aktiverat molnåtgärder.

## 2. Auktorisera en liten träningskörning

Använd en befintlig, uttryckligen godkänd Azure ML-arbetsyta. Kom överens om prenumeration,
resursgrupp, region, administratörsgodkända behörigheter, CPU-kvot och
budget innan du loggar in. Anteckningsboken skapar aldrig någon arbetsyta och
tilldelar inte roller. Be administratören om endast de nödvändiga behörigheterna för arbetsytans data/jobb,
beräkning och (vid behov) slutpunktsåtgärder, inte ägaråtkomst för hela prenumerationen.

Efter auktorisering autentiserar du med Azure CLI på din dator och väljer
den godkända prenumerationen. Referensen använder `AzureCliCredential` så att den
använder den avsiktliga inloggningen i stället för att prova orelaterade autentiseringsuppgifter. Ange
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` och
`AZUREML_TRAINING_SKU` i ditt lokala skal. Dessa identifierare är konfiguration,
inte hemligheter; lägg aldrig token eller autentiseringsuppgifter i en anteckningsbok.

SKU:n är ett medvetet val efter kontroll av regional tillgänglighet, minne,
pris och kvot. En CPU-storlek som `Standard_DS3_v2` är ett exempel, inte ett
löfte om kapacitet eller ett fast pris.

| Inställning | Kursens standardvärde | Varför |
| --- | --- | --- |
| Träningsnoder | Minst 0, högst 1 | Skala ned inaktiv träningsberäkning. |
| Nedskalning vid inaktivitet | 120 sekunder | Undvik en alltid aktiv miniminod. |
| Samtidiga provkörningar | 1 | Begränsa antalet samtidiga träningskörningar. |
| AutoML-tidsgräns / tidsgräns för provkörning | 20 / 5 minuter | Begränsa sökningen; det finns ingen garanti för en användbar modell. |
| Provkörningar / valideringsveck | 3 / 3 | Liten sökning med korsvalidering enbart på träningsdata. |
| Ensemble / förklarbarhetsjobb | Inaktiverade från början | Undvik extra arbete utöver den huvudsakliga tidsgränsen. |
| Beräkningsinstans för anteckningsbok | Krävs inte | Orkestrera lokalt i stället för att hyra ytterligare en virtuell dator. |
| Onlinedistribution | Av | Tillhandahållen inferens kan debiteras även när den är inaktiv. |

Tidsgränser är inte ett kostnadstak: kö,/etablering, lagring och rensning kan
förlänga den faktiska tiden. Referensen avbryter dessutom ett oavslutat tränings
jobb efter ett lokalt övervakningsfönster på 30 minuter. Övervaka Cost Management och
jobbet i Studio; att koppla från anteckningsboken **avbryter** inte fjärrarbetet.

## 3. Skapa, granska och spåra jobbet

Hjälpfunktionen skapar ett jobb utan att skicka det till Azure. Börja med ett litet objekt:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Referensen registrerar den förberedda mappen som en uttryckligen versionshanterad MLTable,
och skickar sedan det returnerade tillgångs-ID:t till den här funktionen. Den använder klassificering,
`AUC_weighted` och korsvalidering med tre veck. AUC mäter rangordning över
trösklar; det är inte en kalibrerad individuell sannolikhet eller ett kliniskt godkännande.
Granska även klasspecifik återkallelse, förväxlingsmatris och begränsningar hos populationen.

När ett **slutfört** överordnat jobb har körts använder du Studio-funktionen **Models + child jobs** för att granska
den valda provkörningen. Anteckna dess exakta underordnade jobbnamn och ett ändligt primärmått
mellan 0 och 1. Välj inte genom att granska de reserverade testresultaten. Referensen
ber dig uttryckligen granska det underordnade jobbet i stället för att införa en
andra lokal AutoML-/MLflow-körmiljö.

I **Outputs + logs**, kontrollerar du att `outputs/mlflow-model` mappen innehåller
`MLmodel`, modellsignaturen och dess `conda.yaml`. Anteckningsboken registrerar
den mappen, inte en gissad pickle-fil, med ett uttryckligt modellnamn och en version.
Därefter hämtar den den registrerade modellen via modellens tillgångs-API och kontrollerar
funktionssignaturen, beroendefilens plats och filernas hashvärden utan att
avserialisera modellen. Därmed undviks även `jobs.download()`, som internt anropar
hämtning av underordnade jobb som inte stöds för vissa AutoML-körningar.
Den kontrollerar att det valda jobbet är ett slutfört underordnat jobb som listas under detta överordnade jobb.
Vissa AutoML-underordnade jobb kan listas via SDK:t men inte hämtas med
`jobs.get(child_name)`. Referensen använder listningen, inte den hämtning
som inte stöds. Om listningen utelämnar miljön kopierar du det valda jobbets lösta
versionshanterade **miljö** referens från Studio till `REVIEWED_ENVIRONMENT_ID`.
Ersätt inte med en gissad version eller en `latest` etikett.

Referensen slår upp den exakta miljöversionen i dess register eller den
aktuella arbetsytan; ett korrekt utformat men obefintligt ID räcker inte.
Den registrerar det lösta miljö-ID:t och dess proveniens tillsammans med data-,
överordnat jobb-, underordnat jobb- och modell-ID:n i `lineage.json`. Bevara miljö
definitionen, den genererade träningskoden och modellens beroendefiler tillsammans med körningens
underlag. Det hävdas inte att den manuellt granskade miljöreferensen har
härletts automatiskt från SDK:t.

Referensen vägrar att skriva över en befintlig `lineage.json`. Innan du startar
en ny körning ska du slutföra och verifiera rensningen och sedan bevara kvittot under dess körnings
ID i din underlagskatalog. Ta aldrig bort ett oavslutat kvitto bara för att kringgå
den här kontrollen; det hjälper dig att hitta resurser efter en misslyckad session i anteckningsboken.

AutoML väljer sin hanterade träningsmiljö; ett lokalt låst SDK låser inte
den fjärrkörda körmiljön. Ersätt den inte med en påhittad ”senaste”-avbildning.
För strikt reproducerbar omskolning bör du granska den exporterade träningskoden och
den lösta miljön innan du skapar ett separat kommandojobb.

## 4. Valfri hanterad HTTPS-inferens och rensning

Referensen kombinerar en registrerad MLflow- `python_function` modell med en
[uttrycklig poängsättningsadapter](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) och den lösta tränings
miljön. För det här AutoML-exemplet använder du den matchande Microsoft-kurerade
miljön och verifierar att den stöder den exporterade modellen och inferens
servern. Hitta inte på en avbildningstagg och installera inte paket i en ogranskad
containerbyggnad.

Detta är den dokumenterade vägen för anpassad poängsättning, inte automatisk generering
av en miljö utan kod. Adaptern läser in den verifierade modellen en gång, hämtar funktionernas namn
från modellsignaturen, validerar begäranden och returnerar numeriska klassetiketter.
Den installerar inga paket. Att bara ange en träningsmiljö
bevisar inte att en automatiskt genererad inferenscontainer startar.

Kontrollera [kvotreservationen för hanterad slutpunkt](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
inte bara antalet kärnor i en virtuell dator. För SKU:er som omfattas av en instansreserv på 20 %
kräver en instans kvot för två efter avrundning uppåt. En fyrkärnig DS3_v2
krävde därför åtta tillgängliga kärnor i familjekvoten vid valideringen, inte sex. Välj
en godkänd SKU som uppfyller både minnesbehoven vid körning och den faktiska kvoten;
kringgå inte kontrollen och anta inte att en mindre instans alltid fungerar.

Hjälpfunktionen kontrollerar hämtade artefakters hashvärden igen före distribution. Kontrollera
modellsignaturen innan du skickar den förberedda `input_data` JSON-filen. Ett genererat
poängsättningsskripts `Inputs` omslag är ett **annat** kontrakt.

Med separat godkänd kvot för servering/och budget anger du `AZUREML_SERVING_SKU` och
aktiverar distribution. Den hanterade slutpunkten använder Microsoft Entra-autentisering,
(`aad_token`)en instans och HTTPS. Den anropande identiteten behöver också
lämplig behörighet för poängsättning via slutpunkten. Inaktivera inte TLS-verifiering och
skriv inte ut bearer-token. Anteckningsboken verifierar en HTTPS-poängsättnings-URI, anropar den
angivna distributionen och kontrollerar ett resultat mellan 0 och 1/per indata. Den utlovar aldrig
några särskilda etiketter. Begäranden med saknade kolumner ska underkännas vid validering; Azure kan
returnera HTTP 400/eller 422 direkt, eller HTTP 424 med en modellfelsrubrik som anger
400/422. Autentiseringsfel är inte giltiga tester av felaktigt formaterade indata.
När distributionen misslyckas försöker hjälpfunktionen spara diagnostikloggar lokalt
före rensningen. Håll dessa privata. Ett fel vid containerstart kräver diagnostik av körmiljön,
inte svagare autentisering eller antagandet att kvoten är orsaken.

Använd de reserverade etiketterna en gång för att rapportera träffsäkerhet och klasspecifik återkallelse,
inklusive baslinjen för majoritetsklassen och den lilla teststorleken. Upprepad
justering mot denna testuppsättning skulle göra den till ytterligare en valideringsuppsättning. Valfria modell
förklaringar kräver extra arbete och förklarar den anpassade modellen, inte orsakssamband.

Kör den uttryckligen bekräftade rensningen i referensen även efter fel. Den
tar endast bort slutpunkten och träningsklustret med de unika namnen
och ägartaggarna för den här körningen. Borttagning av slutpunkten tar bort dess distributioner. Bekräfta borttagningen
och granska Studio efter körande jobb, noder och eventuella separat skapade beräknings
instanser. Modell-/och datatillgångar, uppladdade blobbar, registeravbildningar och loggar kan
finnas kvar och medföra kostnader. Arkivering av en tillgång tar inte bort de lagrade
bytena. Ta endast bort en hel resursgrupp med en separat godkänd
rensningsprocess för dedikerade resurser – inte med den här anteckningsboken.

Azure ML:s [mjuka borttagning av arbetsytor](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
kan bevara metadata och reservera namnet på en borttagen arbetsyta i 14 dagar. Att ta bort
en resursgrupp innebär inte att namnet omedelbart kan användas igen. För en separat
auktoriserad och tillfällig arbetsyta bör du granska permanent borttagning **innan du** tar bort
dess resursgrupp; rensa aldrig en befintlig/delad arbetsyta för att kringgå en
namnkonflikt.

## Sätta ihop helheten

Du har nu två olika slags evidens: lokala schema/API-kontroller och,
först efter godkänd körning, resultat från den aktiva tjänsten. Dokumentera dem separat.
Förvara källhashen, härledda delningshashar, exakt tillgång/miljö/jobb-ID:n,
mått, modellens signatur, svarsschema och kvitto på rensning tillsammans.

Den 11 december 2026 slutfördes isolerade kontroller i klassiska Azure ML: dat registrerades,
alla tre begränsade AutoML-försöken kördes, en modell registrerades och fem
nedladdade modelfiler verifierades. Den explicita poängsättningsadaptern distribuerades på en DS2_v2
instans med den lösta, Microsoft-kurerade miljön och returnerade 60
numeriska prediktioner via en autentiserad HTTPS-slutpunkt.

Noggrannheten på den undanhållna testmängden var **70%**, jämfört med en **68.3%** majoritetsklass-
baslinje. Återkallelsen för dödsklassen var bara **36.8%**; återkallelsen för klassen utan dödsfall var
**85.4%**. Träningsmodellens korsvaliderings-AUC på **0.7738** är ett annat mått
beräknat på andra rader. Resultaten från dessa små kohorter utgör ingen klinisk validering.

Den första kontrollen med en felaktigt formaterad begäran avslöjade ett fel vid SDK:ns feltolkning, eftersom
adaptern returnerade en felsträng i stället för ett objekt med en kod och ett
meddelande. Efter korrigeringen verifierade en begränsad uppföljning i den aktiva tjänsten både SDK-anrop
och direkt autentiserad HTTPS. Båda returnerade samma 60 prediktioner
för giltiga indata. Begäranden med en saknad kolumn respektive ett för stort heltal returnerade
HTTP 424 med modellstatus 400 och ett strukturerat `InvalidRequest` fel. Här
anger 424 att modellen avvisade indata; det här är förväntade avvisningskontroller,
inte lyckade prediktioner eller autentiseringsfel.

Uppföljningen återanvände den verifierade modellen och den exakt förbyggda miljön utan
omträning, och hashen för poängsättningskällan överensstämde med den publicerade adaptern. Slutpunkten och den
dedikerade arbetsytan togs bort, och frånvaron av resursgruppen verifierades
oberoende. Tidigare fel vid containerstart och begränsningar i serveringskvoten
är fortfarande faktiska historiska fel, inte förväntade negativa tester.

En separat genomgång i en fullständig webbläsare skapade därefter den versionshanterade tränings-
tillgången, slutförde ett begränsat jobb som skickats in via Studio och granskade dess mått,
förväxlingsmatris, fem MLflow-filer och körningsmetadata. Den vinnande
VotingEnsemble registrerades via Studio. Dess korsvaliderings-AUC var
**0.7644**; blanda inte ihop den körningen med SDK-tränade modellen som utvärderades ovan.
Se [genomgången i lektion 18](../18-Low-Code/README.md#putting-it-together)
för gränssnittskonfigurationen och tolkningen.

Den avancerade guiden för slutpunkter visade Entra-autentisering och anpassad poängsättning,
men väljaren för den kurerade miljön visade inte modellens lösta version.
Den versionshanterade registersidan var fortfarande tillgänglig. En godkänd SDK-reservlösning
distribuerade den exakta miljön och den oförändrade adaptern med den
Studio-registrerade modellen. SDK-anrop och autentiserad HTTPS returnerade återigen
60 identiska prediktioner, och båda fallen med felaktiga indata returnerade HTTP 424 med
modellstatus 400 och `InvalidRequest`.

För den här Studio-tränade modellen var noggrannheten på den undanhållna testmängden **71.67%** jämfört med
samma **68.33%** baslinje. Återkallelsen för dödsklassen var **26.32%** och återkallelsen för klassen utan dödsfall var
Den högre noggrannheten innebar inte bättre igenkänning av **92.68%**. dödsklassen. Resultaten gäller den separata VotingEnsemble-körningen,
inte den tidigare SDK-tränade RandomForest-modellen. Ingen AUC för den undanhållna testmängden beräknades utifrån
de insamlade klassetiketterna.
Den inbyggda Studio-fliken

Test **visades när distributionen var klar. Dess** användarinitierade begäran med en rad visade
Misslyckades med att testa modellen: Nätverksfel **trots att samma begäran lyckades via autentiserad HTTPS. Slutsatsen är därför att**,
inferens i webbläsaren inte är verifierad; tjänstens framgång upphäver inte gränssnittets
fel. Byt inte i tysthet körningsmiljö, inaktivera inte autentisering och försvaga inte
webbläsarskydden. Spara kvitton på begränsad rensning för varje körning; den slutliga
molnfaktureringen har ännu inte verifierats.
Övningsdags

## Gör klart

uppgiften [. Utan åtkomst till Azure lämnar du in de lokala](assignment.md)kontrollerna och en granskad jobbspecifikation och anger uttryckligen att de aktiva stegen är blockerade.
Det är användbar evidens, inte ett påstående om en distribuerad modell.
Jämför din förklaring av klassificering och utvärdering med Microsofts

klassificeringslektioner i ML for Beginners
[Det här kompletterande materialet om klassisk ML ersätter inte Azure ML-plattformen.](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Om du senare vill skapa generativa AI-program är Microsofts

Generative AI for Beginners
[en valfri, separat utbildningsväg. Dess modeller och arbetsflöden för program](https://github.com/microsoft/generative-ai-for-beginners)
ersätter inte experimentet med klassisk Azure ML SDK v2 i den här lektionen.
Genomgång av lösningen

## Den

referensanteckningsboken [håller förberedelser, träning,](solution/notebook.ipynb) urval,
registrering, distribution och rensning åtskilda. Läs förklaringscellen/innan du aktiverar varje steg. Hjälpfunktionen delas med den guidade anteckningsboken, så
deras nyttolastschema och säkra jobbinställningar kan inte avvika oberoende av varandra.
Förväntade lokala resultat är 239

träningsrader och 60/testrader, inga mål-/eller uppföljningskolumner/i begäranden samt godkända offlinetester. Aktiva vinnare, mått och prediktionsetiketter
beror på körningen; fel och otillgänglig kvot måste rapporteras.
Kunskapskontroll

## Varför minskar uteslutning av

1. risken för läckage vid prediktion utan att bevisa klinisk giltighet? `time` Vilka kostnader kan kvarstå när ett träningskluster med noll minimikapacitet blir inaktivt?
2. Sammanfattning av kapitlet

## Du kopplade ett datakontrakt till ett begränsat, versionshanterat AutoML-arbetsflöde och lärde dig

var den lokala evidensen tar slut. I nästa lektion, lektion 20, undersöker vi hur man ifrågasätter evidens
i verkliga tillämpningar.
Quiz efter lektionen

[Källor och versionsgranskning](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Granskad 11 december 2026:

Azure ML:s versionshistorik

- [och](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) Azure Identity:s versionshistorik [: aktuella stabila klientversioner anges ovan; ej släppta versioner ska inte installeras.](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)PyYAML-versioner
- [: den låsta parsern läser exporterade modellmetadata med](https://github.com/yaml/pyyaml/releases); profilen är inte en fullständig transitive låsfil. `safe_load`Konfigurera AutoML med SDK v2
- [: MLTable, klassificering och begränsningar.](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)Officiellt exempel på AutoML för tabelldata
- [: underordnade jobb och genererade artefakter; dess datauppsättning skiljer sig från vår.](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)Guide till MLflow-hanterade slutpunkter
- [: registrerade modeller, kodfri och explicit anpassad poängsättning samt](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)Autentisering av slutpunkter `input_data`.
- [och](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) behörigheter för arbetsytor [Meddelande om stöd för SDK v1](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [: stödet upphörde den 30 juni 2026; detta innebär inte att alla befintliga v1-jobb slutade köras.](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->