# Definere Data

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definere Data - _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

Data består av fakta, observasjoner og målinger som brukes til å utforske spørsmål og støtte velinformerte beslutninger. Et **datapunkt** er én enkelt observasjon eller verdi i et **datasett**, en samling relaterte data. Datasett har ulike formater og strukturer avhengig av kilde og formål. For eksempel kan månedlig inntekt være lagret i et regneark, mens en smartklokke kan registrere pulsmålinger i JavaScript Object Notation (**JSON**), et tekstformat for navngitte verdier og nestede objekter. Ett datasett kan inneholde flere typer data.

Denne leksjonen fokuserer på å identifisere og klassifisere data etter deres egenskaper og kilder.

## Læringsmål og forkunnskaper

Etter introduksjonsleksjonene vil du klassifisere representasjoner, skille mellom kvantitative størrelser og kategorikoder og forklare primærdata kontra sekundærdata fra en forskers perspektiv. Programmering er ikke nødvendig. Øv på å begrunne en klassifisering i stedet for å pugge filendelser.

## [Pre-forelesningsquiz](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Hvordan Data Beskrives

### Rå Data

Rådata er data som er bevart i den formen det ble samlet inn i, før transformasjonene som brukes i en analyse. Det kan allerede ha en struktur: En sensors opprinnelige CSV-eksport er fortsatt rådata. Undersøk kildeformatet, enhetene og manglende verdier før du endrer dataene, og ta vare på en originalkopi. Strukturert, semistrukturert og ustrukturert beskriver organiseringen, ikke om dataene er analysert.

### Kvantitativ Data

Kvantitativ data er numeriske observasjoner innenfor et datasett og kan vanligvis analyseres, måles og brukes matematisk. Noen eksempler på kvantitativ data er: et lands befolkning, en persons høyde eller et selskaps kvartalsvise inntekter. Med noe ekstra analyse kan kvantitativ data brukes til å oppdage sesongtrender i luftkvalitetsindeksen (AQI) eller estimere sannsynligheten for rushtrafikk på en vanlig arbeidsdag.

### Kvalitativ Data

Kvalitative data beskriver kategorier eller egenskaper, snarere enn mengder. Kategorier kan registreres objektivt (en bils modell) eller subjektivt (en persons mening). Et telefonnummer er en identifikator, ikke en mengde: å beregne gjennomsnittet av telefonnumre har ingen nyttig betydning. Lagre identifikatorer som strenger for å bevare innledende nuller og internasjonale prefikser. Tidsstempler er tidsdata: forskjeller mellom tidsstempler kan måle varigheter. Fritekstkommentarer er kvalitativt innhold, men ikke nødvendigvis et fast sett med kategorier.

### Strukturert Data

Strukturerte data følger et definert skjema, vanligvis med rader og kolonner. Hver kolonne har en navngitt betydning og forventet datatype. Valideringsregler bidrar til å sikre nyttige verdier: Et felt for telefonnummer kan kreve et internasjonalt prefiks og et passende antall sifre, samtidig som verdien lagres som tekst for å bevare `+` og innledende nuller. En regel bør passe til formålet og personene som representeres, i stedet for å anta at formatet er likt i alle land.

En fordel med strukturert data er at den kan organiseres på en måte som gjør at det kan relateres til andre strukturerte data. Men fordi dataene er designet for å organiseres på en spesifikk måte, kan det være mye arbeid å endre den overordnede strukturen. For eksempel, hvis du legger til en e-postkolonne til kunderegnearket som ikke kan være tom, må du finne ut hvordan disse verdiene skal legges til i de eksisterende kunderradene i datasettet.

Eksempler på strukturerte data: et regneark med konsekvent tabellstruktur, en relasjonell tabell eller eksporterte banktransaksjoner med et fast skjema. Et telefonnummer er en feltverdi, ikke en datasettstruktur; en skannet kontoutskrift er et bilde, ikke en tabell, før innholdet er hentet ut.

### Ustrukturert Data

