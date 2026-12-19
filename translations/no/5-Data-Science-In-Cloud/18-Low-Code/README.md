# Datavitenskap i skyen: Low-Code-/No-Code-måten

## Innledning

Du har øvd på å samle inn, analysere og formidle data. Bruk nå de
samme beslutningene i **Azure Machine Learning Studio** for å konfigurere et klassisk
tabellbasert AutoML-eksperiment. AutoML prøver algoritmer og innstillinger; du
avgjør fortsatt om dataene, målet og evalueringen er hensiktsmessige.

Den lokale forberedelsen kan fullføres uten en Azure-konto. Opplæring og
valgfri distribusjon bruker betalte ressurser og krever uttrykkelig godkjenning.
Oppretting av data, avgrenset opplæring, inspeksjon av resultater og modellregistrering er
kontrollert i en full nettleser. Valgfri inferens besto SDK- og HTTPS-kontroller,
men Test-panelet i nettleseren rapporterte en nettverksfeil. Distribusjonen og
valideringsloggen nedenfor forklarer denne avgrensningen. Etiketter i brukergrensesnittet kan variere; bruk de
offisielle veiledningene det lenkes til, og noter forskjellene i stedet for å gjette deg gjennom en
betalt operasjon.

[Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Læringsmål

Du skal beskrive et klassifiseringsproblem, undersøke en versjonert dataressurs,
konfigurere et lite AutoML-søk og tolke valideringsresultatene. Disse
ferdighetene kan overføres til Python SDK v2-arbeidsflyten i leksjon 19 på samme plattform.

Du lærer også å skille opplæring fra valgfri inferens og føre en
oppryddingslogg. En vellykket handling i grensesnittet er ikke bevis på at en modell er
trygg eller nyttig for den tiltenkte befolkningen.

## Konseptgrunnlag

Et **eksperiment** grupperer relaterte opplæringsjobber. En **jobb** er en bestemt kjøring,
og dens **underordnede jobber** er forsøkene som tester ulike modeller. En **dataressurs
navngir** et datasett og en versjon, slik at du kan spore inndataene senere.

Eksempelet vårt bruker det historiske datasettet Heart Failure Clinical Records.
`DEATH_EVENT` er død under oppfølging blant pasienter som allerede hadde hjertesvikt
– ikke hjerteinfarkt og ikke utvikling av hjertesvikt. Dette er kun en
læringsøvelse, ikke en medisinsk prediksjonstjeneste. Oppfølgingsperiodene varierer,
kohorten er liten, og en binær klassifiseringsøvelse erstatter ikke overlevelses
analyse eller klinisk validering.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Forstå og klargjør dataene

Begynn med å avgjøre hvilke opplysninger som ville vært tilgjengelige når en prediksjon gjøres. I denne
øvelsen bruker vi grunnlinjemålinger og utelater oppfølgingsvarighet `time`.
Å inkludere en måling som først blir kjent senere, er **lekkasje fra
prediksjonstidspunktet**: det kan få valideringen til å se bedre ut uten å bidra til en reell prediksjon.

Den opprinnelige CSV-filen har disse 13 kolonnene. Behold numeriske binærkolonner som 0/1;
ikke konverter dem vilkårlig til strenger eller boolske JSON-verdier mellom
opplæring og inferens.

| Kolonne | Betydning / enheter |
| --- | --- |
| `age` | Alder i år |
| `anaemia` | Reduksjon i røde blodlegemer eller hemoglobin, kodet 0/1 |
| `creatinine_phosphokinase` | CPK-enzymnivå, mcg/L i kildebeskrivelsen |
| `diabetes` | Diabetesindikator, 0/1 |
| `ejection_fraction` | Prosentandel blod som forlater hjertet ved hver sammentrekning |
| `high_blood_pressure` | Hypertensjonsindikator, 0/1 |
| `platelets` | Blodplater, kiloplateletter/mL i kildebeskrivelsen |
| `serum_creatinine` | Serumkreatinin, mg/dL |
| `serum_sodium` | Serumnatrium, mEq/L |
| `sex` | Kildens binære kjønnskoding; ikke utled en omfattende kjønnsdefinisjon |
| `smoking` | Røykeindikator, 0/1 |
| `time` | Oppfølgingsperiode i dager; utelat fra prediktorer ved grunnlinjen |
| `DEATH_EVENT` | Død under oppfølging, 0/1; mål, aldri en inndatafunksjon |

Bruk [UCI-datasettet](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([ZIP-fil for nedlasting](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Kaggle-speilet [Kaggle-speilet](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
er bare en alternativ kilde hvis CSV-filen samsvarer med kontrollsummen nedenfor.
Bevar [attribusjonen CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
og oppgi kilden: Chicco og Jurman (2020), *Maskinlæring kan predikere
overlevelse hos pasienter med hjertesvikt ut fra serumkreatinin og ejeksjons
fraksjon alene*. Den opprinnelige kliniske kohorten er beskrevet i den lenkede
dokumentasjonen for datasettet. Artikkeltittelen er ikke en klinisk anbefaling.

Den kontrollerte kilden inneholder **299 rader, 203 nuller og 96 enere i målet**. CSV-filens
SHA-256 er:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Bruk [de lokale klargjøringsinstruksjonene i leksjon 19](../19-Azure/README.md#acquire-and-prepare-the-data)
for å få det nøyaktige treningssettet på 239 rader/og testsettet på 60 rader. Det er valgfritt å kjøre den lille lokale
hjelperen som forberedelse til denne low-code-leksjonen; dette er ikke Azure SDK-opplæring.
En instruktør kan gi elever som
foretrekker en helt UI-basert fremgangsmåte, de klargjorte mappene og manifestet. Ikke bytt i det stille ut med et ubekreftet
datasett.

Last bare opp `artifacts/train` mappen. Den inneholder `records.csv`, med 11
prediktorer ved grunnlinjen og `DEATH_EVENT`, samt en `MLTable` fil. `MLTable` er en liten
tekstfil med leseinstruksjoner: den angir CSV-filen og spesifiserer skilletegn,
koding, overskrifter og heltallstypen til `DEATH_EVENT`. CSV-tekst inneholder ikke
kolonnetyper. Uten en uttrykkelig konvertering til heltall kan Studio utlede desimal
etiketter og avvise dem for klassifisering, selv om alle verdiene er 0 eller 1.
Studios **Tabell (mltable)** arbeidsflyt krever denne filen sammen med dataene;
det er ikke tilstrekkelig å laste opp bare CSV-filen.

Kontroller at denne mappen bare inneholder disse to filene, og at `time` er
fjernet fra CSV-filen. Behold `artifacts/test/records.csv` og `request.json` lokal
for endelig evaluering. Det finnes 19 positive testtilfeller. Ikke last opp hele
artifacts-mappen, siden den blander trenings- og testrader.

## 2. Konfigurer et lite Studio-eksperiment

Før du åpner Studio, må dere bli enige om et eksisterende arbeidsområde, abonnement,/ressurs
gruppe, region, administratorgodkjente tillatelser, CPU-kvote, pengebudsjett
og ansvarlig for opprydding. Ikke opprett et arbeidsområde eller be om en omfattende Owner-rolle
bare for å omgå en tillatelsesfeil. Et abonnementstilbud eller en kreditt
garanterer ikke at dette eksperimentet er gratis.

Logg på [Azure Machine Learning Studio](https://ml.azure.com) først etter
godkjenning. Den [offisielle veiledningen for no-code](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
dokumenterer skjermbildene for jobboppretting, men bruker et **annet datasett**. Noen av
distribusjonseksemplene på den siden beskriver fortsatt ACI/med deaktivert autentisering
for inferens; **ikke bruk disse innstillingene her**. Den valgfrie distribusjonen vår følger i stedet
den gjeldende veiledningen for administrerte MLflow-endepunkter.

Bruk en full nettleser for interaktiv pålogging, og fullfør eventuelle Windows Hello-,
sikkerhetsnøkkel- eller flerfaktorforespørsler der. Kontroller **Profil** og **Bytt
katalog** slik at nettleseren bruker den godkjente kontoen, katalogen og abonnementet.
Autentisering med Azure CLI er separat: en fungerende CLI-økt bekrefter ikke
hvilken konto Studio bruker.

1. Velg det godkjente arbeidsområdet. Gå til **Forfatterverktøy → Automatisert ML → Ny
   Automatisert ML-jobb**. Veiviseren vi kontrollerte, grupperer innstillingene under **Opplærings
   metode**, **Grunnleggende innstillinger**, **Oppgavetype og data**, **Oppgaveinnstillinger**,
   **Databehandling** og **Gjennomgå**. Velg automatisert opplæring hvis du blir bedt om å velge en metode.
2. Under **Grunnleggende innstillinger**, gir du eksperimentet et navn, for eksempel `heart-failure-education`
   og gir jobben et unikt navn som du noterer.
3. Under **Oppgavetype og data**, velger du **Klassifisering**. For en ny ressurs
   velger du **Opprett** og gir den navnet `heart-failure-baseline-studio`. Hvis navnet
   allerede finnes, lar du jobbveiviseren stå åpen og åpner arbeidsområdets **Data**
   liste i en annen nettleserfane. Velg den eksisterende ressursen, og velg
   **Ny versjon** i stedet for å opprette et duplikatnavn. I begge arbeidsflytene beholder du
   **Tabell (mltable)** som type, og velger deretter **Fra lokale filer**.
4. Velg det godkjente datalageret, og velg deretter **Last opp mappe** og velg bare
   `artifacts/train`. Filens `MLTable` må referere til `./records.csv` med skilletegnet komma,
   UTF-8-koding, overskrifter i første rad og en konvertering til heltall for
   `DEATH_EVENT`; klargjøringshjelperen skriver disse innstillingene. Bekreft at begge
   filene er ferdig opplastet, og at
   **Overskriv hvis den allerede finnes** er deaktivert. Denne arbeidsflyten bruker `MLTable`
   leseinstruksjonene i stedet for et separat skjermbilde for CSV-format.
5. Gjennomgå og opprett ressursen. En ny ressurs begynner på versjon `1`; en rettelse
   oppretter en ny versjon. Noter type, ID og versjon. Gå tilbake til jobb
   veiviseren, **Oppdater** datalisten, og velg ressursen på nytt uttrykkelig:
   en oppdatering alene kan beholde det tidligere valget. Ikke overskriv filer
   som ligger til grunn for en tidligere versjon. Det separate navnet hindrer forveksling med leksjon 19s
   `heart-failure-baseline-train:1` MLTable. Kontroller at kildefilen har 239 rader
   og 12 numeriske kolonner, begge målklassene og ingen `time`, og undersøk
   kolonnene Studio leser før opplæringen.
6. Velg `DEATH_EVENT` som mål, og kontroller at Studio rapporterer typen heltall,
   ikke **Desimal**. Velg **AUCWeighted** som primærmåling
   (SDK-staving: `AUC_weighted`). Velg **k-fold kryssvalidering** og angi
   **Antall kryssvalideringer** til **3**. Endring av datavalget kan
   tilbakestille dette feltet, så kontroller det på nytt før innsending. La **Testdata** stå som
   **Ingen**; ikke bruk den holdte testfilen til modellvalg.
7. Åpne **Vis flere konfigurasjonsinnstillinger**. Fjern **Forklar beste
   modell** og **Aktiver ensemble-stabling**. Slå av **Bruk alle støttede
   modeller**, og velg deretter **LogisticRegression** og **RandomForest** under
   **Tillatte modeller**. La det valgfrie feltet **Positiv klasseetikett** stå tomt for
   automatisk valg. Dette er en modellinnstilling, ikke et påloggingsfelt: avvis
   forslag fra passordbehandleren, og fjern eventuelle automatisk utfylte kontodetaljer.
   Lagre disse innstillingene. Noter en tilsvarende blokkeringsliste hvis grensesnittet
   tilbyr dette i stedet.
8. Utvid **Grenser**. Sett **Maks. antall forsøk** til **3**, **Maks. samtidige forsøk**
   til **1**, **Maks. antall noder** til **1**, **Tidsavbrudd for eksperiment (minutter)** til **20**
   og **Tidsavbrudd for iterasjon (minutter)** til **15**. Studio-grensesnittet som ble kontrollert
   avviser tidsavbrudd for iterasjon under 15 minutter; ikke kopier SDK-eksempelets
   grense på fem minutter inn i dette feltet. Se etter innebygde valideringsmeldinger
   før du fortsetter.
9. Velg en godkjent CPU **databehandlingsklynge**, minimum **0**, maksimum **1** node,
   med **120 sekunder** før nedskalering etter inaktivitet. Ikke bruk en permanent kjørende
   databehandlingsinstans eller uverifiserte standardinnstillinger for serverløs kjøring. Velg den faktiske SKU-en
   først etter at du har kontrollert minne, pris, regional kapasitet og kvote.
10. Gjennomgå alle innstillingene før du **sender inn opplæringsjobben**. Hvis det gjeldende brukergrensesnittet ikke kan
    uttrykke grensene, må du stoppe før innsending og bruke den uttrykkelige SDK v2-
    konfigurasjonen i leksjon 19 i stedet for å godta ubegrensede standardinnstillinger.

Det kontrollerte Studio-grensesnittet har en bryter for stabling, men ingen separat bryter for avstemming.
Begge metodene kombinerer trente modeller; å deaktivere stabling alene
beviser ikke at avstemming er deaktivert. En jobb med avstemmingsensemble kan legge til arbeid etter
søksforsøkene. SDK-profilen i leksjon 19 deaktiverer uttrykkelig begge metodene og
bruker tidsavbrudd på fem minutter for forsøk. Velg profilen som passer til det godkjente
budsjettet, i stedet for å behandle de to konfigurasjonene som identiske.

Overvåk jobben og kostnadene. Ved en grense på 30 minutter i faktisk tid avbryter du en uferdig
kjøring i Studio, bekrefter avbrytelsen og rydder deretter opp. Tidsavbrudd for søk er ingen
hard utgiftsgrense: klargjøring, forklaringer og andre operasjoner kan øke tiden
og kostnadene. Et lite budsjett kan helt legitimt føre til at ingen modell lykkes.

## 3. Undersøk resultatet, ikke bare ledertavlen

Når den overordnede jobben har status **Fullført**, åpner du **Modeller + underordnede jobber** og undersøker
forsøket som ble valgt, under **Målinger**. Noter ID-ene til den overordnede jobben og den underordnede jobben, trenings
dataversjonen, den løste miljøversjonen, målingen og valideringsmetoden.
Gå gjennom forvekslingsmatrisen og tilbakekalling for hver klasse, i tillegg til AUC.

«Best» betyr best blant forsøkene som ble kjørt med denne målingen – ikke best mulig,
objektiv eller klinisk validert. Funksjonsforklaringer beskriver den tilpassede modellens
atferd, ikke årsakssammenhenger. Generering av forklaringer er en valgfri,
separat budsjettert jobb.

I den valgte underordnede jobbens **Utdata + logger**, finner du MLflow-modellmappen
som inneholder `MLmodel`, signaturen `conda.yaml`, `python_env.yaml`,
`requirements.txt` og den lagrede modellen. Les kjøretidsmetadataene i tillegg til
funksjonsnavnene; opplæringskjøretiden er separat fra det lokale Python-
miljøet ditt.

Åpne barnjobbens verktøylinjevalg **Flere kommandoer → Registrer modell**. Velg den navngitte
utdataen som inneholder mappen, bekreft **MLflow** som type, og angi et modell
navn og en versjon. Gjennomgå før du velger **Registrer**. Følg lenken for å fullføre, og kontroller
modellens type, versjon og lenken til **Opprettet av jobb** mot den valgte underordnede jobben.
Hvis artefaktene mangler, undersøk jobben i stedet for å velge en
tilfeldig pickle&#46; Sammenlign med
[den offisielle registreringsveiledningen](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4&#46; Valgfri HTTPS&#45;distribusjon og opprydding

Du kan fullføre opplæringsleksjonen uten å la en nettjeneste kjøre videre&#46;
Distribusjon er valgfritt og har separate kvoter/tillatelser/budsjettbegrensninger&#46;
Administrerte nettinstanser kan medføre kostnader selv når det ikke kommer forespørsler&#46;

Hvis du vil prøve inferens, bruker du **Endpoints → Real-time endpoints → Create** og velger
den registrerte MLflow&#45;modellen&#46; Velg **More options** i stedet for å umiddelbart
sende inn hurtigdistribusjonspanelet&#58; standardvalget var avkrysset med tre instanser&#46;
I **Endpoint**, velger du et unikt navn, **Managed** beregning og **Microsoft Entra
tokenbasert (Azure AD)** autentisering (`aad_token`)&#46; Kontroller at den påloggede
identiteten har tillatelse til å kjøre poengberegning&#46; Gå gjennom distribusjons&#45; og beregningsinnstillingene,
inkludert nøyaktig én godkjent serveringsinstans, før du sender inn noe&#46;

MLflow&#45;distribusjon uten kode kan generere et poengberegningsmiljø fra modellen&#46;
Gå gjennom avhengighetene og organisasjonens godkjente pakkekilder før du
tillater et bygg&#46; Leksjon 19 bruker i stedet et løst, Microsoft&#45;kuratert
miljø med en eksplisitt poengberegningsadapter og verifiserer de nedlastede modell&#45;
artefaktene&#46;

I den avanserte veiviserens **Code + environment** trinn finnes det en **Customize environment
og poengberegningsskript** bryter&#46; For denne eksplisitte fremgangsmåten velger du
[poengberegningsadapteren fra leksjon 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) og den nøyaktige kuraterte
miljøversjonen som er registrert for modellen&#46; Ikke erstatt den med veiviserens
nyeste versjon&#46; I grensesnittet som ble kontrollert, `ai-ml-automl:65` var oppført, men
filtrering etter modellens løste versjon `41` ga ingen resultater&#46; Den
versjonerte registeroppføringen og SDK&#45;referansen var fortsatt tilgjengelige&#46; Hvis den nødvendige
versjonen eller autentiseringsinnstillingene ikke er tilgjengelige i veiviseren, må du stoppe før
**Deploy** og bruke den eksplisitte SDK&#45;konfigurasjonen fra leksjon 19 med godkjenning; ikke
deaktiver autentisering eller bygg et ikke&#45;gjennomgått erstatningsmiljø&#46;

Registrer om distribusjonen ble opprettet via Studio eller SDK&#46; Kontroller deretter
det faktiske serveringsmiljøet og modellens signatur opp mot forespørselen med 11 funksjoner&#46;
Vent til distribusjonen får statusen **Succeeded**; det kontrollerte grensesnittet
viste ikke **Test** mens distribusjonen fortsatt ble opprettet&#46; Åpne **Test**,
velg den tiltenkte distribusjonen eksplisitt, og lim inn den klargjorte `request.json`.
Dette kortere eksemplet viser samme struktur med én rad&#58;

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

Raden ovenfor er syntetisk og viser bare formen&#46; Ta aldri med mål&#45;
eller oppfølgingsvarigheten i forespørselen&#46; Dette `input_data` formatet samsvarer med MLflow
servering uten kode og adapteren fra leksjon 19; andre egendefinerte skript kan kreve et
annet format&#46; Kontroller at
endepunktets URI begynner med **HTTPS**, la TLS&#45;verifisering være aktivert, og ikke
lim inn legitimasjon i en lagret notatblokk&#46;

Velg **Test** og undersøk det faktiske svaret&#46; Hvis panelet viser
**Network Error**, må du ikke regne denne meldingen som en prediksjon eller endre
autentisering, TLS eller nettleserbeskyttelse for å få den til å forsvinne&#46; Registrer
nettleserfeilen separat fra eventuelle autoriserte SDK&#45;/HTTPS&#45;kontroller&#46; Under
valideringen lyktes en forespørsel med én rad fra det reserverte testsettet via
autentisert HTTPS, men den samme forespørselen i Studio viste
**Failed to test model: Network Error**.

Forvent én klasseetikett per rad, ikke en garantert `[true, false]` sekvens&#46; En null
betyr at den tilpassede modellen valgte klassen «ingen registrert død i oppfølgingsperioden»;
det bekrefter ikke at en person er trygg eller ikke vil få et hjerteinfarkt&#46; Bruk
de faktiske etikettene fra holdout&#45;settet én gang til å rapportere nøyaktighet, gjenkalling og en majoritetsklasse&#45;
baseline&#46; Dokumenter usikkerheten i stedet for å justere modellen etter det endelige testsettet&#46;

Etter testing – eller etter en mislykket distribusjon – sletter du **bare**
endepunktet og distribusjonene fra denne øvelsen&#46; Avbryt uferdige jobber, slett den dedikerte trenings&#45;
klyngen, og stopp/slett eventuelle separat opprettede beregningsinstanser&#46; Kontroller at disse
navnene er borte og at ingen noder kjører&#46; Registrer en kvittering for oppryddingen&#46; Opplastede
data, modellressurser, lagring, registerbilder og logger kan fortsatt medføre kostnader;
arkivering av ressurser sletter ikke dataene&#46; Sletting av hele ressursgruppen
krever en separat bekreftelse på at alle ressursene tilhører denne øvelsen&#46;
Azure MLs oppbevaring ved myk sletting kan reservere navnet på et fjernet arbeidsområde; bruk et
nytt navn for en ny, midlertidig øvelse i stedet for å gjenopprette eller slette permanent et
arbeidsområde du ikke har bekreftet eierskapet til&#46;

## Sett det hele sammen

Studio og SDK v2 uttrykker de samme ML&#45;beslutningene, selv når veiviserne for dataressurser
er ulike&#46; Ta vare på den opprinnelige datahashen, manifestet for det klargjorte datasplittet og de nøyaktige
ressurs&#45;ID&#45;ene/versjonene, jobb&#45;/miljøet,/modell&#45;ID&#45;ene, evalueringen og oppryddingen samlet&#46;

11&#46; desember 2026 lastet gjennomgangen i full nettleser opp de klargjorte trenings&#45;
dataene, opprettet en korrigert versjon av dataressursen med heltallsmål og sendte inn én avgrenset
Studio&#45;jobb&#46; Den ble fullført på omtrent 12 minutter&#46; Resultatlisten inneholdt to
RandomForest&#45;forsøk og én vinnende VotingEnsemble, med kryssvaliderings&#45;
vektet AUC **0.7644**. Vinnerens måltall, MLflow&#45;filer og kjøretidsmetadata
ble undersøkt før modellen ble registrert via Studio&#46;

Den rå forvekslingsmatrisen samlet de tre valideringsfoldene&#46; Radene er sanne
etiketter, og kolonnene er predikerte etiketter&#58;

| Sann klasse | Predikert 0 | Predikert 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

For klasse 1 er **gjenkalling** andelen faktiske positive tilfeller som ble funnet&#58;
`38 / (39 + 38)`, eller **49.35%**. Dette er en nyttig påminnelse om ikke å bedømme
modellen bare etter AUC&#46; Disse antallene beskriver radene i treningens kryssvalidering,
ikke testsettet på 60 rader som ble holdt utenfor&#46; Forholdstall beregnet fra samlede antall kan også
avvike fra Studios gjennomsnitt av måltall per fold&#46;

Veiviseren for endepunkt ble undersøkt separat&#58; Entra&#45;autentisering og et egendefinert
poengberegningsskript var tilgjengelige, men den nøyaktige kuraterte kjøretiden var ikke oppført&#46;
Det godkjente SDK&#45;alternativet distribuerte den Studio&#45;registrerte modellen med kurs&#45;
adapteren og den nøyaktige kjøretiden&#46; Både SDK&#45;kall og autentisert HTTPS ga
de samme 60 prediksjonene fra holdout&#45;settet&#46; Forespørsler med manglende kolonner og for store heltall
ble avvist med HTTP 424 og modellstatus 400, og ble ikke regnet som prediksjoner&#46;

På dette urørte holdout&#45;settet var nøyaktigheten **71.67%**, sammenlignet med en **68.33%**
baseline for majoritetsklassen&#46; Gjenkallingen for dødsklassen var **26.32%** (5 av 19 tilfeller);
gjenkallingen for klassen uten dødsfall var **92.68%** (38 av 41)&#46; Dette er andre rader og
måltall enn resultatene fra kryssvalideringen ovenfor&#46; Bare klasseetiketter ble
samlet inn, så det ble ikke beregnet noen AUC for holdout&#45;settet&#46;

Den opprinnelige Test&#45;fanen ble undersøkt etter distribusjonen&#46; En forespørsel startet av
brukeren viste **Failed to test model: Network Error**, så inferens i nettleseren er fortsatt
uverifisert til tross for vellykkede tjenestekontroller&#46; Dette er ikke en påstand om
distribusjon kun via brukergrensesnittet eller om at hele brukergrensesnittet fungerte&#46; Se leksjon 19 for resultatene fra den separate
SDK&#45;trente modellen&#46; Du må fortsatt verifisere dine egne kvoter, tillatelser, miljø&#45;
kompatibilitet, distribusjon, kostnader og opprydding; en
tidligere kontroll er ingen garanti eller klinisk validering&#46;

## Øvingsoppgave

Fullfør [oppgaven](assignment.md)&#46; Hvis du ikke har tilgang til skyen, leverer du
en datakontrakt og en kommentert konfigurasjonsplan der de praktiske trinnene er tydelig
merket som blokkert; ikke finn på skjermbilder eller måltall&#46;

Hvis du vil lære mer om klassisk maskinlæring, kan du se Microsofts
[klassifiseringspensum ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Det supplerer evalueringskonseptene uten å endre plattformen i denne leksjonen&#46;

Hvis du vil utforske et separat, valgfritt emne, kan du se Microsofts
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).
Leksjonene om generative KI&#45;applikasjoner erstatter ikke dette klassiske Azure ML
Studio&#45;eksperimentet og legger ikke til krav i oppgaven&#46;

## Gjennomgang av løsningen

Sammenlign konfigurasjonen din med tabellen og de avgrensede jobbinnstillingene i
[leksjon 19](../19-Azure/README.md)&#46; Referansen der inkluderer lokale forespørselskontroller
og en valgfri, sikret Azure&#45;arbeidsflyt&#46; En annen vinnende algoritme eller
prediksjon er ikke i seg selv en feil&#46;

Kontroller i stedet at mål&#45;/og funksjonsvariablene er riktige, at testsettet ble holdt utenfor,
at måltallene er endelige, at opphavsinformasjonen er registrert og at oppryddingen er verifisert&#46; Manglende kvoter
eller en mislykket treningskjøring skal dokumenteres ærlig&#46;

## Kunnskapstest

1. Hvorfor bør en oppfølgingsmåling utelates fra en baseline&#45;prediksjon?
2. Hvorfor viser ikke en høy AUC for validering at modellen er klinisk nyttig?

## Oppsummering av kapitlet

Du knyttet beslutninger om datasettet til Studios AutoML&#45;arbeidsflyt og lærte å
skille et lite undervisningseksperiment fra et operativt system&#46; I
neste leksjon uttrykker du de samme beslutningene med den støttede SDK v2&#46;

[Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Gjennomgang og selvstudium

Kilder gjennomgått 11&#46; desember 2026&#58;

- [Konfigurer AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Administrerte MLflow&#45;endepunkter og inndataformat](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Autentiser online&#45;endepunkter](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI&#45;datasett og attribusjon](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

De eldre skjermbildene i repositoriet er historiske illustrasjoner, ikke dokumentasjon
på dagens virkemåte for brukergrensesnittet&#46; Det antydes ikke at Azure Container Instances fases ut;
kurset velger nå autentiserte, administrerte endepunkter&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->