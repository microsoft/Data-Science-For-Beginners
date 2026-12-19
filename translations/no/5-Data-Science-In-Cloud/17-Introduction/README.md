# Introduksjon til datavitenskap i skyen

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Datavitenskap i skyen: introduksjon – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |


I denne leksjonen lærer du de grunnleggende prinsippene for skyen. Deretter får du se hvorfor det kan være interessant å bruke skytjenester til å kjøre datavitenskapsprosjektene dine, og vi ser på noen eksempler på datavitenskapsprosjekter som kjøres i skyen. 


## [Quiz før leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Hva er skyen?

Skyen, eller nettskyen, er levering av et bredt utvalg av databehandlingstjenester som betales etter forbruk og driftes på en infrastruktur via internett. Tjenestene omfatter blant annet lagring, databaser, nettverk, programvare, analyse og intelligente tjenester. 

Vi skiller vanligvis mellom offentlige, private og hybride skyer på følgende måte: 

* Offentlig sky: En offentlig sky eies og driftes av en tredjepartsleverandør av skytjenester, som leverer databehandlingsressursene sine til offentligheten via internett. 
* Privat sky: viser til databehandlingsressurser i skyen som brukes utelukkende av én bedrift eller organisasjon, med tjenester og infrastruktur som vedlikeholdes på et privat nettverk. 
* Hybrid sky: kobler sammen privat sky eller lokal infrastruktur med offentlige skytjenester, slik at organisasjoner kan velge hvor ulike arbeidsbelastninger og data skal ligge.

De fleste databehandlingstjenester i skyen faller inn under tre kategorier: Infrastruktur som en tjeneste (IaaS), Plattform som en tjeneste (PaaS) og Programvare som en tjeneste (SaaS).

* Infrastruktur som en tjeneste (IaaS): brukerne leier en IT-infrastruktur, for eksempel servere og virtuelle maskiner (VM-er), lagring, nettverk og operativsystemer 
* Plattform som en tjeneste (PaaS): brukerne leier et miljø for utvikling, testing, levering og administrasjon av programvareapplikasjoner. Brukerne trenger ikke å bekymre seg for å sette opp eller administrere den underliggende infrastrukturen av servere, lagring, nettverk og databaser som trengs for utvikling. 
* Programvare som en tjeneste (SaaS): brukerne får tilgang til programvareapplikasjoner via internett, på forespørsel og vanligvis gjennom et abonnement. Brukerne trenger ikke å bekymre seg for drift og administrasjon av programvaren, den underliggende infrastrukturen eller vedlikehold som programvareoppgraderinger og sikkerhetsoppdateringer. 

Noen av de største skyleverandørene er Amazon Web Services, Google Cloud Platform og Microsoft Azure.

Ansvaret er delt: Selv når en leverandør administrerer servere og programvare
oppdateringer, må du fortsatt sørge for riktige datatillatelser, tilgangskontroller,
konfigurasjons- og oppbevaringsvalg. Betaling etter forbruk er ikke en utgiftsgrense.
Lagring og et klargjort endepunkt for inferens kan fortsette å koste penger selv når ingen treningsjobb
kjører.

## Hvorfor velge skyen for datavitenskap? 

Utviklere og IT-fagfolk velger å jobbe med skyen av mange grunner, blant annet følgende:

* Innovasjon: Du kan gi applikasjonene dine nye funksjoner ved å integrere innovative tjenester som skyleverandører har laget, direkte i appene dine.
* Fleksibilitet: Du betaler bare for tjenestene du trenger, og kan velge blant et bredt utvalg av tjenester. Vanligvis betaler du etter forbruk og tilpasser tjenestene etter hvert som behovene dine utvikler seg. 
* Budsjett: Du trenger ikke å foreta innledende investeringer i maskinvare og programvare eller sette opp og drifte lokale datasentre. Du kan ganske enkelt betale for det du bruker. 
* Skalerbarhet: Ressursene dine kan skaleres etter prosjektets behov. Det betyr at appene dine kan bruke mer eller mindre datakraft, lagring og båndbredde ved å tilpasse seg eksterne faktorer når som helst. 
* Produktivitet: Du kan fokusere på virksomheten din i stedet for å bruke tid på oppgaver som andre kan håndtere, for eksempel administrasjon av datasentre. 
* Pålitelighet: Nettskyen tilbyr flere måter å sikkerhetskopiere dataene dine kontinuerlig på, og du kan sette opp planer for nødgjenoppretting for å holde virksomheten og tjenestene i gang, også i krisetider.
* Sikkerhet: Du kan dra nytte av retningslinjer, teknologier og kontroller som styrker sikkerheten i prosjektet ditt. 

 Dette er noen av de vanligste grunnene til at folk velger å bruke skytjenester. Nå som vi har fått en bedre forståelse av hva skyen er og de viktigste fordelene ved den, skal vi se nærmere på arbeidsoppgavene til dataforskere og utviklere som jobber med data, og hvordan skyen kan hjelpe dem med flere utfordringer de kan møte: 

