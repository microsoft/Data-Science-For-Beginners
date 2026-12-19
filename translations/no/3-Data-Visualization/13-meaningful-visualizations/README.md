# Å lage meningsfulle visualiseringer

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Meningsfulle visualiseringer – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

> «Hvis du torturerer dataene lenge nok, vil de tilstå hva som helst» – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

En av de grunnleggende ferdighetene til en dataforsker er evnen til å lage en meningsfull datavisualisering som bidrar til å besvare spørsmål du måtte ha. Før du visualiserer dataene dine, må du sørge for at de er renset og klargjort, slik du gjorde i tidligere leksjoner. Deretter kan du begynne å vurdere hvordan du best kan presentere dataene.

I denne leksjonen skal du gå gjennom:

1. Hvordan du velger riktig diagramtype
2. Hvordan du unngår villedende diagrammer
3. Hvordan du arbeider med farger
4. Hvordan du utformer diagrammer slik at de er lette å lese
5. Når animasjon eller 3D er nyttig, og når det skjuler dataene
6. Hvordan du lager en kreativ visualisering

## [Quiz før leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Velg riktig diagramtype

I tidligere leksjoner prøvde du deg på å lage alle slags interessante datavisualiseringer med Matplotlib og Seaborn til diagrammer. Generelt kan du velge [riktig diagramtype](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) for spørsmålet du stiller, ved hjelp av denne tabellen:

| Du ønsker å:               | Du bør bruke:                 |
| -------------------------- | ------------------------------- |
| Vise utvikling i data over tid | Linjediagram                            |
| Sammenligne kategorier         | Stolpediagram med null som grunnlinje        |
| Sammenligne totaler og deler   | Stolpediagram, stablet stolpediagram                |
| Vise sammenhenger         | Punktdiagram; bruk små multiplum for å sammenligne grupper |
| Vise fordelinger         | Histogram, boksplott, fiolindiagram          |
| Vise andeler           | Stolpediagram; sektordiagram, smultringdiagram eller vaffeldiagram for noen få deler av en helhet |

> ✅ Konverter numerisk tekst til tall før plotting, og kontroller enheter og manglende verdier. Bruk linjer bare når det gir mening å koble sammen observasjoner, for eksempel i en tidsserie; kategorinavn danner ikke automatisk en kontinuerlig skala.

## Unngå villedning

Selv om en dataforsker er nøye med å velge riktig diagram for de riktige dataene, finnes det mange måter å vise data på for å bevise et poeng, ofte på bekostning av selve dataene. Det finnes mange eksempler på villedende diagrammer og infografikk!

