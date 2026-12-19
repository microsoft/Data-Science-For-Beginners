# Brusens overskudd

## Instruksjoner

Dette [regnearket til Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) mangler noen beregninger. Først åpner du en egen kopi i Excel eller LibreOffice Calc. Enkel subtraksjon og `AVERAGE` støttes i begge, selv om formateringen kan variere. Hold makroer deaktivert; denne øvelsen trenger ingen.

Oppgaven din er å:

1. Beregne bruttofortjenesten for regnskapsårene 2015, 2016, 2017 og 2018
    - Bruttofortjeneste = driftsinntekter netto − varekostnad
1. Beregne gjennomsnittet av all bruttofortjenesten. Prøv å bruke en funksjon.
    - Gjennomsnitt = summen av bruttofortjenestene delt på antall regnskapsår (10)
    - Dokumentasjon av [AVERAGE-funksjonen](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Datakilde: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Vurderingskriterier

Fremragende | Tilfredsstillende | Trenger forbedring
--- | --- | -- |
Alle de fire manglende bruttofortjenestene beregnes med formler, gjennomsnittet for ti år viser til ti numeriske verdier, og ett resultat kontrolleres uavhengig | Bruttofortjenestene og gjennomsnittet er riktige, men formler eller en uavhengig kontroll mangler | År mangler, subtraksjonen er feil, eller gjennomsnittet beregnes over feil område |

## Fremgangsmåte

For hver kolonne for regnskapsår skriver du inn `=<revenue cell>-<cost cell>` i raden for bruttofortjeneste, og fyller deretter formelen bortover for de fire manglende årene. Bruk `=AVERAGE(<ten gross-profit cells>)` for sammendraget, og kontroller at området inneholder ti tall, ikke etiketter eller tomme celler. Velg en utfylt celle for å kontrollere at referansene peker på **samme år**. `SUM` av disse ti bruttofortjenestene delt på 10 skal stemme med `AVERAGE`.

I den medfølgende arbeidsboken skriver du inn `=I4-I5` i `I6` og fyller ut til `L6`. Forventet bruttofortjeneste (millioner USD) er **26,812**, **25,398**, **22,155**, og **20,086**. I `C8`, `=AVERAGE(C6:L6)` gir **25 061,2 millioner USD**. Kontroller `=SUM(C6:L6)/10` uavhengig. Disse verdiene gjelder regnskapsårene 2009–2018, ikke selskapets nåværende økonomi.

Lagre en egen fullført arbeidsbok og lever de fire bruttofortjenestene, gjennomsnittet for ti år, formelreferansene og et skjermbilde eller en tilgjengelig tekste eksport. At ZIP-arkivet åpnes uten problemer, er ingen bekreftelse på at formlene er beregnet på nytt.

Kjør `python 2-Working-With-Data/tests/validate_spreadsheets.py` fra rotmappen i depotet med LibreOffice Calc og Poppler (`pdftotext` og `pdftoppm`) installert for å utføre gjentakbare kontroller for vedlikeholdere. Den fullfører og beregner på nytt midlertidige kopier, endrer én inntektsverdi for å kontrollere at avhengige resultater oppdateres, og verifiserer leksjon 16s diagrameksempel separat. Rapporter og gjengitte artefakter lagres under `2-Working-With-Data/tests/artifacts/spreadsheets-*`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->