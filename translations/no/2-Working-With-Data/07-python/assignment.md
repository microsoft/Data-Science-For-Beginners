# Oppgave i databehandling med Python

I denne oppgaven skal vi be deg bygge videre på koden vi har begynt å utvikle i utfordringene våre. Oppgaven består av to deler:

## Modellering av spredningen av COVID-19

 - [ ] Plott den rapporterte vekstraten for tilfeller over fire dager i 5–6 land for tilsvarende datoer. Merk den som en tilnærming, ikke et validert estimat av Rₜ
 - [ ] Se hvordan antallet dødsfall og tilfriskninger korrelerer med antallet smittede.
 - [ ] Sammenlign forskjøvne kurver for tilfeller av/dødsfall, og diskuter rapporteringsforsinkelser og avvik. Forklar hvorfor samlede kurver ikke kan fastslå hvor lenge en enkeltperson er syk.
 - [ ] Beregn et deskriptivt forhold mellom rapporterte dødsfall og/rapporterte tilfeller, med eksplisitt håndtering av nullverdier og/manglende verdier. Forklar hvorfor dette ikke er en infeksjonsdødelighetsrate, og hvordan ufullstendig påvisning av tilfeller og oppfølging påvirker den.

## Analyse av COVID-19-artikler

- [ ] Bygg en samforekomstmatrise over ulike legemidler, og se hvilke legemidler som ofte forekommer sammen (det vil si omtales i samme sammendrag). Du kan endre koden for å bygge samforekomstmatriser for legemidler og diagnoser.
- [ ] Visualiser denne matrisen med et varmekart.
- [ ] Som en ekstra utfordring kan du visualisere samforekomsten av legemidler med et [korddiagram](https://en.wikipedia.org/wiki/Chord_diagram). [Dette biblioteket](https://pypi.org/project/chord/) kan hjelpe deg med å tegne et korddiagram.
- [ ] Som en annen ekstra utfordring kan du hente ut doseringer for ulike legemidler (for eksempel **400 mg** i *ta 400 mg klorokin daglig*) ved hjelp av regulære uttrykk, og bygge en dataramme som viser ulike doseringer for ulike legemidler. **Merk**: at du bør ta hensyn til tallverdier som står tekstlig nær legemiddelnavnet.

## Vurderingskriterier

Fremragende | Tilfredsstillende | Trenger forbedring
--- | --- | -- |
Fullfører de fire tidsseriebaserte oppgavene og varmekartet over samforekomst av legemidler/oppgir datagrunnlag og begrensninger, og kontrollerer meningsfulle invarianter | Fullfører minst fire kjerneoppgaver med lesbare plott og omtaler noen begrensninger | Færre enn fire kjerneoppgaver eller medisinske/kausale konklusjoner som ikke støttes av disse dataene |

Ekstra utfordringer er valgfrie og er ikke nødvendige for å få full uttelling. Bruk standardversjonen med syntetiske sammendrag eller en tydelig identifisert, reell CORD-19-utgivelse; ikke presenter syntetiske resultater som biomedisinske funn.

## Referansekontroller

For legemiddel/samforekomst av legemidler: opprett en binær tilstedeværelsesmatrise `present = df[medications].gt(0).to_numpy(dtype=int)` og beregn `present.T @ present`. Resultatet er 11 × 11, symmetrisk og ikke-negativt, og diagonalen tilsvarer antallet sammendrag som omtaler hvert legemiddel. Gjentatte omtaler i ett sammendrag telles bare én gang.

For COVID må hvert aggregat per land/og dato være lik summen av radene for landets provinser. La vinduer med manglende vekstrater forbli manglende når nevnerne er null eller rapporteringskorreksjoner er negative. Oppgi de faktiske datoene for øyeblikksbildet, og skill mellom historiske rapporterte tall og dagens situasjon. En god forklaring av usikkerhet er viktigere enn en visuelt jevn kurve.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->