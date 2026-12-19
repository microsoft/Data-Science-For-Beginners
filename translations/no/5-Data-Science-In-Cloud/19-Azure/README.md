# Datavitenskap i skyen: Azure Machine Learning SDK v2

## Introduksjon

I leksjon 18 brukte du Azure Machine Learning Studio til å beskrive et trenings-
eksperiment. Her beskriver du den samme klassiske tabellbaserte klassifiseringsoppgaven i
Python. Plattformen er fortsatt **Azure Machine Learning**, og ikke en annen KI-
tjeneste.

Start lokalt: Du kan validere data og opprette SDK-objekter uten å logge
inn eller bruke penger. Trening og eventuell distribusjon er separate, eksplisitt
autoriserte trinn. **Frakoblede kontroller beviser ikke at en skyjobb eller et endepunkt
fungerer.**

[Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Læringsmål

Du skal knytte livssyklusens faser for innsamling, analyse og vedlikehold til
versjonerte Azure ML-ressurser. En versjon er et navngitt øyeblikksbilde som gjør det mulig
å identifisere hvilke inndata som ga et resultat.

Når du er ferdig, kan du klargjøre et lekkasjebevisst datasett, beskrive en avgrenset AutoML-
jobb for/data/miljø/og modellens opphav, samt forklare hvordan du tester og
fjerner et valgfritt, autentisert, administrert endepunkt.

## Konseptuell bakgrunn

Målet `DEATH_EVENT` betyr **død i oppfølgingsperioden blant pasienter med hjertesvikt
hjertesvikt**. Det betyr ikke hjerteinfarkt eller at hjertesvikt oppstår. Dette
lille historiske datasettet er til opplæring, ikke diagnostisering, triage eller behandling.
Varierende oppfølgingsperioder og et utvalg av befolkningen begrenser generaliserbarheten.

Vi utelater `time` (oppfølgingens varighet) fra prediktorene fordi den ikke er kjent på
det foreslåtte tidspunktet for grunnlinjeprediksjonen. Å fjerne den gjør ikke denne øvelsen
til en validert klinisk modell. Se [leksjon 18](../18-Low-Code/README.md) for
betydningen av funksjonene, kildehenvisning og de tilsvarende Studio-innstillingene.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Klargjør det lokale miljøet

Bruk kursets Python-miljø for notatbøker. Installer den ekstra
[skyprofilen](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) i et isolert miljø, ikke i
miljøet som kjører et produksjonsprogram. Python 3.10–3.13 oppfyller kravene til
klientpakken; det eksternt administrerte AutoML-treningsmiljøet
er et annet miljø.

De stabile, offentlige versjonene som ble kontrollert **11. desember 2026** er
`azure-ai-ml==1.35.2` og `azure-identity==1.27.1`. «SDK v2» er API-generasjonen;
pakkens `1.x` versjon gjør **den ikke** til SDK v1. Den avviklede
`azureml.core`/`azureml-sdk` banen brukes ikke. Ikke kopier eksemplene for `AutoMLConfig`,
`AciWebservice` eller `Model.deploy` inn i denne notatboken.

Fra `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Disse testene bygger og serialiserer faktiske SDK-enheter mens nettverkstilgang er blokkert.
De avviser også ugyldige inndata for poengberegning. De autentiserer ikke, sender ikke inn
jobber og validerer ikke tjenestetillatelser.

### Hent og klargjør dataene

Last ned [ZIP-filen UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
og pakk ut `heart_failure_clinical_records_dataset.csv` til `artifacts/source`.
Du kan også hente de samme bytene fra [Kaggle-speilet til kurset](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Ikke last opp personopplysninger om pasienter. Kildefilens byteinnhold ble kontrollert mot denne SHA-256-sjekksummen:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Klargjøringsskriptet [kontrollerer denne sjekksummen, de 13 kildekolonnene,](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) endelige numeriske verdier, 299 rader og måltallene
203 nuller, 96 ettall (En annen nedlasting må undersøkes, ikke godtas i stillhet som versjon 1.).
Det skriver 239 treningsrader og 60 rader som holdes utenfor, en

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

fil ved siden av hver CSV-fil, `MLTable` og
`request.json` . En MLTable beskriver hvordan en tabell skal leses. `data-manifest.json`Hver fil konverterer eksplisitt
til et heltall: CSV-tekst `DEATH_EVENT` deklarerer ikke kolonnetyper, og Studio avviser utledede desimaltallsmål for
klassifisering. Denne leseinstruksjonen endrer ikke CSV-verdiene.
SDK-en laster opp mappen bare når du eksplisitt registrerer dataene.
Delingen bruker seed 42 innenfor hver måltallsklasse, med 19 positive testtilfeller.

Hold dette testsettet utenfor modellvalget. De klargjorte CSV-filene inneholder 11 grunnlinje-
prediktorer pluss målet; ingen av dem inneholder
Åpne notatbøkene `time`.

### Kjør

den veiledede notatboken [fra leksjonsmappen. Den starter](notebook.ipynb) med syntetiske inndata utelukkende for å teste forespørselsformatet, ikke for å simulere kliniske
bevis. Kjør
referansenotatboken [fra](solution/notebook.ipynb) Den finner foreldrehjelperen og artefaktene eksplisitt. `solution`;
Alle skybryterne i referansen er som standard

. La dem være deaktivert til `False`følgende vilkår er oppfylt. Ikke bruk «Kjør alle» etter at du har aktivert skyoperasjoner.
2. Autoriser en liten treningskjøring

## Bruk et eksisterende, eksplisitt godkjent Azure ML-arbeidsområde. Avtal abonnement,

ressursgruppe, region, tillatelser godkjent av administratoren, CPU-kvote og
pengebudsjett før du logger inn. Notatboken oppretter aldri et arbeidsområde eller
tilordner roller. Be administratoren om bare de nødvendige operasjonene for arbeidsområdets data
jobb,/databehandling og
om nødvendig (endepunkt, ikke Owner-tilgang for hele abonnementet.) Etter autorisering logger du på med Azure CLI på maskinen din og velger

det godkjente abonnementet. Referansen bruker
slik at den `AzureCliCredential` bruker denne bevisste påloggingen i stedet for å prøve uvedkommende legitimasjon. Angi
og
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` i det lokale skallet. Disse identifikatorene er konfigurasjon,
`AZUREML_TRAINING_SKU` ikke hemmeligheter; legg aldri inn tokener eller legitimasjon i en notatbok.
SKU-en velges bevisst etter at du har kontrollert tilgjengelighet i regionen, minne,

pris og kvote. En CPU-størrelse som
er et eksempel, ikke et `Standard_DS3_v2` løfte om kapasitet eller en fast pris.
Innstilling

| Standardverdi for kurset | Hvorfor | Treningsnoder |
| --- | --- | --- |
| Minimum 0, maksimum 1 | Skaler inaktive treningsressurser ned. | Nedskalering ved inaktivitet |
| 120 sekunder | Unngå en minimumsnode som alltid er på. | Samtidighet for prøvekjøringer |
| Begrens samtidige treningskjøringer. | 1 | Tidsavbrudd for AutoML |
| tidsavbrudd for prøvekjøring / 5 minutter | 20 / Begrens søket; en nyttig modell er ikke garantert. | Prøvekjøringer |
| valideringsfold / Lite søk med kryssvalidering bare på treningsdata. | 3 / 3 | Ensemble |
| jobber for forklarbarhet / Deaktivert til å begynne med | Unngå ekstra arbeid utover hovedtidsavbruddet. | Databehandlingsinstans for notatbok |
| Ikke nødvendig | Orkestrer lokalt i stedet for å leie en ekstra VM. | Distribusjon på nett |
| Av | Klargjort inferens kan koste penger selv når den er inaktiv. | Tidsavbrudd er ikke en øvre grense for kostnader: kø |

for klargjøring, lagring og opprydding kan/forlenge den totale tiden. Referansen avbryter i tillegg en uferdig trenings-
jobb etter et lokalt overvåkingsvindu på 30 minutter. Følg med på Cost Management og
jobben i Studio; det å koble fra notatboken
avbryter **ikke** fjernarbeid.

## 3. Bygg, inspiser og spor jobben

Hjelperen bygger en jobb uten å sende den til Azure. Begynn med et lite objekt:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Referansen registrerer den klargjorte mappen som en eksplisitt versjonert MLTable,
og sender deretter den returnerte ressurs-ID-en til denne funksjonen. Den bruker klassifisering,
`AUC_weighted` og kryssvalidering med tre fold. AUC måler rangering på tvers av
terskler; det er ikke en kalibrert individuell sannsynlighet eller klinisk godkjenning.
Undersøk også klassespesifikk sensitivitet, forvekslingsmatrisen og begrensningene ved populasjonen.

Etter at en **fullført** overordnet jobb er ferdig, bruker du Studio-funksjonen **Modeller + underordnede jobber** for å undersøke
den valgte prøvekjøringen. Noter det nøyaktige navnet på den underordnede jobben og en endelig primærmåling
mellom 0 og 1. Ikke velg ved å se på resultatene fra testsettet som holdes utenfor. Referansen
ber deg bevisst om å undersøke denne underordnede jobben i stedet for å innføre en
ekstra lokal AutoML-/MLflow-kjøretid.

Under **Utdata + logger**, kontrollerer du at `outputs/mlflow-model` mappen inneholder
`MLmodel`, modellens signatur og dens `conda.yaml`. Notatboken registrerer
den mappen, ikke en gjetning om hvilken pickle-fil som skal brukes, med et eksplisitt modellnavn og en versjon.
Deretter laster den ned den registrerte modellen via modellressursens API og kontrollerer
funksjonssignaturen, plasseringen av avhengighetsfilen og filenes hasher uten
å avserialisere modellen. Dette unngår også `jobs.download()`, som internt kaller
den ikke-støttede hentingen av underordnet jobb for enkelte AutoML-kjøringer.
Den kontrollerer at den valgte jobben er en fullført underordnet jobb som er oppført under denne overordnede jobben.
Enkelte AutoML-underordnede jobber kan listes opp via SDK-en, men kan ikke hentes med
`jobs.get(child_name)`. Referansen bruker opplistingen, ikke denne ikke-støttede
hentingen. Hvis opplistingen ikke viser miljøet, kopierer du den valgte jobbens løste,
versjonerte **miljøreferanse** fra Studio til `REVIEWED_ENVIRONMENT_ID`.
Ikke erstatt den med en versjon du gjetter eller en `latest` etikett.

Referansen slår opp den nøyaktige miljøversjonen i registeret eller det
gjeldende arbeidsområdet; en velformet, men ikke-eksisterende ID er ikke tilstrekkelig.
Den lagrer den løste miljø-ID-en og opprinnelsen sammen med ID-ene for data,
overordnet jobb, underordnet jobb og modell i `lineage.json`. Ta vare på miljødefinisjonen,
den genererte treningskoden og modellens avhengighetsfiler som dokumentasjon for kjøringen.
Det hevdes ikke at den manuelt gjennomgåtte miljøreferansen
automatisk ble utledet fra SDK-en.

Referansen nekter å overskrive en eksisterende `lineage.json`. Før du starter
en ny kjøring, fullfør og bekreft oppryddingen, og ta deretter vare på kvitteringen under kjøringens
ID i dokumentasjonsmappen. Fjern aldri en uferdig kvittering bare for å omgå
denne kontrollen; det er slik du finner ressurser etter en mislykket notatbokøkt.

AutoML velger det administrerte treningsmiljøet; en lokalt låst SDK-versjon
låser ikke den eksterne kjøretiden. Ikke overstyr den med et oppdiktet «latest»-bilde.
For streng reproduserbarhet ved ny trening bør du gjennomgå den eksporterte treningskoden og
det løste miljøet før du bygger en separat kommandojobb.

## 4. Valgfri HTTPS-inferens med administrert tjeneste og opprydding

Referansen kobler en registrert MLflow- `python_function` modell til en
[eksplisitt poengberegningsadapter](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) og det løste trenings-
miljøet. For dette AutoML-eksemplet bruker du det tilsvarende Microsoft-kuraterte
miljøet og kontrollerer at det støtter den eksporterte modellen og inferens-
serveren. Ikke finn på en bildetag eller installer pakker i et container-
bygg som ikke er gjennomgått.

Dette er den dokumenterte ruten med egendefinert poengberegning, ikke automatisk generering av et miljø uten kode.
Adapteren laster den verifiserte modellen én gang, leser funksjonsnavnene
fra modellens signatur, validerer forespørsler og returnerer numeriske klasseetiketter.
Den installerer ikke pakker. Det at du oppgir et treningsmiljø alene
beviser ikke at en automatisk generert inferenscontainer vil starte.

Kontroller [kvotereserveringen for administrerte endepunkter](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
ikke bare antallet kjerner i én VM. For SKU-er som omfattes av en 20 % reservasjon per instans,
krever én instans kvote for to etter avrunding oppover. En firekjerners DS3_v2
trengte derfor åtte tilgjengelige kjerner i riktig kvotefamilie under valideringen, ikke seks. Velg
en godkjent SKU som oppfyller både minnebehovet under kjøring og den faktiske kvoten;
ikke omgå denne kontrollen eller gå ut fra at en mindre instans alltid vil fungere.

Hjelperen kontrollerer de nedlastede artefaktenes hasher på nytt før distribusjon. Kontroller
modellens signatur før du sender den klargjorte `input_data` JSON-en. Et generert
poengberegningsskripts `Inputs` innpakning er en **annen** kontrakt.

Med separat godkjent kvote for betjening/og budsjett angir du `AZUREML_SERVING_SKU` og
aktiverer distribusjon. Det administrerte endepunktet bruker Microsoft Entra-autentisering
(`aad_token`), én instans og HTTPS. Identiteten som kaller tjenesten trenger også
riktig tillatelse til poengberegning via endepunktet. Ikke deaktiver TLS-verifisering eller
skriv ut bearer-tokener. Notatboken verifiserer en HTTPS-poengberegnings-URI, kaller den
bestemte distribusjonen og kontrollerer ett 0/1-resultat per inndata. Den lover aldri
bestemte etiketter. Forespørsler med manglende kolonner skal ikke bestå valideringen; Azure kan
returnere HTTP 400/eller 422 direkte, eller HTTP 424 med en modellfeilheader som angir
400/422. Autentiseringsfeil er ikke vellykkede tester av ugyldige inndata.
Når distribusjonen mislykkes, forsøker hjelperen å lagre diagnostikklogger lokalt
før opprydding. Hold disse private. Feil ved oppstart av en container krever diagnostisering av kjøretiden,
ikke svakere autentisering eller en antakelse om at kvoten er årsaken.

Bruk etikettene fra testsettet som holdes utenfor én gang for å rapportere nøyaktighet og klassespesifikk sensitivitet,
inkludert majoritetsklassens grunnlinje og den lille teststørrelsen. Gjentatt
tilpasning til dette testsettet ville gjort det til enda et valideringssett. Valgfrie modell-
forklaringer krever ekstra arbeid og forklarer den tilpassede modellen, ikke årsakssammenhenger.

Kjør referansens eksplisitt bekreftede opprydding også etter feil. Den
sletter bare endepunktet og treningsklyngen med denne kjøringens unike navn
og eiertagger. Sletting av endepunktet fjerner distribusjonene. Bekreft slettingen
og undersøk i Studio om det finnes kjørende jobber, noder eller separat opprettede databehandlings-
instanser. Modell-/dataressurser, opplastede blobber, registerbilder og logger kan
bli liggende og medføre kostnader. Arkivering av en ressurs sletter ikke de lagrede
bytene. Slett en hel ressursgruppe bare gjennom en separat godkjent prosess for
opprydding av dedikerte ressurser – ikke fra denne notatboken.

Azure ML [myk sletting av arbeidsområder](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
kan beholde metadata og reservere navnet til et slettet arbeidsområde i 14 dager. Fjerning
av en ressursgruppe innebærer ikke at navnet umiddelbart kan brukes igjen. For et separat
autorisert engangsarbeidsområde må du gjennomgå permanent sletting **før** du fjerner
ressursgruppen; aldri slett et eksisterende/delt arbeidsområde for å omgå en navne-
konflikt.

## Sett det hele sammen

Du har nå to ulike typer evidens&#58; lokale skjemakontroller/API&#45;kontroller og,
først etter godkjent kjøring, resultater fra aktive tjenester&#46; Registrer dem hver for seg&#46;
Hold kildehashen, hashene for de avledede deldatasettene, nøyaktig ressurs/miljø/jobb&#45;ID&#45;er,
måltall, modellsignatur, svarstruktur og kvittering for opprydding samlet&#46;

11&#46; desember 2026 fullførte isolerte kontroller med klassisk Azure ML dataregistrering,
alle tre avgrensede AutoML&#45;forsøkene, modellregistrering og verifisering av fem
nedlastede modellfiler&#46; Den eksplisitte poengberegningsadapteren ble distribuert på en DS2_v2
forekomst med det løste, Microsoft&#45;kuraterte miljøet og returnerte 60
numeriske prediksjoner via et autentisert HTTPS&#45;endepunkt&#46;

Nøyaktigheten på holdout&#45;dataene var **70%**, sammenlignet med en **68.3%** baseline for
flertallsklassen&#46; Gjenkallingen for dødsklassen var bare **36.8%**; gjenkallingen for ikke&#45;dødsklassen var
**85.4%**. AUC&#45;en for kryssvalidering under trening på **0.7738** er et annet måltall
beregnet på andre rader&#46; Disse resultatene fra et lite utvalg er ikke klinisk validering&#46;

Den første kontrollen av en feilformet forespørsel avdekket en feil i SDK&#45;ens feiltolking fordi
adapteren returnerte en feilstreng i stedet for et objekt med en kode og
melding&#46; Etter denne rettingen bekreftet en avgrenset oppfølgingskjøring i sanntid både SDK&#45;
kall og direkte autentisert HTTPS&#46; Begge returnerte de samme 60 prediksjonene
for gyldige inndata&#46; Forespørsler med manglende kolonner og for store heltall returnerte hver
HTTP 424 med modellstatus 400 og en strukturert `InvalidRequest` feil&#46; Her
viser 424 at modellen avviste inndataene; dette er forventede avvisnings&#45;
kontroller, ikke vellykkede prediksjoner eller autentiseringsfeil&#46;

Oppfølgingskjøringen brukte den verifiserte modellen og det nøyaktige, forhåndsbygde miljøet på nytt uten
ny trening, og hashen for kildekoden til poengberegningen samsvarte med den publiserte adapteren&#46; Endepunktet
og det dedikerte arbeidsområdet ble fjernet, og fraværet av ressursgruppen ble
verifisert uavhengig&#46; Tidligere feil ved oppstart av containere og kvotebegrensninger for serving
er fortsatt reelle historiske feil, ikke forventede negative tester&#46;

En separat full gjennomgang i nettleseren opprettet deretter den versjonerte trenings&#45;
ressursen, fullførte en avgrenset jobb sendt inn via Studio og undersøkte måltallene,
forvekslingsmatrisen, fem MLflow&#45;filer og kjøretidsmetadataene&#46; Den beste modellen,
VotingEnsemble, ble registrert via Studio&#46; AUC&#45;en for kryssvalidering var
**0.7644**; ikke forveksle denne kjøringen med SDK&#45;trente modellen som ble evaluert ovenfor&#46;
Se [gjennomgangen i leksjon 18](../18-Low-Code/README.md#putting-it-together)
for konfigurasjonen i brukergrensesnittet og tolkningen&#46;

Den avanserte veiviseren for endepunkter viste Entra&#45;autentisering og egendefinert poengberegning,
men velgeren for kuraterte miljøer viste ikke den løste versjonen til modellen&#46;
Den versjonerte registeroppføringen var fortsatt tilgjengelig&#46; En godkjent SDK&#45;reserveløsning
distribuerte akkurat dette miljøet og den uendrede adapteren sammen med den
Studio&#45;registrerte modellen&#46; SDK&#45;kall og autentisert HTTPS returnerte igjen
60 samsvarende prediksjoner, og begge tilfellene med feilformede inndata returnerte HTTP 424 med
modellstatus 400 og `InvalidRequest`.

For denne Studio&#45;trente modellen var nøyaktigheten på holdout&#45;dataene **71.67%** sammenlignet med den
samme **68.33%** baselinen&#46; Gjenkallingen for dødsklassen var **26.32%** og gjenkallingen for ikke&#45;dødsklassen
var **92.68%**. Den høyere nøyaktigheten innebar ikke bedre gjenkjenning av
dødsklassen&#46; Disse resultatene gjelder den separate VotingEnsemble&#45;kjøringen,
ikke den tidligere SDK&#45;trente RandomForest&#45;modellen&#46; Det ble ikke beregnet noen AUC på holdout&#45;dataene ut fra
de innsamlede klasseetikettene&#46;

Den innebygde Studio&#45; **Test&#45;** fanen ble synlig da distribusjonen var fullført&#46; Den
brukerutløste forespørselen med én rad viste **Failed to test model: Network Error**,
selv om den samme forespørselen lyktes via autentisert HTTPS&#46; Infernens i nettleseren
er derfor ikke verifisert; vellykket kjøring i tjenesten opphever ikke feilen i brukergrensesnittet&#46;
Ikke bytt kjøretidsmiljø i det stille, deaktiver autentisering eller svekk
nettleserbeskyttelsen&#46; Ta vare på kvitteringer for avgrenset opprydding for hver kjøring; endelig
fakturering fra skyen er ennå ikke verifisert&#46;

## Øving

Fullfør [oppgaven](assignment.md)&#46; Uten tilgang til Azure leverer du de lokale
kontrollene og en gjennomgått jobbspesifikasjon, og markerer tydelig at aktive trinn er blokkert&#46;
Dette er nyttig evidens, ikke en påstand om at en modell er distribuert&#46;

Sammenlign forklaringen din av klassifisering og evaluering med Microsofts
[leksjoner om klassifisering i ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Dette supplerende materialet om klassisk ML erstatter ikke Azure ML&#45;plattformen&#46;

Hvis du senere vil lage generative KI&#45;applikasjoner, er Microsofts
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
en valgfri, separat læringssti&#46; Modellene og arbeidsflytene for applikasjoner der er
ikke alternativer til det klassiske Azure ML SDK v2&#45;eksperimentet i denne leksjonen&#46;

## Gjennomgang av løsningen

Den [referansenotatboken](solution/notebook.ipynb) skiller mellom forberedelse, trening,
valg/registrering, distribusjon og opprydding&#46; Les forklaringscellen
før du aktiverer hvert trinn&#46; Hjelperen brukes også i den veiledede notatboken, slik at
skjemaet for nyttelasten og de trygge jobbinnstillingene ikke kan utvikle seg uavhengig av hverandre&#46;

Forventede lokale resultater er 239/treningsrader og 60/testrader, uten målets/oppfølgingskolonner
i forespørslene, og beståtte frakoblede tester&#46; Beste modeller, måltall og prediksjons&#45;
etiketter fra aktive kjøringer avhenger av kjøringen; feil og utilgjengelig kvote må rapporteres&#46;

## Kunnskapstest

1. Hvorfor reduserer det å utelate `time` lekkasje ved prediksjonstidspunktet uten å bevise klinisk gyldighet?
2. Hvilke kostnader kan fortsatt påløpe etter at en treningsklynge med null minimumsstørrelse blir inaktiv?

## Oppsummering av kapittelet

Du koblet en datakontrakt til en avgrenset, versjonert AutoML&#45;arbeidsflyt og lærte
hvor den lokale evidensen tar slutt&#46; I neste leksjon utforsker vi hvordan man stiller kritiske spørsmål til evidens
i applikasjoner fra den virkelige verden&#46;

[Etterforelesningsquiz](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Kilder og versjonsgjennomgang

Gjennomgått 11&#46; desember 2026&#58;

- [Azure MLs utgivelseshistorikk](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) og [Azure Identitys utgivelseshistorikk](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)&#58; gjeldende stabile klientversjoner er låst ovenfor; ikke&#45;utgitte oppføringer er ikke installasjonsmål&#46;
- [PyYAML&#45;utgivelser](https://github.com/yaml/pyyaml/releases)&#58; den versjonslåste parseren leser eksporterte modelldata med `safe_load`; profilen er ikke en fullstendig låsefil for transitive avhengigheter&#46;
- [Konfigurer AutoML med SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)&#58; MLTable, klassifisering og grenser&#46;
- [Offisielt AutoML&#45;eksempel for tabelldata](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)&#58; underordnede jobber og genererte artefakter; datasettet er forskjellig fra vårt&#46;
- [MLflow&#45;veiledning for administrerte endepunkter](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)&#58; registrerte modeller, kodefri og eksplisitt egendefinert poengberegning, og `input_data`.
- [Autentisering av endepunkter](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) og [arbeidsområdetillatelser](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Varsel om støtte for SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1)&#58; støtten ble avsluttet 30&#46; juni 2026; dette betyr ikke at alle eksisterende v1&#45;jobber sluttet å kjøre&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->