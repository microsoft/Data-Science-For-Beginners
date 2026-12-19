# Et reproduserbart Azure ML SDK v2-eksperiment

## Instruksjoner

Bruk dataene om hjertesvikt fra leksjonen, eller foreslå et annet lisensiert tabellbasert
klassifikasjonsdatasett med et eksplisitt mål og prediksjonstidspunkt. Ikke bruk
private pasientjournaler. Utarbeid en dataordbok, kilde/lisens/kontrollsum,
trenings/testdeling og en begrunnelse for å utelukke lekkasje.

Kjør de lokale skjema-/og nyttelasttestene, og konstruer en AutoML-jobb med SDK v2 og
eksplisitte dataversjoner, valideringsmetrikk og begrensede beregnings-/tidsinnstillinger.
Forklar hvordan du ville sammenlignet med en enkel grunnlinjemodell. Hold det endelige testsettet
utenfor modellutvalget.

Kjør trening og registrer den valgte modellen bare med godkjent arbeidsområde, tillatelser, kvote og budsjett. Registrer kilde-
delingshashene, dataversjon, overordnede/og underordnede jobb-ID-er, løst miljøversjon, metrikk og modellversjon.
En valgfri administrert HTTPS-distribusjon krever separat budsjettgodkjenning, gyldige
forespørsels-
og svarskontroller samt dokumentasjon på avgrenset opprydding. Forklar modellens begrensninger;/ikke påstå at dette er et klinisk prediksjonssystem eller at etiketter er garantert.
Uten tilgang leverer du den lokale dokumentasjonen og markerer hvert trinn som krever aktiv kjøring som

blokkert **En ærlig offline-innlevering kan oppfylle læringsrubrikken; den er ikke en skybasert**.
godkjenning. Sammenlign arbeidet ditt med
referansen [Vurderingsrubrikk](solution/notebook.ipynb).

## Kriterium

| Fremragende | Tilfredsstillende | Trenger forbedring | Data |
| --- | --- | --- | --- |
| evalueringsdesign/Oppgir lisens og kontrollsum; begrunner egenskaper, prediksjonstidspunkt, datasplitt, metrikk og grunnlinjemodell. | Definerer mål og datasplitt, med enkelte begrensninger. | Lekker målvariabelen | eller fremtidig informasjon, eller mangler kildeinformasjon./SDK |
| reproduserbarhet/Bruker SDK v2, eksplisitte versjoner og beståtte offline-kontroller av skjema | og API; registrerer aktiv kjøringslinje eller markerer tydelig trinn som er blokkert./Bygger en gyldig jobb og registrerer de fleste inndataene. | Bruker foreldede API-er eller hevder at trinn som ikke er kjørt, er bestått. | Tolkning |
| Forklarer usikkerhet, klasseubalanse og bruk av holdout-data uten å garantere resultater. | Rapporterer resultater med en begrensning. | Behandler rangeringsmetrikker som klinisk validitet eller årsakssammenheng. | Kostnads |
| drift/Bruker trening uten kostnader, begrenset søk, valgfri modellservering og dokumentert avgrenset opprydding | eller en uttrykkelig plan for opprydding som ikke er utført (Beskriver beregning og opprydding, men overser gjenværende kostnader.). | Lar betalte ressurser stå uten å redegjøre for dem, eller foreslår omfattende sletting. | Valgfri videre læring |

## Microsofts

Generativ KI for nybegynnere [tilbyr en separat vei for å bygge applikasjoner. Som en leseøvelse uten vurdering kan du](https://github.com/microsoft/generative-ai-for-beginners)
sammenligne evalueringsspørsmålene der med metrikkene i denne klassifikasjonsoppgaven og
det reserverte testsettet. Ikke erstatt arbeidsflyten med Azure ML SDK v2 eller distribuer
flere ressurser for denne sammenligningen.
Ytterligere ressurser for denne sammenligningen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->