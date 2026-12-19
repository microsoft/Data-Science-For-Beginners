# Meningsfulde visualiseringer

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/da/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Meningsfulde visualiseringer – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

> »Hvis du torturerer data længe nok, vil de tilstå hvad som helst« -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

En af de grundlæggende færdigheder for en dataforsker er evnen til at skabe en meningsfuld datavisualisering, der hjælper med at besvare spørgsmål, du måtte have. Før du visualiserer dine data, skal du sikre dig, at de er blevet renset og klargjort, sådan som du gjorde i de foregående lektioner. Derefter kan du begynde at beslutte, hvordan dataene bedst præsenteres.

I denne lektion gennemgår du:

1. Sådan vælger du den rigtige diagramtype
2. Sådan undgår du vildledende diagrammer
3. Sådan arbejder du med farver
4. Sådan udformer du dine diagrammer, så de er lette at læse
5. Hvornår animation eller 3D hjælper, og hvornår det skjuler dataene
6. Sådan skaber du en kreativ visualisering

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Vælg den rigtige diagramtype

I de foregående lektioner brugte du ggplot2 og base R til at oprette diagrammer. Vælg den [rigtige type diagram](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) til det spørgsmål, du stiller, ved hjælp af denne tabel:

| Du skal:               | Du bør bruge:                 |
| -------------------------- | ------------------------------- |
| Vise datatendenser over tid | Linjediagram                            |
| Sammenligne kategorier         | Søjlediagram med nulpunkt som basislinje        |
| Sammenligne totaler og dele   | Søjlediagram, stablet søjlediagram                |
| Vise relationer         | Punktdiagram; brug facetter til at sammenligne grupper |
| Vise fordelinger         | Histogram, boksplot, violinplot          |
| Vise proportioner           | Søjlediagram; cirkel-, doughnut- eller waffle-diagram for nogle få dele af en helhed |

> ✅ Konvertér numerisk tekst til tal, før du laver diagrammer, og kontrollér enheder og manglende værdier. Brug kun linjer, når det giver mening at forbinde observationerne, f.eks. i en tidsserie; kategorinavne udgør ikke automatisk en kontinuerlig skala.

## Undgå at vildlede

Selv når en dataforsker omhyggeligt vælger det rigtige diagram til de rigtige data, er der masser af måder at vise data på, så de understøtter en pointe, ofte på bekostning af selve dataene. Der findes mange eksempler på vildledende diagrammer og infografikker!

