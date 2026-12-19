# Introduksjon til datavitenskapens livssyklus

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Introduksjon til datavitenskapens livssyklus – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Læringsmål og forkunnskaper

Bygg videre på leksjon 1–8: skill mellom beslutninger om innsamling, behandling og vedlikehold;
still målbare spørsmål til interessenter; og vurder om et datasett er egnet til å besvare
dem. Oppgaven bruker den medfølgende taxi-CSV-filen og grunnleggende pandas fra leksjon 7
(eller et regnearkvisningsprogram). Du trenger ikke en skykonto.

Nå har du sikkert innsett at datavitenskap er en prosess. Denne prosessen kan deles inn i fem trinn:

- Innsamling
- Behandling
- Analyse
- Kommunikasjon
- Vedlikehold


Denne leksjonen fokuserer på tre deler av livssyklusen: innsamling, behandling og vedlikehold.

![Diagram over datavitenskapens livssyklus](../../../../translated_images/no/data-science-lifecycle.a1e362637503c4fb.webp)
> Foto av [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Innsamling

Før du starter oppgaven, bruker du kursets Python-miljø og åpner
`notebook.ipynb` med denne leksjonskatalogen som arbeidskatalog. Du trenger ingen Azure-
konto: taxi-eksempelfilen følger allerede med i repositoriet.

Det første trinnet i livssyklusen er svært viktig, ettersom de neste trinnene avhenger av det. Det består i praksis av to trinn slått sammen til ett: å skaffe dataene og å definere formålet og problemene som må løses. 
Når prosjektets mål skal defineres, må man ha en dypere forståelse av problemet eller spørsmålet. Først må vi finne ut hvem som trenger hjelp til å løse problemet sitt, og komme i kontakt med dem. Dette kan være interessenter i en virksomhet eller prosjektsponsorer, som kan bidra til å identifisere hvem eller hva som vil dra nytte av prosjektet, samt hva de trenger og hvorfor. Et godt definert mål bør være målbart og kvantifiserbart, slik at man kan fastsette et akseptabelt resultat. 

Spørsmål en dataforsker kan stille:

-	Har man forsøkt å løse dette problemet før? Hva fant man ut?
-	Er formålet og målet forstått av alle involverte?
-	Finnes det uklarheter, og hvordan kan de reduseres?
-	Hvilke begrensninger finnes?
-	Hvordan kan sluttresultatet komme til å se ut?
-	Hvor mye ressurser ((tid, personer, datakraft)) er tilgjengelige?

Deretter identifiserer og samler man inn dataene som trengs for å nå de definerte målene, før man til slutt utforsker dem. I dette innsamlingstrinnet må dataforskere også vurdere datamengden og datakvaliteten. Dette krever at man utforsker dataene for å bekrefte at det som er samlet inn, gjør det mulig å oppnå det ønskede resultatet.  

Spørsmål en dataforsker kan stille om dataene:

-	Hvilke data har jeg allerede tilgang til?
-	Hvem eier disse dataene?
-	Hvilke personvernhensyn må tas? 
-	Har jeg nok data til å løse dette problemet?
-	Er dataene av akseptabel kvalitet for dette problemet?
-	Hvis jeg oppdager ytterligere informasjon gjennom disse dataene, bør vi vurdere å endre eller omdefinere målene?

## Behandling

Behandlingstrinnet i livssyklusen handler om å finne mønstre i dataene og lage modeller. Noen teknikker som brukes i dette trinnet, krever statistiske metoder for å avdekke mønstrene. Vanligvis ville dette vært en tidkrevende oppgave for et menneske med et stort datasett, og man er avhengig av datamaskiner til å gjøre det tunge arbeidet for å få fart på prosessen. Det er også i dette trinnet at datavitenskap og maskinlæring møtes. Som du lærte i den første leksjonen, er maskinlæring prosessen med å bygge modeller for å forstå dataene. Modeller viser forholdet mellom variabler i dataene og bidrar til å forutsi resultater.

Vanlige teknikker som brukes i dette trinnet, gjennomgås i læreplanen ML for Beginners. Følg lenkene for å lære mer om dem:

- [Klassifisering](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Organisering av data i kategorier for mer effektiv bruk.
- [Klynging](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Gruppering av data i lignende grupper.
- [Regresjon](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Finne forhold mellom variabler for å forutsi eller anslå verdier.

## Vedlikehold

I diagrammet over livssyklusen la du kanskje merke til at vedlikehold ligger mellom innsamling og behandling. Vedlikehold er en kontinuerlig prosess der dataene administreres, lagres og sikres gjennom hele prosjektforløpet, og bør tas med i betraktningen gjennom hele prosjektet. 

### Lagring av data

Valg av hvordan og hvor dataene lagres, kan påvirke både lagringskostnadene og hvor raskt dataene kan åpnes. Slike beslutninger tas sannsynligvis ikke av en dataforsker alene, men dataforskere kan måtte ta valg om hvordan de skal arbeide med dataene, basert på hvordan de er lagret.

Her er noen aspekter ved moderne datalagringssystemer som kan påvirke disse valgene: 

**Lokalt kontra eksternt kontra offentlig eller privat sky**

**Lokalt** betyr at dataene driftes og administreres på infrastruktur der organisasjonen din holder til; **eksternt** betyr at de driftes et annet sted. Leverandører av offentlige skytjenester deler den underliggende infrastrukturen mellom kunder, samtidig som ressursene deres holdes logisk adskilt. Du må fortsatt velge passende regioner, tilgangskontroller, innstillinger for oppbevaring og tiltak for databeskyttelse. Bruk av skyen fritar deg ikke fra dette ansvaret. En privat sky betjener én organisasjon og kan driftes lokalt eller eksternt. Du skal utforske disse valgene i [skyleksjonene](../../5-Data-Science-In-Cloud/README.md).

**Kald kontra varm data**

Når du trener modellene dine, kan du ha behov for mer treningsdata. Hvis du er fornøyd med modellen, vil det komme flere data som modellen skal brukes på. Uansett vil kostnadene ved lagring og tilgang til data øke etter hvert som du samler inn mer. Å skille data som sjelden brukes (kald data), fra data som brukes ofte (varm data), kan være et rimeligere alternativ for datalagring gjennom maskinvare- eller programvaretjenester. Hvis du trenger tilgang til kald data, kan det ta litt lengre tid å hente den enn varm data.

### Administrere data

Når du arbeider med data, kan du oppdage at noe av dem må renses ved hjelp av teknikker som er gjennomgått i leksjonen om [dataklargjøring](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) for å bygge nøyaktige modeller. Når nye data kommer inn, må noen av de samme metodene brukes for å opprettholde jevn kvalitet. I enkelte prosjekter brukes et automatisert verktøy til rensing, aggregering og komprimering før dataene flyttes til sin endelige plassering. Azure Data Factory er et eksempel på et slikt verktøy.

### Sikre dataene

Et av hovedmålene med datasikkerhet er å sørge for at de som arbeider med dataene, har kontroll over hva som samles inn og i hvilken sammenheng dataene brukes. Å holde data sikre innebærer å begrense tilgangen til dem som trenger den, følge lokale lover og regler og opprettholde etiske standarder, slik det er omtalt i [leksjonen om etikk](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Her er noen tiltak et team kan gjøre av hensyn til sikkerheten:

- Kontroller at alle data er kryptert
- Gi kundene informasjon om hvordan dataene deres brukes
- Fjern datatilgang for dem som har forlatt prosjektet 
- La bare enkelte prosjektmedlemmer endre dataene


## 🚀 Utfordring

Det finnes mange versjoner av datavitenskapens livssyklus. Hvert trinn kan ha ulike navn og antall trinn, men versjonene omfatter de samme prosessene som er nevnt i denne leksjonen.

Utforsk [livssyklusen til Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) og [Cross-industry standard process for data mining](https://www.datascience-pm.com/crisp-dm-2/). Nevn tre likheter og forskjeller mellom de to.

|Team Data Science Process (TDSP)|Cross-industry standard process for data mining (CRISP-DM)|
|--|--|
|![Livssyklusen for datavitenskap i Team Data Science](../../../../translated_images/no/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Bilde fra Data Science Process Alliance](../../../../translated_images/no/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Bilde av [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Bilde av [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Repetisjon og selvstudium

Å ta i bruk datavitenskapens livssyklus innebærer flere roller og oppgaver, og noen kan fokusere på bestemte deler av hvert trinn. Team Data Science Process tilbyr noen ressurser som forklarer hvilke typer roller og oppgaver man kan ha i et prosjekt.

* [Roller og oppgaver i Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Utføre datavitenskapelige oppgaver: utforskning, modellering og utrulling](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Oppgave

[Vurdering av et datasett](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->