# Evaluering av data fra et skjema

En klient har testet et [enkelt skjema](../../../../2-Working-With-Data/08-data-preparation/index.html) for å samle inn grunnleggende data om kundebasen sin. De har tatt med funnene sine til deg for å validere dataene de har samlet inn. Du kan åpne `index.html` siden i nettleseren for å ta en titt på skjemaet.

Du har fått et [datasett med CSV-poster](../../../../data/form.csv) som inneholder oppføringer fra skjemaet samt noen grunnleggende visualiseringer. Klienten påpekte at noen av visualiseringene ser feil ut, men er usikker på hvordan de kan løses. Du kan utforske det i [oppgavenotatboken](assignment.ipynb).

## Instruksjoner

Bruk teknikkene i denne leksjonen til å komme med anbefalinger om skjemaet, slik at det samler inn nøyaktig og konsistent informasjon. 

## Vurderingskriterier

Fremragende | Tilfredsstillende | Trenger forbedring
--- | --- | -- |
Identifiserer inkonsistente delstater/måneder og problemer med skjemavalidering, foreslår tilgjengelige løsninger, bevarer råverdier og forklarer manglende/tvetydige oppføringer | Finner minst to problemer og foreslår plausible løsninger, men mangler dokumentasjon eller håndtering av tvetydigheter | Behandler hver ulik skrivemåte som en ny kategori eller sletter i det stille/gjettede verdier |

## Referansetilnærming

HTML-en er et **bevisst mangelfullt eksempel**, ikke et produksjonsskjema som skal tas i bruk. Kjør oppgavenotatboken fra denne katalogen med rotmiljøet for Python; den laster inn 10 rader og 3 kolonner fra `data/form.csv`.

Undersøk unike `state` og `birth_month` verdier før rengjøring. Tilordne bekreftede forkortelser og fulle delstatsnavn til én kanonisk verdi, normaliser mellomrom/og store og små bokstaver, og valider måneder mot en kjent liste. Bevar råkolonnene, merk uavklarte verdier, og sammenlign antall før/og etter; kategoritotalene pluss manglende oppføringer må fortsatt utgjøre alle ti radene. Ikke finn på en persons delstat eller fødselsmåned.

Anbefal tydelige feltetiketter, klare formater, egnede valgkontroller, tastaturtilgang og nyttige feilmeldinger. Nettleservalidering gir bedre tilbakemelding, men må gjentas på serveren i en faktisk applikasjon. Samle bare inn informasjon som trengs til et angitt formål. Lever inn tilordningen din, de reviderte diagrammene og tre begrunnede anbefalinger for skjemaet; ikke lever inn reelle kundedata.

## Referanse for utfordringen i hovednotatboken

For den separate, avsluttende TODO-oppgaven i `notebook.ipynb`, bør rad 13 beholde `customer_id=13` og `purchase_amount=150.00`, normaliser navnet til `Diana Prince`, tilordne `U.S.A.` til `USA`, og merk alder 250 som manglende i påvente av avklaring. Legg den til med `pd.concat` og merk begge treffene på det normaliserte navnet for gjennomgang; ikke forkast det nye kjøpet eller anta at de to postene gjelder samme person. Et fullstendig svar forklarer hver transformasjon og beholder alle 13 ID-er.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->