[![How Charts Lie af Alberto Cairo](../../../../../translated_images/da/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klik på billedet ovenfor for at se et foredrag om vildledende diagrammer

Dette diagram vender X-aksen om for at vise det modsatte af sandheden baseret på datoen:

![dårligt diagram 1](../../../../../translated_images/da/bad-chart-1.596bc93425a8ac30.webp)

[Dette diagram](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) er endnu mere vildledende, fordi øjet ledes mod højre, så man konkluderer, at COVID-tilfældene i de forskellige amter er faldet over tid. Hvis du ser nærmere på datoerne, opdager du faktisk, at de er blevet omarrangeret for at skabe den vildledende nedadgående tendens.

![dårligt diagram 2](../../../../../translated_images/da/bad-chart-2.62edf4d2f30f4e51.webp)

Dette eksempel bruger farver og en omvendt lodret akse: Større dødstal vises længere nede på siden. Det kan få en stigning til at se ud som et fald. At en lov er markeret på diagrammet, fastslår ikke i sig selv, at loven forårsagede en ændring:

![dårligt diagram 3](../../../../../translated_images/da/bad-chart-3.e201e2e915a230bc.webp)

Dette mærkelige diagram viser, hvordan proportioner kan manipuleres med komisk resultat:

![dårligt diagram 4](../../../../../translated_images/da/bad-chart-4.8872b2b881ffa96c.webp)

En **tilsyneladende korrelation** er en tilsyneladende statistisk sammenhæng, som ikke dokumenterer en meningsfuld årsagssammenhæng. [Spurious Correlations](https://tylervigen.com/spurious-correlations) illustrerer dette med tidsserier uden relation til hinanden, f.eks. skilsmisserater og margarineforbrug. En Reddit-gruppe samler også på [vildledende eller forvirrende diagrammer](https://www.reddit.com/r/dataisugly/top/?t=all).

Det er vigtigt at forstå, hvor let øjet kan narres af vildledende diagrammer. Selv hvis dataforskerens hensigt er god, kan valget af en forkert diagramtype, f.eks. et cirkeldiagram med for mange kategorier, være vildledende.

## Farver

I diagrammet »Florida gun violence« ovenfor så du, hvordan farver kan tilføre diagrammer et ekstra lag af betydning, især diagrammer, der ikke er lavet med biblioteker som ggplot2 og RColorBrewer, der indeholder forskellige gennemprøvede farvebiblioteker og -paletter. Hvis du laver et diagram i hånden, så brug lidt tid på at studere [farveteori](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Stol ikke kun på farver. Tilføj direkte etiketter, tydeligt forskellige markørformer eller linjetyper, tilstrækkelig kontrast samt et tekstresumé eller en datatabel. Værktøjstip bør supplere, ikke erstatte, information, der er tilgængelig uden at holde markøren over noget.

Farvernes betydning varierer mellem kulturer og sammenhænge; rød betyder ikke altid fare, og grøn betyder ikke altid succes. Forklar betydningen med etiketter i stedet for at forvente, at læserne selv udleder den.

Vælg en palet, der passer til den type variabel, du har:

| Variabel | Farvepalet | Eksempel |
| --- | --- | --- |
| Uordnede kategorier | Særskilte farver uden antydning af en rangorden | Fuglearter |
| Sorterede numeriske værdier | Sekventiel: en tydelig overgang fra lys til mørk | Produktion fra lav til høj |
| Værdier omkring et meningsfuldt midtpunkt | Divergerende: to retninger væk fra et neutralt midtpunkt | Ændring under eller over nul |

## Udformning af diagrammer, så de er lette at læse

Diagrammer er ikke meningsfulde, hvis de ikke er lette at læse. Vælg en størrelse, hvor etiketterne er læselige. Hvis en kategorisk variabel har mange lange etiketter, f.eks. delstatsnavne, kan du bruge vandrette søjler eller opdele diagrammet i mindre paneler.

Navngiv dine akser, tilføj om nødvendigt en signaturforklaring, og brug værktøjstip, så dataene bliver lettere at forstå.

Hvis etiketterne er lange, kan du prøve at ombryde dem, før du roterer dem. Den valgfrie [plot3D-pakke](https://cran.r-project.org/web/packages/plot3D/index.html) kan plotte tredimensionelle data, men perspektivet kan skjule punkter og forvrænge sammenligninger. Foretræk en todimensionel visning eller små paneler, medmindre den tredje dimension besvarer dit spørgsmål. Denne lektion kræver ikke installation af plot3D.

![3D-diagrammer](../../../../../translated_images/da/3d.db1734c151eee87d.webp)

## Visning af animation og 3D-diagrammer

Animation kan hjælpe læserne med at følge en overgang, men den kan også distrahere eller gøre sammenligninger sværere at huske. Tilføj pausekontroller, respekter indstillinger for reduceret bevægelse, og giv et statisk resumé, når du udformer et animeret diagram.

Et historisk eksempel er The Guardians *Bussed Out*, som kombinerer interaktive kort og diagrammer med en artikel, der ruller, for at undersøge programmer, der flytter mennesker uden fast bolig rundt i USA. Se det som et eksempel på historiefortælling, ikke som en aktuel vejledning i biblioteksopsætning.

![transport med bus](../../../../../translated_images/da/busing.8157cf1bc89a3f65.webp)

> »Bussed Out: How America Moves its Homeless« fra [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualiseringer af Nadieh Bremer og Shirley Wu

Denne lektion går ikke i dybden med at undervise i disse effektive visualiseringsbiblioteker, men prøv selv kræfter med D3 i en Vue.js-app ved hjælp af et bibliotek til at vise en visualisering af bogen »Dangerous Liaisons« som et animeret socialt netværk.

> *Les Liaisons Dangereuses* (1782), af Choderlos de Laclos, er en **brevroman**: en fortælling i brevform. Blandt personerne er Vicomte de Valmont og Marquise de Merteuil. Ved at kortlægge afsendere og modtagere kan du undersøge, hvem der kommunikerer med hvem, uden at betragte grafen som en fuldstændig gengivelse af historien.

Du skal færdiggøre en webapp ved hjælp af [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 og Vues kompatibilitetsbuild. En **node** repræsenterer en person; et **link**, eller en kant repræsenterer et brev. En kraftsimulering flytter noderne for at skabe et overskueligt layout. Når du trækker i noderne, ændres deres placering, ikke de underliggende korrespondancedata. Afstandene er layoutvalg, ikke målinger af venskab eller betydning.

Den ældre grafkomponent er bevaret til denne øvelse og præsenteres ikke som en indbygget Vue 3-implementering. Brug projektets medfølgende afhængigheder i stedet for at udskifte dem med versioner fra en ekstern vejledning. Den animerede visning giver ikke et fuldstændigt tilgængeligt alternativ: Tilføj en tabel over afsendere og modtagere samt et tekstresumé, hvis andre skal bruge den.

![liaisons](../../../../../translated_images/da/liaisons.90ce7360bcf84765.webp)

## Projekt: Byg et diagram, der viser et netværk ved hjælp af D3.js

> Dette R-forløb deler JavaScript- [startprojektet](../../13-meaningful-visualizations/starter/README.md) og [løsningen](../../13-meaningful-visualizations/solution/README.md) med Python-forløbet; der findes ingen separate lokale webapps.

1. Følg instruktionerne i den fælles README-fil til startprojektet, som der linkes til ovenfor. Sørg for, at du har npm og en understøttet Node.js-version, før du installerer projektets afhængigheder.

2. Åbn `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Dens `assets` mappe indeholder brevene, nummereret og forsynet med en »til«- og en »fra«-angivelse.

3. Færdiggør `createLinks()` i `components/Nodes.vue` ved hjælp af opslaget nedenfor. Navnene skal stemme nøjagtigt overens; begge datasæt bruger konsekvent `Cécile Volanges` (herunder brev 1, som oprindeligt var stavet `Cécile de Volanges`).

Opret et opslag fra personnævn til node-id'er, og opret derefter én post i `links` arrayet for hvert brev. Afvis ukendte navne i stedet for stiltiende at forbinde et brev med den forkerte person:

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

Kontrollér medlemskab med `Map.has`: node-id `0` er gyldigt, men et ukendt navn skal udløse en fejl i stedet for at genbruge endepunkterne fra det foregående brev. Genopbygning erstatter arrayet i stedet for at duplikere kanter. Se den [fælles lektion](../../13-meaningful-visualizations/README.md) for kommandoen til regressionstest af grafen og de forventede 176 links fordelt på 15 noder.

Kør `npm run serve` fra den fælles mappe til startprojektet, og undersøg grafen. Sammenlign flere links med brevregistreringerne, før du fortolker netværket.

## 🚀 Udfordring

Gå på opdagelse på internettet for at finde vildledende visualiseringer. Hvordan narrer forfatteren brugeren, og er det med vilje? Prøv at rette visualiseringerne, så de viser, hvordan de burde se ud.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Gennemgang og selvstudium

Her er nogle artikler om vildledende datavisualisering, som du kan læse:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Udforsk disse visualiseringer af historiske aktiver og genstande:

https://handbook.pubpub.org/

Læs denne artikel om, hvordan animation kan forbedre dine visualiseringer:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Opgave

[Byg din egen tilpassede visualisering](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->