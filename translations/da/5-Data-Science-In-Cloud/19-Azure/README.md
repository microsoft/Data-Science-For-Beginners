# Datavidenskab i skyen: Azure Machine Learning SDK v2

## Introduktion

I lektion 18 brugte du Azure Machine Learning Studio til at beskrive et trænings-
eksperiment. Her beskriver du den samme klassiske tabulære klassifikationsopgave i
Python. Platformen er stadig **Azure Machine Learning**, og ikke en anden AI-
tjeneste.

Begynd lokalt: Du kan validere data og oprette SDK-objekter uden at logge
ind eller bruge penge. Træning og eventuel implementering er separate, udtrykkeligt
godkendte trin. **Offlinekontroller beviser ikke, at et cloudjob eller et endpoint
virker.**

[Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Læringsmål

Du vil forbinde livscyklusstadierne indsamling, analyse og vedligeholdelse med
versionsstyrede Azure ML-aktiver. En version er et navngivet øjebliksbillede, som gør det muligt
at identificere, hvilke input der frembragte et resultat.

Når lektionen er slut, kan du forberede en opdeling, der tager højde for datalækage, beskrive et afgrænset AutoML-
job, spore data-/job-/miljø-/og modelafstamning samt forklare, hvordan man tester og
fjerner et valgfrit, godkendt administreret endpoint.

## Grundlæggende begreber

Målet `DEATH_EVENT` betyder **død i opfølgningsperioden blandt patienter med hjertesvigt
fejl**. Det betyder ikke et hjerteanfald eller begyndende hjertesvigt. Dette
lille historiske datasæt er til undervisning, ikke til diagnose, triage eller behandling.
De varierende opfølgningsperioder og den udvalgte population begrænser generaliserbarheden.

Vi udelader `time` (opfølgningsvarigheden) blandt prædiktorerne, fordi den ikke kendes på det
foreslåede tidspunkt for baseline-forudsigelsen. At fjerne den gør ikke denne øvelse
til en valideret klinisk model. Se [lektion 18](../18-Low-Code/README.md) for
betydningen af funktioner, kildeangivelse og de tilsvarende Studio-indstillinger.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Klargør dit lokale miljø

Brug kursets Python-miljø til notebooks. Installer den ekstra
[cloudprofil](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) i et isoleret miljø, ikke i det
miljø, der kører et produktionsprogram. Python 3.10–3.13 opfylder disse
krav til klientpakker; det fjernadministrerede AutoML-træningsmiljø
er et andet miljø.

De stabile offentlige versioner, der blev kontrolleret den **11. december 2026** er
`azure-ai-ml==1.35.2` og `azure-identity==1.27.1`. »SDK v2« er API-generationen;
pakkens `1.x` version gør **den** ikke til SDK v1. Den udfasede
`azureml.core`/`azureml-sdk` sti bruges ikke. Kopiér ikke dens `AutoMLConfig`,
`AciWebservice` eller `Model.deploy` eksempler ind i denne notebook.

Fra `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Disse test opretter og serialiserer faktiske SDK-entiteter, mens netværk er blokeret.
De afviser også fejlformaterede input til scoring. De logger ikke på, indsender
job eller validerer tjenestetilladelser.

### Hent og klargør dataene

Download [ZIP-filen UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
og pak `heart_failure_clinical_records_dataset.csv` ud i `artifacts/source`.
Alternativt kan du hente de samme bytes fra [kursets Kaggle-spejl](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Upload ikke personhenførbare patientdata. Kildebytes blev kontrolleret mod denne SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Klargøringsscriptet [kontrollerer denne kontrolsum, de 13 kilde-](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) kolonner, endelige numeriske værdier, 299 rækker og måltal
203 nuller, 96 ettaller (Et andet download skal undersøges, ikke stiltiende accepteres som version 1.).
Det skriver 239 træningsrækker og 60 reserverede testrækker, en

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

fil ved siden af hver CSV-fil `MLTable` og
`request.json` . En MLTable beskriver, hvordan en tabel skal læses. `data-manifest.json`Hver fil konverterer udtrykkeligt
til et heltal: CSV-tekst erklærer ikke `DEATH_EVENT` kolonnetyper, og Studio afviser udledte decimaltal som målværdier til
klassifikation. Denne læseinstruktion omskriver ikke CSV-værdierne.
SDK'et uploader kun mappen, når du udtrykkeligt registrerer dataene.
Opdelingen bruger seed 42 inden for hver målværdiklasse, med 19 positive testtilfælde.

Hold dette testsæt ude af modeludvælgelsen. De klargjorte CSV-filer indeholder 11 baseline-
prædiktorer plus målværdien; ingen af dem indeholder
Åbn notebooks `time`.

### Kør

den guidede notebook [fra denne lektionsmappe. Den begynder](notebook.ipynb) med syntetiske input, der udelukkende bruges til at teste anmodningsformatet, ikke til at simulere klinisk
evidens. Kør
referencenotebooken [fra](solution/notebook.ipynb) den finder overordnet hjælpefunktion og artefakter eksplicit. `solution`;
Alle referenceindstillinger for cloudtjenester er som standard

. Lad dem være deaktiveret, indtil følgende `False`betingelse er opfyldt. Brug ikke »Kør alle«, når cloudhandlinger er aktiveret.
2. Godkend en lille træningskørsel

## Brug et eksisterende, udtrykkeligt godkendt Azure ML-arbejdsområde. Aftal abonnement,

ressourcegruppe, region, administratorgodkendte tilladelser, CPU-kvote og
pengebudget, før du logger på. Notebooken opretter aldrig et arbejdsområde eller
tildeler roller. Bed administratoren om kun de nødvendige tilladelser til arbejdsområdets data
job,/beregning og
om nødvendigt (endpointhandlinger, ikke ejeradgang for hele abonnementet.) Når det er godkendt, skal du godkende med Azure CLI på din maskine og vælge

det godkendte abonnement. Referencen bruger
så den `AzureCliCredential` bruger dette bevidste login i stedet for at forsøge med uvedkommende legitimationsoplysninger. Angiv
og
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` i din lokale shell. Disse identifikatorer er konfiguration,
`AZUREML_TRAINING_SKU` ikke hemmeligheder; læg aldrig tokens eller legitimationsoplysninger i en notebook.
Valget af SKU foretages bevidst efter kontrol af regional tilgængelighed, hukommelse,

pris og kvote. En CPU-størrelse som
er et eksempel, ikke et `Standard_DS3_v2` løfte om kapacitet eller en fast pris.
Indstilling

| Standard for kurset | Hvorfor | Træningsnoder |
| --- | --- | --- |
| Minimum 0, maksimum 1 | Skalér inaktiv træningsberegning ned. | Nedskalering ved inaktivitet |
| 120 sekunder | Undgå en minimumsnode, der altid er tændt. | Samtidighed for prøveversioner |
| Begræns samtidig træning. | 1 | AutoML-timeout |
| timeout for prøveversion / 5 minutter | 20 / Begræns søgningen; en brugbar model er ikke garanteret. | Prøvekørsler |
| valideringsfold / Lille søgning med krydsvalidering udelukkende på træningsdata. | 3 / 3 | Ensemble |
| forklaringsjob / Deaktiveret til at begynde med | Undgå ekstra arbejde uden for den primære timeout. | Notebook-beregningsinstans |
| Ikke påkrævet | Orkestrér lokalt i stedet for at leje en ekstra VM. | Onlineimplementering |
| Fra | Klargjort inferens kan koste penge, selv når den er inaktiv. | Timeouts er ikke et loft over udgifterne: kø, |

klargøring, lagring og oprydning kan/forlænge den forløbne tid. Referencen annullerer desuden et uafsluttet trænings-
job efter et lokalt overvågningsvindue på 30 minutter. Overvåg Cost Management og
jobbet i Studio; det
annullerer ikke fjernarbejde, hvis du afbryder notebooken. **3. Opret, undersøg og spor jobbet** Hjælpefunktionen opretter et job uden at sende det til Azure. Begynd med et lille objekt:

## Referencen registrerer den klargjorte mappe som en MLTable med udtrykkeligt angivet version

og sender derefter det returnerede aktiv-id til denne funktion. Den bruger klassifikation,

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

og krydsvalidering med tre fold. AUC måler rangordning på tværs af
tærskler; det er hverken en kalibreret individuel sandsynlighed eller en klinisk godkendelse.
`AUC_weighted` Undersøg også klassespecifik genfinding, forvekslingsmatrix og begrænsninger ved populationen.
Efter et
Completed

overordnet job kan du bruge Studio-funktionen **Models + child jobs** til at undersøge **den valgte prøveversion. Notér det nøjagtige underordnede jobnavn og en endelig primær metrik** mellem 0 og 1. Vælg ikke ud fra resultaterne på de reserverede testdata. Referencen
beder dig bevidst om at gennemgå det underordnede job i stedet for at indføre en
anden lokal AutoML-
MLflow-kørsel.
I/Outputs + logs

skal du kontrollere, at **mappen indeholder**, , modelsignaturen og dens `outputs/mlflow-model` . Notebooken registrerer
`MLmodel`denne mappe, ikke en gættet pickle-fil, med et eksplicit modelnavn og en version. `conda.yaml`Derefter downloader den den registrerede model via modelaktiv-API'et og kontrollerer
funktionssignaturen, placeringen af afhængighedsfilen og filernes hashværdier uden at
afserialisere modellen. Det undgår også
, som internt kalder
ikke-understøttet hentning af underordnede job for visse AutoML-kørsler. `jobs.download()`Den kontrollerer, at det valgte job er et afsluttet underordnet job, der er opført under dette overordnede job.
Nogle AutoML-underordnede job kan vises via SDK'et, men kan ikke hentes med
. Referencen bruger fortegnelsen, ikke den ikke-understøttede
hentning. Hvis fortegnelsen udelader miljøet, skal du kopiere det valgte jobs løste
`jobs.get(child_name)`versionsstyrede
Environment
reference fra Studio til **Erstat den ikke med en gættet version eller en** etiket. `REVIEWED_ENVIRONMENT_ID`.
Referencen slår den præcise miljøversion op i dens register eller i det `latest` aktuelle arbejdsområde; et velformet, men ikke-eksisterende id er ikke tilstrækkeligt.

Den registrerer det løste miljø-id og dets oprindelse sammen med data-,
overordnet job-, underordnet job- og model-id'er i
. Bevar miljødefinitionen,
genereret træningskode og modelafhængighedsfiler sammen med dokumentationen for din kørsel. `lineage.json`Det manuelt gennemgåede miljøreference-id hævdes ikke at være
udledt automatisk fra SDK'et.
Referencen nægter at overskrive en eksisterende
. Før du starter

en ny kørsel, skal du afslutte og kontrollere oprydningen og derefter bevare kvitteringen under dens kørsels- `lineage.json`id i din dokumentationsmappe. Fjern aldrig en uafsluttet kvittering blot for at omgå
denne kontrol; det er sådan, du finder ressourcer efter en mislykket notebooksession.
AutoML vælger sit administrerede træningsmiljø; en lokalt fastlåst SDK-version
fastlåser ikke dette fjernmiljøs kørselstid. Tilsidesæt den ikke med et opdigtet »latest«-image.

Hvis træningen skal kunne genskabes strengt reproducerbart, skal du gennemgå den eksporterede træningskode og
det løste miljø, før du opretter et separat kommandojob.
4. Valgfri administreret HTTPS-inferens og oprydning
Referencen parrer en registreret MLflow-

## model med en

eksplicit scoreadapter `python_function` og det løste trænings-
[miljø. Til dette AutoML-eksempel skal du bruge det tilsvarende Microsoft-kuraterede](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) miljø og kontrollere, at det understøtter den eksporterede model og inferens-
server. Opfind ikke et image-tag, og installer ikke pakker i en ikke-gennemgået
containerbygning.
Dette er den dokumenterede løsning med tilpasset scoring, ikke automatisk generering af et miljø uden kode.
Adapteren indlæser den verificerede model én gang, læser dens funktionsnavne

fra modelsignaturen, validerer anmodninger og returnerer numeriske klasselabels.
Den installerer ikke pakker. At angive et træningsmiljø alene beviser ikke,
at en automatisk genereret inferenscontainer starter.
Kontrollér
kvotereservationen for det administrerede endpoint

og ikke blot kernetallet for én VM. For SKU'er, der er omfattet af en instansreservation på 20 %, [kræver én instans kvote til to efter oprunding. En](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
krævede derfor otte tilgængelige kerner i den relevante familie ved validering, ikke seks. Vælg
en godkendt SKU, der opfylder både kravene til hukommelse under kørsel og den faktiske kvote; DS3_v2
omgå ikke denne kontrol, og gå ikke ud fra, at en mindre instans altid virker.
Hjælpefunktionen kontrollerer hashværdierne for downloadede artefakter igen før implementering. Kontrollér
modelsignaturen, før du sender den klargjorte

JSON. Et genereret
scoringsscripts `input_data` format er en
anden `Inputs` kontrakt. **Når kvote til drift og** budget er godkendt særskilt, skal du angive

og/aktivere implementering. Det administrerede endpoint bruger Microsoft Entra-godkendelse `AZUREML_SERVING_SKU` , én instans og HTTPS. Den identitet, der foretager kaldet, skal også have
den relevante tilladelse til endpoint-scoring. Deaktivér ikke TLS-verificering, og
(`aad_token`)udskriv ikke bearer-tokens. Notebooken verificerer en HTTPS-score-URI, kalder den
specifikke implementering og kontrollerer ét resultat mellem 0 og 1
for hvert input. Den lover aldrig
bestemte labels. Anmodninger med manglende kolonner skal fejle valideringen; Azure kan/returnere HTTP 400
eller 422 direkte, eller HTTP 424 med en model-fejlheader, der angiver
422. Godkendelsesfejl er ikke vellykkede test af fejlformaterede input./Når implementeringen mislykkes, forsøger hjælpefunktionen at gemme diagnosticeringslogfiler lokalt
400/før oprydning. Hold disse private. En fejl ved opstart af containeren kræver diagnosticering af kørselstid,
ikke svagere godkendelse eller en antagelse om, at kvoten er årsagen.
Brug de reserverede etiketter én gang til at rapportere nøjagtighed og klassespecifik genfinding,
herunder baseline for den største klasse og den lille teststørrelse. Gentagen

tilpasning til dette testsæt ville gøre det til endnu et valideringssæt. Valgfrie modelforklaringer
medfører ekstra arbejde og forklarer den tilpassede model, ikke årsagssammenhænge.
Udfør referencens udtrykkeligt bekræftede oprydning, også efter fejl. Den
sletter kun endpointet og træningsklyngen med denne kørsels unikke navne

og ejerskabstags. Sletning af endpointet fjerner dets implementeringer. Bekræft sletningen
og undersøg Studio for kørende job, noder og eventuelle særskilt oprettede beregnings-
instanser. Model-
dataaktiver, uploadede blobs, registeraftryk og logfiler kan
blive tilbage og medføre omkostninger. Arkivering af et aktiv sletter ikke dets lagrede/bytes. Slet kun en hel ressourcegruppe gennem en separat godkendt
oprydningsproces for dedikerede ressourcer – ikke denne notebook.
Azure ML
blød sletning af arbejdsområder

kan bevare metadata og reservere navnet på et slettet arbejdsområde i 14 dage. Fjernelse af [en ressourcegruppe betyder ikke, at navnet straks kan genbruges. For et særskilt](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
godkendt arbejdsområde til engangsbrug skal du gennemgå permanent sletning
før du
fjerner **dets ressourcegruppe; ryd aldrig et eksisterende** delt arbejdsområde for at omgå en navne-
konflikt./konflikt.
konflikt.

## Sæt det hele sammen

Du har nu to forskellige slags evidens: lokale skema/og API-kontroller samt,
først efter godkendt kørsel, resultater fra den aktive tjeneste. Registrér dem separat.
Saml hashværdien for kilden, afledte hashværdier for opdelingen, præcise dataaktiv/miljø/job-id'er,
målinger, modelsignatur, svarformat og kvittering for oprydning.

Den 11. december 2026 gennemførte isolerede kontroller af klassisk Azure ML dataregistrering,
alle tre afgrænsede AutoML-forsøg, modelregistrering og verifikation af fem
downloadede modelfiler. Den eksplicitte scoringsadapter blev udrullet på en DS2_v2
instans med det afklarede Microsoft-kuraterede miljø og returnerede 60
numeriske forudsigelser via et godkendt HTTPS-endpoint.

Nøjagtigheden på holdout-dataene var **70%**, sammenlignet med en **68.3%** baseline for majoritetsklassen
. Genkaldelsen for dødsklassen var kun **36.8%**; genkaldelsen for ikke-dødsklassen var
**85.4%**. . Træningens krydsvaliderings-AUC på **0.7738** er en anden måling
beregnet på andre rækker. Disse resultater fra en lille kohorte er ikke klinisk validering.

Den første kontrol med en fejlformet anmodning afslørede en fejl i SDK'ets fejlanalyse, fordi
adapteren returnerede en fejlstreng i stedet for et objekt med en kode og en
meddelelse. Efter rettelsen bekræftede en afgrænset opfølgning i det aktive miljø både SDK-kald
og direkte godkendt HTTPS. Begge returnerede de samme 60 forudsigelser
for gyldigt input. Anmodninger med manglende kolonner og for store heltal returnerede hver især
HTTP 424 med modelstatus 400 og en struktureret `InvalidRequest` fejl. Her
angiver 424, at modellen afviste inputtet; dette er forventede afvisnings
kontroller, ikke vellykkede forudsigelser eller godkendelsesfejl.

Opfølgningen genbrugte den verificerede model og det præcise forudbyggede miljø uden
at træne igen, og dens hashværdi for scoringskilden stemte overens med den offentliggjorte adapter. Endepunktet og det
dedikerede arbejdsområde blev fjernet, og fraværet af ressourcegruppen blev
verificeret uafhængigt. Tidligere fejl ved containeropstart og servicekvoter
er fortsat reelle historiske fejl, ikke forventede negative tests.

En separat, komplet gennemgang i browseren oprettede efterfølgende det versionerede trænings
aktiv, gennemførte et afgrænset job indsendt via Studio og undersøgte dets målinger,
forvekslingsmatrix, fem MLflow-filer og kørselsmetadata. Den vindende
VotingEnsemble blev registreret via Studio. Dens krydsvaliderings-AUC var
**0.7644**; forveksl ikke denne kørsel med den SDK-trænede model, der blev evalueret ovenfor.
Se [gennemgangen i lektion 18](../18-Low-Code/README.md#putting-it-together)
for konfigurationen af brugergrænsefladen og fortolkningen.

Guiden til avancerede endpoints viste Entra-godkendelse og tilpasset scoring,
men dens vælger af kuraterede miljøer viste ikke modellens afklarede version.
Den versionerede registreringsside var stadig tilgængelig. En godkendt SDK-reserve
udrullede præcis dette miljø og den uændrede adapter sammen med den
Studio-registrerede model. SDK-kald og godkendt HTTPS returnerede igen
60 ensartede forudsigelser, og begge tilfælde med fejlformet input returnerede HTTP 424 med
modelstatus 400 og `InvalidRequest`.

For denne Studio-trænede model var nøjagtigheden på holdout-dataene **71.67%** sammenlignet med den
samme **68.33%** baseline. Genkaldelsen for dødsklassen var **26.32%** og genkaldelsen for ikke-dødsklassen
var **92.68%**. Den højere nøjagtighed betød ikke bedre genkendelse af
dødsklassen. Disse resultater tilhører den separate VotingEnsemble-kørsel,
ikke den tidligere SDK-trænede RandomForest. Der blev ikke beregnet nogen AUC for holdout-dataene ud fra
de indsamlede klassemærkater.

Studios indbyggede **Test** fane blev vist, da udrulningen var fuldført. Dens
brugerudløste anmodning med én række viste **Kunne ikke teste modellen: Netværksfejl**,
selvom den samme anmodning lykkedes via godkendt HTTPS. Inferens i browseren
er derfor ikke verificeret; succes for tjenesten ophæver ikke fejlen i brugergrænsefladen.
Skift ikke lydløst kørselsmiljø, slå godkendelse fra eller svæk
browserbeskyttelsen. Gem afgrænsede kvitteringer for oprydning for hver kørsel; den endelige
cloudfakturering er endnu ikke verificeret.

## Øvetid

Gennemfør [opgaven](assignment.md). Uden adgang til Azure skal du indsende de lokale
kontroller og en gennemgået jobspecifikation og tydeligt markere blokerede trin i det aktive miljø.
Det er nyttig evidens, ikke en påstand om en udrullet model.

Sammenlign din forklaring af klassifikation og evaluering med Microsofts
[lektioner om klassifikation i ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Dette supplerende materiale om klassisk ML erstatter ikke Azure ML-platformen.

Hvis du senere vil bygge generative AI-applikationer, er Microsofts
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
en valgfri, separat læringssti. Dens modeller og applikationsarbejdsgange er
ikke erstatninger for dette kapitels eksperiment med klassisk Azure ML SDK v2.

## Gennemgang af løsningen

Den [referencenotesbog](solution/notebook.ipynb) adskiller forberedelse, træning,
udvælgelse,/registrering, udrulning og oprydning. Læs den forklarende celle
før du aktiverer hvert trin. Hjælpefunktionen deles med den guidede notesbog, så
deres nyttelastskema og sikre jobindstillinger ikke kan afvige uafhængigt af hinanden.

De forventede lokale resultater er 239/60 trænings/testrækker, ingen målvariabler/eller opfølgningskolonner
i anmodningerne og beståede offline-tests. Vindere, målinger og forudsigelses
mærkater i det aktive miljø afhænger af kørslen; fejl og manglende kvoter skal rapporteres.

## Videnstest

1. Hvorfor reducerer udelukkelse af `time` lækage ved forudsigelsestidspunktet uden at bevise klinisk validitet?
2. Hvilke omkostninger kan fortsætte, efter at en træningsklynge med minimum nul bliver inaktiv?

## Opsummering af kapitlet

Du koblede en datakontrakt til en afgrænset, versioneret AutoML-arbejdsgang og lærte,
hvor den lokale evidens ophører. I næste lektion undersøger lektion 20, hvordan man stiller spørgsmål til evidens
i virkelige applikationer.

[Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Kilder og versionsgennemgang

Gennemgået 11. december 2026:

- [Azure ML-versionshistorik](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) og [Azure Identity-versionshistorik](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): aktuelle stabile klientversioner er fastlåst ovenfor; ikke-udgivne versioner er ikke installationsmål.
- [PyYAML-udgivelser](https://github.com/yaml/pyyaml/releases): den fastlåste parser læser eksporterede modelmetadata med `safe_load`; profilen er ikke en fuldstændig låsefil for afhængigheder.
- [Konfigurer AutoML med SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, klassifikation og begrænsninger.
- [Officielt AutoML-eksempel for tabeldata](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): underordnede jobs og genererede artefakter; dets datasæt adskiller sig fra vores.
- [Vejledning til MLflow-administrerede endpoints](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): registrerede modeller, no-code og eksplicit tilpasset scoring samt `input_data`.
- [Endpoint-godkendelse](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) og [arbejdsområdets tilladelser](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Meddelelse om SDK v1-support](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): supporten sluttede 30. juni 2026; dette indebærer ikke, at alle eksisterende v1-jobs holdt op med at køre.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->