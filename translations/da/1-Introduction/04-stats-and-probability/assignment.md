# Lille diabetesundersøgelse

I denne opgave arbejder vi med et lille datasæt over diabetespatienter hentet fra [her](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instruktioner

* Åbn [opgavenotebooken](assignment.ipynb) i et Jupyter-notebookmiljø
* Fuldfør alle opgaverne i notebooken, nemlig:
   * [ ] Beregn middelværdier og varians for alle værdier
   * [ ] Lav boksplot for BMI, BP og Y fordelt efter den registrerede SEX-kategori; udled ikke kønsidentitet ud fra denne kode
   * [ ] Hvordan er fordelingen af variablerne Age, Sex, BMI og Y?
   * [ ] Test korrelationen mellem forskellige variabler og sygdomsprogression (Y)
   * [ ] Brug en tosidet Welch-test til at sammenligne gennemsnittet af Y på tværs af de to registrerede SEX-kategorier; rapportér teststørrelsen, p-værdien og begrænsningerne

Kør fra denne lektionsmappe ved hjælp af rodens Python-miljø. Det medfølgende datasæt har **442 rækker og 11 kolonner**. Y er et kvantitativt mål for sygdomsprogression efter ét år. SEX er kategorisk, selvom den er kodet numerisk, så dens aritmetiske gennemsnit er ikke en meningsfuld fysisk størrelse. S5 er logaritmen af serumtriglycerider, og S6 er blodsukker.

## Referenceudfald

Den [løsningsnotebook](solution/assignment.ipynb) køres fra dens `solution` mappe. BMI og S5 har de største positive korrelationer med Y blandt variablerne. Welch-testen giver cirka `p = 0.3674`: ved en på forhånd valgt tærskel på 0,05 er dette ikke tilstrækkelig evidens for forskellige gennemsnit af Y, men det er ikke et bevis på ens gennemsnit eller evidens for årsagssammenhæng. Histogrammer alene beviser ikke, at data følger en bestemt fordelingsfamilie. Denne historiske observationsøvelse er ikke medicinsk rådgivning.
   
## Bedømmelseskriterier

Fremragende | Tilstrækkelig | Skal forbedres
--- | --- | -- |
Alle påkrævede opgaver er fuldført, illustreret grafisk og forklaret | De fleste opgaver er fuldført, men forklaringer eller pointer fra grafer og/eller beregnede værdier mangler | Kun grundlæggende opgaver såsom beregning af middelværdi/varians og grundlæggende diagrammer er fuldført; der drages ingen konklusioner ud fra dataene

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->