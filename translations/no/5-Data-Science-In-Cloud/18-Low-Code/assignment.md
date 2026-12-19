# Planlegg og evaluer et lavkodeeksperiment for klassifisering

## Instruksjoner

Bruk datasettet fra leksjonen, eller foreslå et lisensiert, ikke-privat tabellbasert datasett.
Beskriv målet, prediksjonstidspunktet, kilden/lisensen, kolonnetypene og risikoen for datalekkasje
risikoer. Klargjør separate trenings- og sluttestdata, og begrunn en evaluerings
metrik og en enkel grunnlinje.

Konfigurer (eller dokumenter, hvis du ikke har tilgang,) en avgrenset AutoML-jobb i Azure ML Studio:
versjonerte data, null som minimumsverdi/og én treningsnode som maksimum, én samtidig prøvekjøring og
eksplisitte tids-/og prøvekjøringsgrenser. Aktiv kjøring krever godkjent arbeidsområde, roller, kvote og budsjett. Registrer faktiske data-
data-,/modell-,/miljø-,/jobb-ID-er og måltall bare
hvis du kjørte jobben; hvis ikke, merk disse trinnene som **blokkert**.

Administrert HTTPS-distribusjon er valgfritt og har et separat budsjett. Hvis du gjennomfører det,
kontrollerer du autentisert forespørsel/og svarformat samt håndtering av feilformaterte inndata, evaluerer
det endelige holdout-datasettet uten å justere på nytt, og bekrefter avgrenset opprydding. Forklar hvorfor
modellen ikke er et klinisk verktøy. Ikke påstå at en bestemt algoritme eller etikett er
garantert.

## Vurderingskriterier

| Kriterium | Fremragende | Tilfredsstillende | Trenger forbedring |
| --- | --- | --- | --- |
| Datakontrakt | Oppgir lisensen/og kilden, kontrollerer skjema og versjoner, forklarer prediksjonstidspunktet og utelatt datalekkasje. | Definerer målet og kontrollerer de fleste kolonnene. | Mangler proveniens eller inneholder framtidig/mållekkasje. |
| Eksperiment | Reproduserbare, avgrensede innstillinger, begrunnet validering,/holdout og grunnlinje; registrerer faktiske bevis eller uttrykkelige hindringer. | Beskriver kjerneinnstillingene, men mangler noen begrensninger eller bevis. | Bruker ukontrollerte standardinnstillinger eller finner på at kjøringen var vellykket. |
| Tolkning | Forklarer metrikk, ubalanse, usikkerhet og ikke-kausale forklaringer. | Rapporterer resultater med én begrensning. | Behandler en vinner på resultatlisten som bevis på sikkerhet i den virkelige verden. |
| Drift | Valgfri servering er godkjent; avgrenset opprydding og gjenværende kostnader registreres, eller planlegges ærlig uten å bli utført. | Inkluderer opprydding, men overser noen ressurser. | Lar kjørende ressurser være uten regnskap eller foreslår omfattende sletting. |

## Valgfri videre læring

Les Microsofts [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
for å sammenligne innholdsgenerering med prediksjon av et tabellbasert klassifiseringsmål.
Dette separate emnet vurderes ikke her og krever ingen ekstra distribusjon;
hold denne oppgaven til klassisk Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->