[![Hvordan diagrammer lyver, av Alberto Cairo](../../../../translated_images/no/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klikk på bildet ovenfor for å se et foredrag om villedende diagrammer

Dette diagrammet snur X-aksen for å vise det motsatte av sannheten, basert på dato:

![dårlig diagram 1](../../../../translated_images/no/bad-chart-1.93130f495b748bed.webp)

[Dette diagrammet](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) er enda mer villedende, ettersom blikket trekkes mot høyre og får en til å konkludere med at antallet COVID-tilfeller i de ulike fylkene har gått ned over tid. Hvis du ser nøye på datoene, oppdager du at de er blitt omorganisert for å skape denne villedende nedadgående trenden.

![dårlig diagram 2](../../../../translated_images/no/bad-chart-2.c20e36dd4e6f617c.webp)

Dette eksemplet bruker farger og en omvendt vertikal akse: høyere dødstall vises lenger ned på siden. Det kan få en økning til å se ut som en nedgang. Tidspunktet for en lov i diagrammet fastslår ikke i seg selv at loven forårsaket en endring:

![dårlig diagram 3](../../../../translated_images/no/bad-chart-3.6865d0afac4108d7.webp)

Dette merkelige diagrammet viser hvordan andeler kan manipuleres, med komisk resultat:

![dårlig diagram 4](../../../../translated_images/no/bad-chart-4.68cfdf4011b45447.webp)

En **tilfeldig korrelasjon** er en tilsynelatende statistisk sammenheng som ikke fastslår at det finnes en meningsfull årsakssammenheng. [Tilfeldige korrelasjoner](https://tylervigen.com/spurious-correlations) illustrerer dette med tidsserier uten sammenheng, for eksempel skilsmisserater og margarinforbruk. En Reddit-gruppe samler også [villedende eller forvirrende diagrammer](https://www.reddit.com/r/dataisugly/top/?t=all).

Det er viktig å forstå hvor lett øyet kan lures av villedende diagrammer. Selv om dataforskerens hensikt er god, kan et dårlig diagramvalg, som et sektordiagram med for mange kategorier, være villedende.

## Farger

I diagrammet «Våpenvold i Florida» ovenfor så du hvordan farger kan gi diagrammer et ekstra meningslag, særlig diagrammer som ikke er laget med biblioteker som Matplotlib og Seaborn, som leveres med ulike kvalitetssikrede fargebiblioteker og paletter. Hvis du lager et diagram for hånd, bør du sette deg litt inn i [fargelære](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Ikke stol på farger alene. Bruk direkte etiketter, tydelig atskilte markørformer eller linjestiler, god kontrast og et tekstsammendrag eller en datatabell. Verktøytips bør supplere informasjonen, ikke erstatte informasjon som er tilgjengelig uten å holde pekeren over.

Farger har ulik betydning i ulike kulturer og sammenhenger; rødt betyr ikke alltid fare, og grønt betyr ikke alltid suksess. Forklar betydningen med etiketter i stedet for å forvente at leserne skal utlede den selv.

Velg en palett som passer til variabeltypen:

| Variabel | Palett | Eksempel |
| --- | --- | --- |
| Uordnede kategorier | Ulike farger uten antydning til rangering | Fuglearter |
| Ordnete numeriske verdier | Sekvensiell: tydelig overgang fra lys til mørk | Produksjon fra lav til høy |
| Verdier rundt et meningsfullt midtpunkt | Divergerende: to retninger ut fra et nøytralt midtpunkt | Endring under eller over null |

## Utforming av diagrammer for bedre lesbarhet

Diagrammer er ikke meningsfulle hvis de ikke er lesbare. Velg en størrelse som gjør etikettene lette å lese. Hvis en kategorisk variabel har mange lange etiketter, for eksempel delstatsnavn, kan du bruke horisontale stolper eller dele diagrammet opp i mindre paneler.

Merk aksene, legg til en forklaring hvis det trengs, og bruk verktøytips for å gjøre dataene lettere å forstå.

Hvis etikettene er lange, kan du prøve å dele dem over flere linjer før du roterer dem. [Matplotlibs 3D-verktøysett](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) kan plotte tredimensjonale data, men perspektivet kan skjule punkter og forvrenge sammenligninger. Foretrekk en todimensjonal visning eller små paneler, med mindre den tredje dimensjonen bidrar til å besvare spørsmålet ditt.

![3D-diagrammer](../../../../translated_images/no/3d.0cec12bcc60f0ce7.webp)

## Animasjon og 3D-visning av diagrammer

Animasjon kan hjelpe leserne med å følge en overgang, men den kan også virke distraherende eller gjøre sammenligninger vanskeligere å huske. Legg til pausekontroller, ta hensyn til innstillinger for redusert bevegelse, og gi et statisk sammendrag når du utformer et animert diagram.

Et historisk eksempel er Guardians *Bussed Out*, som kombinerer interaktive kart og diagrammer med en artikkel som ruller, for å undersøke programmer som flytter mennesker uten fast bolig rundt i USA. Se på dette som et eksempel på historiefortelling, ikke som en veiledning i hvordan du setter opp et bibliotek i dag.

![transporten](../../../../translated_images/no/busing.7b9e3b41cd4b981c.webp)

> «Bussed Out: How America Moves its Homeless» fra [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualiseringer av Nadieh Bremer og Shirley Wu

Denne leksjonen går ikke grundig nok til å lære bort disse kraftige visualiseringsbibliotekene, men prøv deg gjerne på D3 i en Vue.js-app ved hjelp av et bibliotek for å vise en visualisering av boken «Dangerous Liaisons» som et animert sosialt nettverk.

> *Les Liaisons Dangereuses* (1782), av Choderlos de Laclos, er en **brevroman**: en fortelling som formidles gjennom brev. Blant karakterene er Vicomte de Valmont og Marquise de Merteuil. Ved å kartlegge avsendere og mottakere kan du utforske hvem som kommuniserer med hvem, uten å behandle grafen som en fullstendig gjengivelse av historien.

Du skal fullføre en nettapp ved hjelp av [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 og Vue sin kompatibilitetsversjon. En **node** representerer en karakter; en **lenke**, eller kant representerer et brev. En kraftsimulering flytter nodene for å lage en lesbar layout. Når du drar i noder, endres posisjonene deres, ikke de underliggende korrespondansedataene. Avstandene er valg for layouten, ikke målinger av vennskap eller betydning.

Den eldre grafkomponenten er beholdt for denne øvelsen, ikke presentert som en innebygd Vue 3-implementasjon. Bruk prosjektavhengighetene som ligger i prosjektet, i stedet for å bytte dem ut med versjoner fra en ekstern veiledning. Den animerte visningen gir ikke et fullstendig tilgjengelig alternativ: Ta med en tabell over avsendere og mottakere samt et tekstsammendrag når du tilpasser den for andre.

![liaisons](../../../../translated_images/no/liaisons.7b440b28f6d07ea4.webp)

## Prosjekt: Lag et diagram som viser et nettverk ved hjelp av D3.js

> Denne leksjonsmappen inneholder en `solution` mappe der du finner det ferdige prosjektet som referanse.

1. Følg instruksjonene i README.md-filen i rotmappen til startmappen. Sørg for at NPM og Node.js er installert og kjører på maskinen din før du installerer prosjektets avhengigheter.

2. Åpne `starter/src` mappen. Der finner du en `assets` mappe med en .json-fil som inneholder alle brevene fra romanen, nummerert og merket med «to» og «from».

3. Fullfør koden i `components/Nodes.vue` for å aktivere visualiseringen. Se etter metoden som heter `createLinks()` og legg til følgende kode.

Lag et oppslag fra hvert karakternavn til node-ID-en, og opprett deretter én lenke per brev. Navnene må samsvare nøyaktig: Datasettet bruker konsekvent `Cécile Volanges`, også i brev 1 (der den opprinnelige skrivemåten er `Cécile de Volanges`). Kontroller begge endepunktene før du oppretter en kant; bruk aldri node null som erstatning, eller gjenbruk endepunktene fra det foregående brevet når et navn er ukjent.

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

`Map.has` skiller et ukjent navn fra en gyldig ID `0`. Ved å erstatte `this.links` unngår du også dupliserte kanter hvis du bygger grafen på nytt. Referanseløsningen trekker denne algoritmen ut i `src/graph.mjs` slik at den kan testes uten en nettleser. Kjør følgende fra denne leksjonsmappen: `node --test tests/graph.test.mjs`: Begge datasettene skal gi 176 korrekt identifiserte lenker fordelt på 15 karakterer. Gjentatte brev mellom de samme karakterene forblir separate kanter.

Hvis du vil ha litt bakgrunn om JavaScript-matriser og nettleserhendelser, kan du se på Microsofts [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). Dette er et supplement til visualiseringsøvelsen, ikke en erstatning for den.

Kjør `npm run serve` fra startmappen, og undersøk grafen. Sammenlign flere lenker med brevoppføringene før du tolker nettverket.

## 🚀 Utfordring

Ta en rundtur på internett for å finne villedende visualiseringer. Hvordan lurer forfatteren brukeren, og er det med vilje? Prøv å korrigere visualiseringene slik at de viser hvordan de burde se ut.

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

[Lag din egen tilpassede visualisering](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->