# Planlæg og evaluer et low-code-eksperiment med klassifikation

## Instruktioner

Brug lektionsdatasættet, eller foreslå et licenseret, ikke-privat tabeldatasæt.
Beskriv målet, forudsigelsestidspunktet, kilden/licensen, kolonnetyperne og risikoen for datalækage
. Klargør separate trænings- og endelige testdata, og begrund en evaluerings-
metrik og en enkel baseline.

Konfigurer (eller dokumentér, hvis du ikke har adgang,) et afgrænset AutoML-job i Azure ML Studio:
versionsstyrede data, minimum på nul,/maksimum på én træningsnode, ét samtidigt forsøg og
eksplicitte tids-/og forsøgsgrænser. Livekørsel kræver et godkendt arbejdsområde, roller,
kvote og budget. Registrér kun faktiske data-,/model-,/miljø-,/og job-id'er samt målinger
hvis du kørte det; ellers markeres disse trin som **blokeret**.

Administreret HTTPS-udrulning er valgfri og budgetteres separat. Hvis den udføres,
kontrollér svarformatet for en autentificeret forespørgsel/og håndteringen af fejlformede input, evaluer
det endelige holdout-datasæt uden at justere modellen igen, og kontrollér, at afgrænset oprydning er udført. Forklar, hvorfor
modellen ikke er et klinisk værktøj. Påstå ikke, at en bestemt algoritme eller etiket er
garanteret.

## Bedømmelseskriterier

| Kriterium | Fremragende | Tilstrækkelig | Kræver forbedring |
| --- | --- | --- | --- |
| Datakontrakt | Angiver licens,/kilde, kontrollerer skema og versioner, forklarer forudsigelsestidspunkt og udelukket datalækage. | Definerer målet og kontrollerer de fleste kolonner. | Mangler dokumentation for dataoprindelse eller indeholder fremtidig/måldatalækage. |
| Eksperiment | Reproducerbare, afgrænsede indstillinger, begrundet validering af/holdout-datasæt og baseline; registrerer dokumentation fra livekørsel eller eksplicitte blokeringer. | Beskriver kerneindstillingerne, men overser nogle begrænsninger eller mangler dokumentation. | Bruger ukontrollerede standardindstillinger eller finder på, at kørslen lykkedes. |
| Fortolkning | Forklarer metrik, ubalance, usikkerhed og ikke-kausale forklaringer. | Rapporterer resultater med én begrænsning. | Behandler en vinder på et leaderboard som bevis på sikkerhed i den virkelige verden. |
| Drift | Valgfri modelservering er godkendt; afgrænset oprydning og resterende omkostninger registreres eller planlægges ærligt uden at være udført. | Omfatter oprydning, men overser nogle ressourcer. | Efterlader kørende ressourcer uden at gøre rede for dem eller foreslår bred sletning. |

## Valgfri videre læring

Læs Microsofts [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
for at sammenligne indholdsgenerering med forudsigelse af et tabelbaseret klassifikationsmål.
Dette separate emne bedømmes ikke her og kræver ingen yderligere udrulning;
hold denne opgave inden for klassisk Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->