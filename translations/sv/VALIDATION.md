# Validering av den engelskspråkiga kursen

Kursen innehåller körbara referensexempel, avsiktligt ofullständiga student-
övningar och aktiviteter som kräver en webbläsare, ett kalkylprogram, R eller ett Azure-konto.
Dessa kräver olika kontroller. En lyckad Python-import eller JavaScript-bygge
bevisar inte att varje lektion fungerar.

Följ [INSTALLATION.md](INSTALLATION.md) först. Använd en isolerad Python-miljö
och den incheckade beroendeprofilen. Den lokala profilen är separat från profilen för
[Azure Machine Learning SDK](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Molnspåret fortsätter att handla om klassisk maskininlärning på tabelldata i Azure ML Studio
och SDK v2, inte om en migrering till en annan AI-plattform.

## Avgränsning till engelskspråkigt material

`scripts/english-manifest.json` identifierar den engelskspråkiga lektionen och dess leverans-
källor. `scripts/python-assets.json` klassificerar anteckningsböcker efter roll och körnings-
krav. Inkludera den författade engelskspråkiga quizkatalogen under
`quiz-app/src/assets/translations/en`; uteslut alla icke-engelska kataloger,
rotens/översättningsträd och `translated_images`.
Genererade `artifacts` kataloger utesluts så att lokal valideringsutdata
inte räknas som kursmaterial.

Fyll inte i studenternas TODO:er bara för att få en godkänd körning. Reparera inte det
avsiktligt felaktiga HTML-formuläret i förberedelseuppgiften som om det vore
referenslösningen. Ändra inte genererade översättningsavsnitt i rotfiler.
Uppdatera inventeringen och acceptanstesterna när du lägger till en engelskspråkig tillgång.

## Lokala Python-exempel

Från arkivets rotkatalog:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Exempelt testen startar skript från arkivets rotkatalog, sin egen katalog
och en orelaterad katalog; de kontrollerar meningsfulla resultat och sex faktiska PNG-
filer. De omfattar också omdirigerad Windows-utdata och fågelarbetsflödets
interaktiva/och icke-interaktiva lägen. Genererade filer sparas i en tillfällig katalog.

Den fastlåsta profilen löstes på Windows/Python 3.13; Windows-beroenden
markeras som sådana. CI installerar profilen i nya Linux- och Windows-miljöer
för den exakta undervisningsbaslinjen CPython 3.13.5 och de aktuella underhålls-/versionerna 3.12
och 3.13. Den äldre baslinjen är ingen rekommendation om säkerhetsuppdateringar; se
[INSTALLATION.md](INSTALLATION.md). Anteckna den faktiska tolkversionen och
resultatet från varje jobb i stället för att dra slutsatser om kompatibilitet utifrån en annan lokal körning.
`requirements.in` dokumenterar direkta beroendeintervall; underhållare bör lösa beroenden
och testa ändringar medvetet i stället för att ta bort alla versionslås för att åtgärda
ett paket. Den här undervisningsprofilen låser pandas till version 2.3. Ett separat Linux-/kompatibilitetsjobb för CPython 3.13.5
uppgraderar endast pandas till den aktuella 3.x-versionen och kör samma kontroller
utan att ändra undervisningens låsfil. Rapportera jobbets faktiska
pandas-version och resultat separat.

## Anteckningsböcker i nya kärnor

Validera först strukturen och rapportera varje tillgångs roll:

```console
python scripts/validate_notebooks.py
```

Kör de granskade lokala Python-referensanteckningsböckerna:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Använd `--only <path-fragment>` för en riktad omkörning. Köraren använder den här tolken
kärna, inte en godtycklig Jupyter-kärna som användaren har installerat. Den kopierar stödtillgångar
till en tillfällig katalog, kör från varje anteckningsboks angivna plats,
begränsar cellernas körtid och skriver körda anteckningsböcker samt `notebook-results.json`
utanför arbetskopian. Den skriver aldrig körningsutdata till lektionskällorna.

Oväntade fel gör att körningen misslyckas. Det avsiktliga
undervisningsundantaget i databehandlingslektionen anges med cell och undantagstyp; det är inte ett tillstånd
att tillåta alla fel. Installations-/skalceller avvisas i den lokala körnings-
vägen. Installera beroenden innan du kör analysen.

Rapportera **godkända**, **misslyckade**, **blockerade**, **avsiktliga övningar**, eller
**godkänd strukturkontroll** korrekt. En godkänd strukturkontroll är inte bevis på körning.
Moln- och R-anteckningsböcker är fortsatt blockerade i Python-köraren tills deras
separata kontroller har genomförts. `--require-all` returnerar felstatus om en referenspost
fortfarande är blockerad; det vanliga lokala kommandot testar avsiktligt endast dess
angivna lokala omfattning.

## Diagram, R, databaser och uppgifter

Granska diagrammen efter att ha kört en anteckningsbok för visualisering, inte bara dess slutstatus:
enheter, etiketter, aggregering, förklaringar, varningar om glesa grupper och slutsatser måste
stämma överens med data. En bild som inte är tom visar inte i sig att diagrammet är korrekt.

Följ [den engelskspråkiga R-guiden](3-Data-Visualization/R/README.md) i en verklig R-
miljö. Python-resultat och historiska bilder validerar inte R-kod. Kör
exempel utan installation med `Rscript --vanilla`och granska sedan de genererade diagrammen.

Validera SQL-exempel mot nya lokala testdata och den tillhandahållna flygplats-
databasen, inklusive förväntade antal sammanfogade rader. Kalkylbladsövningar kräver ett verkligt
kalkylprogram eller en kompatibel beräkningsmotor; ZIP-integritet visar inte att
formler eller diagram är korrekta. Aktivera inte arbetsboksmakron bara
för att granska en formellektion. Följ bedömningsmatrisen för varje uppgift vid öppna
analyser i stället för att kräva identiska slutsatser från deltagarna.

### Omberäkning och återgivning av kalkylblad

Den repeterbara kalkylbladskontrollen kräver installerade LibreOffice Calc och
Poppler-verktyg (`pdftotext` samt `pdftoppm`). Den använder temporära kopior av
den finansiella arbetsboken från lektion 6 och kommunikationsarbetsboken från lektion 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Köraren tar bort cachelagrade formelsvar, ber Calc att räkna om och kontrollerar
bruttovinsten och genomsnittsberäkningarna. Den ändrar indatavärden i separata
kopior för att verifiera att formler och diagramserier uppdateras. Den återger också
kommunikationsdiagrammen till PDF och PNG och kontrollerar de förväntade diagrametiketterna.
Rapporter och temporära arbetsböcker sparas under
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; källarbetsbokens
hashar måste förbli oförändrade.

Om beräkningsmotorn saknas returneras slutkod 2 och kontrollen är **blockerad**, inte godkänd. En huvudlös
Calc-kontroll visar kompatibel beräkning och återgivning, inte beteendet i Microsoft
Excels användargränssnitt. Dokumentera en separat genomgång i Excel för att ange formler,
ändra diagramdata och observera de resulterande värdena och etiketterna.

### Cosmos DB för NoSQL

Den valfria Cosmos-profilen är separat från den lokala Python-miljön:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Dessa enhetstester kontrollerar testdata, begränsningar för slutpunkter, ägarskap för rensning och
felhantering utan att ansluta till en tjänst. De visar inte att en
emulator eller ett Azure-konto fungerar.

För en befintlig lokal emulator anger du `COSMOS_KEY` privat och litar på dess
certifikat via `COSMOS_CA_BUNDLE` vid behov. Inaktivera inte TLS-
verifiering. Standardslutpunkten är `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Live-testning i Azure kräver dessutom ett uttryckligen auktoriserat, dedikerat
`dsbeg-validate-*` konto, en `dsbeg-validation-*` databas och `Persons` samt
`Tweets` containrar med partitionsnyckeln `/id`. Skapa dessa via hanterings-
API:er, använd dataplansbehörigheter med minsta möjliga omfattning och ange `COSMOS_ENDPOINT`
privat till det kontots HTTPS-slutpunkt. Ersätt platshållarna nedan
med den verifierade testprenumerationen och databasen:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Köraren kontrollerar sex personer, fyra personer under 40 år, tio tweets och sex
skiftlägeskänsliga Microsoft-träffar. Den kräver HTTP 409 för ett dubblettobjekt
och HTTP 400 för en felaktigt utformad fråga samt verifierar att testdatafilerna inte
har ändrats. Rapporterna innehåller inte autentiseringsuppgifter eller råtext från leverantörsfel.

Molnhjälparen skapar eller tar inte bort det förberedda kontots/databas:
den auktoriserade ägaren av resursgruppen måste ta bort dessa testresurser och verifiera
rensningen, även om ett fel inträffar. Den lokala emulatormiljön tar endast bort sin egen
tillfälliga databas. Saknade beroenden eller valfria flaggor är **blockerade**, inte
godkända. Bevis från livekörning av NoSQL SDK är inte bevis för emulatorns användargränssnitt.

## Engelskspråkiga quiz, webbplats och PDF

Installera beroendena för rotkatalogen och quizzen från respektive låsfil:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Använd de engelskspråkiga valideringskommandon som anges i rotens `package.json` för
katalog-, lokallänks- och webbläsarkontroller. Kör lektion 13:s lint-/bygg- och graf-
beteendekontroller i dess startkods-/och lösningskataloger. Att startkoden saknar kanter
innan övningen är klar är avsiktligt; det är inte avsiktligt att en referenslösning tilldelar
en kant till fel tecken.

Kör följande efter ändringar i Markdown:

```console
npm run test:markdown
npm run validate:markdown
```

Kvalitetskontrollen använder den engelskspråkiga inventeringen och inkluderar även rotens
`AGENTS.md`. Den kontrollerar rubrikstruktur, kodstängsel med etiketter och avslut,
tabellkolumner, mellanrum som behövs för läsbara block, tomma länkar och lokala
mål,/ankare. Genererade översättningsblock utesluts utan att de rapporterade
källradnumren förskjuts. Det behövs fortfarande mänsklig granskning av
innebörden i en förklaring, en tillgänglig diagrambeskrivning eller ett vetenskapligt
påstående; en lint-kontroll kan inte fastställa att något är sakligt korrekt.

Den inledande Python-testsviten kör också de tre granskade exemplen
i `study_guide.md` separat och kontrollerar deras beräkningar och beteende vid tom indata.
Den kör inte godtyckliga skalkommandon som kopierats från Markdown.

Webbläsaracceptansen omfattar de första och sista engelskspråkiga quizzen, ogiltiga ID:n,
poängsättning,/slutförande, direkt omladdning och den dokumenterade basadressen för driftsättning. Webbplats-
kontroller omfattar navigering och representativa lokala bilder. Bevara beteendet på andra språk
utan att redigera genererat innehåll.

PDF-acceptansen måste kontrollera alla 20 kapitel, representativ text och
bilder samt länkmål, inte bara en `%PDF-` signatur. Länkar i en distribuerad
PDF får inte avslöja en utvecklares lokala sökväg till arbetskopian. Genererade PDF-filer och isolerade
testbyggen är inte källkodändringar; checka inte in dem. Den befintliga spårade
`quiz-app/dist` är ett avsiktligt undantag: generera den på nytt från den slutgiltiga källan
med `npm --prefix quiz-app run build`, kopiera aldrig ett paket från en annan gren.

## Livekontroll för Azure Machine Learning

Kör [offline-testerna för lektion 19](5-Data-Science-In-Cloud/19-Azure/README.md)
innan du begär ett molnjobb. De skapar verkliga SDK-entiteter utan nätverksåtkomst
och validerar källschemat, den deterministiska delningen och poängsättningspayloaden.
De **bevisar inte** Azure-behörigheter, träning, modellregistrering eller inferens.

Välj uttryckligen prenumeration, arbetsyta,/resurs-
grupp och region för liveacceptansen och verifiera sedan behörigheter, kvot, tillgängliga SKU:er och en budget.
Använd en unik, taggad testkörning; minst noll träningsnoder och högst en; begränsa
AutoML-försök och körtid; använd vid behov kortlivad, autentiserad HTTPS-inferens.
Återanvänd aldrig någon annans slutpunkt och försvaga inte organisationens policyer för att få ett
test godkänt.

Dokumentera hashvärden för källan och härledda artefakter, data-,/modell-/och miljöversioner, ID:n för överordnade/och underordnade
jobb, ändliga utvärderingsmått, poängsättningssvarets struktur och förväntat beteende vid felaktigt utformad
indata. Förutsägelser är inte garanterade etiketter eller medicinska råd. Testa
det aktuella Studio-flödet separat från SDK-orkestreringen.

Lektionens poängsättningsadapter körs i en granskad, versionshanterad fjärrmiljö,
inte i den lokala SDK-miljön. Verifiera både giltiga förutsägelser och en felaktigt utformad
begäran mot den driftsatta adaptern. Förväntat avslag är HTTP 400/422,
eller HTTP 424 med modellfelsrubriken som anger 400/eller 422. Ett autentiserings-
fel, ett SDK-tolkningsundantag eller HTTP 404 efter nedmontering är inte bevis för att
indatakontraktet fungerar. Spara svaret före rensning och anteckna den
exakta hashvärdet för poängsättningskällan så att en senare lokal korrigering inte misstas för ett godkänt live-test.

Avbryt oavslutade jobb, ta endast bort de testresurser som har auktoriserats
och verifiera rensningen. Lagring, avbildningar och loggar kan fortsätta att kosta pengar efter att beräkningen
har stoppats. Ta bara bort en hel resursgrupp om den uttryckligen var avsedd enbart för denna
körning och borttagningen har godkänts. Ett kostnadsmål är inte ett verkställt Azure-
faktureringsstopp.

## Automatisering av pull requests

Arbetsflödet för den engelskspråkiga kursen körs vid ändringar i engelskspråkiga lektioner, stödda
data, exempel, leveranskod och egna kontroller. Sökvägar som enbart innehåller översättningar
utesluts, medan den författade engelskspråkiga quizkatalogen uttryckligen inkluderas.

Arbetsflödet kontrollerar Markdown och lokala länkar, quiz, webbläsarbeteende, graf-
interaktioner, PDF-leverans, Python-exempel och anteckningsböcker i nya kärnor. Separata
jobb testar R och offline-kontrakt för Azure SDK. SDK-jobbet installerar och
kontrollerar de separata ML- och Cosmos-profilerna och kör Cosmos-testerna för testdata och
isolering utan autentisering. Ett enda låst Linux-/jobb med Python 3.13
installerar den verkliga kalkylbladsmotorn och bevarar bevisen för omberäkning och
återgivning, inklusive rapporter från misslyckade körningar.

Tester av arbetsflödeskontrakt och checksummeverifierad actionlint kontrollerar själva automatiseringen.
Åtgärderna använder oföränderliga revisioner, utcheckning sparar inte autentiseringsuppgifter
och behörigheterna för PR:er är skrivskyddade. Vanliga PR-körningar får inte Azure-
autentiseringsuppgifter och skapar inte betalda molnresurser. Livekontroller i Azure och autentiserade
genomgångar av portalen förblir separata, auktoriserade acceptanstester.

## Valideringsunderlag

Dokumentera tolk-,/Node-,/R-,/webbläsar- och/SDK-versioner, exakta kommandon, resultat, meningsfulla
kontroller och återstående hinder i pull requesten eller valideringsrapporten.
Checka inte in autentiseringsuppgifter, privata paketadresser, prenumerationsspecifik konfiguration,
brus från körda anteckningsböcker eller genererade datauppsättningar och/modeller.

Alla 20 lektioner måste ha ett granskat övningsresultat och en uttrycklig validerings-
status. Otillgängliga kontroller av R, kalkylblad, Studio eller live-molnet ska fortsatt redovisas
som hinder för att hävda att hela kursen fungerar fullt ut, även när lokal CI godkänns.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->