Ustrukturert innhold passer ikke direkte inn i en fast tabell med felt. Eksempler er teksten i en kundekommentar, et lydopptak eller et fotografi. Disse filene har fortsatt tekniske formater og kodingsregler; «ustrukturert» betyr ikke «uten struktur».

For å analysere dette innholdet som en tabell kan du først hente ut egenskaper som ordtellinger eller bildedimensjoner. Behold det opprinnelige innholdet, og dokumenter hvordan disse egenskapene ble utledet. En sensorpost med navngitte temperatur- og trykkfelt er vanligvis strukturert eller semistrukturert, selv om enkelte verdier mangler eller er ugyldige.

Eksempler på ustrukturert data: tekstfiler, tekstmeldinger, videofiler

### Semi-strukturert

Semi-strukturert data har egenskaper som gjør at det er en kombinasjon av strukturert og ustrukturert data. Det følger vanligvis ikke et format av rader og kolonner, men er organisert på en måte som anses som strukturert og kan følge et fast format eller sett med regler. Strukturen vil variere mellom kilder, fra en veldefinert hierarki til noe mer fleksibelt som tillater enkel integrering av ny informasjon. Metadata er indikatorer som hjelper med å avgjøre hvordan data er organisert og lagret, og vil ha ulike navn basert på hvilken type data det er. Noen vanlige navn for metadata er tagger, elementer, enheter og attributter. For eksempel har en vanlig e-postmelding et emne, innhold og et sett mottakere, og kan organiseres etter hvem som sendte den eller når.

Eksempler på semistrukturerte data: HTML og nestet JavaScript Object Notation (JSON). En CSV-fil med konsistente kolonner er normalt strukturerte tabelldata; et JSON-dokument kan også følge et strengt skjema. Klassifiser den faktiske representasjonen og feltene, ikke bare filtypen. Ett datasett kan inneholde kvantitative mengder, kategoriske identifikatorer og ustrukturerte kommentarer samtidig.

## Datakilder

En datakilde er stedet der dataene ble generert eller innhentet. **Primærdata** samles inn direkte for forskerens aktuelle studie; **sekundærdata** ble samlet inn tidligere eller av noen andre og brukes på nytt. Skillet avhenger av hvem som stiller spørsmålet, og hvorfor dataene ble samlet inn, ikke av om de kom via et API eller en fil. Observasjoner av regnskogen kan være primærdata for feltforskerteamet og sekundærdata for et annet team som bruker dem på nytt.

Databaser er en vanlig kilde og bruker et databasesystem for å være vert og opprettholde dataene hvor brukere bruker kommandoer kalt spørringer for å utforske dataene. Filer som datakilder kan være lyd-, bilde- og videofiler samt regneark som Excel. Internettkilder er et vanlig sted for hosting av data hvor både databaser og filer kan finnes. Programmeringsgrensesnitt, også kjent som API-er, gjør det mulig for programmerere å lage måter å dele data med eksterne brukere gjennom internett, mens prosessen med webskraping henter data fra en nettside. [Leksjonene i Working with Data](../../../../../../../../../2-Working-With-Data) fokuserer på hvordan bruke ulike datakilder.

## Konklusjon

I denne leksjonen har vi lært:

- Hva data er
- Hvordan data beskrives
- Hvordan data klassifiseres og kategoriseres
- Hvor data kan finnes

## 🚀 Utfordring

Bruk Kaggles [verktøy for datasettsøk](https://www.kaggle.com/datasets) for å finne 3–5 datasett. Kontroller lisensen og tilgangskravene for hvert datasett, og klassifiser det faktiske innholdet:

- Hvilke felt er kvantitative, kvalitative eller tidsbaserte? Et datasett kan inneholde alle tre.
- Er dataene strukturerte, ustrukturerte eller semistrukturerte?

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Gjennomgang & Selvstudium

- Denne Microsoft Learn-enheten, med tittelen [Identify data formats](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) har en detaljert gjennomgang av strukturert, semi-strukturert og ustrukturert data.

## Oppgave

[Klassifisering av Datasett](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->