# Evaluering af data fra en formular

En klient har testet en [lille formular](../../../../2-Working-With-Data/08-data-preparation/index.html) for at indsamle nogle grundlæggende oplysninger om sin kundebase. Vedkommende har bragt sine resultater til dig, så du kan validere de indsamlede data. Du kan åbne `index.html` siden i browseren for at se på formularen.

Du har fået stillet et [datasæt med CSV-poster](../../../../data/form.csv) der indeholder poster fra formularen samt nogle grundlæggende visualiseringer. Klienten har påpeget, at nogle af visualiseringerne ser forkerte ud, men er usikker på, hvordan de skal rettes. Du kan udforske det i [opgave-notesbogen](assignment.ipynb).

## Instruktioner

Brug teknikkerne i denne lektion til at komme med anbefalinger til formularen, så den indsamler nøjagtige og ensartede oplysninger. 

## Bedømmelseskriterier

Fremragende | Tilstrækkeligt | Kræver forbedring
--- | --- | -- |
Finder inkonsistente delstater/måneder og problemer med formularvalidering, foreslår tilgængelige løsninger, bevarer rå værdier og forklarer manglende/tvetydige poster | Finder mindst to problemer og foreslår plausible løsninger, men mangler dokumentation eller håndtering af tvetydighed | Behandler hver særskilt stavemåde som en ny kategori eller sletter stiltiende/gættede værdier |

## Referencefremgangsmåde

HTML-koden er et **bevidst fejlbehæftet eksempel**, ikke en formular til produktionsbrug. Kør opgave-notesbogen fra denne mappe med rodens Python-miljø; den indlæser 10 rækker og 3 kolonner fra `data/form.csv`.

Undersøg unikke `state` og `birth_month` værdier før rensning. Tilknyt verificerede forkortelser og fulde delstatsnavne til én kanonisk værdi, normalisér mellemrum og store og små bogstaver, og validér måneder mod en kendt liste. Bevar de rå kolonner, markér uafklarede værdier, og sammenlign antal før/og efter; kategorisummer plus manglende poster skal stadig udgøre alle ti rækker. Opfind ikke en persons delstat eller fødselsmåned./Anbefal tydelige feltetiketter, klare formater, passende rullemenuer, tastaturadgang og nyttige fejlmeddelelser. Validering i browseren forbedrer feedbacken, men skal gentages på serveren i en rigtig applikation. Indsaml kun oplysninger, der er nødvendige til et angivet formål. Indsend din tilknytning, dine reviderede diagrammer og tre velbegrundede anbefalinger til formularen; indsend ikke rigtige kundedata.

Reference til udfordringen i hovednotesbogen

## For den separate afsluttende TODO i

, skal række 13 beholde `notebook.ipynb`og `customer_id=13` , normalisér navnet til `purchase_amount=150.00`, tilknyt `Diana Prince`til `U.S.A.` , og markér alder 250 som manglende, indtil det er afklaret. Tilføj den med `USA`og markér begge match på det normaliserede navn til gennemgang; kassér ikke det nye køb, og antag ikke, at de to poster vedrører samme person. Et fuldstændigt svar forklarer hver transformation og bevarer alle 13 ID'er. `pd.concat` og markér begge match på det normaliserede navn til gennemgang; kassér ikke det nye køb, og antag ikke, at de to poster vedrører samme person. Et fuldstændigt svar forklarer hver transformation og bevarer alle 13 ID'er.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->