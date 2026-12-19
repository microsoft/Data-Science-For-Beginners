# Definere datavitenskap

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Definere datavitenskap – _Sketchnote av [@nitya](https://twitter.com/nitya)_               |

---

[![Video om definering av datavitenskap](../../../../translated_images/no/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Hva er data?

I hverdagen er vi hele tiden omgitt av data. Teksten du leser nå, er data. Listen over vennenes telefonnumre på smarttelefonen din er data, og det samme er klokkeslettet som vises på klokken din. Som mennesker håndterer vi data helt naturlig, for eksempel når vi teller pengene vi har, eller skriver brev til vennene våre.

Data ble imidlertid mye viktigere da datamaskinene ble utviklet. Datamaskiners viktigste oppgave er å utføre beregninger, men de trenger data for å gjøre det. Derfor må vi forstå hvordan datamaskiner lagrer og behandler data.

Med internettets fremvekst fikk datamaskiner en større rolle som enheter for håndtering av data. Hvis du tenker over det, bruker vi nå datamaskiner stadig mer til databehandling og kommunikasjon, heller enn til faktiske beregninger. Når vi skriver en e-post til en venn eller søker etter informasjon på internett, oppretter, lagrer, overfører og manipulerer vi i bunn og grunn data.
> Husker du sist du brukte en datamaskin til å faktisk beregne noe? 

## Hva er datavitenskap?

På [Wikipedia](https://en.wikipedia.org/wiki/Data_science), **datavitenskap** defineres som *et vitenskapelig fagfelt som bruker vitenskapelige metoder til å hente ut kunnskap og innsikt fra strukturerte og ustrukturerte data, og anvende kunnskapen og den praktisk anvendbare innsikten fra data på tvers av et bredt spekter av bruksområder*. 

Denne definisjonen fremhever følgende viktige aspekter ved datavitenskap:

* Hovedmålet med datavitenskap er å **hente ut kunnskap** fra data, med andre ord å **forstå** data, finne skjulte sammenhenger og lage en **modell**.
* Datavitenskap bruker **vitenskapelige metoder**, som sannsynlighet og statistikk. Da begrepet *datavitenskap* først ble introdusert, hevdet noen faktisk at datavitenskap bare var et nytt og fancy navn på statistikk. I dag er det tydelig at fagfeltet er mye bredere.    
* Kunnskapen som innhentes, bør anvendes til å skape **praktisk anvendbar innsikt**, det vil si praktisk innsikt som du kan bruke i reelle forretningssituasjoner.
* Vi bør kunne håndtere både **strukturerte** og **ustrukturerte** data. Vi kommer tilbake til de ulike datatypene senere i kurset.
* **Bruksområde** er et viktig begrep, og dataforskere trenger ofte en viss grad av ekspertise innenfor problemområdet, for eksempel finans, medisin eller markedsføring.

> Et annet viktig aspekt ved datavitenskap er at faget undersøker hvordan data kan samles inn, lagres og behandles ved hjelp av datamaskiner. Statistikk gir oss det matematiske grunnlaget, mens datavitenskap anvender matematiske begreper for å trekke innsikt ut av data.

En av måtene (som tilskrives [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) å se på datavitenskap på er å betrakte det som et eget vitenskapelig paradigme:

* **Empirisk**, der vi hovedsakelig baserer oss på observasjoner og resultater fra eksperimenter
* **Teoretisk**, der nye begreper oppstår fra eksisterende vitenskapelig kunnskap
* **Beregningsbasert**, der vi oppdager nye prinsipper ved hjelp av beregningseksperimenter
* **Datadrevet**, basert på å oppdage sammenhenger og mønstre i dataene  

## Andre beslektede fagfelt

Siden data finnes overalt, er datavitenskap også et bredt fagfelt som berører mange andre disipliner.

<dl>
<dt>Databaser</dt>
<dd>
En viktig vurdering er <b>hvordan lagre</b> dataene, det vil si hvordan strukturere dem på en måte som muliggjør raskere behandling. Det finnes ulike typer databaser som lagrer strukturerte og ustrukturerte data, noe <a href="../../2-Working-With-Data/README.md">vi skal se nærmere på i kurset vårt</a>.
</dd>
<dt>Stordata</dt>
<dd>
Ofte trenger vi å lagre og behandle svært store datamengder med en relativt enkel struktur. Det finnes egne metoder og verktøy for å lagre slike data distribuert på en dataklynge og behandle dem effektivt.
</dd>
<dt>Maskinlæring</dt>
<dd>
En måte å forstå data på er å <b>bygge en modell</b> som kan forutsi et ønsket resultat. Utvikling av modeller fra data kalles <b>maskinlæring</b>. Du kan gjerne ta en titt på <a href="https://aka.ms/ml-beginners">Maskinlæring for nybegynnere</a> -læreplanen vår for å lære mer om dette.
</dd>
<dt>Kunstig intelligens</dt>
<dd>
Kunstig intelligens (KI) utvikler systemer som utfører oppgaver som resonnering, persepsjon og språkbehandling. Noen tilnærminger bruker modeller som er lært fra data, mens andre bruker eksplisitte regler. Maskinlæring er ett av områdene innen KI. Disse systemene kan bidra til å hente ut strukturert informasjon fra tekst eller bilder, men prediksjonene deres viser ikke at de har menneskelignende forståelse.
</dd>
<dt>Visualisering</dt>
<dd>
Store datamengder er uforståelige for mennesker, men når vi lager nyttige visualiseringer ved hjelp av dataene, kan vi forstå dem bedre og trekke noen konklusjoner. Derfor er det viktig å kjenne til mange måter å visualisere informasjon på – noe vi skal ta for oss i <a href="../../3-Data-Visualization/README.md">del 3</a> av kurset vårt. Beslektede fagområder omfatter også <b>infografikk</b>, og <b>menneske–datamaskin-interaksjon</b> generelt. 
</dd>
</dl>

## Datatyper

Som vi allerede har nevnt, finnes data overalt. Det er nyttig å skille mellom **strukturerte** og **ustrukturerte** representasjoner. Strukturerte data følger et definert skjema, ofte i form av en tabell eller en samling tabeller. Ustrukturert innhold, som prosa eller et bilde, følger ikke direkte et tabellskjema. **Semistrukturerte** data bruker funksjoner som navngitte felt eller tagger uten nødvendigvis å ha ett fast tabelloppsett til felles. En fil kan inneholde hvilken som helst av disse representasjonene.

| Strukturert                                                                   | Semistrukturert                                                                                | Ustrukturert                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Liste over personer med telefonnumrene deres                                      | Wikipedia-sider med lenker                                                                     | Teksten fra Encyclopaedia Britannica        |
| Temperaturen i alle rom i en bygning hvert minutt de siste 20 årene | Samling av vitenskapelige artikler i JSON-format med forfattere, publiseringsdato og sammendrag | Fildeling med bedriftsdokumenter     |
| Antall besøkende som kommer inn i en bygning per time                              | Nettsider                                                                                 | Bilder brukt med tillatelse             |

## Hvor får man tak i data?

Det finnes mange mulige datakilder, og det er umulig å ramse opp alle! La oss likevel nevne noen typiske steder du kan hente data fra:

* **Strukturert**
  - **Tingenes internett** (IoT), inkludert data fra ulike sensorer, for eksempel temperatur- eller trykksensorer, gir mye nyttig data. Hvis en kontorbygning for eksempel er utstyrt med IoT-sensorer, kan vi automatisk styre oppvarming og belysning for å minimere kostnadene. 
  - **Undersøkelser** som vi ber brukere om å fylle ut etter et kjøp eller etter å ha besøkt et nettsted.
  - **Atferdsanalyse** kan for eksempel hjelpe oss med å forstå hvor langt inn på et nettsted en bruker går, og hva som vanligvis er grunnen til at brukeren forlater nettstedet.
* **Ustrukturert**
  - **Tekster** kan være en rik kilde til innsikt, for eksempel en samlet **sentimentskår**, eller å hente ut nøkkelord og semantisk betydning.
  - **Bilder** eller **video**. En video fra et overvåkningskamera kan brukes til å anslå trafikkmengden på veien og informere folk om mulige trafikkorker.
* **Semistrukturert**
  - Webserverens **logger**, som JSON-poster, kan hjelpe med å telle forespørsler til ulike sider. Et tidsstempel for en forespørsel alene forteller oss ikke hvor lenge noen leste en side.
  - **Poster fra sosiale nettverk** kan beskrive forbindelser og samhandling. De fastslår ikke noens personlighet eller hensikter. Samle inn og analyser personopplysninger bare når det finnes et passende formål og tillatelse.

Når du kjenner til ulike mulige datakilder, kan du tenke på forskjellige situasjoner der datavitenskapelige teknikker kan brukes til å forstå situasjonen bedre og forbedre forretningsprosesser. 

## Hva kan du gjøre med data?

I datavitenskap fokuserer vi på følgende trinn i datareisen:

<dl>
<dt>1) Datainnsamling</dt>
<dd>
Det første trinnet er å samle inn dataene. I mange tilfeller kan dette være en enkel prosess, for eksempel når data fra en nettapplikasjon sendes til en database, men noen ganger må vi bruke spesielle teknikker. Data fra IoT-sensorer kan for eksempel være overveldende, og det er god praksis å bruke buffringsendepunkter som IoT Hub til å samle inn alle dataene før videre behandling.
</dd>
<dt>2) Datalagring</dt>
<dd>
Det kan være utfordrende å lagre data, spesielt når det er snakk om stordata. Når du bestemmer hvordan dataene skal lagres, er det lurt å tenke på hvordan du ønsker å spørre etter dataene i fremtiden. Det finnes flere måter å lagre data på:
<ul>
<li>En relasjonsdatabase lagrer en samling tabeller og bruker et eget språk kalt SQL til å spørre etter data i dem. Tabellene er vanligvis organisert i ulike grupper kalt skjemaer. I mange tilfeller må vi konvertere dataene fra det opprinnelige formatet slik at de passer til skjemaet.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> systemer kan lagre dokumenter, nøkkel-verdi-par, grafer eller andre modeller. Azure Cosmos DB for NoSQL lagrer for eksempel JSON-dokumenter og støtter SQL-lignende spørringer. Validering av skjemaer, koblinger og begrensninger for relasjoner varierer fra produkt til produkt; et fleksibelt skjema fjerner ikke behovet for å validere data.</li>
<li>En <a href="https://en.wikipedia.org/wiki/Data_lake">datasjø</a> kan inneholde strukturerte, semistrukturerte og ustrukturerte data i opprinnelig eller bearbeidet form. Store samlinger kan kreve distribuert behandling. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, for eksempel, er et kolonneorientert format for strukturerte tabelldata som ofte lagres i en datasjø.</li>
</ul>
</dd>
<dt>3) Databehandling</dt>
<dd>
Dette er den mest spennende delen av datareisen, som innebærer å konvertere dataene fra den opprinnelige formen til en form som kan brukes til visualisering/modelltrening. Når vi arbeider med ustrukturerte data som tekst eller bilder, kan vi måtte bruke KI-teknikker for å hente ut <b>trekk</b> fra dataene og dermed konvertere dem til strukturert form.
</dd>
<dt>4) Visualisering / Menneskelig innsikt</dt>
<dd>
Ofte må vi visualisere dataene for å forstå dem. Ulike visualiseringer kan avdekke mønstre, mangler eller overraskende verdier. Statistiske teknikker bidrar til å vurdere hypoteser og kvantifisere sammenhenger, men en observert korrelasjon beviser ikke årsakssammenheng.
</dd>
<dt>5) Opplæring av en prediktiv modell</dt>
<dd>
Siden det endelige målet med datavitenskap er å kunne ta beslutninger basert på data, kan vi ønske å bruke teknikkene innen <a href="http://github.com/microsoft/ml-for-beginners">maskinlæring</a> til å bygge en prediktiv modell. Deretter kan vi bruke den til å lage prediksjoner med nye datasett med lignende strukturer.
</dd>
</dl>

