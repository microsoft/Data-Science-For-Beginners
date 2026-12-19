# Opgave i databehandling med Python

I denne opgave beder vi dig bygge videre på den kode, vi er begyndt at udvikle i vores udfordringer. Opgaven består af to dele:

## Modellering af COVID-19-spredning

 - [ ] Plot vækstforholdet for rapporterede tilfælde over fire dage i notesbogen for 5-6 lande på sammenfaldende datoer; angiv, at det er en proxy og ikke et valideret Rₜ-estimat
 - [ ] Se, hvordan antallet af dødsfald og helbredelser korrelerer med antallet af smittede.
 - [ ] Sammenlign forskudte kurver for tilfælde/og dødsfald, og diskutér forsinkelser og anomalier i rapporteringen. Forklar, hvorfor aggregerede kurver ikke kan fastslå varigheden af en enkelt persons sygdom.
 - [ ] Beregn et deskriptivt forhold mellem indberettede dødsfald/indberettede tilfælde med eksplicit håndtering af nul/og manglende værdier. Forklar, hvorfor det ikke er en infektionsfatalitetsrate, og hvordan ufuldstændig registrering af tilfælde og opfølgning påvirker det.

## Analyse af COVID-19-artikler

- [ ] Lav en samforekomstmatrix for forskellige lægemidler, og se, hvilke lægemidler der ofte optræder sammen (dvs. nævnes i samme abstract). Du kan ændre koden, der opbygger samforekomstmatricen for lægemidler og diagnoser.
- [ ] Visualisér denne matrix med et heatmap.
- [ ] Som et ekstra mål kan du visualisere lægemidlernes samforekomst ved hjælp af et [korddiagram](https://en.wikipedia.org/wiki/Chord_diagram). [Dette bibliotek](https://pypi.org/project/chord/) kan hjælpe dig med at tegne et korddiagram.
- [ ] Som endnu et ekstra mål kan du udtrække doseringer for forskellige lægemidler (såsom **400 mg** i *tag 400 mg klorokin dagligt*) ved hjælp af regulære udtryk og opbygge en dataframe, der viser forskellige doseringer for forskellige lægemidler. **Bemærk**: at tage højde for numeriske værdier, der står tæt på lægemidlets navn i teksten.

## Bedømmelseskriterier

Fremragende | Tilstrækkeligt | Kræver forbedring
--- | --- | -- |
Gennemfører de fire tidsserierelaterede opgaver og samforekomsten af lægemidler/heatmap, oplyser datakilder og begrænsninger og kontrollerer meningsfulde invarianter | Gennemfører mindst fire kerneopgaver med læsbare plot og omtaler nogle begrænsninger | Færre end fire kerneopgaver eller medicinske/årsagskonklusioner, der ikke understøttes af disse data |

De ekstra mål er valgfrie og er ikke nødvendige for at få fuld pointscore. Arbejd med de syntetiske abstracts, der er valgt som standard, eller med en tydeligt identificeret, reel CORD-19-udgivelse; fremstil aldrig syntetiske resultater som biomedicinske fund.

## Referencekontroller

For lægemidler/samforekomst skal du danne en binær tilstedeværelsesmatrix `present = df[medications].gt(0).to_numpy(dtype=int)` og beregne `present.T @ present`. Resultatet er 11 × 11, symmetrisk og ikke-negativt, og diagonalen svarer til antallet af abstracts, der nævner hvert lægemiddel. Gentagne omtaler i ét abstract tælles kun én gang.

For COVID-19 skal hvert land/og datoaggregat svare til summen af dets provinsrækker. Lad vækstforholdsvinduer med manglende data forblive manglende, når nævnerne er nul, eller når rapporteringskorrektioner er negative. Angiv de faktiske snapshotdatoer, og skeln mellem historiske, rapporterede tal og de aktuelle forhold. En god forklaring af usikkerheden er vigtigere end en visuelt jævn kurve.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->