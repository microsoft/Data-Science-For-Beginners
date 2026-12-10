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
Et viktig hensyn er <b>hvordan dataene skal lagres</b> det vil si hvordan de skal struktureres for å muliggjøre raskere behandling. Det finnes ulike typer databaser som lagrer strukturerte og ustrukturerte data, og disse <a href="../../2-Working-With-Data/README.md">skal vi se nærmere på i kurset</a>.
</dd>
<dt>Stordata</dt>
<dd>
Ofte må vi lagre og behandle svært store datamengder med en forholdsvis enkel struktur. Det finnes spesielle metoder og verktøy for å lagre slike data distribuert på en dataklynge og behandle dem effektivt.
</dd>
<dt>Maskinlæring</dt>
<dd>
En måte å forstå data på er å <b>bygge en modell</b> som kan forutsi et ønsket resultat. Å utvikle modeller fra data kalles <b>maskinlæring</b>. Du kan gjerne ta en titt på læreplanen vår <a href="https://aka.ms/ml-beginners">Maskinlæring for nybegynnere</a> for å lære mer om det.
</dd>
<dt>Kunstig intelligens</dt>
<dd>
Kunstig intelligens (KI) bygger også på data og innebærer utvikling av svært komplekse modeller som etterligner menneskets tankeprosesser. Maskinlæring er et av områdene innen KI. KI-metoder gjør det ofte mulig å omdanne ustrukturerte data (for eksempel naturlig språk) til strukturert innsikt.
</dd>
<dt>Visualisering</dt>
<dd>
Store datamengder er uforståelige for mennesker, men når vi lager nyttige visualiseringer av dataene, blir de lettere å forstå, og vi kan trekke noen konklusjoner. Derfor er det viktig å kjenne til mange måter å visualisere informasjon på – noe vi tar for oss i <a href="../../3-Data-Visualization/README.md">del 3</a> av kurset. Beslektede fagfelt omfatter også <b>infografikk</b>, og <b>menneske–datamaskin-interaksjon</b> generelt. 
</dd>
</dl>

## Datatyper

Som vi allerede har nevnt, finnes data overalt. Vi trenger bare å fange dem opp på riktig måte!  Det er nyttig å skille mellom **strukturerte** og **ustrukturerte** data. Førstnevnte er vanligvis representert i en velstrukturert form, ofte som en tabell eller flere tabeller, mens sistnevnte bare er en samling filer. Noen ganger snakker vi også om **semistrukturerte** data, som har en form for struktur som kan variere mye.

| Strukturert                                                                   | Semistrukturert                                                                                | Ustrukturert                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Liste over personer med telefonnumrene deres                                      | Wikipedia-sider med lenker                                                                     | Teksten i Encyclopædia Britannica        |
| Temperatur i alle rom i en bygning hvert minutt de siste 20 årene | Samling av vitenskapelige artikler i JSON-format med forfattere, publiseringsdato og sammendrag | Fildeling med bedriftsdokumenter     |
| Data om alder og kjønn for alle som går inn i bygningen                  | Nettsider                                                                                 | Rå videostrøm fra overvåkningskamera |

## Hvor får man tak i data?

Det finnes mange mulige datakilder, og det er umulig å ramse opp alle! La oss likevel nevne noen typiske steder du kan hente data fra:

* **Strukturerte**
  - **Tingenes internett** (IoT), inkludert data fra ulike sensorer, for eksempel temperatur- eller trykksensorer, gir oss store mengder nyttige data. Hvis en kontorbygning for eksempel er utstyrt med IoT-sensorer, kan vi automatisk styre oppvarming og belysning for å minimere kostnadene. 
  - **Spørreundersøkelser** som vi ber brukerne fylle ut etter et kjøp eller etter at de har besøkt et nettsted.
  - **Atferdsanalyse** kan for eksempel hjelpe oss med å forstå hvor langt en bruker kommer på et nettsted, og hva som er den vanligste grunnen til at brukeren forlater det.
* **Ustrukturerte**
  - **Tekster** kan være en rik kilde til innsikt, for eksempel en samlet **sentimentverdi**, eller uttrekk av nøkkelord og semantisk mening.
  - **Bilder** eller **video**. En video fra et overvåkningskamera kan brukes til å anslå trafikken på veien og varsle folk om mulige trafikkorker.
  - Nettserver **logger** kan brukes til å finne ut hvilke sider på nettstedet vårt som besøkes oftest, og hvor lenge de besøkes.
* Semistrukturerte
  - **sosiale nettverks** grafer kan være gode datakilder for å forstå brukernes personlighet og hvor effektive de kan være til å spre informasjon.
  - Når vi har en samling bilder fra en fest, kan vi prøve å hente ut data om **gruppedynamikk** ved å lage en graf over personer som tar bilder av hverandre.

Når du kjenner til ulike mulige datakilder, kan du tenke på forskjellige situasjoner der datavitenskapelige teknikker kan brukes til å forstå situasjonen bedre og forbedre forretningsprosesser. 

## Hva kan du gjøre med data?

I datavitenskap fokuserer vi på følgende trinn i datareisen:

