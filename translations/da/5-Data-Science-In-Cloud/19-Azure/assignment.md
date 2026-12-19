# Et reproducerbart Azure ML SDK v2-eksperiment

## Instruktioner

Brug lektionens data om hjertesvigt, eller foreslå et andet licenseret tabelbaseret
klassifikationsdatasæt med et eksplicit mål og forudsigelsestidspunkt. Brug ikke
private patientjournaler. Udarbejd en dataordbog, kilde/licens/kontrolsum,
trænings/testsæt og en begrundelse for at udelukke datalækage.

Kør de lokale skema/og payloadtests, og opret et AutoML-job med SDK v2 med
eksplicitte dataversioner, valideringsmetrik og begrænsede indstillinger for beregnings/tid.
Forklar, hvordan du ville sammenligne med en enkel baseline. Hold det endelige testsæt
ude af modeludvælgelsen.

Kun med godkendt arbejdsområde, tilladelser, kvote og budget skal du køre træningen og
registrere den valgte model. Registrer kilde/split-hashes, dataversion, overordnet
og underordnede job-id'er, fastlagt miljøversion, metrik og modelversion.
Valgfri administreret HTTPS-implementering kræver separat budgetgodkendelse, gyldige
anmodnings/og svarvalideringer samt dokumentation for afgrænset oprydning. Forklar modellens begrænsninger;
påstå ikke, at det er et klinisk forudsigelsessystem eller garanterede etiketter.

Uden adgang skal du indsende de lokale beviser og markere hvert live-trin som **blokeret**.
En ærlig offline-aflevering kan opfylde læringsrubrikken; den er ikke cloud
godkendelse. Sammenlign dit arbejde med [referencen](solution/notebook.ipynb).

## Bedømmelseskriterier

| Kriterium | Fremragende | Tilstrækkelig | Kræver forbedring |
| --- | --- | --- | --- |
| Data/evalueringsdesign | Angiver licens og kontrolsum; begrunder funktioner, forudsigelsestidspunkt, split, metrik og baseline. | Definerer mål og split med nogle begrænsninger. | Lækker målet/fremtidig information eller mangler proveniens. |
| SDK/reproducerbarhed | Bruger SDK v2, eksplicitte versioner og beståede offline-skema/API-tjek; registrerer live-lineage eller tydeligt blokerede trin. | Opretter et gyldigt job og registrerer de fleste input. | Bruger forældede API'er eller hævder, at ikke-udførte trin bestod. |
| Fortolkning | Forklarer usikkerhed, klasseubalance og brug af holdout uden garanterede resultater. | Rapporterer resultater med en begrænsning. | Behandler rangeringsmetrikker som klinisk validitet eller årsagssammenhæng. |
| Omkostninger/drift | Bruger nul-minutters træning, begrænset søgning, valgfri modelservering og dokumentation for afgrænset oprydning (eller en eksplicit plan for oprydning, der ikke er udført). | Beskriver beregning og oprydning, men overser resterende omkostninger. | Efterlader betalte ressourcer uden regnskab eller foreslår bred sletning. |

## Valgfri videre læring

Microsofts [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
tilbyder en separat vej til at bygge applikationer. Som en ikke-bedømt læseøvelse
kan du sammenligne dets evalueringsspørgsmål med metrikkerne for denne klassifikationsopgave og
det tilbageholdte testsæt. Erstat ikke Azure ML SDK v2-arbejdsgangen, og implementer ikke
yderligere ressourcer til denne sammenligning.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->