# Meningsfulle visualiseringer

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/no/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Meningsfulle visualiseringer – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

> «Hvis du torturerer dataene lenge nok, vil de tilstå hva som helst» – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

En av de grunnleggende ferdighetene til en dataforsker er evnen til å lage en meningsfull datavisualisering som bidrar til å besvare spørsmål du måtte ha. Før du visualiserer dataene, må du sørge for at de er renset og klargjort, slik du gjorde i tidligere leksjoner. Deretter kan du begynne å avgjøre hvordan dataene best kan presenteres.

I denne leksjonen skal du gå gjennom:

1. Hvordan du velger riktig diagramtype
2. Hvordan du unngår villedende diagrammer
3. Hvordan du arbeider med farger
4. Hvordan du utformer diagrammer slik at de er lettleste
5. Når animasjon eller 3D er nyttig, og når det skjuler dataene
6. Hvordan du lager en kreativ visualisering

## [Quiz før leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Velg riktig diagramtype

I tidligere leksjoner brukte du ggplot2 og base R til å lage diagrammer. Velg den [riktige diagramtypen](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) for spørsmålet du stiller, ved hjelp av denne tabellen:

| Du skal:               | Bruke:                 |
| -------------------------- | ------------------------------- |
| Vise datatrender over tid | Linjediagram                            |
| Sammenligne kategorier         | Stolpediagram med null som utgangspunkt        |
| Sammenligne totaler og deler   | Stolpe- eller stablet stolpediagram                |
| Vise sammenhenger         | Punktdiagram; bruk fasetter for å sammenligne grupper |
| Vise fordelinger         | Histogram, boksplott eller fiolindiagram          |
| Vise andeler           | Stolpediagram; sektordiagram, smultringdiagram eller vaffeldiagram for noen få deler av en helhet |

> ✅ Gjør numerisk tekst om til tall før du lager diagrammer, og kontroller enheter og manglende verdier. Bruk linjer bare når det gir mening å koble sammen observasjoner, for eksempel i en tidsserie; kategorinavn utgjør ikke automatisk en kontinuerlig skala.

## Unngå å villede

Selv om en dataforsker er nøye med å velge riktig diagram for de riktige dataene, finnes det mange måter å vise data på for å bevise et poeng, ofte på bekostning av selve dataene. Det finnes mange eksempler på villedende diagrammer og infografikk!

