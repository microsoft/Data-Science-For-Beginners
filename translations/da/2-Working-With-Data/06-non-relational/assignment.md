# Sodavandsoverskud

## Instruktioner

Det [Coca Cola Co-regneark](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) mangler nogle beregninger. Åbn først en separat kopi i Excel eller LibreOffice Calc. Grundlæggende subtraktion og `AVERAGE` understøttes i begge programmer, selvom formateringen kan variere. Lad makroer være deaktiveret; denne øvelse kræver ingen.

Din opgave er at:

1. Beregne bruttofortjenesten for FY '15, '16, '17 og '18
    - Bruttofortjeneste = nettoomsætning fra drift - vareforbrug
1. Beregne gennemsnittet af alle bruttofortjenesterne. Prøv at gøre det med en funktion.
    - Gennemsnit = summen af bruttofortjenesterne divideret med antallet af regnskabsår (10)
    - Dokumentation for funktionen [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Datakilde: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Bedømmelseskriterier

Fremragende | Tilstrækkeligt | Skal forbedres
--- | --- | -- |
Alle fire manglende bruttofortjenester beregnes med formler, gennemsnittet for ti år refererer til ti numeriske bruttofortjenester, og ét resultat kontrolleres uafhængigt | Korrekte bruttofortjenester og gennemsnit, men formler eller en uafhængig kontrol mangler | Manglende år, forkert subtraktion eller gennemsnit beregnet over et forkert område |

## Fremgangsmåde

For hver kolonne for regnskabsåret skal du indtaste `=<revenue cell>-<cost cell>` i rækken for bruttofortjeneste og derefter udfylde på tværs af de fire manglende år. Brug `=AVERAGE(<ten gross-profit cells>)` til opsummeringen, og kontrollér, at området indeholder ti tal og ikke etiketter eller tomme celler. Vælg en udfyldt celle for at kontrollere, at referencerne peger på **samme år**. `SUM` Summen af de ti bruttofortjenester divideret med 10 bør svare til `AVERAGE`.

I den medfølgende projektmappe skal du indtaste `=I4-I5` i `I6` og udfylde frem til `L6`. Forventede bruttofortjenester (millioner USD) er **26,812**, **25,398**, **22,155**, og **20,086**. I `C8`, `=AVERAGE(C6:L6)` giver **25,061.2 millioner USD**. Kontrollér `=SUM(C6:L6)/10` uafhængigt. Disse værdier gælder FY 2009–2018 og afspejler ikke virksomhedens aktuelle økonomi.

Gem en separat udfyldt projektmappe, og indsend de fire bruttofortjenester, gennemsnittet for ti år, formelreferencerne og et skærmbillede eller en tilgængelig tekstepport. At ZIP-beholderen åbnes korrekt, bekræfter ikke, at formlerne er genberegnet.

Kør for at udføre gentagelige kontroller for vedligeholdere `python 2-Working-With-Data/tests/validate_spreadsheets.py` fra rodmappen i arkivet med LibreOffice Calc og Poppler (`pdftotext` samt `pdftoppm`) installeret. Det færdiggør og genberegner midlertidige kopier, ændrer én omsætningsværdi for at kontrollere, at afhængige resultater opdateres, og verificerer eksemplet med diagrammet i lektion 16 separat. Rapporter og gengivne artefakter gemmes under `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Denne hovedløse Calc-kontrol hævder ikke at være kompatibel med Excels brugergrænseflade og udfylder ikke den oprindelige projektmappe, som eleven arbejder med.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->