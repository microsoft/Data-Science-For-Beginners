# Skab meningsfulde visualiseringer

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Meningsfulde visualiseringer – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

> »Hvis du torturerer dataene længe nok, vil de tilstå hvad som helst« – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

En af de grundlæggende færdigheder for en dataforsker er evnen til at skabe en meningsfuld datavisualisering, der hjælper med at besvare spørgsmål, du måtte have. Før du visualiserer dine data, skal du sikre dig, at de er blevet renset og klargjort, som du gjorde i de tidligere lektioner. Derefter kan du begynde at beslutte, hvordan dataene bedst præsenteres.

I denne lektion gennemgår du:

1. Sådan vælger du den rette diagramtype
2. Sådan undgår du vildledende diagrammer
3. Sådan arbejder du med farver
4. Sådan formaterer du diagrammer, så de er lette at aflæse
5. Hvornår animation eller 3D hjælper, og hvornår det skjuler dataene
6. Sådan opbygger du en kreativ visualisering

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Vælg den rette diagramtype

I de tidligere lektioner har du prøvet at opbygge alle mulige interessante datavisualiseringer med Matplotlib og Seaborn til diagrammer. Generelt kan du vælge den [rette diagramtype](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) til det spørgsmål, du stiller, ved hjælp af denne tabel:

| Du skal:               | Bruge:                 |
| -------------------------- | ------------------------------- |
| Vise datatendenser over tid | Linjediagram                            |
| Sammenligne kategorier         | Søjlediagram med nul som grundlinje        |
| Sammenligne totaler og dele   | Søjlediagram, stablet søjlediagram                |
| Vise relationer         | Punktdiagram; brug facetter til at sammenligne grupper |
| Vise fordelinger         | Histogram, boksdiagram, violinplot          |
| Vise andele           | Søjlediagram; cirkel-, ring- eller vaffeldiagram for nogle få dele af en helhed |

> ✅ Konvertér numerisk tekst til tal før plotning, og kontrollér enheder og manglende værdier. Brug kun linjer, når det giver mening at forbinde observationer, f.eks. i en tidsserie; kategorinavne udgør ikke automatisk en kontinuerlig skala.

## Undgå at vildlede

Selv hvis en dataforsker omhyggeligt vælger det rette diagram til de rette data, er der mange måder at vise data på, så de understøtter en pointe, ofte på bekostning af selve dataene. Der findes mange eksempler på vildledende diagrammer og infografikker!