Avhengig av de aktuelle dataene kan noen trinn selvsagt utelates (for eksempel når dataene allerede finnes i databasen, eller når vi ikke trenger å trene en modell), og noen trinn kan gjentas flere ganger (for eksempel databehandling).

## Digitalisering og digital transformasjon

I løpet av det siste tiåret har mange bedrifter begynt å forstå hvor viktige data er når de skal ta forretningsbeslutninger. For å anvende datavitenskapelige prinsipper i driften av en bedrift må man først samle inn data, det vil si oversette forretningsprosesser til digital form. Dette kalles **digitalisering**.  Når datavitenskapelige teknikker brukes på disse dataene for å veilede beslutninger, kan det føre til betydelige produktivitetsøkninger (eller til og med en omlegging av virksomheten), og kalles **digital transformasjon**.

La oss se på et eksempel. Tenk deg at vi har et kurs i datavitenskap (som dette) som vi tilbyr studenter på nettet, og at vi vil bruke datavitenskap til å forbedre det. Hvordan kan vi gjøre det?

Vi kan begynne med å spørre: «Hva kan digitaliseres?» Den enkleste måten er å måle hvor lang tid hver student bruker på å fullføre hver modul, og måle kunnskapen de har tilegnet seg ved å gi en flervalgsprøve på slutten av hver modul. Ved å beregne gjennomsnittlig tidsbruk for alle studentene kan vi finne ut hvilke moduler som er vanskeligst for dem, og arbeide med å forenkle dem.

