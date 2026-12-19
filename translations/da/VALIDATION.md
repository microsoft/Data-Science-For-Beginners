# Validering af det engelske kursus

Kurset indeholder kørbare referenceeksempler, bevidst ufuldstændige elev
øvelser og aktiviteter, der kræver en browser, et regneark, R eller en Azure-konto.
Disse kræver forskellige kontroller. En vellykket Python-import eller JavaScript-build
beviser ikke, at alle lektioner fungerer.

Følg [INSTALLATION.md](INSTALLATION.md) først. Brug et isoleret Python-miljø
og den indtjekkede afhængighedsprofil. Den lokale profil er adskilt fra profilen for
[Azure Machine Learning SDK](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Cloudsporet omhandler fortsat klassisk tabulær maskinlæring i Azure ML Studio
og SDK v2, ikke en migrering til en anden AI-platform.

## Kun engelsk omfattet

`scripts/english-manifest.json` identificerer de engelske lektioner og leverings-
kilder. `scripts/python-assets.json` klassificerer notesbøger efter rolle og krav til
kørsel. Medtag det forfattede engelske quizkatalog under
`quiz-app/src/assets/translations/en`; udelad alle ikke-engelske kataloger,
rodens/indlejrede oversættelsestræ og `translated_images`.
genererede `artifacts` mapper udelades, så lokalt valideringsoutput
ikke tælles med som kursusmateriale.

Udfyld ikke elevens TODO'er blot for at få en kørsel til at bestå. Ret ikke den
bevidst fejlbehæftede HTML-formular i forberedelsesopgaven, som om den var
referenceløsningen. Rediger ikke genererede oversættelsesafsnit i rodfiler.
Når du tilføjer et engelsk aktiv, skal du opdatere dets inventar og acceptkontroller.

## Lokale Python-eksempler

Fra roden af repositoriet:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Eksempelkontrollerne starter scripts fra roden af repositoriet, deres egen mappe
og en uvedkommende mappe; de kontrollerer meningsfulde resultater og seks faktiske PNG-
filer. De dækker også omdirigeret Windows-output og fuglearbejdsgangens
interaktive/og ikke-interaktive tilstande. Genererede filer gemmes i en midlertidig mappe.

Den fastlåste profil blev løst på Windows/Python 3.13; Windows-afhængigheder
markeres efter behov. CI installerer profilen i nye Linux- og Windows-miljøer
til det præcise undervisningsgrundlag CPython 3.13.5 og de aktuelle 3.12-/og 3.13-vedligeholdelses-
versioner. Det ældre grundlag er ikke en anbefaling om sikkerhedsopdateringer; se
[INSTALLATION.md](INSTALLATION.md). Notér den faktiske fortolkerversion og
resultatet af hvert job i stedet for at udlede kompatibilitet fra en anden lokal kørsel.
`requirements.in` dokumenterer direkte afhængighedsintervaller; vedligeholdere bør løse
og teste ændringer bevidst i stedet for at fjerne fastlåsningen af hele miljøet for at rette
én pakke. Denne undervisningsprofil fastlåser pandas 2.3. Et separat Linux-/CPython 3.13.5-
kompatibilitetsjob opgraderer kun pandas til den aktuelle 3.x-version og kører de
samme kontroller uden at ændre undervisningens lockfil. Rapportér det jobs faktiske
pandas-version og resultat separat.

## Notesbøger i en frisk kerne

Validér først strukturen, og rapportér hvert aktivs rolle:

```console
python scripts/validate_notebooks.py
```

Kør de gennemgåede lokale Python-referencenotesbøger:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Brug `--only <path-fragment>` til en målrettet genkørsel. Køreren bruger denne fortolkers
kerne, ikke en vilkårlig Jupyter-kerne installeret af brugeren. Den kopierer understøttende
aktiver til en midlertidig mappe, kører fra hver notesbogs erklærede placering,
begrænser cellernes køretid og skriver kørte notesbøger samt `notebook-results.json`
uden for checkout-mappen. Den skriver aldrig kørselsoutput ind i lektionskilderne.

Uventede fejl får kørslen til at fejle. Den bevidste
undervisningsundtagelse i dataklargøringslektionen identificeres med celle og undtagelsestype; det er ikke tilladelse
til at tillade alle fejl. Installations-/shell-celler afvises i den lokale kørsels-
sti. Installér afhængigheder, før du kører analysen.

Rapportér **bestået**, **mislykket**, **blokeret**, **tilsigtet øvelse**, eller
**bestået strukturtjek** nøjagtigt. Et bestået strukturtjek er ikke dokumentation for kørsel.
Cloud- og R-notesbogsindgange forbliver blokeret i Python-køreren, indtil deres
separate kontroller er udført. `--require-all` returnerer en fejl, hvis en reference-
indgang stadig er blokeret; den sædvanlige lokale kommando tester bevidst kun sit
erklærede lokale omfang.

## Diagrammer, R, databaser og opgaver

Når du har kørt en notesbog med diagrammer, skal du kontrollere diagrammerne såvel som afslutningsstatus:
enheder, etiketter, aggregering, signaturforklaringer, advarsler om sparsomme grupper og konklusioner skal
stemme overens med dataene. Et billede, der ikke er tomt, beviser ikke i sig selv, at diagrammet er korrekt.

Følg [den engelske R-vejledning](3-Data-Visualization/R/README.md) i et ægte R-
miljø. Python-resultater og historiske billeder validerer ikke R-kode. Kør
eksempler uden installation med `Rscript --vanilla`, og undersøg derefter de genererede diagrammer.

Validér SQL-eksempler mod nye lokale fixtures og den medfølgende lufthavns-
database, inklusive forventede antal join-resultater. Regnearksøvelser kræver et rigtigt
regnearksprogram eller en kompatibel beregningsmotor; ZIP-integritet beviser ikke
korrekte formler eller diagrammer. Aktivér ikke makroer i projektmapper blot
for at undersøge en formellektion. Følg hver opgaves bedømmelseskriterier for åbne
analyser i stedet for at kræve identiske konklusioner fra eleverne.

### Genberegning og gengivelse af regneark

Den reproducerbare regnearkskontrol kræver installeret LibreOffice Calc og
Poppler-værktøjer (`pdftotext` og `pdftoppm`). Den bruger kasserbare kopier af
lektion 6's økonomiske projektmappe og lektion 16's kommunikationsprojektmappe:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Køreren fjerner cachelagrede formelsvar, beder Calc om at genberegne og kontrollerer
bruttofortjeneste- og gennemsnitsberegningerne. Den ændrer inputværdier i separate
kopier for at kontrollere, at formler og diagramserier opdateres. Den gengiver også
kommunikationsdiagrammerne til PDF og PNG og kontrollerer de forventede diagrametiketter.
Rapporter og kasserbare projektmapper gemmes under
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; hashværdier for kildeprojektmapperne
skal forblive uændrede.

Hvis beregningsmotoren mangler, returneres afslutningskode 2, og resultatet er **blokeret**, ikke bestået. Et headless-
Calc-bestået resultat dokumenterer kompatibel beregning og gengivelse, ikke Microsofts
adfærd i Excels brugergrænseflade. Registrér en separat gennemgang i Excel af indtastning af formler,
ændring af diagramdata og observation af de resulterende værdier og etiketter.

### Cosmos DB for NoSQL

Den valgfrie Cosmos-profil er adskilt fra det lokale Python-miljø:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Disse enhedstests kontrollerer fixtures, endpointbegrænsninger, ejerskab af oprydning og
fejlhåndtering uden at oprette forbindelse til en tjeneste. De fastslår ikke, at en
emulator eller Azure-konto fungerer.

For en eksisterende lokal emulator skal du angive `COSMOS_KEY` privat og have tillid til dens
certifikat via `COSMOS_CA_BUNDLE` om nødvendigt. Deaktivér ikke TLS-
bekræftelse. Standardendpointet er `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Test i Azure kræver desuden en specifikt godkendt dedikeret
`dsbeg-validate-*` konto, en `dsbeg-validation-*` database og `Persons` og
`Tweets` containere med partitionsnøglen `/id`. Klargør disse via administrations-
API'er, brug mindst mulige afgrænsede dataadgangsrettigheder, og angiv `COSMOS_ENDPOINT`
privat til kontoens HTTPS-endpoint. Erstat pladsholderne nedenfor
med det verificerede testabonnement og den verificerede database:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Køreren kontrollerer seks personer, fire personer under 40, ti tweets og seks
skelnen mellem store og små bogstaver for Microsoft-match. Den kræver HTTP 409 for et dubleret element
og HTTP 400 for en fejlformet forespørgsel og verificerer, at fixturefilerne ikke
er ændret. Rapporter udelader legitimationsoplysninger og rå fejltekst fra udbyderen.

Cloudhjælperen klargør eller sletter ikke den forberedte kontos/database:
den autoriserede ejer af ressourcegruppen skal fjerne disse testressourcer og verificere
oprydningen, også efter en fejl. Den lokale emulatorsti fjerner kun sin egen
midlertidige database. Manglende afhængigheder eller tilvalg er **blokeret**, ikke
bestået. Dokumentation for live NoSQL SDK er ikke dokumentation for emulatorens brugergrænseflade.

## Engelske quizzer, websted og PDF

Installér afhængighederne for roden og quizzen fra deres respektive lockfiler:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Brug de engelske valideringskommandoer, der er angivet i rodens `package.json` til
katalog-, lokale link- og browsertjek. Kør lektion 13's lint-,/build- og graf-
adfærdskontroller i dens startkode-/og løsningsmapper. Det er tilsigtet, at en startkode uden kanter
før øvelsen er fuldført; det er ikke tilsigtet, at en referenceløsning tildeler
en kant til den forkerte figur.

Kør følgende ved ændringer i Markdown:

```console
npm run test:markdown
npm run validate:markdown
```

Kvalitetstjekket bruger det engelske inventar og omfatter også rodens
`AGENTS.md`. Det kontrollerer overskriftsstruktur, mærkede og lukkede kodehegn,
tabelkolonner, mellemrum, der er nødvendige for læsbare blokke, tomme links og lokale
mål,/ankre. Genererede oversættelsesblokke udelades, uden at de rapporterede
kildelinjenumre forskydes. Det er stadig nødvendigt med menneskelig gennemgang af
betydningen af en forklaring, en tilgængelig diagrambeskrivelse eller en videnskabelig
påstand; en linter kan ikke fastslå faktuel korrekthed.

Den indledende Python-testpakke kører også de tre gennemgåede eksempler
i `study_guide.md` hver for sig og kontrollerer deres beregninger og adfærd ved tomt input.
Den kører ikke vilkårlige shellkommandoer kopieret fra Markdown.

Browseraccept omfatter den første og sidste engelske quiz, ugyldige ID'er,
pointgivning,/gennemførelse, direkte genindlæsning og den dokumenterede implementeringsbase. Webstedstjek
omfatter navigation og repræsentative lokale billeder. Bevar ikke-engelsk
adfærd uden at redigere det genererede indhold.

PDF-accept skal kontrollere alle 20 kapitler, repræsentativ tekst og
billeder samt linkdestinationer, ikke kun en `%PDF-` signatur. Links i en distribueret
PDF må ikke afsløre en udviklers lokale checkout-sti. Genererede PDF'er og isolerede
testbuilds er ikke kildeændringer; indtjek dem ikke. Den eksisterende indtjekkede
`quiz-app/dist` er en bevidst undtagelse: generér den igen fra den endelige kilde
med `npm --prefix quiz-app run build`, og kopiér aldrig en bundle fra en anden gren.

## Livekontrol for Azure Machine Learning

Kør [offline-testene for lektion 19](5-Data-Science-In-Cloud/19-Azure/README.md)
før du anmoder om et cloudjob. De opretter rigtige SDK-entiteter uden netværks-
adgang og validerer kildeskemaet, den deterministiske opdeling og scoringsindholdet.
De **beviser ikke** Azure-tilladelser, træning, modelregistrering eller inferens.

Ved liveaccept skal du eksplicit vælge abonnement, arbejdsområde,/ressource-
gruppe og region og derefter verificere tilladelser, kvote, SKU-tilgængelighed og budget.
Brug en unik, mærket testkørsel; minimum nul træningsknuder, maksimum én; begrænsede
AutoML-forsøg og køretid; valgfri, kortvarig, autentificeret HTTPS-inferens.
Genbrug aldrig en andens endpoint, og svækk ikke organisationens politikker for at få en
test til at bestå.

Registrér kilde- og afledte hashværdier, data-,/model-/og miljøversioner, overordnet/og underordnet
job-id'er, endelige evalueringsmålinger, scoringssvarets struktur og forventet adfærd ved fejlformet
input. Forudsigelser er ikke garanterede etiketter eller klinisk rådgivning. Test
det aktuelle Studio-forløb separat fra SDK-orkestreringen.

Lektionens scoringsadapter kører i et gennemgået, versionsstyret fjernmiljø,
ikke i det lokale SDK-miljø. Verificér både gyldige forudsigelser og en fejlformet
anmodning mod den faktisk implementerede adapter. Forventet afvisning er HTTP 400/422,
eller HTTP 424 med model-fejlhovedet, der identificerer 400/422. En autentificerings-
fejl, SDK-parsingsundtagelse eller HTTP 404 efter nedlukning er ikke dokumentation for, at
inputkontrakten fungerer. Gem svaret før oprydning, og registrér den præcise hash for
scoringskilden, så en senere lokal rettelse ikke forveksles med en bestået livekontrol.

Annullér uafsluttede job, fjern kun de testressourcer, der er godkendt,
og verificér oprydningen. Lager, billeder og logfiler kan fortsat koste penge, efter at
beregningen er stoppet. Slet kun en hel ressourcegruppe, hvis den udtrykkeligt var dedikeret til denne
kørsel, og sletningen var godkendt. Et forbrugsmål er ikke et håndhævet Azure-
faktureringsloft.

## Automatisering af pull requests

Arbejdsgangen for det engelske kursus køres ved ændringer i engelske lektioner, understøttende
data, eksempler, leveringskode og egne kontroller. Stier, der kun vedrører oversættelser,
udelades, mens det forfattede engelske quizkatalog udtrykkeligt medtages.

Arbejdsgangen kontrollerer Markdown og lokale links, quizzer, browseradfærd, graf-
interaktioner, PDF-levering, Python-eksempler og notesbøger i en frisk kerne. Separate
job tester R og offlinekontrakter for Azure SDK. SDK-jobbet installerer og
kontrollerer de separate ML- og Cosmos-profiler og kører Cosmos-fixture- og
isoleringstests uden autentificering. Ét låst Linux-job med/Python 3.13
installerer den rigtige regnearksmotor og bevarer dokumentationen for genberegning og
gengivelse, herunder rapporter fra mislykkede kørsler.

Test af arbejdsgangskontrakten og checksum-fastlåst actionlint kontrollerer selve automatiseringen
selv. Actions bruger uforanderlige revisioner, checkout gemmer ikke legitimationsoplysninger,
og PR-tilladelser er skrivebeskyttede. Almindelige PR-kørsler får ikke Azure-
legitimationsoplysninger og opretter ikke betalte cloudressourcer. Live Azure og autentificerede
gennemgange i portalen forbliver særskilt godkendte acceptkontroller.

## Dokumentation for gennemførelse

Registrér fortolker-,/Node-,/R-,/browser- og/SDK-versioner, præcise kommandoer, resultater, meningsfulde
påstande og resterende blokeringer i pull requesten eller valideringsrapporten.
Indtjek ikke legitimationsoplysninger, private pakke-URL'er, abonnementsspecifik konfiguration,
støj fra kørte notesbøger eller genererede datasæt/og modeller.

Alle 20 lektioner skal have et gennemgået øvelsesresultat og en eksplicit valideringsstatus.
Utilgængelige kontroller for R, regneark, Studio eller live-cloud forbliver synlige
blokeringer for en påstand om, at hele kurset fungerer fuldt ud, selv når den lokale CI består.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->