* Lagring av store datamengder: I stedet for å kjøpe, administrere og beskytte store servere kan du lagre dataene direkte i skyen med løsninger som Azure Cosmos DB, Azure SQL Database og Azure Data Lake Storage.
* Utføring av dataintegrasjon: Dataintegrasjon er en viktig del av datavitenskap, som gjør det mulig å gå fra datainnsamling til handling. Med dataintegrasjonstjenester i skyen kan du samle inn, transformere og integrere data fra ulike kilder i ett datavarehus med Data Factory. 
* Databehandling: Behandling av store datamengder krever mye datakraft, og ikke alle har tilgang til maskiner som er kraftige nok. Derfor velger mange å utnytte skyens enorme datakraft direkte for å kjøre og distribuere løsningene sine. 
* Bruk av dataanalysetjenester: Skytjenester som Azure Synapse Analytics, Azure Stream Analytics og Azure Databricks kan hjelpe deg med å gjøre dataene om til innsikt du kan handle ut fra. 
* Bruk av maskinlæring og datainformasjonstjenester: I stedet for å starte fra bunnen av kan du bruke maskinlæringsalgoritmer som tilbys av skyleverandøren, med tjenester som AzureML. Du kan også bruke kognitive tjenester som tale-til-tekst, tekst-til-tale, datasyn og mer.

## Læringsmål og forkunnskaper

Bygg videre på datalivssyklusen for å forklare når ekstern databehandling og/lagring er nyttig,
sammenlign ansvarsområder og kostnader for skytjenester, og identifiser når lokal
analyse er tilstrekkelig. Dette er en lesebasert/undersøkelsesleksjon: Du trenger ingen konto, utrulling
eller betalte ressurser. De to neste leksjonene handler fortsatt om Azure Machine
Learning og klassisk tabellbasert maskinlæring.

## Eksempler på datavitenskap i skyen 

La oss gjøre dette mer konkret ved å se på et par scenarioer. 
 
### Sanntidsanalyse av sentiment i sosiale medier

Dette er en historisk arkitekturillustrasjon, ikke en øvelse som kan kjøres. Per
gjennomgangen av dette kurset (11. desember 2026), krever sanntidsdata fra X/Twitter separat
verifisert API-tilgang, vurdering av vilkår og personvern,/samtykkebeslutninger og betaling. Azure-strømmeressurser
kan også medføre kostnader. Ikke klargjør slike ressurser for undersøkelsesoppgaven i denne leksjonen; bruk et statisk eksempel med passende lisens for å drøfte utformingen.
—

Vi begynner med et scenario som ofte utforskes av dem som starter med maskinlæring: sanntidsanalyse av sentiment i sosiale medier. 

La oss si at du driver et nyhetsnettsted og ønsker å utnytte sanntidsdata for å forstå hvilket innhold leserne dine kan være interessert i. For å finne ut mer kan du lage et program som utfører sanntidsanalyse av sentiment i Twitter-innlegg om temaer som er relevante for leserne dine. 

De viktigste indikatorene du vil se på, er volumet av tweet-er om bestemte temaer (emneknagger) og sentiment, som fastslås ved hjelp av analyseverktøy som utfører sentimentanalyse av de angitte temaene. 

Fremgangsmåten for å opprette dette prosjektet er som følger: 

* Opprett en event hub for inndata i strøm, som samler inn data fra Twitter 
* Konfigurer og start et Twitter-klientprogram som kaller Twitter Streaming-API-ene 
* Opprett en Stream Analytics-jobb 
* Angi jobbens inndata og spørring 
* Opprett en utgangsmottaker og angi jobbens utdata 
* Start jobben 

Se hele prosessen i [dokumentasjonen](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analyse av vitenskapelige artikler

La oss ta et annet eksempel på et prosjekt laget av [Dmitry Soshnikov](http://soshnikov.com), en av forfatterne av dette læreplanmaterialet. 

Dmitry laget et verktøy som analyserer COVID-artikler. Når du går gjennom dette prosjektet, får du se hvordan du kan lage et verktøy som henter ut kunnskap fra vitenskapelige artikler, gir innsikt og hjelper forskere med å navigere effektivt gjennom store artikkelsamlinger.

La oss se på de ulike trinnene som brukes: 

* Uthenting og forhåndsbehandling av informasjon med [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Bruk av [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) til parallellisering av behandlingen
* Lagring og spørring av informasjon med [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Opprett et interaktivt instrumentbord for datautforskning og visualisering med Power BI

Se hele prosessen på [Dmitrys blogg](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Som du ser, kan vi utnytte skytjenester på mange måter for å utføre datavitenskap. 

## Fotnote

Kilder:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Quiz etter leksjonen

## [Quiz etter leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Oppgave

[Markedsundersøkelse](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->