> Du kan innvende at denne framgangsmåten ikke er ideell, fordi modulene kan ha ulik lengde. Det er sannsynligvis mer rettferdig å dele tiden på lengden av modulen (målt i antall tegn)og sammenligne disse verdiene i stedet.

Når vi begynner å analysere resultatene fra flervalgsprøver, kan vi prøve å finne ut hvilke konsepter elevene har problemer med å forstå, og bruke denne informasjonen til å forbedre innholdet. For å gjøre det må vi utforme prøvene slik at hvert spørsmål er knyttet til et bestemt konsept eller en kunnskapsdel.

Vi kan også sammenligne fullføringsmønstre på tvers av læringsforhold, for eksempel enhetstype eller tilgang til et rolig studiested, når denne informasjonen kan samles inn på en hensiktsmessig måte. Fullføringstid alene måler ikke evner: tidligere erfaring, tilgjengelighet, avbrytelser og nettilkobling kan alle påvirke den. Kombiner målingene med frivillige tilbakemeldinger fra deltakerne før du endrer kurset, i stedet for å ekskludere deltakere på grunnlag av alder eller en annen demografisk kategori.

## Læringsmål og forkunnskaper

Du vil beskrive datavitenskapsprosessen, skille mellom en observasjon og en begrunnet konklusjon, og følge et teksteksempel fra innsamling til visualisering. Ingen forkunnskaper i statistikk er nødvendig; grunnleggende Python er nyttig for den valgfrie notatboken. Bruk rotens [installasjonsveiledning](../../INSTALLATION.md).

