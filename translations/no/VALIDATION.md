# Validering av det engelske kurset

Kurset inneholder kjørbare referanseeksempler, bevisst ufullstendige student
oppgaver og aktiviteter som krever en nettleser, et regneark, R eller en Azure-konto.
Disse krever ulike kontroller. En vellykket Python-import eller JavaScript-bygging beviser
ikke at hver leksjon fungerer.

Følg [INSTALLATION.md](INSTALLATION.md) først. Bruk et isolert Python-miljø
og den innsjekkede avhengighetsprofilen. Den lokale profilen er separat fra
[Azure Machine Learning SDK-profilen](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Skydelen er fortsatt klassisk tabulær maskinlæring i Azure ML Studio
og SDK v2, ikke en migrering til en annen AI-plattform.

## Avgrensning til engelsk

`scripts/english-manifest.json` identifiserer den engelske leksjonen og leverings
kildene. `scripts/python-assets.json` klassifiserer notatbøker etter rolle og kjø
ringskrav. Ta med den forfattede engelske quizkatalogen under
`quiz-app/src/assets/translations/en`; utelat alle ikke-engelske kataloger,
rotens/nestede oversettelsestre og `translated_images`.
Genererte `artifacts` kataloger utelates slik at lokalt valideringsresultat
ikke telles som pensumkilde.

Ikke fyll ut studentenes TODO-er bare for å få en vellykket kjøring. Ikke reparer det
bevisst feilaktige HTML-skjemaet i forberedelsesoppgaven som om det var
referanseløsningen. Ikke endre genererte oversettelsesseksjoner i rotfiler.
Oppdater inventaret og akseptkontrollene når du legger til en engelsk ressurs.

## Lokale Python-eksempler

Fra rotkatalogen til repositoriet:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Eksempelfiltestene starter skript fra rotkatalogen til repositoriet, sin egen katalog
og en uvedkommende katalog; de kontrollerer meningsfulle resultater og seks faktiske PNG-
filer. De dekker også omdirigert Windows-utdata og fuglearbeidsflytens
interaktive/og ikke-interaktive moduser. Genererte filer lagres i en midlertidig katalog.

Den låste profilen ble løst på Windows/Python 3.13; Windows-avhengigheter
er merket tilsvarende. CI installerer den i ferske Linux- og Windows-miljøer
for det nøyaktige undervisningsgrunnlaget CPython 3.13.5 og gjeldende 3.12/og 3.13-vedlikeholds
utgaver. Det eldre grunnlaget er ingen anbefaling om sikkerhetsoppdateringer; se
[INSTALLATION.md](INSTALLATION.md). Registrer den faktiske tolkeversjonen og
resultatet for hver jobb i stedet for å utlede kompatibilitet fra en annen lokal kjøring.
`requirements.in` dokumenterer direkte avhengighetsintervaller; vedlikeholdere bør løse avhengigheter
og teste endringer bevisst i stedet for å fjerne låsingen for hele miljøet for å rette
én pakke. Denne undervisningsprofilen låser pandas 2.3. En separat Linux-/kompatibilitetsjobb for CPython 3.13.5
oppgraderer bare pandas til den gjeldende 3.x-utgaven og kjører de samme kontrollene
uten å endre undervisningslåsfilen. Rapporter jobbens faktiske
pandas-versjon og resultat separat.

## Notatbøker i fersk kjerne

Valider først strukturen og rapporter rollen til hver ressurs:

```console
python scripts/validate_notebooks.py
```

Kjør de gjennomgåtte lokale Python-referansenotatbøkene:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Bruk `--only <path-fragment>` for en målrettet ny kjøring. Kjøreprogrammet bruker denne tolkerens
kjerne, ikke en vilkårlig Jupyter-kjerne installert av brukeren. Det kopierer tilhørende
ressurser til en midlertidig katalog, kjører fra hver notatboks angitte plassering,
begrenser kjøretiden for celler og skriver kjørte notatbøker pluss `notebook-results.json`
utenfor arbeidskopien. Det skriver aldri kjøringsutdata inn i leksjonskildene.

Uventede feil fører til at kjøringen mislykkes. Det bevisste
undervisningsunntaket i dataklargjøringsleksjonen identifiseres etter celle og unntakstype; det gir ikke tillatelse
til å godta alle feil. Installasjons/skallceller avvises i den lokale kjørings
banen. Installer avhengighetene før du kjører analysen.

Rapporter **bestått**, **mislykket**, **blokkert**, **bevisst oppgave**, eller
**bestått strukturell kontroll** nøyaktig. En bestått strukturell kontroll er ikke bevis på kjøring.
Oppføringer for sky- og R-notatbøker forblir blokkert i Python-kjøreprogrammet til deres
separate kontrollporter er gjennomført. `--require-all` returnerer feil hvis en referanse
oppføring fortsatt er blokkert; den vanlige lokale kommandoen tester bevisst bare sitt
deklarerte lokale omfang.

## Diagrammer, R, databaser og oppgaver

Etter at du har kjørt en diagramnotatbok, kontroller diagrammene i tillegg til avslutningsstatusen:
enheter, etiketter, aggregering, forklaringer, advarsler om små grupper og konklusjoner må
samsvare med dataene. Et bilde som ikke er tomt, er ikke i seg selv bevis på at diagrammet er riktig.

Følg [den engelske R-veiledningen](3-Data-Visualization/R/README.md) i et ekte R-
miljø. Python-resultater og historiske bilder validerer ikke R-kode. Kjør
eksempler uten installasjon med `Rscript --vanilla`, og kontroller deretter de genererte diagrammene.

Valider SQL-eksempler mot ferske lokale testdata og den medfølgende flyplass-
databasen, inkludert forventede antall sammenføyninger. Regnearkoppgaver krever et ekte
regnearkprogram eller en kompatibel beregningsmotor; ZIP-integritet beviser ikke at
formler eller diagrammer er riktige. Ikke aktiver makroer i arbeidsboken bare
for å undersøke en formelleksjon. Følg vurderingskriteriene for hver oppgave ved
åpen analyse, i stedet for å kreve identiske konklusjoner fra deltakerne.

### Ny beregning og gjengivelse av regneark

Den repeterbare regnearkkontrollen krever installert LibreOffice Calc og
Poppler-verktøy (`pdftotext` og `pdftoppm`). Den bruker midlertidige kopier av
leksjon 6s finansarbeidsbok og leksjon 16s kommunikasjonsarbeidsbok:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Kjøreprogrammet fjerner bufrede formelsvar, ber Calc beregne på nytt og kontrollerer
bruttofortjeneste- og gjennomsnittsberegningene. Det endrer inndata i separate
kopier for å kontrollere at formler og diagramserier oppdateres. Det gjengir også
kommunikasjonsdiagrammene til PDF og PNG og kontrollerer de forventede diagrametikettene.
Rapporter og midlertidige arbeidsbøker lagres under
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; kontrollsummer for kildearbeidsbøkene
må forbli uendret.

Hvis en motor mangler, returneres avslutningskode 2, og kontrollen er **blokkert**, ikke bestått. En hodeløs
Calc-beståttstatus bekrefter kompatibel beregning og gjengivelse, ikke atferd i Microsoft
Excel-grensesnittet. Registrer en separat Excel-gjennomgang av hvordan formler legges inn,
diagramdata endres og de resulterende verdiene og etikettene vises.

### Cosmos DB for NoSQL

Den valgfrie Cosmos-profilen er separat fra det lokale Python-miljøet:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Disse enhetstestene kontrollerer testdata, endepunktbegrensninger, eierskap til opprydding og
feilhåndtering uten å koble til en tjeneste. De fastslår ikke at en
emulator eller Azure-konto fungerer.

For en eksisterende lokal emulator angir du `COSMOS_KEY` privat og stoler på sertifikatet via
når det er nødvendig. Ikke deaktiver TLS- `COSMOS_CA_BUNDLE` verifisering. Standardendepunktet er
Testing mot Azure i tillegg krever en uttrykkelig autorisert dedikert `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

konto, en
`dsbeg-validate-*` database og `dsbeg-validation-*` og `Persons` beholdere med partisjonsnøkkel
`Tweets` . Opprett disse via administrasjons- `/id`API-er, bruk dataminste tillatelser med begrenset omfang, og angi
privat til kontoens HTTPS-endepunkt. Erstatt plassholderne nedenfor `COSMOS_ENDPOINT`
med den verifiserte testabonnement-ID-en og databasen:
Kjøreprogrammet kontrollerer seks personer, fire personer under 40 år, ti tweets og seks

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

skiller mellom store og små bokstaver i Microsoft-treff. Det krever HTTP 409 for et duplisert element
og HTTP 400 for et feilformatert spørring, og bekrefter at testdatafilene
ikke er endret. Rapporter utelater legitimasjon og rå feiltekst fra leverandøren.
Hjelpeprogrammet for skyen oppretter eller sletter ikke den klargjorte kontoens

database:/den autoriserte eieren av ressursgruppen må fjerne disse testressursene og kontrollere
oppryddingen, også etter feil. Den lokale emulatorbanen fjerner bare sin egen
midlertidige database. Manglende avhengigheter eller opt-in-flagg er
blokkert **ikke**, bestått. Bevis fra den aktive NoSQL SDK-en er ikke bevis fra emulatorens brukergrensesnitt.
Engelske quizer, nettsted og PDF

## Installer rotavhengighetene og quizavhengighetene fra de respektive låsefilene:

Bruk de engelske valideringskommandoene som er oppført i roten

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

for `package.json` katalog-, lokal lenke- og nettleserkontroller. Kjør leksjon 13s lint-
byggings- og graf/atferdskontroller i startkode-
og løsningskatalogene. En startkode uten kanter/før oppgaven er fullført, er tilsiktet; en referanseløsning som tilordner
en kant til feil tegn, er det ikke.
Kjør følgende for Markdown-endringer:

Kvalitetskontrollen bruker det engelske inventaret og inkluderer også roten

```console
npm run test:markdown
npm run validate:markdown
```

. Den kontrollerer overskriftsstruktur, merkede og lukkede kodegjerder,
`AGENTS.md`tabellkolonner, mellomrom som trengs for lesbare blokker, tomme lenker og lokale
mål
og ankerlenker. Genererte oversettelsesblokker utelates uten å endre/de rapporterte kildelinjenumrene. Menneskelig gjennomgang er fortsatt nødvendig for
meningen i en forklaring, en tilgjengelig diagrambeskrivelse eller en vitenskapelig
påstand; en lint-kontroll kan ikke fastslå faktanøyaktighet.
Den innledende Python-testpakken kjører også de tre gjennomgåtte eksemplene

i
hver for seg og kontrollerer beregningene deres og oppførselen ved tom inndata `study_guide.md` . Den kjører ikke vilkårlige skallkommandoer kopiert fra Markdown.
Akseptansetesting i nettleseren omfatter den første og siste engelske quizen, ugyldige ID-er,

poengberegning
fullføring, direkte omlasting og den dokumenterte utrullingsbasen. Nettstedskontrollene/omfatter navigering og representative lokale bilder. Bevar ikke-engelsk
atferd uten å redigere det genererte innholdet.
PDF-akseptansetesting må kontrollere alle de 20 kapitlene, representative tekster og

bilder samt lenkemål, ikke bare en
signatur. Lenker i en distribuert `%PDF-` PDF må ikke eksponere en utviklers lokale utsjekkingsbane. Genererte PDF-er og isolerte
testbygg er ikke kildeendringer; ikke sjekk dem inn. Den eksisterende sporede
filen er et tilsiktet unntak: generer den på nytt fra den endelige kilden
`quiz-app/dist` med
, kopier aldri en pakke fra en annen gren. `npm --prefix quiz-app run build`Aktiv kontrollport for Azure Machine Learning

## Kjør

frakoblede tester for leksjon 19 [før du ber om en skyjobb. De oppretter ekte SDK-entiteter uten nettverkstilgang](5-Data-Science-In-Cloud/19-Azure/README.md)
og validerer kildeskjemaet, den deterministiske oppdelingen og poengberegningsdataene.
De beviser
ikke **Azure-tillatelser, trening, modellregistrering eller inferens.** Velg abonnement, arbeidsområde

og/ressursgruppe og region uttrykkelig, og kontroller deretter tillatelser, kvote, SKU-tilgjengelighet og budsjett.
Bruk en unik, merket testkjøring; minst null treningsnoder og maksimalt én; begrensede
AutoML-forsøk og kjøretid; eventuelt kortvarig, autentisert HTTPS-inferens.
Aldri gjenbruk andres endepunkt eller svekk organisasjonens retningslinjer for å få en
test til å bestå.
Registrer kilde- og avledede kontrollsummer, data-

modell-/og miljøversjoner, overordnet/underordnet/jobb-ID-er, endelige evalueringsmålinger, svarformat for poengberegning og forventet atferd ved feilformatert
inndata. Prediksjoner er ikke garanterte etiketter eller kliniske råd. Test
den gjeldende Studio-flyten separat fra SDK-orkestreringen.
Leksjonens poengberegningsadapter kjører i et gjennomgått, versjonert eksternt miljø,

ikke i det lokale SDK-miljøet. Kontroller både gyldige prediksjoner og en feilformatert
forespørsel mot den faktisk utrullede adapteren. Forventet avvisning er HTTP 400
eller HTTP 424 med modellfeilheaderen som angir 400/422,
422. En autentiserings/feil, et SDK-parsingsunntak eller HTTP 404 etter nedrigging er ikke bevis på at
inndatakontrakten fungerer. Registrer svaret før opprydding, og noter
den nøyaktige kontrollsummen for poengberegningskilden, slik at en senere lokal retting ikke forveksles med en bestått live-test.
Avbryt uferdige jobber, fjern bare de testressursene som er autorisert,

og kontroller oppryddingen. Lagring, bilder og logger kan fortsette å koste penger etter at beregningen
har stoppet. Slett en hel ressursgruppe bare dersom den uttrykkelig var dedikert til denne
kjøringen og slettingen ble godkjent. Et kostnadsmål er ikke et håndhevet Azure-
faktureringstak.
Automatisering av pull requests

## Arbeidsflyten for det engelske pensumet kjøres ved endringer i engelske leksjoner, støttende

data, eksempler, leveringskode og egne kontroller. Bare oversettelsesstier
utelates; den forfattede engelske quizkatalogen er uttrykkelig inkludert.
Arbeidsflyten kontrollerer Markdown og lokale lenker, quizer, nettleseratferd, graf-

samhandling, PDF-levering, Python-eksempler og notatbøker i fersk kjerne. Separate
jobber tester R og frakoblede Azure SDK-kontrakter. SDK-jobben installerer og
kontrollerer de separate ML- og Cosmos-profilene og kjører Cosmos-testdata- og
isolasjonstestene uten autentisering. Én låst Linux-
jobb med Python 3.13/installerer den ekte regnearkmotoren og beholder bevisene for ny beregning
og gjengivelse, inkludert rapporter fra mislykkede kjøringer.
Arbeidsflytens kontrakttester og checksum-pinned actionlint kontrollerer selve

automatiseringen. Actions bruker uforanderlige revisjoner, utsjekking lagrer ikke legitimasjon,
og PR-tillatelser er skrivebeskyttet. Vanlige PR-kjøringer får ikke Azure-
legitimasjon og oppretter ikke betalte skyressurser. Aktive Azure-tester og autentiserte
portal-gjennomganger forblir separate, autoriserte akseptanseporter.
Dokumentasjon av fullføring

## Registrer tolke-,

Node-,/R-,/nettleser-/og SDK-versjoner, nøyaktige kommandoer, resultater, meningsfulle/påstander som er kontrollert og gjenværende blokkeringer i pull requesten eller valideringsrapporten.
Ikke sjekk inn legitimasjon, private pakke-URL-er, abonnementsbestemt oppsett,
støy fra kjørte notatbøker eller genererte datasett
og modeller./Alle 20 leksjonene må ha et gjennomgått læringsresultat og en uttrykkelig validerings

status. Utilgjengelige kontroller av R, regneark, Studio eller aktiv sky forblir synlige
blokkeringer for en påstand om at hele kurset «fungerer fullt ut»,
selv når lokal CI består.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->