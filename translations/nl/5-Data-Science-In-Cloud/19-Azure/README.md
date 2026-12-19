# Datawetenschap in de cloud: Azure Machine Learning SDK v2

## Inleiding

In les 18 heb je Azure Machine Learning Studio gebruikt om een trainings-
experiment te beschrijven. Hier beschrijf je dezelfde klassieke tabulaire classificatietaak in
Python. Het platform is nog steeds **Azure Machine Learning**, en geen andere AI-
service.

Begin lokaal: je kunt gegevens valideren en SDK-objecten maken zonder je aan te melden
of geld uit te geven. Training en optionele implementatie zijn afzonderlijke, expliciet
geautoriseerde stappen. **Offlinecontroles bewijzen niet dat een cloudtaak of endpoint
werkt.**

[Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Leerdoelen

Je koppelt de fasen vastleggen, analyseren en onderhouden van de levenscyclus aan
versiebeheerde Azure ML-assets. Een versie is een benoemde momentopname waarmee je kunt vaststellen
welke invoer een resultaat heeft opgeleverd.

Na afloop kun je een splitsing zonder datalekken voorbereiden, een begrensde AutoML-
taak beschrijven en de herkomst van gegevens,/taak,/omgeving en/model volgen, en uitleggen hoe je een optioneel geverifieerd beheerd endpoint test en
verwijdert.

## Conceptuele basis

De doelvariabele `DEATH_EVENT` betekent **overlijden tijdens de follow-up bij patiënten met hart-
falen**. Het betekent geen hartaanval of het ontstaan van hartfalen. Deze
kleine historische dataset is bedoeld voor onderwijs, niet voor diagnose, triage of behandeling.
De uiteenlopende follow-upperioden en geselecteerde populatie beperken de generaliseerbaarheid.

We laten `time` (de follow-upduur) buiten beschouwing als voorspeller, omdat die niet bekend is op het moment van
de voorgestelde basisvoorspelling. Door deze weg te laten, wordt deze oefening niet
een gevalideerd klinisch model. Zie [les 18](../18-Low-Code/README.md) voor
betekenissen van kenmerken, bronvermelding en de bijbehorende Studio-instellingen.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Je lokale omgeving voorbereiden

Gebruik voor notebooks de Python-omgeving van de cursus. Installeer het aanvullende
[cloudprofiel](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) in een geïsoleerde omgeving, niet in de
omgeving waarin een productietoepassing wordt uitgevoerd. Python 3.10–3.13 voldoet aan deze
vereisten van het clientpakket; de extern beheerde AutoML-trainingsomgeving
is een andere omgeving.

De stabiele openbare releases die zijn gecontroleerd op **11 december 2026** zijn
`azure-ai-ml==1.35.2` en `azure-identity==1.27.1`. ‘SDK v2’ is de API-generatie;
de `1.x` versie van het pakket maakt **het** niet tot SDK v1. Het verouderde
`azureml.core`/`azureml-sdk` pad wordt niet gebruikt. Kopieer de voorbeelden niet uit `AutoMLConfig`,
`AciWebservice` of `Model.deploy` naar dit notebook.

Voer uit vanuit `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Deze tests maken en serialiseren echte SDK-entiteiten terwijl netwerkverkeer is geblokkeerd.
Ze wijzen ook ongeldige score-invoer af. Ze melden je niet aan, dienen geen
taken in en valideren geen servicemachtigingen.

### De gegevens ophalen en voorbereiden

Download het [UCI Heart Failure Clinical Records ZIP-bestand](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
en pak het uit in `heart_failure_clinical_records_dataset.csv` Als alternatief kun je dezelfde bytes ophalen via de `artifacts/source`.
Kaggle-mirror van de cursus [.](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Upload geen persoonlijke patiëntgegevens. De bronbytes zijn gecontroleerd aan de hand van deze SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Het [voorbereidingsscript](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) controleert deze checksum, de 13 bronkolommen,
eindige numerieke waarden, 299 rijen en aantallen per doelklasse (203 nullen, 96 enen).
Een andere download moet worden onderzocht en mag niet stilzwijgend als versie 1 worden geaccepteerd.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Het schrijft 239 trainingsrijen en 60 achtergehouden rijen, met een `MLTable` bestand naast elk CSV-bestand,
`request.json` en `data-manifest.json`. Een MLTable beschrijft hoe een tabel moet worden gelezen.
Elk bestand zet `DEATH_EVENT` expliciet om naar een geheel getal: CSV-tekst
declareert geen kolomtypen en Studio wijst afgeleide decimale doelwaarden voor
classificatie af. Deze leesinstructie wijzigt de CSV-waarden niet.
De SDK uploadt de map alleen wanneer je de gegevens expliciet registreert.

De splitsing gebruikt seed 42 binnen elke doelklasse, met 19 positieve testgevallen.
Houd die testset buiten de modelselectie. De voorbereide CSV-bestanden bevatten 11 basisvoorspellers
plus de doelvariabele; geen van beide bevat `time`.

### De notebooks openen

Voer [het begeleide notebook](notebook.ipynb) uit vanuit de map van deze les. Het begint
uitsluitend met synthetische invoer om de aanvraagindeling te testen, niet om klinisch
bewijs te simuleren. Voer [het referentienotebook](solution/notebook.ipynb) uit vanuit `solution`;
deze locatie; het notebook vindt de bovenliggende helper en artefacten expliciet.

Alle cloudschakelaars in de referentie staan standaard op `False`. Laat ze uitgeschakeld totdat aan de
volgende voorwaarde is voldaan. Gebruik ‘Alles uitvoeren’ niet nadat je cloudbewerkingen hebt ingeschakeld.

## 2. Een kleine trainingsrun autoriseren

Gebruik een bestaande, expliciet goedgekeurde Azure ML-werkruimte. Spreek vóór het aanmelden de
abonnements-ID, resourcegroep, regio, door de beheerder goedgekeurde machtigingen, CPU-quota en
geldlimiet af. Het notebook maakt geen werkruimte aan en
kent geen rollen toe. Vraag de beheerder alleen om de benodigde bewerkingen voor werkruimtegegevens,/taken,
compute en (indien nodig) endpoints, niet om de rol Owner voor het hele abonnement.

Meld je na autorisatie met Azure CLI aan op je computer en selecteer
het goedgekeurde abonnement. De referentie gebruikt `AzureCliCredential` zodat
die expliciete aanmelding wordt gebruikt in plaats van andere inloggegevens te proberen. Stel
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` en
`AZUREML_TRAINING_SKU` in je lokale shell in. Deze identificatiegegevens zijn configuratie,
geen geheimen; plaats nooit tokens of inloggegevens in een notebook.

De SKU is een bewuste keuze, nadat je de beschikbaarheid in de regio, het geheugen,
de prijs en het quota hebt gecontroleerd. Een CPU-grootte zoals `Standard_DS3_v2` is een voorbeeld, geen
garantie op capaciteit of een vaste prijs.

| Instelling | Standaard voor de cursus | Waarom |
| --- | --- | --- |
| Trainingsknooppunten | Minimum 0, maximum 1 | Schaal inactieve trainingscompute terug. |
| Terugschalen bij inactiviteit | 120 seconden | Voorkom een permanent actief minimumaantal knooppunten. |
| Gelijktijdigheid van proefruns | 1 | Beperk gelijktijdige training. |
| Time-out voor AutoML / time-out per proefrun | 20 / 5 minuten | Beperk de zoekopdracht; een bruikbaar model is niet gegarandeerd. |
| Proefruns / validatiefolds | 3 / 3 | Kleine zoekopdracht met kruisvalidatie, uitsluitend op trainingsgegevens. |
| Ensemble / verklaarbaarheidsopdrachten | Aanvankelijk uitgeschakeld | Voorkom extra werk buiten de hoofdtime-out. |
| Notebook-compute-instance | Niet vereist | Orkestreer lokaal in plaats van een extra VM te huren. |
| Online-implementatie | Uit | Ingerichte inferentie kan ook bij inactiviteit kosten met zich meebrengen. |

Time-outs zijn geen geldlimiet: wachtrij,/inrichting, opslag en opschoning kunnen de
verstreken tijd verlengen. De referentie annuleert bovendien een onvoltooide trainingstaak
na een lokaal bewakingsvenster van 30 minuten. Houd Kostenbeheer en de
taak in Studio in de gaten; de notebook loskoppelen **annuleert** werk op afstand niet.

## 3. De taak bouwen, inspecteren en volgen

De helper bouwt een taak zonder iets naar Azure te verzenden. Begin met een klein object:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

De referentie registreert de voorbereide map als een expliciet versiebeheerde MLTable,
en geeft vervolgens de geretourneerde asset-ID door aan deze functie. De functie gebruikt classificatie,
`AUC_weighted` en kruisvalidatie met drie folds. AUC meet de rangschikking over
drempelwaarden; het is geen gekalibreerde individuele waarschijnlijkheid en geen klinische goedkeuring.
Inspecteer ook de recall per klasse, de verwarringsmatrix en de beperkingen van de populatie.

Nadat een **voltooide** bovenliggende taak is afgerond, gebruik je in Studio **Modellen + onderliggende taken** om
de geselecteerde proefrun te inspecteren. Noteer de exacte naam van de onderliggende taak en een eindige primaire metriek
tussen 0 en 1. Selecteer niet op basis van de resultaten van de achtergehouden testset. De
referentie vraagt je bewust die onderliggende taak te beoordelen in plaats van
een tweede lokale AutoML-/MLflow-runtime te introduceren.

Controleer in **Uitvoer + logboeken**, of de `outputs/mlflow-model` map het volgende bevat:
`MLmodel`, de modelhandtekening en het bijbehorende `conda.yaml`. De notebook registreert
die map met een expliciete modelnaam en versie, niet een geraden pickle-bestand.
Daarna downloadt de notebook het geregistreerde model via de model-asset-API en controleert
de kenmerkhandtekening, de locatie van het afhankelijkhedenbestand en de bestandshashes zonder
het model te unpicklen. Hiermee wordt ook `jobs.download()`vermeden, dat intern
de niet-ondersteunde manier gebruikt om onderliggende taken op te halen bij sommige AutoML-runs.
De controle bevestigt dat de geselecteerde taak een voltooide onderliggende taak is die bij deze bovenliggende taak staat vermeld.
Sommige AutoML-onderliggende taken kunnen via de SDK worden weergegeven, maar kunnen niet worden opgehaald met
`jobs.get(child_name)`. De referentie gebruikt de lijstweergave, niet die niet-ondersteunde
ophaalbewerking. Als de lijst de omgeving niet bevat, kopieer dan de opgeloste, versiebeheerde
referentie van de geselecteerde taak **Environment** vanuit Studio naar `REVIEWED_ENVIRONMENT_ID`.
. Vervang deze niet door een geraden versie of een `latest` label.

De referentie zoekt die exacte omgevingsversie op in het register of de
huidige werkruimte; een correct opgemaakte maar niet-bestaande ID volstaat niet.
De opgeloste omgevings-ID en de herkomst ervan worden vastgelegd naast de ID's van de gegevens,
bovenliggende taak, onderliggende taak en model in `lineage.json`. Bewaar de omgevingsdefinitie,
de gegenereerde trainingscode en de modelafhankelijkheidsbestanden als bewijs van je run.
Er wordt niet beweerd dat de handmatig gecontroleerde omgevingsreferentie
automatisch uit de SDK is afgeleid.

De referentie weigert een bestaande `lineage.json`te overschrijven. Voordat je
een nieuwe run start, rond je de opschoning af en controleer je die. Bewaar vervolgens het bewijs onder de ID van die run in je
bewijsm map. Verwijder nooit een onvoltooid bewijsbestand om deze controle te omzeilen;
zo kun je resources terugvinden na een mislukte notebooksessie.

AutoML kiest de beheerde trainingsomgeving; een lokaal vastgezette SDK
zet die externe runtime niet vast. Overschrijf deze niet met een verzonnen afbeelding met de tag ‘latest’.
Controleer voor strikte reproduceerbaarheid van retraining de geëxporteerde trainingscode en
de opgeloste omgeving voordat je een afzonderlijke commandotaak bouwt.

## 4. Optionele beheerde HTTPS-inferentie en opschoning

De referentie combineert een geregistreerd MLflow- `python_function` model met een
[expliciete scoreadapter](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) en de opgeloste trainings-
omgeving. Gebruik voor dit AutoML-voorbeeld de bijbehorende, door Microsoft samengestelde
omgeving en controleer of deze het geëxporteerde model en de inferentie
server ondersteunt. Verzin geen imagetag en installeer geen pakketten in een niet-gecontroleerde
containerbuild.

Dit is de gedocumenteerde route voor aangepaste scoring, geen automatische generatie van een omgeving zonder code.
De adapter laadt het geverifieerde model één keer, leest de kenmerknamen
uit de modelhandtekening, valideert aanvragen en retourneert numerieke klasselabels.
De adapter installeert geen pakketten. Alleen een trainingsomgeving opgeven
bewijst niet dat een automatisch gegenereerde inferentiecontainer zal starten.

Controleer de [quotumreservering voor beheerde endpoints](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
en niet alleen het aantal cores van één VM. Voor SKU's waarvoor 20% van de instanties wordt gereserveerd,
vereist één instantie na afronding naar boven quota voor twee. Voor een DS3_v2
DS3_v2 waren bij de validatie daarom acht beschikbare cores in de betreffende familie nodig, geen zes. Kies
een goedgekeurde SKU die zowel aan de geheugenvereisten tijdens runtime als aan het werkelijke quota voldoet;
omzeil deze controle niet en ga er niet van uit dat een kleinere instantie altijd werkt.

De helper controleert de hashes van gedownloade artefacten opnieuw vóór de implementatie. Controleer de
modelhandtekening voordat je de voorbereide `input_data` JSON verstuurt. De gegenereerde
scoringscript- `Inputs` envelop is een **ander** contract.

Stel met afzonderlijk goedgekeurd serveerquota/en budget `AZUREML_SERVING_SKU` in en
schakel de implementatie in. Het beheerde endpoint gebruikt Microsoft Entra-verificatie
(`aad_token`), één instantie en HTTPS. De aanroepende identiteit heeft ook de
juiste machtiging nodig om scores op te vragen bij het endpoint. Schakel TLS-verificatie niet uit en
druk geen bearer-tokens af. De notebook verifieert een HTTPS-score-URI, roept de
specifieke implementatie aan en controleert één resultaat tussen 0 en/1 per invoer. Het belooft nooit
specifieke labels. Aanvragen met ontbrekende kolommen moeten de validatie niet doorstaan; Azure kan
rechtstreeks HTTP 400/of 422 retourneren, of HTTP 424 met een modelfoutheader die
400/422 vermeldt. Verificatiefouten gelden niet als geslaagde tests met ongeldige invoer.
Wanneer de implementatie mislukt, probeert de helper vóór de opschoning diagnostische logboeken lokaal op te slaan.
Houd deze privé. Een fout bij het starten van de container vereist een diagnose van de runtime,
geen zwakkere verificatie of de aanname dat het quota de oorzaak is.

Gebruik de achtergehouden labels één keer om de nauwkeurigheid en recall per klasse te rapporteren,
inclusief de meerderheid-baseline en de kleine testomvang. Herhaaldelijk
afstemmen op deze testset zou er een nieuwe validatieset van maken. Optionele model
verklaringen brengen extra werk met zich mee en verklaren het gefitte model, niet de causaliteit.

Voer de expliciet bevestigde opschoning van de referentie uit, ook na fouten. Deze
verwijdert alleen het endpoint en trainingscluster met de unieke namen en
eigendomstags van deze run. Door het endpoint te verwijderen, worden de implementaties ervan verwijderd. Bevestig de verwijdering
en controleer in Studio op actieve taken, knooppunten en eventueel afzonderlijk gemaakte compute-
instances. Model-/en data-assets, geüploade blobs, registerafbeeldingen en logboeken kunnen
achterblijven en kosten veroorzaken. Een asset archiveren verwijdert de opgeslagen bytes niet.
Verwijder een volledige resourcegroep alleen via een afzonderlijk goedgekeurd
opschoningsproces voor specifieke resources, niet via dit notebook.

Het [soft verwijderen van een Azure ML-werkruimte](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
kan metadata behouden en de naam van een verwijderde werkruimte 14 dagen reserveren. Een
resourcegroep verwijderen betekent niet dat de naam onmiddellijk opnieuw beschikbaar is. Voor een afzonderlijk
geautoriseerde, tijdelijke werkruimte moet je permanente verwijdering beoordelen **voordat je** de
resourcegroep verwijdert; verwijder nooit een bestaande/gedeelde werkruimte om een naamconflict
te omzeilen.

## Alles samenbrengen

controles van het lokale schema/API-controles en,
pas na geautoriseerde uitvoering, resultaten van de live service. Leg ze afzonderlijk vast.
Bewaar de hash van de bron, de hashes van de afgeleide splitsingen, de exacte asset/omgeving/taak-ID's,
metriek, modelhandtekening, responsstructuur en opruimbewijs bij elkaar.

Op 11 december 2026 zijn geïsoleerde controles met klassieke Azure ML afgerond voor de gegevensregistratie,
alle drie de begrensde AutoML-proeven, de modelregistratie en de verificatie van vijf
gedownloade modelbestanden. De expliciete scoreadapter is geïmplementeerd op een DS2_v2
instantie met de opgeloste, door Microsoft samengestelde omgeving en gaf 60
numerieke voorspellingen terug via een geauthenticeerd HTTPS-eindpunt.

De nauwkeurigheid op de hold-outset was **70%**, vergeleken met een **68.3%** meerderheidsklasse-
baseline. De recall voor de sterfteklasse was slechts **36.8%**; de recall voor de niet-sterfteklasse was
**85.4%**. De AUC van de cross-validatie tijdens training van **0.7738** is een andere metriek
voor andere rijen. Deze resultaten van een kleine cohort vormen geen klinische validatie.

Bij de eerste controle met een ongeldig verzoek bleek dat de SDK fouten niet goed kon parseren, omdat
de adapter een fouttekst retourneerde in plaats van een object met een code en
bericht. Na die correctie controleerde een begrensde live vervolgtest zowel de aanroep van de SDK
als directe geauthenticeerde HTTPS. Beide leverden dezelfde 60 voorspellingen op
voor geldige invoer. Verzoeken met een ontbrekende kolom en een te groot geheel getal leverden elk
HTTP 424 op, met modelstatus 400 en een gestructureerde `InvalidRequest` fout. Hier
geeft 424 aan dat het model de invoer heeft afgewezen; dit zijn verwachte afwijzings-
controles, geen geslaagde voorspellingen of authenticatiefouten.

Bij de vervolgtest is het geverifieerde model en de exacte vooraf gebouwde omgeving opnieuw gebruikt, zonder
opnieuw te trainen; de hash van de scorebron kwam overeen met die van de gepubliceerde adapter. Het
eindpunt en de speciale werkruimte zijn verwijderd en de afwezigheid van de resourcegroep is
onafhankelijk geverifieerd. Eerdere fouten bij het starten van containers en quota voor serving
blijven echte historische fouten, geen verwachte negatieve tests.

Bij een afzonderlijke, volledige walkthrough in de browser is vervolgens de versiebeheerde trainings-
asset aangemaakt, een begrensde taak uitgevoerd die vanuit Studio was ingediend en zijn de metrieken,
verwarringsmatrix, vijf MLflow-bestanden en runtime-metadata bekeken. Het winnende
VotingEnsemble is via Studio geregistreerd. De AUC van de cross-validatie was
**0.7644**; verwar die uitvoering niet met het hierboven geëvalueerde model dat met de SDK is getraind.
Zie [de walkthrough bij les 18](../18-Low-Code/README.md#putting-it-together)
voor de UI-configuratie en interpretatie.

De geavanceerde wizard voor eindpunten bood Entra-authenticatie en aangepaste scoring,
maar in de keuzelijst voor samengestelde omgevingen stond de opgeloste versie van het model niet.
De versiebeheerde registerpagina bleef toegankelijk. Een goedgekeurde terugvaloptie met de SDK
implementeerde die exacte omgeving en de ongewijzigde adapter met het
in Studio geregistreerde model. Een SDK-aanroep en geauthenticeerde HTTPS leverden opnieuw
60 overeenkomende voorspellingen op; beide gevallen met ongeldige invoer leverden HTTP 424 op, met
modelstatus 400 en `InvalidRequest`.

Voor dit in Studio getrainde model was de nauwkeurigheid op de hold-outset **71.67%** tegenover de
zelfde **68.33%** baseline. De recall voor de sterfteklasse was **26.32%** en die voor de niet-sterfteklasse
was **92.68%**. De hogere nauwkeurigheid betekende niet dat de
sterfteklasse beter werd herkend. Deze resultaten horen bij de afzonderlijke VotingEnsemble-uitvoering,
niet bij de eerdere RandomForest die met de SDK was getraind. Er is geen AUC voor de hold-outset berekend op basis van
de verzamelde klasselabels.

Het eigen Studio- **Test-** tabblad verscheen nadat de implementatie was voltooid. De
door de gebruiker gestarte aanvraag voor één rij toonde **Model testen mislukt: netwerkfout**,
hoewel diezelfde aanvraag via geauthenticeerde HTTPS slaagde. Inferentie in de browser
is daarom niet geverifieerd; succes van de service maakt de UI-fout niet ongedaan.
Schakel niet ongemerkt over naar andere runtimes, schakel authenticatie niet uit en verzwak de
browserbeveiliging niet. Bewaar voor elke uitvoering opruimbewijzen met beperkte scope; de uiteindelijke
cloudfacturering is nog niet geverifieerd.

## Tijd om te oefenen

Voltooi de [opdracht](assignment.md). Dien zonder toegang tot Azure de lokale
controles en een beoordeelde taakspecificatie in, en markeer live stappen expliciet als geblokkeerd.
Dat is bruikbaar bewijs, geen bewering dat een model is geïmplementeerd.

Vergelijk je uitleg over classificatie en evaluatie met de classificatielessen van
[ML for Beginners van Microsoft](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Dit aanvullende materiaal over klassieke ML vervangt het Azure ML-platform niet.

Als je later generatieve AI-toepassingen wilt bouwen, is
[Generative AI for Beginners van Microsoft](https://github.com/microsoft/generative-ai-for-beginners)
een optioneel, afzonderlijk leertraject. De modellen en toepassingsworkflows daarin zijn
geen vervanging voor het experiment met klassieke Azure ML SDK v2 in deze les.

## Walkthrough van de oplossing

Het [referentienotebook](solution/notebook.ipynb) scheidt voorbereiding, training,
selectie,/registratie, implementatie en opruiming. Lees de toelichtende cel
voordat je elke fase inschakelt. De helper wordt gedeeld met het begeleide notebook, zodat
hun payloadschema en veilige taakinstellingen niet onafhankelijk van elkaar kunnen afwijken.

De verwachte lokale resultaten zijn 239/trainings- en 60/testrijen, geen doel-/kolommen voor de vervolgtest
in verzoeken en geslaagde offlinetests. Live winnaars, metrieken en voorspellingslabels
zijn afhankelijk van de uitvoering; fouten en ontbrekende quota moeten worden gemeld.

## Kenniscontrole

1. Waarom voorkomt het uitsluiten van `time` voorspellingslekkage zonder klinische validiteit aan te tonen?
2. Welke kosten kunnen blijven bestaan nadat een trainingscluster met nul als minimum ongebruikt raakt?

## Samenvatting van het hoofdstuk

Je hebt een gegevenscontract gekoppeld aan een begrensde AutoML-workflow met versiebeheer en geleerd
waar lokaal bewijs ophoudt. In de volgende les onderzoekt les 20 hoe je bewijs
in toepassingen in de echte wereld kritisch kunt bevragen.

[Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Bronnen en versiecontrole

Gecontroleerd op 11 december 2026:

- [Azure ML-releasegeschiedenis](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) en [Azure Identity-releasegeschiedenis](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): hierboven staan de huidige stabiele clientversies vastgepind; niet-uitgebrachte versies zijn geen installatiedoelen.
- [PyYAML-releases](https://github.com/yaml/pyyaml/releases): de vastgepinde parser leest geëxporteerde modelmetadata met `safe_load`; het profiel is geen volledige lockfile voor transitieve afhankelijkheden.
- [AutoML configureren met SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, classificatie en limieten.
- [Officieel voorbeeld van AutoML voor tabelgegevens](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): child-taken en gegenereerde artefacten; de dataset verschilt van de onze.
- [Handleiding voor beheerde MLflow-eindpunten](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): geregistreerde modellen, no-code en expliciete aangepaste scoring, en `input_data`.
- [Authenticatie van eindpunten](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) en [machtigingen voor werkruimten](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Ondersteuningsmelding voor SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): de ondersteuning is beëindigd op 30 juni 2026; dit betekent niet dat elke bestaande v1-taak niet meer wordt uitgevoerd.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->