Før du samler inn data, bør du fastsette et formål, nødvendige tillatelser og en oppbevaringsperiode. En nyttig analyse kan avsluttes med en tydelig visualisering eller en beslutning; det er ikke alltid nødvendig å trene en prediktiv modell.

## 🚀 Utfordring

### Konfigurering og forventet resultat

Følg rotens [installasjonsveiledning](../../INSTALLATION.md) og installer avhengighetene før du velger kjernen for notatblokken. Kjør hver notatblokk fra sin egen katalog. Tilgang til Wikipedia i sanntid kreves som standard; notatblokken forklarer hvordan du oppgir en lagret HTML-artikkel med `WIKIPEDIA_HTML` når du er frakoblet. En utilgjengelig artikkel er et blokkert innhentingstrinn, ikke en tom, vellykket analyse.

Notatboken produserer ikke-tom artikkeltekst, poengsummer for nøkkelord, et stolpediagram og en ordsky under `outputs` (eller `COURSE_OUTPUT_DIR`). Den overskriver aldri den sporede illustrasjonen. [referansenotatboken](solution/notebook.ipynb) analyserer maskinlæring; rangeringene avhenger av den hentede artikkelen. Sammenlign minst tre fraser og forklar hvorfor en poengsum for et nøkkelord ikke er en vitenskapelig konklusjon.

I denne utfordringen skal vi prøve å finne konsepter som er relevante for fagområdet datavitenskap ved å se på tekster. Vi skal hente en Wikipedia-artikkel om datavitenskap, laste ned og behandle teksten, og deretter lage en ordsky som denne:

![Ordsky for datavitenskap](../../../../translated_images/no/ds_wordcloud.664a7c07dca57de0.webp)

Besøk [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') for å gå gjennom koden. Du kan også kjøre koden og se hvordan den utfører alle datatransformasjonene i sanntid. 

> Hvis du ikke vet hvordan du kjører kode i en Jupyter-notatbok, kan du ta en titt på [denne artikkelen](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Oppgaver

* **Oppgave 1**: Endre koden ovenfor for å finne relaterte konsepter innen fagområdene **Big Data** og **maskinlæring**
* **Oppgave 2**: [Tenk gjennom scenarier innen datavitenskap](assignment.md)

## Kreditering

Denne leksjonen er skrevet med ♥️ av [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->