[![How Charts Lie av Alberto Cairo](../../../../../translated_images/no/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klikk på bildet ovenfor for å se et konferanseforedrag om villedende diagrammer

Dette diagrammet snur X-aksen for å vise det motsatte av sannheten, basert på dato:

![dårlig diagram 1](../../../../../translated_images/no/bad-chart-1.596bc93425a8ac30.webp)

[Dette diagrammet](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) er enda mer villedende, ettersom blikket trekkes mot høyre og får deg til å konkludere med at COVID-tilfellene i de ulike fylkene har gått ned over tid. Hvis du ser nøye på datoene, oppdager du at de er blitt stokket om for å skape den villedende nedadgående trenden.

![dårlig diagram 2](../../../../../translated_images/no/bad-chart-2.62edf4d2f30f4e51.webp)

Dette eksemplet bruker farger og en snudd vertikal akse: høyere dødstall vises lenger ned på siden. Det kan få en økning til å se ut som en nedgang. Tidspunktet for en lov i diagrammet viser ikke i seg selv at loven forårsaket en endring:

![dårlig diagram 3](../../../../../translated_images/no/bad-chart-3.e201e2e915a230bc.webp)

Dette merkelige diagrammet viser hvordan andeler kan manipuleres, med komisk resultat:

![dårlig diagram 4](../../../../../translated_images/no/bad-chart-4.8872b2b881ffa96c.webp)

En **tilfeldig korrelasjon** er en tilsynelatende statistisk sammenheng som ikke viser at det finnes en meningsfull årsakssammenheng. [Spurious Correlations](https://tylervigen.com/spurious-correlations) viser dette med tidsserier som ikke har noe med hverandre å gjøre, for eksempel skilsmisserater og margarinforbruk. En Reddit-gruppe samler også [villedende eller forvirrende diagrammer](https://www.reddit.com/r/dataisugly/top/?t=all).

Det er viktig å forstå hvor lett blikket kan lures av villedende diagrammer. Selv om dataforskeren har gode hensikter, kan valget av en uegnet diagramtype, for eksempel et sektordiagram med for mange kategorier, være villedende.

## Farger

I diagrammet «Florida gun violence» ovenfor så du hvordan farger kan tilføre diagrammer et ekstra meningslag, særlig diagrammer som ikke er laget med biblioteker som ggplot2 og RColorBrewer, som inneholder ulike kvalitetssikrede fargebiblioteker og paletter. Hvis du lager et diagram for hånd, bør du sette deg litt inn i [fargelære](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Ikke baser deg på farger alene. Legg til direkte etiketter, tydelig atskilte markørformer eller linjestiler, god kontrast og et tekstsammendrag eller en datatabell. Verktøytips bør supplere informasjonen, ikke erstatte informasjon som er tilgjengelig uten at man holder pekeren over noe.

Betydningen av farger varierer mellom kulturer og kontekster; rødt betyr ikke alltid fare, og grønt betyr ikke alltid suksess. Forklar hva fargene står for med etiketter i stedet for å forvente at leserne skal utlede det selv.

Velg en palett som passer til variabeltypen:

| Variabel | Palett | Eksempel |
| --- | --- | --- |
| Uordnede kategorier | Tydelig forskjellige farger uten antydning om rangering | Fuglearter |
| Ordnete tallverdier | Sekvensiell: en tydelig overgang fra lys til mørk | Produksjon fra lav til høy |
| Verdier rundt et meningsfullt midtpunkt | Divergerende: to retninger ut fra et nøytralt midtpunkt | Endring under eller over null |

## Utforming av diagrammer for bedre lesbarhet

Diagrammer er ikke meningsfulle hvis de ikke er lesbare. Velg en størrelse som gjør etikettene leselige. Hvis en kategorisk variabel har mange lange etiketter, for eksempel delstatsnavn, kan du bruke vannrette stolper eller dele diagrammet opp i mindre paneler.

Merk aksene, legg til en tegnforklaring om nødvendig, og tilby verktøytips for å gjøre dataene lettere å forstå.

Hvis etikettene er lange, kan du prøve å bryte dem over flere linjer før du roterer dem. Den valgfrie [plot3D-pakken](https://cran.r-project.org/web/packages/plot3D/index.html) kan tegne tredimensjonale data, men perspektivet kan skjule punkter og forvrenge sammenligninger. Foretrekk en todimensjonal visning eller små paneler, med mindre den tredje dimensjonen bidrar til å besvare spørsmålet ditt. Denne leksjonen krever ikke at du installerer plot3D.

![3D-diagrammer](../../../../../translated_images/no/3d.db1734c151eee87d.webp)

## Animasjon og 3D-visning av diagrammer

Animasjon kan hjelpe leserne med å følge en overgang, men den kan også distrahere eller gjøre sammenligninger vanskeligere å huske. Tilby avspillingskontroller, respekter innstillinger for redusert bevegelse, og gi et statisk sammendrag når du utformer et animert diagram.

Et historisk eksempel er Guardians *Bussed Out*, som kombinerer interaktive kart og diagrammer med en artikkel som rulles, for å undersøke programmer som flytter mennesker uten fast bolig rundt i USA. Se på dette som et eksempel på historiefortelling, ikke som en oppdatert veiledning i oppsett av biblioteker.

![transport](../../../../../translated_images/no/busing.8157cf1bc89a3f65.webp)

> «Bussed Out: How America Moves its Homeless» fra [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualiseringer av Nadieh Bremer og Shirley Wu

Denne leksjonen går ikke grundig nok til å lære bort disse kraftige visualiseringsbibliotekene, men prøv deg på D3 i en Vue.js-app ved hjelp av et bibliotek for å vise en visualisering av boken «Dangerous Liaisons» som et animert sosialt nettverk.

> *Les Liaisons Dangereuses* (1782), av Choderlos de Laclos, er en **brevroman**: en fortelling som formidles gjennom brev. Blant personene er vicomte de Valmont og markise de Merteuil. Ved å kartlegge avsendere og mottakere kan du utforske hvem som kommuniserer med hvem, uten å behandle grafen som en fullstendig gjengivelse av fortellingen.

Du skal fullføre en nettapp ved hjelp av [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 og Vue sin kompatibilitetsversjon. En **node** representerer en person; en **lenke**, eller kant representerer et brev. En kraftsimulering flytter nodene for å lage en lettlest layout. Når du drar i nodene, endres plasseringen deres, ikke de underliggende korrespondansedataene. Avstander er et valg i layouten, ikke et mål på vennskap eller betydning.

Den eldre grafkomponenten beholdes for denne øvelsen, men presenteres ikke som en innebygd Vue 3-implementasjon. Bruk prosjektavhengighetene som følger med prosjektet i stedet for å bytte dem ut med versjoner fra en ekstern veiledning. Den animerte visningen er ikke et fullstendig tilgjengelig alternativ: Ta med en tabell over avsendere og mottakere og et tekstsammendrag hvis du tilpasser den for andre.

![liaisons](../../../../../translated_images/no/liaisons.90ce7360bcf84765.webp)

## Prosjekt: Lag et diagram som viser et nettverk med D3.js

> Dette R-sporet bruker samme JavaScript- [startprosjekt](../../13-meaningful-visualizations/starter/README.md) og [løsning](../../13-meaningful-visualizations/solution/README.md) som Python-sporet; det finnes ingen separate lokale nettapper.

1. Følg instruksjonene i den delte README-filen for startprosjektet, som er lenket til ovenfor. Sørg for at du har npm og en støttet versjon av Node.js før du installerer prosjektets avhengigheter.

2. Åpne `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Mappen `assets` inneholder brevene, nummerert og merket med «til» og «fra».

3. Fullfør `createLinks()` i `components/Nodes.vue` ved hjelp av oppslaget nedenfor. Navnene må være helt identiske; begge datasettene bruker konsekvent `Cécile Volanges` (også for brev 1, som opprinnelig ble stavet `Cécile de Volanges`).

Lag et oppslag fra personnavn til node-ID-er, og opprett deretter én oppføring i `links` matrisen for hvert brev. Avvis navn som ikke gjenkjennes, i stedet for å koble et brev til feil person i det stille:

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Kontroller medlemskap med `Map.has`: node-ID `0` er gyldig, men et ukjent navn må føre til en feil i stedet for å gjenbruke endepunktene fra det foregående brevet. Byggingen erstatter matrisen i stedet for å duplisere kanter. Se [den delte leksjonen](../../13-meaningful-visualizations/README.md) for kommandoen som tester grafen og forventningen om 176 lenker fordelt på 15 noder.

Kjør `npm run serve` fra den delte mappen for startprosjektet, og undersøk grafen. Sammenlign flere lenker med brevoppføringene før du tolker nettverket.

## 🚀 Utfordring

Ta en rundtur på internett for å finne villedende visualiseringer. Hvordan lurer forfatteren brukeren, og er det med vilje? Prøv å rette opp visualiseringene slik at de viser hvordan de burde se ut.

## [Quiz etter leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Repetisjon og selvstudium

Her er noen artikler om villedende datavisualisering du kan lese:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Utforsk disse visualiseringene av historiske eiendeler og gjenstander:

https://handbook.pubpub.org/

Les denne artikkelen om hvordan animasjon kan forbedre visualiseringene dine:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Oppgave

[Lag din egen tilpassede visualisering](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->