<dl>
<dt>1) Datainnsamling</dt>
<dd>
Det første trinnet er å samle inn data. I mange tilfeller kan dette være en enkel prosess, for eksempel når data sendes fra en nettapplikasjon til en database. Noen ganger må vi imidlertid bruke spesielle teknikker. Data fra IoT-sensorer kan for eksempel være overveldende, og det er god praksis å bruke buffrende endepunkter, som IoT Hub, til å samle inn alle dataene før videre behandling.
</dd>
<dt>2) Datalagring</dt>
<dd>
Det kan være krevende å lagre data, særlig når det dreier seg om stordata. Når vi bestemmer hvordan data skal lagres, er det lurt å tenke på hvordan vi ønsker å spørre etter dataene senere. Data kan lagres på flere måter:
<ul>
<li>En relasjonsdatabase lagrer en samling tabeller og bruker et spesielt språk kalt SQL til å spørre etter data i dem. Tabeller organiseres vanligvis i ulike grupper som kalles skjemaer. I mange tilfeller må vi konvertere dataene fra originalformatet slik at de passer til skjemaet.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">En NoSQL</a> -database, for eksempel <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, håndhever ikke skjemaer for dataene og gjør det mulig å lagre mer komplekse data, for eksempel hierarkiske JSON-dokumenter eller grafer. NoSQL-databaser har imidlertid ikke like avanserte spørringsmuligheter som SQL, og de kan ikke håndheve referanseintegritet, det vil si regler for hvordan data er strukturert i tabeller og hvordan relasjonene mellom tabellene styres.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Datasjø</a> -lagring brukes til store samlinger av data i rå, ustrukturert form. Datasjøer brukes ofte sammen med stordata, der alle dataene ikke får plass på én maskin og må lagres og behandles av en klynge av servere. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> er et dataformat som ofte brukes sammen med stordata.</li> 
</ul>
</dd>
<dt>3) Databehandling</dt>
<dd>
Dette er den mest spennende delen av datareisen. Den innebærer å konvertere dataene fra originalformatet til et format som kan brukes til visualisering/og modelltrening. Når vi arbeider med ustrukturerte data som tekst eller bilder, må vi kanskje bruke KI-teknikker for å trekke ut <b>egenskaper</b> fra dataene og dermed konvertere dem til strukturert form.
</dd>
<dt>4) Visualisering / menneskelig innsikt</dt>
<dd>
Ofte må vi visualisere dataene for å forstå dem. Med mange ulike visualiseringsteknikker i verktøykassen kan vi finne den rette visningen for å oppdage innsikt. Ofte må en dataforsker «leke med dataene», visualisere dem mange ganger og lete etter sammenhenger. Vi kan også bruke statistiske metoder til å teste hypoteser eller påvise korrelasjon mellom ulike datamengder.   
</dd>
<dt>5) Trening av en prediksjonsmodell</dt>
<dd>
Siden det endelige målet med datavitenskap er å kunne ta beslutninger basert på data, kan vi ønske å bruke teknikkene innen <a href="http://github.com/microsoft/ml-for-beginners">maskinlæring</a> til å bygge en prediksjonsmodell. Deretter kan vi bruke den til å lage prediksjoner basert på nye datasett med lignende strukturer.
</dd>
</dl>

Avhengig av de aktuelle dataene kan noen trinn selvsagt utelates (for eksempel når dataene allerede finnes i databasen, eller når vi ikke trenger å trene en modell), og noen trinn kan gjentas flere ganger (for eksempel databehandling).

## Digitalisering og digital transformasjon

I løpet av det siste tiåret har mange bedrifter begynt å forstå hvor viktige data er når de skal ta forretningsbeslutninger. For å anvende datavitenskapelige prinsipper i driften av en bedrift må man først samle inn data, det vil si oversette forretningsprosesser til digital form. Dette kalles **digitalisering**.  Når datavitenskapelige teknikker brukes på disse dataene for å veilede beslutninger, kan det føre til betydelige produktivitetsøkninger (eller til og med en omlegging av virksomheten), og kalles **digital transformasjon**.

La oss se på et eksempel. Tenk deg at vi har et kurs i datavitenskap (som dette) som vi tilbyr studenter på nettet, og at vi vil bruke datavitenskap til å forbedre det. Hvordan kan vi gjøre det?

Vi kan begynne med å spørre: «Hva kan digitaliseres?» Den enkleste måten er å måle hvor lang tid hver student bruker på å fullføre hver modul, og måle kunnskapen de har tilegnet seg ved å gi en flervalgsprøve på slutten av hver modul. Ved å beregne gjennomsnittlig tidsbruk for alle studentene kan vi finne ut hvilke moduler som er vanskeligst for dem, og arbeide med å forenkle dem.

> Du kan innvende at denne framgangsmåten ikke er ideell, fordi modulene kan ha ulik lengde. Det er sannsynligvis mer rettferdig å dele tiden på lengden av modulen (målt i antall tegn)og sammenligne disse verdiene i stedet.

Når vi begynner å analysere resultatene fra flervalgsprøver, kan vi prøve å finne ut hvilke konsepter elevene har problemer med å forstå, og bruke denne informasjonen til å forbedre innholdet. For å gjøre det må vi utforme prøvene slik at hvert spørsmål er knyttet til et bestemt konsept eller en kunnskapsdel.

Hvis vi vil gjøre det enda mer avansert, kan vi plotte tiden som brukes på hver modul mot alderskategorien til elevene. Vi kan kanskje oppdage at det tar uforholdsmessig lang tid å fullføre modulen for enkelte alderskategorier, eller at elever faller fra før de fullfører den. Dette kan hjelpe oss med å gi aldersanbefalinger for modulen og minimere folks misnøye som følge av feil forventninger.

## 🚀 Utfordring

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