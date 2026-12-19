# Datavidenskab i skyen: Low-Code/No-Code-metoden

## Introduktion

Du har øvet dig i at indsamle, analysere og formidle data. Brug nu de
samme beslutninger i **Azure Machine Learning Studio** til at konfigurere et klassisk
tabulært AutoML-eksperiment. AutoML afprøver algoritmer og indstillinger; du
vurderer stadig, om dataene, målet og evalueringen er passende.

Den lokale forberedelse kan gennemføres uden en Azure-konto. Træning og
valgfri udrulning bruger betalte ressourcer og kræver udtrykkelig godkendelse.
Oprettelse af data, begrænset træning, inspektion af resultater og modelregistrering er
blevet kontrolleret i en fuld browser. Valgfri serving bestod SDK- og HTTPS-kontroller,
men browserens Test-panel rapporterede en netværksfejl. Udrulningen og
valideringsregistreringen nedenfor forklarer denne begrænsning. UI-etiketter kan variere; brug
de officielle vejledninger, der er linket til, og noter forskelle i stedet for at gætte dig gennem en
betalt handling.

[Quiz før forelæsningen](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Læringsmål

Du vil beskrive et klassifikationsproblem, undersøge et versionsstyret dataaktiv,
konfigurere en lille AutoML-søgning og fortolke dens valideringsresultater. Disse
færdigheder kan overføres til lektion 19's Python SDK v2-arbejdsgang på samme platform.

Du vil også lære at adskille træning fra valgfri inferens og føre en
registrering af oprydning. En vellykket handling i grænsefladen er ikke bevis på, at en model er
sikker eller nyttig for den tiltænkte population.

## Begrebsgrundlag

Et **eksperiment** samler relaterede træningsjob. Et **job** er en bestemt kørsel,
og dets **underordnede job** er de forsøg, der tester forskellige modeller. Et **data
aktiv** navngiver et datasæt og en version, så du senere kan spore inputtene.

Vores eksempel bruger det historiske datasæt Heart Failure Clinical Records.
`DEATH_EVENT` er død under opfølgningen blandt patienter, der allerede havde hjertesvigt
– ikke et hjerteanfald og ikke opståen af hjertesvigt. Dette er kun en
læringsøvelse, ikke en medicinsk forudsigelsestjeneste. Opfølgningsperioderne varierer,
kohorten er lille, og en binær klassifikationsøvelse erstatter ikke overlevelsesanalyse
eller klinisk validering.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Forstå og klargør dataene

Begynd med at beslutte, hvilke oplysninger der ville være tilgængelige, når en forudsigelse foretages. Til denne
øvelse bruger vi basismålinger og udelader opfølgningsvarigheden `time`.
Hvis en måling, der først bliver kendt senere, medtages, er det **lækage af
information fra fremtiden**: det kan få valideringen til at se bedre ud uden at hjælpe med en reel forudsigelse.

Den oprindelige CSV-fil har disse 13 kolonner. Behold numeriske binære kolonner som 0/1;
og 1; konvertér dem ikke vilkårligt til strenge eller booleske JSON-værdier mellem
træning og inferens.

| Kolonne | Betydning / enheder |
| --- | --- |
| `age` | Alder i år |
| `anaemia` | Fald i røde blodlegemer eller hæmoglobin, kodet som 0/1 |
| `creatinine_phosphokinase` | CPK-enzymniveau, mcg/L i kildens beskrivelse |
| `diabetes` | Diabetesindikator, 0/1 |
| `ejection_fraction` | Procentdel af blodet, der forlader hjertet ved hver sammentrækning |
| `high_blood_pressure` | Hypertensionsindikator, 0/1 |
| `platelets` | Blodplader, kilotrombocytter/mL i kildens beskrivelse |
| `serum_creatinine` | Serumkreatinin, mg/dL |
| `serum_sodium` | Serumnatrium, mEq/L |
| `sex` | Kildens binære kønskodning; udled ikke en omfattende kønsdefinition |
| `smoking` | Rygeindikator, 0/1 |
| `time` | Opfølgningsperiode i dage; udelades fra basismodellens prædiktorer |
| `DEATH_EVENT` | Død under opfølgningen, 0/1; mål, aldrig en inputfunktion |

Brug [UCI-datasættet](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([download ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Det [Kaggle-spejl](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
er kun en alternativ kilde, hvis CSV-filen stemmer overens med kontrolsummen nedenfor.
Bevar [CC BY 4.0-tilskrivningen](https://creativecommons.org/licenses/by/4.0/)
og angiv kilden: Chicco og Jurman (2020), *Maskinlæring kan forudsige
overlevelse blandt patienter med hjertesvigt ud fra serumkreatinin og ejektionsfraktion
alene*. Den oprindelige kliniske kohorte er beskrevet i den linkede
dokumentation for datasættet. Artikeltitlen er ikke en klinisk anbefaling.

Den kontrollerede kilde indeholder **299 rækker, 203 nuller og 96 ettaller i målet**. CSV-filens
SHA-256 er:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Brug [de lokale klargøringsinstruktioner fra lektion 19](../19-Azure/README.md#acquire-and-prepare-the-data)
til at oprette det præcise træningssæt på 239 rækker og/testopdeling på 60 rækker. Det er valgfrit at køre denne lille lokale
hjælper; det er forberedelse til denne low-code-lektion, ikke Azure SDK-træning.
En underviser kan give de klargjorte mapper og manifestet til deltagere, der
foretrækker en fuldstændig UI-baseret fremgangsmåde. Erstat ikke stiltiende med et ubekræftet
datasæt.

Upload kun `artifacts/train` mappen. Den indeholder `records.csv`, med 11
basisprediktorer og `DEATH_EVENT`, samt en `MLTable` fil. `MLTable` er en lille
tekstfil med læseinstruktioner: den angiver CSV-filen og specificerer dens afgrænser,
kodning, overskrifter og heltalstypen for `DEATH_EVENT`. CSV-tekst indeholder ikke
kolonnetyper. Uden en udtrykkelig heltalskonvertering kan Studio udlede decimaletiketter
og afvise dem til klassifikation, selv når alle værdier er 0 eller 1.
Studios **Table (mltable)** arbejdsgang kræver denne fil sammen med dataene;
det er ikke tilstrækkeligt kun at uploade CSV-filen.

Kontrollér, at denne mappe kun indeholder de to filer, og at `time` er blevet
fjernet fra CSV-filen. Behold `artifacts/test/records.csv` og `request.json` lokalt
til den endelige evaluering. Der er 19 positive testtilfælde. Upload ikke hele
mappen artifacts, da den blander trænings- og testrækker.

## 2. Konfigurér et lille Studio-eksperiment

Inden du åbner Studio, skal du aftale et eksisterende arbejdsområde, abonnement/ressource
gruppe, region, administratorgodkendte tilladelser, CPU-kvote, budget
og oprydningsansvarlig. Opret ikke et arbejdsområde, og anmod ikke om en bred Owner-rolle
blot for at omgå en tilladelsesfejl. Et abonnementstilbud eller en kredit
garanterer ikke, at dette eksperiment er gratis.

Log ind på [Azure Machine Learning Studio](https://ml.azure.com) først efter
godkendelse. Den [officielle no-code-vejledning](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
dokumenterer skærmbillederne til oprettelse af job, men bruger et **andet datasæt**. Nogle af
denne sides eksempler på udrulning beskriver stadig ACI/med deaktiveret godkendelse
til serving; **brug ikke disse indstillinger her**. Vores valgfrie udrulning følger i stedet
den aktuelle vejledning til administrerede MLflow-endpoints.

Brug en fuld browser til interaktivt login, og gennemfør eventuelle Windows Hello-,
sikkerhedsnøgle- eller multifaktorprompter dér. Kontrollér **Profil** og **Skift
bibliotek** for at sikre, at browseren bruger den godkendte konto, mappe og det godkendte abonnement.
Azure CLI-godkendelse er separat: en fungerende CLI-session bekræfter ikke,
hvilken konto Studio bruger.

1. Vælg det godkendte arbejdsområde. Gå til **Udarbejdelse → Automatisk ML → Nyt
   Automatisk ML-job**. I den kontrollerede guide er indstillingerne grupperet under **Trænings
   metode**, **Grundlæggende indstillinger**, **Opgavetype og data**, **Opgaveindstillinger**,
   **Beregningsressourcer** og **Gennemse**. Vælg automatisk træning, hvis du bliver bedt om at vælge en metode.
2. Under **Grundlæggende indstillinger**, skal du navngive et eksperiment, f.eks. `heart-failure-education`
   og give jobbet et entydigt navn, som du registrerer.
3. Under **Opgavetype og data**, skal du vælge **Klassifikation**. For et nyt aktiv skal du
   vælge **Opret** og navngive det `heart-failure-baseline-studio`. Hvis dette navn
   allerede findes, skal du lade jobguiden stå åben og åbne arbejdsområdets **Data**
   liste i en anden browserfane. Vælg det eksisterende aktiv, og vælg
   **Ny version** i stedet for at oprette et dubletnavn. I begge arbejdsgange skal du beholde
   **Table (mltable)** som type og derefter vælge **Fra lokale filer**.
4. Vælg det godkendte datalager, og vælg derefter **Upload mappe** og vælg kun
   `artifacts/train`. Dens `MLTable` skal referere til `./records.csv` med komma som
   afgrænser, UTF-8-kodning, overskrifter i første række og en heltalskonvertering for
   `DEATH_EVENT`; klargøringshjælperen skriver disse indstillinger. Bekræft, at begge
   filer er færdiguploadet, og at
   **Overskriv, hvis den allerede findes** ikke er markeret. Denne arbejdsgang bruger `MLTable`
   læseinstruktionerne i stedet for en separat skærm til CSV-format.
5. Gennemse og opret aktivet. Et nyt aktiv starter ved version `1`; en rettelse
   opretter en ny version. Registrer dens type, ID og version. Gå tilbage til jobguiden,
   opdatér **listen over data, og vælg aktivet eksplicit igen:** en opdatering alene kan bevare det tidligere valg. Overskriv ikke filer,
   der ligger til grund for en tidligere version. Det særskilte navn undgår forveksling med lektion 19's
   MLTable. Kontrollér, at kildefilen har 239 rækker
   `heart-failure-baseline-train:1` og 12 numeriske kolonner, indeholder begge måleklasser og ikke har
   , og undersøg `time`de kolonner, Studio læser, før træningen.
   Vælg
6. som mål, og kontrollér, at Studio rapporterer heltalstypen `DEATH_EVENT` og ikke
   Decimal **Vælg**. AUCWeighted **som primært måltal** SDK-stavemåde:
   (. Vælg `AUC_weighted`)k-fold-krydsvalidering **og indstil** Antal krydsvalideringer
   **til** Hvis du ændrer dataudvalget, kan **3**. dette felt blive nulstillet, så kontrollér det igen inden indsendelse. Lad
   Testdata **stå som** Ingen
   **brug ikke den tilbageholdte testfil til modelvalg.**; Åbn
7. Vis yderligere konfigurationsindstillinger **Ryd**. Forklar den bedste **model
   og** Aktivér ensemble-stacking **Slå**. Brug alle understøttede **modeller
   fra, og vælg derefter**, LogisticRegression **og** RandomForest **under** Tilladte modeller
   **Lad det valgfrie**. Etiket for positiv klasse **stå tomt for** automatisk valg. Det er en modelindstilling, ikke et loginfelt: afvis
   forslag fra adgangskodeadministratorer, og fjern eventuelle automatisk udfyldte kontooplysninger.
   Gem disse indstillinger. Registrer en tilsvarende blokeringsliste, hvis grænsefladen
   i stedet tilbyder det.
   Udvid
8. Grænser **Indstil**. Maks. antal forsøg **til** Maks. samtidige forsøg **3**, **til**
   Maks. antal noder **1**, **til** Timeout for eksperiment **1**, **minutter (til)** og **20**
   Timeout for iteration **minutter (til)** Studio-grænsefladen, der blev kontrolleret, **15**. afviser iterationstimeouts under 15 minutter; kopier ikke SDK-eksemplets
   grænse på fem minutter til dette felt. Se efter indbyggede valideringsmeddelelser,
   før du fortsætter.
   Vælg en godkendt CPU
9. beregningsklynge **minimum**, maksimum **0**, node, **1** med
   120 sekunder **før skalering ned ved inaktivitet. Brug ikke en permanent kørende** beregningsinstans eller ukontrollerede serverless-standardindstillinger. Vælg den faktiske SKU
   først efter kontrol af hukommelse, pris, regional kapacitet og kvote.
   Gennemgå alle indstillinger, før du
10. sender træningsjobbet **Hvis den aktuelle brugergrænseflade ikke kan**. udtrykke begrænsningerne, skal du stoppe før indsendelse og bruge den eksplicitte SDK v2-
    konfiguration i lektion 19 i stedet for at acceptere ubegrænsede standardindstillinger.
    Den kontrollerede Studio-grænseflade viser en kontakt til stacking, men ingen separat kontakt til voting.

Begge metoder kombinerer trænede modeller; deaktivering af stacking alene
beviser ikke, at voting er deaktiveret. Et job med voting-ensemble kan tilføje arbejde efter
søgeforsøgene. SDK-profilen i lektion 19 deaktiverer udtrykkeligt begge metoder og
bruger fem minutters timeout for forsøg. Vælg den profil, der passer til dit godkendte
budget, i stedet for at behandle de to konfigurationer som identiske.
Overvåg jobbet og omkostningerne. Ved en tidsgrænse på 30 minutter skal du annullere en uafsluttet

kørsel i Studio, kontrollere annulleringen og derefter rydde op. Søgetimeouts er ikke en
hård udgiftsgrænse: klargøring, forklaringer og andre handlinger kan tilføje tid
og omkostninger. Et lille budget kan med rette løbe ud uden en vellykket model.
3. Undersøg resultatet, ikke kun ranglisten

## Når det overordnede job når status

Fuldført **skal du åbne**, Modeller + underordnede job **og undersøge** målingerne for
det valgte forsøg **Registrer ID'erne for det overordnede og underordnede job, versionen af trænings**. dataene, den fastlagte miljøversion, måltallet og valideringsmetoden.
Gennemgå forvekslingsmatricen og klassespecifik genfinding samt AUC.
»Bedst« betyder bedst blandt de afprøvede forsøg målt på dette måltal – ikke bedst muligt,

upartisk eller klinisk gyldigt. Funktionernes forklaringer beskriver den tilpassede models
adfærd, ikke årsagssammenhænge. Generering af forklaringer er et valgfrit
job med særskilt budget.
I det valgte underordnede jobs

Output + logfiler **skal du finde MLflow-modelmappen**, som indeholder
, dens signatur, `MLmodel`og den gemte model. Læs kørselsmetadataene samt `conda.yaml`, `python_env.yaml`,
`requirements.txt` funktionsnavnene; træningsmiljøet er adskilt fra dit lokale Python
miljø.
Åbn det underordnede jobs værktøjslinje

Flere kommandoer → Registrer model **Vælg det navngivne**. output, der indeholder mappen, bekræft
MLflow **typen, og angiv et model** navn og en version. Gennemgå, før du vælger
Registrer **Følg succeslinket, og kontrollér**. modellens type, version og
linket Oprettet af job **i forhold til det valgte underordnede job.** Hvis artefakterne mangler, skal du undersøge jobbet i stedet for at vælge en
anden model
tilfældig pickle&#46; Sammenlign med
[den officielle registreringsvejledning](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4&#46; Valgfri HTTPS&#45;implementering og oprydning

Du kan afslutte lektionen uden at lade en webtjeneste køre&#46;
Implementering er valgfri og har separate kvote&#45;/tilladelser/og budgetkontrol&#46;
Administrerede onlinetjenester kan medføre omkostninger, selv når der ikke kommer anmodninger&#46;

Hvis du vil prøve inferens, skal du bruge **Endpoints → Real-time endpoints → Create** og vælge
den registrerede MLflow&#45;model&#46; Vælg **More options** i stedet for straks at
indsende panelet til hurtig implementering&#58; standardvalget var markeret til tre instanser&#46;
Under **Endpoint**, skal du vælge et entydigt navn, **Managed** compute og **Microsoft Entra
tokenbaseret (Azure AD)** godkendelse (`aad_token`)&#46; Kontrollér, at den godkendte
identitet har tilladelse til scoring&#46; Gennemgå indstillingerne for implementering og beregning,
herunder præcis én godkendt instans til serving, før du indsender noget&#46;

MLflow&#45;implementering uden kode kan generere et scoringsmiljø ud fra modellen&#46;
Gennemgå dets afhængigheder og organisationens godkendte pakkekilder, før du
tillader en build&#46; Lektion 19 leverer i stedet et løst, Microsoft&#45;kurateret
miljø med en eksplicit scoring&#45;adapter og verificerer de downloadede model&#45;
artefakter&#46;

Guiden til avancerede indstillinger har trinnet **Code + environment** med en **Customize environment
&#45; og scoring&#45;script** &#45;knap&#46; For denne eksplicitte metode skal du vælge
[lektion 19&#39;s scoring&#45;adapter](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) og den nøjagtige kuraterede
miljøversion, der er registreret for modellen&#46; Erstat den ikke med den nyeste version i vælgeren&#46; I den kontrollerede grænseflade
blev følgende vist, men `ai-ml-automl:65` var angivet, mens
filtrering efter modellens løste version `41` ikke gav nogen resultater&#46; Den
versionerede registreringsside og SDK&#45;referencen var stadig tilgængelige&#46; Hvis den nødvendige
version eller godkendelsesindstilling ikke er tilgængelig i guiden, skal du stoppe, før du vælger
**Deploy** og i stedet bruge lektion 19&#39;s eksplicitte SDK&#45;konfiguration med godkendelse; du må ikke
deaktivere godkendelse eller bygge et ikke&#45;gennemgået erstatningsmiljø&#46;

Notér, om implementeringen blev oprettet via Studio eller SDK&#39;et&#46; Kontrollér derefter
det faktiske serving&#45;miljø og modellens signatur i forhold til anmodningen med 11 funktioner&#46; Vent, indtil implementeringen når status
Succeeded **I den kontrollerede grænseflade**; blev
ikke vist **Test** mens implementeringen stadig blev oprettet&#46; Åbn **Test**,
vælg den tilsigtede implementering eksplicit, og indsæt den forberedte `request.json`.
Dette kortere eksempel viser den samme struktur med én række&#58;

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

Rækken ovenfor er syntetisk og viser kun formatet&#46; Medtag aldrig målet
eller opfølgningsvarigheden i anmodningen&#46; Denne `input_data` konvolut matcher serving uden kode i MLflow
og adapteren fra lektion 19; andre brugerdefinerede scripts kan kræve et
andet format&#46; Kontrollér, at
endpoint&#45;URI&#39;en begynder med **HTTPS**, TLS&#45;verificering er slået til, og indsæt aldrig
legitimationsoplysninger i en gemt notesbog&#46;

Vælg **Test** og undersøg det faktiske svar&#46; Hvis panelet viser
**Network Error**, må du ikke betragte meddelelsen som en forudsigelse eller ændre
godkendelse, TLS eller browserbeskyttelse for at få den til at forsvinde&#46; Registrér
browserfejlen separat fra eventuelle godkendte SDK&#45;/HTTPS&#45;kontroller&#46; Under
valideringen lykkedes en anmodning med én række fra det reserverede testsæt via
godkendt HTTPS, men den samme anmodning i Studio viste
**Failed to test model: Network Error**.

Forvent én klasseetiket pr&#46; række, ikke en garanteret `[true, false]` sekvens&#46; Et nul
betyder, at den tilpassede model valgte klassen »intet registreret dødsfald under opfølgningen«;
det bekræfter ikke, at en person er uden for fare eller ikke får et hjerteanfald&#46; Brug
de faktiske etiketter fra testsættet én gang til at rapportere nøjagtighed, recall og en baseline for majoritetsklassen&#46; Dokumentér usikkerhed i stedet for at tilpasse til det endelige testsæt&#46;
Efter testning – eller efter en mislykket implementering – skal du slette

kun dette øvelses **endpoint og implementeringer&#46; Annullér ufærdige job, slet den dedikerede træningsklynge, og stop**
slet eventuelle særskilt oprettede beregningsinstanser&#46; Kontrollér, at disse
navne ikke længere findes, og at ingen noder kører&#46; Registrér en kvittering for oprydningen&#46; Uploadede/data, modelaktiver, lager, registeraftryk og logfiler kan stadig medføre omkostninger;
arkivering af aktiver sletter ikke deres bytes&#46; Sletning af hele ressourcegruppen
kræver særskilt bekræftelse af, at alle ressourcer tilhører denne øvelse&#46;
Azure ML&#39;s opbevaring ved soft&#45;delete kan reservere et fjernet arbejdsområdenavn; brug et
nyt navn til en ny, midlertidig øvelse i stedet for at gendanne eller slette permanent et
arbejdsområde, hvis ejerskab du ikke har verificeret&#46;
At samle det hele
Studio og SDK v2 udtrykker de samme ML&#45;beslutninger, selv når deres guider til dataaktiver

## er forskellige&#46; Opbevar den oprindelige datahash, manifestet for det klargjorte split, de præcise

aktiv&#45;id&#39;er
versioner, job&#45;
miljø,/model&#45;id&#39;er, evaluering og oprydning samlet&#46;/Den 11&#46; december 2026 uploadede gennemgangen i en fuld browser de klargjorte trænings&#45;/data, oprettede en korrigeret version af aktivet med heltalsmål og indsendte ét afgrænset

Studio&#45;job&#46; Det blev færdigt på cirka 12 minutter&#46; Dets rangliste indeholdt to
RandomForest&#45;forsøg og ét vindende VotingEnsemble med krydsvaliderings&#45;
vægtet AUC
Vinderens målinger, MLflow&#45;filer og kørselsmetadata
blev undersøgt, før modellen blev registreret via Studio&#46; **0.7644**. Den rå forvekslingsmatrix samlede de tre valideringsfolds&#46; Rækkerne er sande
etiketter, og kolonnerne er forudsagte etiketter&#58;

Sand klasse
Forudsagt 0

| Forudsagt 1 | For klasse 1 er | recall |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

andelen af faktiske positive, der blev fundet&#58; **, eller** Det er en nyttig advarsel mod kun at vurdere
`38 / (39 + 38)`modellen ud fra AUC&#46; Disse antal beskriver rækkerne fra træningens krydsvalidering, **49.35%**. ikke det tilbageholdte testsæt på 60 rækker&#46; Forhold beregnet ud fra samlede antal kan også
afvige fra Studios gennemsnit af målinger pr&#46; fold&#46;
Guiden til endpoint&#45;implementering blev undersøgt separat&#58; Entra&#45;godkendelse og et brugerdefineret
scoring&#45;script var tilgængelige, men det præcise kuraterede kørselsmiljø var ikke angivet&#46;

Den godkendte SDK&#45;reserveløsning implementerede den Studio&#45;registrerede model med kursets
adapter og præcise kørselsmiljø&#46; Både SDK&#45;kald og godkendt HTTPS returnerede
de samme 60 forudsigelser for de tilbageholdte data&#46; Anmodninger med manglende kolonner og for store heltal
blev afvist med HTTP 424 og modelstatus 400 og blev ikke talt som forudsigelser&#46;
På det urørte holdout var nøjagtigheden
sammenlignet med en

baseline for majoritetsklassen&#46; Recall for dødsfaldsklassen var **71.67%**, 5 ud af 19 tilfælde **68.33%**
recall for klassen uden dødsfald var **26.32%** (38 ud af 41);
&#46; Dette er andre rækker og **92.68%** (målinger end resultaterne fra krydsvalideringen ovenfor&#46; Kun klasseetiketter blev)indsamlet, så der blev ikke beregnet en AUC for holdout&#45;sættet&#46;
Den oprindelige Test&#45;fane blev undersøgt efter implementeringen&#46; En brugerudløst anmodning
viste

Failed to test model&#58; Network Error
så inferens i browseren er fortsat **uverificeret trods vellykkede tjenestekontroller&#46; Dette er ikke en påstand om**, implementering udelukkende via brugergrænsefladen eller succes fra start til slut i brugergrænsefladen&#46; Se lektion 19 for resultaterne fra den særskilt
SDK&#45;trænede model&#46; Din egen kvote, dine tilladelser, miljøets
kompatibilitet, implementering, omkostninger og oprydning skal stadig verificeres; en
tidligere kontrol er ingen garanti eller klinisk validering&#46;
Øvelsestid
Gennemfør

## opgaven

&#46; Hvis cloudadgang ikke er tilgængelig, skal du indsende [en datakontrakt og en kommenteret konfigurationsplan, hvor de praktiske trin udtrykkeligt er](assignment.md)markeret som blokerede; opfind ikke skærmbilleder eller målinger&#46;
Hvis du vil have mere baggrund om klassisk ML, kan du se Microsofts
klassifikationspensum ML for Beginners

Det supplerer evalueringsbegreberne uden at ændre platformen i denne lektion&#46;
[Hvis du vil udforske et separat, valgfrit emne, kan du se Microsofts](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Generative AI for Beginners

Lektionerne om generative AI&#45;applikationer erstatter ikke dette klassiske Azure ML
[Studio&#45;eksperiment og tilføjer ikke krav til opgaven&#46;](https://github.com/microsoft/generative-ai-for-beginners).
Gennemgang af løsningen
Sammenlign din konfiguration med tabellen og de afgrænsede jobindstillinger i

## lektion 19

&#46; Dens reference omfatter lokale kontroller af anmodninger
[og en valgfri, kontrolleret Azure&#45;arbejdsgang&#46; En anden vindende algoritme eller](../19-Azure/README.md)forudsigelse er ikke i sig selv en fejl&#46;
Kontrollér i stedet, at mål&#45;
og funktionskolonnerne er korrekte, at testsættet blev holdt tilbage,

at målingerne er endelige, at linjeføringen er registreret, og at oprydningen er verificeret&#46; Manglende kvote/eller en mislykket træningskørsel skal dokumenteres ærligt&#46;
Videnstjek
Hvorfor bør en opfølgningsmåling udelades fra en baseline&#45;forudsigelse?

## Hvorfor viser en høj AUC ved validering ikke klinisk nytte?

1. Opsummering af kapitlet
2. Du knyttede beslutninger om datasættet til Studios AutoML&#45;arbejdsgang og lærte at

## skelne mellem et lille undervisningseksperiment og et operationelt system&#46; I den

næste lektion udtrykker du de samme beslutninger med det understøttede SDK v2&#46;
Quiz efter forelæsningen
Gennemgang og selvstudium

[Kilder gennemgået 11&#46; december 2026&#58;](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Konfigurer AutoML

Administrerede MLflow&#45;endpoints og inputformat

- [Godkend online&#45;endpoints](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [UCI&#45;datasæt og kildeangivelse](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Ældre skærmbilleder i arkivet er historiske illustrationer, ikke dokumentation](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [for den aktuelle brugergrænseflades funktionsmåde&#46; Der antydes ikke, at Azure Container Instances udfases;](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

dette kursus vælger nu godkendte administrerede endpoints&#46;
Dette kursus vælger nu godkendte administrerede endpoints&#46;
Dette kursus vælger nu godkendte administrerede endpoints&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->