[![Sådan lyver diagrammer af Alberto Cairo](../../../../translated_images/da/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klik på billedet ovenfor for at se et foredrag om vildledende diagrammer

Dette diagram vender X-aksen om for at vise det modsatte af sandheden baseret på datoerne:

![dårligt diagram 1](../../../../translated_images/da/bad-chart-1.93130f495b748bed.webp)

[Dette diagram](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) er endnu mere vildledende, fordi øjet ledes mod højre og får en til at konkludere, at antallet af COVID-tilfælde i de forskellige amter er faldet over tid. Hvis du ser nærmere på datoerne, opdager du, at de er blevet omarrangeret for at skabe den vildledende faldende tendens.

![dårligt diagram 2](../../../../translated_images/da/bad-chart-2.c20e36dd4e6f617c.webp)

Dette eksempel bruger farver og en omvendt lodret akse: større dødstal vises længere nede på siden. Det kan få en stigning til at ligne et fald. At en lov træder i kraft på et bestemt tidspunkt i diagrammet, beviser ikke i sig selv, at loven forårsagede en ændring:

![dårligt diagram 3](../../../../translated_images/da/bad-chart-3.6865d0afac4108d7.webp)

Dette mærkelige diagram viser, hvordan andele kan manipuleres med komisk effekt:

![dårligt diagram 4](../../../../translated_images/da/bad-chart-4.68cfdf4011b45447.webp)

En **tilfældig korrelation** er en tilsyneladende statistisk sammenhæng, der ikke påviser en meningsfuld årsagssammenhæng. [Spurious Correlations](https://tylervigen.com/spurious-correlations) illustrerer dette med tidsserier uden forbindelse, såsom skilsmisserater og margarineforbrug. En Reddit-gruppe samler også [vildledende eller forvirrende diagrammer](https://www.reddit.com/r/dataisugly/top/?t=all).

Det er vigtigt at forstå, hvor let øjet kan narres af vildledende diagrammer. Selv hvis dataforskerens hensigt er god, kan valget af en forkert diagramtype, som f.eks. et cirkeldiagram med for mange kategorier, være vildledende.

## Farver

I diagrammet om våbenvold i Florida ovenfor så du, hvordan farver kan tilføre diagrammer et ekstra lag af betydning, især diagrammer, der ikke er lavet med biblioteker som Matplotlib og Seaborn, der leveres med forskellige gennemprøvede farvebiblioteker og paletter. Hvis du laver et diagram i hånden, så læs lidt om [farveteori](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Stol ikke udelukkende på farver. Tilføj direkte etiketter, tydeligt forskellige markørformer eller linjetyper, tilstrækkelig kontrast samt en tekstlig opsummering eller datatabel. Værktøjstip bør supplere, ikke erstatte, oplysninger, der kan ses uden at holde markøren over diagrammet.

Farvers betydning varierer på tværs af kulturer og sammenhænge; rød betyder ikke altid fare, og grøn betyder ikke altid succes. Forklar farvekodningen med etiketter i stedet for at forvente, at læserne selv regner den ud.

Vælg en palet, der passer til den type variabel, du har:

| Variabel | Farvepalet | Eksempel |
| --- | --- | --- |
| Uordnede kategorier | Forskellige farver uden antydning af rangorden | Fuglearter |
| Ord­nede numeriske værdier | Sekventiel: en tydelig overgang fra lys til mørk | Produktion fra lav til høj |
| Værdier omkring et meningsfuldt midtpunkt | Divergerende: to retninger ud fra et neutralt centrum | Ændring under eller over nul |

## Formatér diagrammer, så de er lette at aflæse

Diagrammer er ikke meningsfulde, hvis de ikke kan aflæses. Vælg en størrelse, hvor etiketterne er tydelige. Hvis en kategorisk variabel har mange lange etiketter, f.eks. delstatsnavne, kan du bruge vandrette søjler eller opdele diagrammet i mindre paneler.

Mærk akserne, tilføj en signaturforklaring om nødvendigt, og tilbyd værktøjstip, så dataene bliver lettere at forstå.

Hvis etiketterne er lange, kan du prøve at ombryde dem, før du roterer dem. [Matplotlibs 3D-værktøjssæt](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) kan plotte tredimensionelle data, men perspektivet kan skjule punkter og forvrænge sammenligninger. Foretræk en todimensional visning eller små paneler, medmindre den tredje dimension besvarer dit spørgsmål.

![3D-plot](../../../../translated_images/da/3d.0cec12bcc60f0ce7.webp)

## Animation og visning af 3D-diagrammer

Animation kan hjælpe læserne med at følge en udvikling, men den kan også virke distraherende eller gøre sammenligninger sværere at huske. Tilføj pauseknapper, respekter indstillinger for reduceret bevægelse, og vis en statisk opsummering, når du designer et animeret diagram.

Et historisk eksempel er The Guardians *Bussed Out*, der kombinerer interaktive kort og diagrammer med en artikel, der udfolder sig ved rulning, for at undersøge programmer, der flytter mennesker uden fast bolig rundt i USA. Se det som et eksempel på historiefortælling, ikke som en aktuel vejledning i opsætning af biblioteker.

![transport med bus](../../../../translated_images/da/busing.7b9e3b41cd4b981c.webp)

> »Bussed Out: How America Moves its Homeless« fra [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualiseringer af Nadieh Bremer og Shirley Wu

Selvom denne lektion ikke går tilstrækkeligt i dybden til at lære dig disse effektive visualiseringsbiblioteker, kan du prøve kræfter med D3 i en Vue.js-app ved hjælp af et bibliotek til at vise en visualisering af bogen »Dangerous Liaisons« som et animeret socialt netværk.

> *Les Liaisons Dangereuses* (1782), af Choderlos de Laclos, er en **brevroman**: en historie fortalt gennem breve. Blandt personerne er vicomte de Valmont og marquise de Merteuil. Ved at kortlægge afsendere og modtagere kan du undersøge, hvem der kommunikerer med hvem, uden at behandle grafen som en fuldstændig gengivelse af historien.

Du færdiggør en webapp ved hjælp af [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 og Vues kompatibilitetsbuild. En **node** repræsenterer en person; et **link**, eller en kant repræsenterer et brev. En kraftsimulering flytter noderne for at skabe et overskueligt layout. Når du trækker i noderne, ændres deres placering, ikke de underliggende korrespondancedata. Afstandene er layoutvalg, ikke mål for venskab eller betydning.

Den ældre grafkomponent er medtaget til denne øvelse, ikke præsenteret som en indbygget Vue 3-implementering. Brug projektets medfølgende afhængigheder i stedet for at erstatte dem med versioner fra en ekstern vejledning. Den animerede visning giver ikke et fuldstændigt tilgængeligt alternativ: Tilføj en tabel over afsendere og modtagere samt en tekstlig opsummering, hvis du tilpasser den til andre.

![liaisons](../../../../translated_images/da/liaisons.7b440b28f6d07ea4.webp)

## Projekt: Byg et diagram, der viser et netværk med D3.js

> Denne lektionsmappe indeholder en `solution` mappe, hvor du kan finde det færdige projekt til reference.

1. Følg instruktionerne i filen README.md i rodmappen til startmappen. Sørg for, at NPM og Node.js er installeret og fungerer på din computer, før du installerer projektets afhængigheder.

2. Åbn `starter/src` mappen. Her finder du en `assets` mappe med en .json-fil, der indeholder alle romanens breve, nummereret og forsynet med en 'to'- og 'from'-annotation.

3. Færdiggør koden i `components/Nodes.vue` for at aktivere visualiseringen. Find metoden, der hedder `createLinks()` og tilføj følgende kode.

Opret et opslag fra hver persons navn til vedkommendes node-id, og opret derefter ét link pr. brev. Navnene skal stemme nøjagtigt overens: Datasættet bruger konsekvent `Cécile Volanges`, også i brev 1 (hvor den oprindelige stavemåde var `Cécile de Volanges`). Kontrollér begge endepunkter, før du opretter en kant; indsæt aldrig node nul, og genbrug aldrig endepunkterne fra det foregående brev, hvis et navn er ukendt.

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

`Map.has` skelner et ukendt navn fra et gyldigt id `0`. Ved at erstatte `this.links` undgår du også dublerede kanter, hvis du genopbygger grafen. Referenceløsningen udtrækker denne algoritme til `src/graph.mjs` så den kan testes uden en browser. Kør følgende fra denne lektionsmappe: `node --test tests/graph.test.mjs`: Begge datasæt skal give 176 korrekt identificerede links fordelt på 15 personer. Gentagne breve mellem de samme personer forbliver separate kanter.

Se Microsofts [Webudvikling for begyndere](https://github.com/microsoft/Web-Dev-For-Beginners)for valgfrit baggrundsmateriale om JavaScript-arrays og browserhændelser. Det supplerer visualiseringsøvelsen, men erstatter den ikke.

Kør `npm run serve` fra startmappen, og undersøg grafen. Sammenlign flere links med brevposterne, før du fortolker netværket.

## 🚀 Udfordring

Gå på opdagelse på internettet for at finde vildledende visualiseringer. Hvordan narrer ophavsmanden brugeren, og er det med vilje? Prøv at rette visualiseringerne, så de viser dataene, som de bør.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Opsummering og selvstudium

Her er nogle artikler om vildledende datavisualisering, som du kan læse:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Udforsk disse visualiseringer af historiske genstande og artefakter:

https://handbook.pubpub.org/

Læs denne artikel om, hvordan animation kan forbedre dine visualiseringer:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Opgave

[Byg din egen skræddersyede visualisering](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->