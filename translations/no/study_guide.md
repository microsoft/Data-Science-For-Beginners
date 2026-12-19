# Studieveiledning: bygg selvtillit med data

Velkommen! Du trenger ikke å forstå hele fagområdet datavitenskap før
du begynner. Start med et spørsmål du bryr deg om, jobb deg gjennom ett lite eksempel,
og bruk det du lærer til å stille et bedre spørsmål.

Denne veiledningen hjelper deg med å finne fram i [læreplanen med 20 leksjoner](README.md#lessons).
Den er et supplement til leksjonene, ikke en erstatning for forklaringene,
datasettene, quizzene eller oppgavene. Ta egne notater underveis.

## Innledning

Datavitenskap bruker observasjoner til å undersøke spørsmål. For eksempel kan en liste
over daglige temperaturer hjelpe deg med å beskrive en uke, men den kan ikke forklare alle
grunnene til at været endret seg. Det er like viktig å lære å skille mellom det dataene viser og det
de ikke kan fastslå, som å lære å skrive kode.

Du går fra spørsmål og ansvarlig bruk av data til klargjøring, diagrammer
og kommunikasjon. Senere leksjoner introduserer skytjenester og maskinlæring,
der et program lærer mønstre fra eksempler. Begynn med de lokale
aktivitetene; du trenger ikke en Azure-konto for å starte.

## Læringsmål

Målet er å forklare valgene dine, ikke bare gjenskape et resultat. Et nyttig
resultat inkluderer spørsmålet, dataene som ble brukt, trinnene du fulgte og begrensningene
ved konklusjonen din.

Bruk målene nedenfor til å sjekke framgangen din. Hvis noe fortsatt virker ukjent,
gå tilbake til den aktuelle leksjonen og prøv et mindre eksempel før du går videre.

- **Still et nyttig spørsmål**: Finn ut hva du vil lære, og om de
  tilgjengelige observasjonene kan bidra til å besvare spørsmålet.
- **Arbeid ansvarlig med data**: Sjekk tillatelser, personvern og mulig skjevhet,
  det vil si en systematisk forvrengning i dataene eller i hvordan du tolker dem.
- **Klargjør og utforsk observasjoner**: Finn manglende verdier, sammenlign grupper og
  velg beregninger som passer til spørsmålet.
- **Forklar et resultat tydelig**: Velg et passende diagram, beskriv måleenhetene
  og unngå å hevde at en sammenheng beviser årsak og virkning.
- **Gjør arbeidet ditt reproduserbart**: Noter nok informasjon til at en annen person
  kan gjenta trinnene dine med de samme dataene og den samme programvaren.

## Nødvendig bakgrunnskunnskap

Begynn med [installasjonsveiledningen](INSTALLATION.md), og kjør deretter ett av
[introduksjonseksemplene](examples/README.md). Disse små programmene gir deg en
mulighet til å kontrollere oppsettet før du åpner en større notatbok.

En notatbok kombinerer forklaringer med kjørbare kodeceller. Dens *kjerne* er
prosessen som kjører koden og husker verdier mellom cellene. Hvis du starter
kjernen på nytt og kjører cellene i rekkefølge, blir det lettere å avdekke trinn som ved et uhell
er avhengige av et tidligere eksperiment.

- **Grunnleggende Python**: Øv på å lagre verdier, bruke en liste med elementer og kalle
  en funksjon, som er en navngitt operasjon som kan ta imot inndata og returnere et
  resultat. Leksjon 07 bygger videre på disse ideene i stedet for å lære deg hele Python.
- **Et separat miljø**: Bruk Python-miljøet som kursdokumentasjonen beskriver,
  en samling pakker som holdes atskilt fra de andre prosjektene dine. Følg de
  støttede versjonene og sikkerhetsmerknaden i installasjonsveiledningen i stedet for
  å installere versjoner som tilfeldigvis er tilgjengelige.
- **Et sted for arbeidet ditt**: Hold notatene og kopiene av øvelsene atskilt fra
  referanseløsningene. Ikke legg inn påloggingsopplysninger, private oppføringer eller genererte
  resultater når du deler en fork.

## Planlegg veien videre

Kurset foreslår ti uker med to leksjoner per uke. Se på dette som et
planleggingshjelpemiddel, ikke en frist: statistikk eller et nytt programmeringsverktøy kan
fortjene en ekstra studieøkt.

Tabellen gir deg et lite resultat å sikte mot på hvert trinn. Gjør også
aktivitetene i selve leksjonen; disse korte kontrollpunktene erstatter ikke
oppgaven eller veiledningen for vurdering.

| Uke | Leksjoner | Et nyttig kontrollpunkt |
| --- | --- | --- |
| 1 | [01: Definere datavitenskap](1-Introduction/01-defining-data-science/README.md) og [02: Etikk](1-Introduction/02-ethics/README.md) | Formuler et spørsmål og finn ut hvem som kan bli påvirket av at dataene brukes. |
| 2 | [03: Definere data](1-Introduction/03-defining-data/README.md) og [04: Statistikk og sannsynlighet](1-Introduction/04-stats-and-probability/README.md) | Beskriv typene verdier i et datasett og forklar ett sammendrag uten å hevde at det viser årsakssammenheng. |
| 3 | [05: Relasjonelle data](2-Working-With-Data/05-relational-databases/README.md) og [06: Ikke-relasjonelle data](2-Working-With-Data/06-non-relational/README.md) | Forklar når relaterte tabeller eller dokumentformede oppføringer passer til et spørsmål. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) og [08: Klargjøring](2-Working-With-Data/08-data-preparation/README.md) | Last inn en tabell, undersøk manglende verdier og forklar et valg du tok under datarensing. |
| 5 | [09: Mengder](3-Data-Visualization/09-visualization-quantities/README.md) og [10: Fordelinger](3-Data-Visualization/10-visualization-distributions/README.md) | Sammenlign grupper og vis hvordan målingene er fordelt. |
| 6 | [11: Proporsjoner](3-Data-Visualization/11-visualization-proportions/README.md) og [12: Sammenhenger](3-Data-Visualization/12-visualization-relationships/README.md) | Merk en sammenligning av deler av en helhet, og forklar hvorfor korrelasjon ikke beviser årsakssammenheng. |
| 7 | [13: Meningsfulle visualiseringer](3-Data-Visualization/13-meaningful-visualizations/README.md) og [14: Livssyklusen for datavitenskap](4-Data-Science-Lifecycle/14-Introduction/README.md) | Velg et diagram som passer for målgruppen, og noter hvor dataene kom fra. |
| 8 | [15: Analyse](4-Data-Science-Lifecycle/15-analyzing/README.md) og [16: Kommunikasjon](4-Data-Science-Lifecycle/16-communication/README.md) | Presenter ett funn med tilhørende dokumentasjon og begrensninger. |
| 9 | [17: Skybegreper](5-Data-Science-In-Cloud/17-Introduction/README.md) og [18: Maskinlæring med lite kode](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Forklar når skyressurser er nyttige, og finn ut hvilke tillatelser, kostnader og oppryddingsbehov de innebærer. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) og [20: Eksempler fra virkeligheten](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Skil mellom trening (der mønstre læres) og inferens, (der en trent modell brukes til å lage prediksjoner), og vurder en påstand fra virkeligheten. |

Hvis du vil bruke et alternativt språk for plotting, dekker
[visualiseringsløpet for R](3-Data-Visualization/R/README.md) leksjon 09–12.
Følg oppsettsinstruksjonene for dette løpet; et fungerende Python-miljø installerer ikke R.

## Lag en rutine for leksjonene

Du har nå en plan for kurset. En rutine du kan gjenta gjør det enklere
å finne ut om en utfordring skyldes en ny idé, dataene eller oppsettet ditt.

Prøv den samme rekkefølgen for hver leksjon. Quizzene gir deg mulighet til å oppdage
hva du bør se på igjen, ikke en grunn til å skynde deg eller sammenligne tempoet ditt med
andres.

1. **Prøv quizen før leksjonen** og noter begreper du ikke kjenner.
2. **Les leksjonen i små deler**, og forklar hver nye idé med dine egne
   ord før du kopierer koden.
3. **Kjør eksemplet i det dokumenterte miljøet og arbeidskatalogen**.
   Arbeidskatalogen er mappen som brukes til å finne relative filbaner.
4. **Endre én inndata og forutsi resultatet**. Sammenlign forutsigelsen din med
   det som faktisk skjer, og prøv deretter oppgaven før du åpner løsningen.
5. **Ta quizen etter leksjonen og skriv en kort refleksjon**: hva som fungerte,
   hva som overrasket deg, og hva du vil se på igjen.

Det er noen ganger meningen at en øvelsescelle skal stå uferdig. Bruk leksjonens
instruksjoner og [valideringsveiledning](VALIDATION.md) til å skille mellom en lærers
TODO og et referanseeksempel som skal kjøres uten endringer.

## Øv på en liten beregning

Prøv en beregning du kan kontrollere for hånd før du arbeider med et større datasett.
De tre fuglevektene nedenfor er **oppdiktede øvingsverdier i gram,**, ikke
observasjoner fra fugledatasettet i kurset eller et utvalg fra en virkelig bestand.

Kjør hvert eksempel i sin egen Python-celle. Hver kodeblokk inneholder inndataene den
trenger, så du kan også kjøre den separat. Først teller vi observasjoner,
deretter beregner vi gjennomsnittet, og til slutt gjør vi beregningen gjenbrukbar.

### Trinn 1: tell observasjonene

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

De firkantede klammene lager en *liste*, en ordnet samling av verdier.
`len` teller elementene i den, og `print` viser resultatet: `3`. Tenk på dette som å
sjekke hvor mange målinger det er på et registreringsskjema før du oppsummerer dem.

### Trinn 2: beregn gjennomsnittet

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Gjennomsnittet *er* summen av målingene delt på antallet målinger.
Her er `20 + 35 + 45` lik `100`, og `100 / 3` er omtrent `33.3` gram.
Du kan også se for deg at den samlede vekten fordeles likt på tre observasjoner.

Programmet skriver ut `Mean mass: 33.3 g`. `f` foran anførselstegnene
gjør at en verdi i klammeparenteser vises i teksten; `:.1f` viser én desimal
. Avrunding i visningen endrer ikke den lagrede beregningen.

### Trinn 3: bruk beregningen på nytt

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` definerer en funksjon, og `masses` er navnet på listen som oppgis når funksjonen
kalles. `return` sender det beregnede gjennomsnittet tilbake til den som kalte funksjonen. Resultatet er
fortsatt `Mean mass: 33.3 g`, men nå kan du bruke den samme operasjonen på en annen
liste med numeriske målinger i gram.

`if not masses` sjekker om listen er tom. I så fall
`raise ValueError(...)` avslutter med en tydelig melding i stedet for å dele på null.
En tom liste betyr ikke at gjennomsnittet er null; det betyr at det ikke kan beregnes noe gjennomsnitt
ut fra de oppgitte observasjonene.

## Sett det hele sammen

Det lille eksemplet følger samme mønster som en større analyse: still et
spørsmål, undersøk observasjonene, utfør en passende beregning og forklar
hva resultatet betyr. Et diagram eller en trent modell gir flere verktøy i denne prosessen;
men det fjerner ikke behovet for å bruke skjønn.

Bruk denne sløyfen til å knytte sammen delene av kurset. Tillatelser, personvern og mulig
skjevhet er viktig gjennom hele prosessen, og et uventet resultat kan føre deg tilbake til
det opprinnelige spørsmålet.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Diagrammet bruker Mermaid, et tekstbasert diagramformat som støttes av GitHub.
Hvis leseren viser kildekoden i stedet for en tegning, kan du lese trinnene slik:
spørsmål, data, klargjøring, analyse, kommunikasjon og deretter et nytt spørsmål.

## Veiledet øving

Du har telt observasjoner og beregnet et gjennomsnitt. Endre nå inndataene
for å se hvilke deler av resultatet som avhenger av dataene, og hvilke som avhenger av rekkefølgen
deres.

Forutsi resultatet før hver endring, og kjør deretter det tredje eksemplet på nytt.
Ta vare på de opprinnelige verdiene i notatene dine, slik at du kan sammenligne resultater i stedet for
å prøve å huske dem.

1. Legg til `100` i øvingslisten. Forutsi om gjennomsnittet vil stige eller synke.
2. Gjenopprett de opprinnelige verdiene og ordne dem på nytt som `[45, 20, 35]`. Forutsi
   om omorganiseringen endrer gjennomsnittet.
3. Prøv `mean_mass([])` etter at du har definert funksjonen. Les feilmeldingen
   og forklar hvorfor det ville være misvisende å returnere null.
4. Skriv to setninger: én som beskriver det beregnede gjennomsnittet, og en annen
   som forklarer hvorfor disse oppdiktede observasjonene ikke kan beskrive alle fugler.

Som et neste trinn med faktiske kursdata kan du prøve
[eksemplene for innlasting og analyse](examples/README.md). Sjekk datakilden,
kolonnebeskrivelsene og måleenhetene før du tolker en verdi.

## Gjennomgang av løsningen

Sammenlign resonnementet ditt med disse forklaringene etter at du har prøvd øvelsen.
Et uventet resultat er nyttig informasjon: sjekk inndataverdiene og
operasjonen før du antar at du trenger en mer komplisert metode.

Den samme funksjonen håndterer de to første endringene fordi den tar imot en liste som
inndata. Den tredje endringen tester med hensikt kontrollen for tom inndata; denne
feilen er forventet, ikke et tegn på at installasjonen din er ødelagt.

- **Legge til en større observasjon**: Summen blir `200` og antallet
  blir `4`, så gjennomsnittet er `50.0 g`. En større verdi kan flytte gjennomsnittet
  betydelig, noe som er én grunn til også å undersøke fordelingen.
- **Endre rekkefølgen**: Summen og antallet forblir `100` og `3`, så det
  viste gjennomsnittet forblir `33.3 g`.
- **Fjerne alle observasjoner**: Funksjonen utløser `ValueError` med meldingen
  `Provide at least one mass in grams.` Samle inn eller oppgi gyldige observasjoner
  før du beregner et gjennomsnitt.
- **Forklare begrensningen**: Du kan skrive: «Gjennomsnittet av disse tre øvings-
  verdiene er omtrent 33,3 g. De er oppdiktet for denne øvelsen, så de fastslår ikke
  gjennomsnittsvekten for noen fuglebestand.»

## Kunnskapssjekk

Ta en pause og forklar disse ideene uten å se på koden. Å kunne gi
en forklaring med egne ord er en nyttig måte å sjekke at beregningen gir
mening for deg.

Hvis et svar er uklart, gå tilbake til det lille eksemplet i stedet for å legge til flere
verktøy. Du kan sammenligne resonnementet ditt med de foreslåtte svarene nedenfor.

1. Hvorfor bør en tom liste ikke gi et gjennomsnitt på null?
2. Hvis to målinger har en tendens til å øke sammen, beviser det at den ene får den
   andre til å endre seg?

<details>
<summary>Sammenlign resonnementet ditt</summary>

En tom liste inneholder ingen observasjoner. Null er en mulig måleverdi,
er ikke en erstatning for manglende evidens.

Nei. En sammenheng kan gjenspeile andre påvirkninger, hvordan observasjonene ble
valgt, eller tilfeldigheter. For å fastslå årsakssammenheng trengs det ytterligere evidens og
et egnet studiedesign.

</details>

## Feir fremgangen din og velg et neste steg

Du har et læringsløp, en fast leksjonsrutine og en liten beregning
som du kan forklare og tilpasse. Behold disse vanene når datasettene blir større:
undersøk inndataene, kontroller operasjonen og oppgi begrensningene ved resultatet.

Fortsett med den neste leksjonen i læreplanen før du legger til en ny plattform.
Skyaktiviteter krever egne tillatelser og opprydding, og en vellykket
lokal eller automatisert kontroll betyr ikke at alle vertsbaserte tjenester er
tilgjengelige for kontoen din.

- **Fordyp deg i klassisk maskinlæring**: Fortsett med
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  når du vil øve mer på å velge og evaluere modeller.
- **Utforsk bredere AI-konsepter**: Bruk
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) for å studere
  tilnærminger utover dette datavitenskapskurset.
- **Utforsk generativ AI separat**: Bruk
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  for systemer som genererer innhold. Denne valgfrie utvidelsen erstatter ikke
  kursets klassiske Azure Machine Learning-løp.

Hvis et trinn ikke fungerer, kan du se i [feilsøkingen](TROUBLESHOOTING.md) og
[brukerstøtten](SUPPORT.md), eller spør i den
[dedikerte Discord-kanalen](https://aka.ms/foundry/discord).
Når du ber om hjelp, ta med leksjonen, kommandoen,
programvareversjonene og feilmeldingen, men fjern legitimasjon og personopplysninger.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->