# Studieguide: opbyg selvtillid med data

Velkommen! Du behøver ikke forstå hele fagområdet datavidenskab, før
du går i gang. Begynd med et spørgsmål, du interesserer dig for, arbejd dig gennem ét lille eksempel,
og brug det, du lærer, til at stille et bedre spørgsmål.

Denne guide hjælper dig med at finde rundt i [pensummet med 20 lektioner](README.md#lessons).
Den supplerer lektionerne, men erstatter ikke deres forklaringer,
datasæt, quizzer eller opgaver. Tag dine egne noter undervejs.

## Introduktion

Datavidenskab bruger observationer til at undersøge spørgsmål. For eksempel kan en liste
over daglige temperaturer hjælpe dig med at beskrive en uge, men den kan ikke forklare alle
årsager til, at vejret ændrede sig. Det er lige så vigtigt at lære at skelne mellem, hvad data viser, og hvad
data ikke kan fastslå, som det er at lære at skrive kode.

Du bevæger dig fra spørgsmål og ansvarlig brug af data til forberedelse, diagrammer
og formidling. Senere lektioner introducerer cloudtjenester og maskinlæring,
hvor et program lærer mønstre fra eksempler. Begynd med de lokale
aktiviteter; du behøver ikke en Azure-konto for at gå i gang.

## Læringsmål

Målet er at kunne forklare dine valg, ikke blot genskabe et resultat. Et brugbart
resultat omfatter spørgsmålet, de anvendte data, de trin, du fulgte, og begrænsningerne
i din konklusion.

Brug følgende mål til at følge dine fremskridt. Hvis et af dem stadig virker ukendt,
så vend tilbage til den tilhørende lektion, og prøv et mindre eksempel, før du går videre.

- **Stil et relevant spørgsmål**: Find ud af, hvad du gerne vil lære, og om de
  tilgængelige observationer kan hjælpe med at besvare spørgsmålet.
- **Arbejd ansvarligt med data**: Undersøg tilladelse, privatliv og mulig skævhed,
  det vil sige en systematisk forvrængning i dataene eller i din fortolkning af dem.
- **Forbered og udforsk observationer**: Find manglende værdier, sammenlign grupper, og
  vælg beregninger, der passer til spørgsmålet.
- **Forklar et resultat tydeligt**: Vælg et passende diagram, beskriv dets enheder,
  og undgå at hævde, at en sammenhæng beviser årsag og virkning.
- **Gør dit arbejde reproducerbart**: Notér tilstrækkeligt med oplysninger til, at en anden person
  kan gentage dine trin med de samme data og den samme software.

## Vigtig baggrundsviden

Begynd med [installationsvejledningen](INSTALLATION.md), og kør derefter et af de
[indledende eksempler](examples/README.md). Disse små programmer giver dig
mulighed for at kontrollere din opsætning, før du åbner en længere notesbog.

En notesbog kombinerer forklaringer med kodeceller, der kan køres. Dens *kerne* er
den proces, der kører koden og husker værdier mellem cellerne. Hvis du genstarter
kernen og kører cellerne i rækkefølge, bliver det lettere at opdage trin, der utilsigtet
afhænger af et tidligere eksperiment.

- **Grundlæggende Python**: Øv dig i at gemme værdier, bruge en liste med elementer og kalde
  en funktion, som er en navngiven handling, der kan modtage input og returnere et
  resultat. Lektion 07 bygger videre på disse idéer i stedet for at undervise i hele Python.
- **Et separat miljø**: Brug kursets dokumenterede Python-miljø,
  en samling pakker, der holdes adskilt fra dine andre projekter. Følg de
  understøttede versioner og sikkerhedsanvisningerne i installationsvejledningen i stedet for
  at installere de versioner, der tilfældigvis er tilgængelige.
- **Et sted til dit arbejde**: Hold dine noter og kopier af øvelser adskilt fra
  referenceløsninger. Når du deler en fork, må du ikke indsende legitimationsoplysninger, private optegnelser eller genererede
  resultater.

## Planlæg dit forløb

Kurset foreslår ti uger med to lektioner om ugen. Se det som en
planlægningshjælp snarere end en deadline: statistik eller et nyt programmeringsværktøj kan
fortjene en ekstra studiesession.

Tabellen giver dig et lille mål at arbejde hen imod på hvert trin. Gennemfør også
lektionens egne aktiviteter; disse korte kontrolpunkter erstatter ikke dens
opgave eller vejledning om bedømmelse.

| Uge | Lektioner | Et nyttigt kontrolpunkt |
| --- | --- | --- |
| 1 | [01: Definition af datavidenskab](1-Introduction/01-defining-data-science/README.md) og [02: Etik](1-Introduction/02-ethics/README.md) | Formulér et spørgsmål, og find ud af, hvem der kan blive påvirket af brugen af dataene. |
| 2 | [03: Definition af data](1-Introduction/03-defining-data/README.md) og [04: Statistik og sandsynlighed](1-Introduction/04-stats-and-probability/README.md) | Beskriv typerne af værdier i et datasæt, og forklar et opsummerende mål uden at hævde årsagssammenhæng. |
| 3 | [05: Relationelle data](2-Working-With-Data/05-relational-databases/README.md) og [06: Ikke-relationelle data](2-Working-With-Data/06-non-relational/README.md) | Forklar, hvornår relaterede tabeller eller dokumentlignende poster passer til et spørgsmål. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) og [08: Forberedelse](2-Working-With-Data/08-data-preparation/README.md) | Indlæs en tabel, undersøg manglende værdier, og forklar en beslutning om datarensning. |
| 5 | [09: Mængder](3-Data-Visualization/09-visualization-quantities/README.md) og [10: Fordelinger](3-Data-Visualization/10-visualization-distributions/README.md) | Sammenlign grupper, og vis, hvordan målingerne er fordelt. |
| 6 | [11: Proportioner](3-Data-Visualization/11-visualization-proportions/README.md) og [12: Sammenhænge](3-Data-Visualization/12-visualization-relationships/README.md) | Mærk en sammenligning af dele af en helhed, og forklar, hvorfor korrelation ikke er bevis for årsagssammenhæng. |
| 7 | [13: Meningsfulde visualiseringer](3-Data-Visualization/13-meaningful-visualizations/README.md) og [14: Datavidenskabens livscyklus](4-Data-Science-Lifecycle/14-Introduction/README.md) | Vælg et diagram, der passer til målgruppen, og notér, hvor dataene stammer fra. |
| 8 | [15: Analyse](4-Data-Science-Lifecycle/15-analyzing/README.md) og [16: Formidling](4-Data-Science-Lifecycle/16-communication/README.md) | Præsentér ét resultat med dets understøttende belæg og begrænsninger. |
| 9 | [17: Cloudbegreber](5-Data-Science-In-Cloud/17-Introduction/README.md) og [18: Maskinlæring med få eller ingen kode](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Forklar, hvornår cloudressourcer er nyttige, og identificér deres tilladelser, omkostninger og behov for oprydning. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) og [20: Eksempler fra den virkelige verden](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Skeln mellem træning (at lære mønstre) og inferens (at bruge en trænet model til at lave forudsigelser), og vurder en påstand fra den virkelige verden. |

Hvis du vil bruge et alternativt sprog til diagrammer, dækker
[R-visualiseringssporet](3-Data-Visualization/R/README.md) lektion 09-12.
Følg dets egne installationsanvisninger; et fungerende Python-miljø installerer ikke R.

## Skab en rutine for lektionerne

Nu har du en vej gennem kurset. En rutine, du kan gentage, gør det lettere
at afgøre, om en vanskelighed skyldes en ny idé, dataene eller din opsætning.

Prøv den samme rækkefølge for hver lektion. Quizzer giver mulighed for at opdage,
hvad du bør se på igen, ikke en grund til at skynde dig eller sammenligne dit tempo med
en andens.

1. **Tag quizzen før lektionen** og notér eventuelle ukendte fagudtryk.
2. **Læs lektionen i små afsnit**, og forklar hver ny idé med dine egne
   ord, før du kopierer koden.
3. **Kør eksemplet i det dokumenterede miljø og den angivne arbejdsmappe**.
   Arbejdsbiblioteket er den mappe, der bruges til at finde relative filstier.
4. **Ændr ét input, og forudsig resultatet**. Sammenlign din forudsigelse med
   det, der faktisk sker, og prøv derefter opgaven, før du åbner løsningen.
5. **Tag quizzen efter lektionen, og skriv en kort refleksion**: over, hvad der fungerede,
   hvad der overraskede dig, og hvad du vil vende tilbage til.

Det er nogle gange med vilje, at en øvelsescelle ikke er færdig. Brug lektionens
anvisninger og [valideringsvejledningen](VALIDATION.md) til at skelne mellem en lærendes
TODO og et referenceeksempel, der bør kunne køres uden ændringer.

## Øv dig med en lille beregning

Prøv en beregning, som du kan kontrollere manuelt, før du arbejder med et større datasæt.
De tre fuglevægte nedenfor er **opdigtede øvelsesværdier i gram,**, ikke
observationer fra kursets fugledatasæt eller en stikprøve fra en virkelig population.

Kør hvert eksempel i sin egen Python-celle. Hver blok indeholder de input, den
skal bruge, så du også kan køre den selvstændigt. Først tæller vi observationerne,
derefter beregner vi deres gennemsnit og gør til sidst beregningen genanvendelig.

### Trin 1: Tæl observationerne

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

De kantede parenteser opretter en *liste*, en ordnet samling af værdier.
`len` tæller dens elementer, og `print` viser resultatet: `3`. Tænk på det som at
kontrollere, hvor mange målinger der står på et registreringsark, før du opsummerer dem.

### Trin 2: Beregn gennemsnittet

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Gennemsnittet *er* summen af målingerne divideret med deres antal.
Her er `20 + 35 + 45` lig med `100`, og `100 / 3` er cirka `33.3` gram.
Du kan også forestille dig, at den samlede vægt fordeles ligeligt på tre observationer.

Programmet udskriver `Mean mass: 33.3 g`. `f` foran anførselstegnene
gør det muligt at indsætte en værdi i klammerne i teksten; `:.1f` viser én decimal
plads. Afrunding ved visning ændrer ikke den gemte beregning.

### Trin 3: Genbrug beregningen

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` definerer en funktion, og `masses` navngiver den liste, der angives, når funktionen
kaldes. `return` sender det beregnede gennemsnit tilbage til den, der kaldte funktionen. Resultatet er
stadig `Mean mass: 33.3 g`, men nu kan du genbruge den samme handling med en anden
liste med numeriske målinger i gram.

`if not masses` kontrollerer, om listen er tom. I så fald
`raise ValueError(...)` stopper med en tydelig meddelelse i stedet for at dividere med nul.
En tom liste betyder ikke, at gennemsnittet er nul; det betyder, at der ikke kan beregnes noget gennemsnit
ud fra de angivne observationer.

## Sæt det hele sammen

Det lille eksempel følger samme mønster som en større analyse: Stil et
spørgsmål, undersøg observationerne, udfør en passende beregning, og forklar,
hvad resultatet betyder. Et diagram eller en trænet model føjer værktøjer til denne proces;
det fjerner ikke behovet for dømmekraft.

Brug denne løkke til at forbinde kursets afsnit. Tilladelse, privatliv og mulig
skævhed er relevante hele vejen igennem, og et uventet resultat kan sende dig tilbage til dit
oprindelige spørgsmål.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Diagrammet bruger Mermaid, et tekstbaseret diagramformat, der understøttes af GitHub.
Hvis din læser viser kildekoden i stedet for et diagram, kan du læse trinnene sådan:
spørgsmål, data, forberedelse, analyse, formidling og derefter et nyt spørgsmål.

## Vejledt øvelse

Du har talt observationer og beregnet et gennemsnit. Ændr nu inputtene
for at se, hvilke dele af resultatet der afhænger af dataene, og hvilke der afhænger af deres
rækkefølge.

Forudsig resultatet, før hver ændring, og kør derefter det tredje eksempel igen.
Behold de oprindelige værdier i dine noter, så du kan sammenligne resultater i stedet for
at forsøge at huske dem.

1. Tilføj `100` til øvelseslisten. Forudsig, om gennemsnittet vil stige eller falde.
2. Gendan de oprindelige værdier, og omarrangér dem som `[45, 20, 35]`. Forudsig,
   om en ændret rækkefølge påvirker gennemsnittet.
3. Prøv `mean_mass([])` efter at have defineret funktionen. Læs fejlmeddelelsen,
   og forklar, hvorfor det ville være misvisende at returnere nul.
4. Skriv to sætninger: én, der beskriver det beregnede gennemsnit, og en anden,
   der forklarer, hvorfor disse opdigtede observationer ikke kan beskrive alle fugle.

Prøv som næste skridt med faktiske kursusdata
[eksemplerne på indlæsning og analyse](examples/README.md). Kontrollér deres datakilde,
kolonnebeskrivelser og enheder, før du fortolker en værdi.

## Gennemgang af løsningen

Sammenlign dine overvejelser med disse forklaringer, når du har prøvet øvelsen.
Et uventet resultat er nyttig information: Kontrollér inputværdierne og
handlingen, før du antager, at du har brug for en mere kompliceret metode.

Den samme funktion håndterer de to første ændringer, fordi den modtager en liste som
input. Den tredje ændring afprøver med vilje kontrollen af tomt input; den
fejl er forventet og betyder ikke, at din installation er gået i stykker.

- **Tilføjelse af en større observation**: Summen bliver `200` og antallet
  bliver `4`, så gennemsnittet er `50.0 g`. En større værdi kan flytte et gennemsnit
  betydeligt, og det er en af grundene til også at undersøge fordelingen.
- **Ændring af rækkefølgen**: Summen og antallet forbliver `100` henholdsvis `3`, så det
  viste gennemsnit forbliver `33.3 g`.
- **Fjernelse af alle observationer**: Funktionen udløser `ValueError` med
  `Provide at least one mass in grams.` Indsaml eller angiv gyldige observationer
  før du beregner et gennemsnit.
- **Forklaring af begrænsningen**: Du kunne skrive: »Gennemsnittet af disse tre øvelses-
  værdier er cirka 33,3 g. De er opdigtet til denne øvelse, så de fastslår ikke
  gennemsnitsvægten for nogen fuglepopulation.«

## Videnstjek

Hold en pause, og forklar disse idéer uden at se på koden. At kunne give
en forklaring i almindeligt sprog er en nyttig måde at kontrollere, om beregningen giver
mening for dig.

Hvis et svar er uklart, så vend tilbage til det lille eksempel i stedet for at tilføje flere
værktøjer. Du kan sammenligne dine overvejelser med de foreslåede svar nedenfor.

1. Hvorfor bør en tom liste ikke give et gennemsnit på nul?
2. Hvis to målinger har en tendens til at stige sammen, beviser det så, at den ene får
   den anden til at ændre sig?

<details>
<summary>Sammenlign dine overvejelser</summary>

En tom liste indeholder ingen observationer. Nul er en mulig målt værdi,
ikke en erstatning for manglende evidens.

Nej. En sammenhæng kan afspejle andre påvirkninger, hvordan observationerne blev
udvalgt eller tilfældigheder. At fastslå årsagssammenhæng kræver yderligere evidens og
et passende studiedesign.

</details>

## Fejr dine fremskridt, og vælg et næste skridt

Du har en studierute, en gentagelig lektionsrutine og en lille beregning,
som du kan forklare og tilpasse. Hold fast i disse vaner, når datasættene bliver større:
undersøg inputtet, kontrollér operationen, og angiv resultatets begrænsninger.

Fortsæt med den næste lektion i pensum, før du tilføjer endnu en platform.
Aktiviteter i skyen kræver deres egne tilladelser og oprydning, og en vellykket
lokal eller automatiseret kontrol betyder ikke, at alle hostede tjenester er
tilgængelige for din konto.

- **Gå mere i dybden med klassisk maskinlæring**: Fortsæt med
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  hvis du vil have mere øvelse i at vælge og evaluere modeller.
- **Udforsk bredere AI-koncepter**: Brug
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) til at studere
  tilgange ud over dette datavidenskabskursus.
- **Udforsk generativ AI separat**: Brug
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  til systemer, der genererer indhold. Denne valgfrie udvidelse erstatter ikke
  kursets klassiske spor i Azure Machine Learning.

Hvis et trin ikke virker, kan du læse [fejlfindingsvejledningen](TROUBLESHOOTING.md) og
[support](SUPPORT.md), eller spørge i den
[dedikerede Discord-kanal](https://aka.ms/foundry/discord).
Når du beder om hjælp, skal du angive lektionen, kommandoen,
softwareversionerne og fejlmeddelelsen, men fjerne legitimationsoplysninger og personoplysninger.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->