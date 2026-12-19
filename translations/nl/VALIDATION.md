# De Engelstalige cursus valideren

De cursus bevat uitvoerbare referentievoorbeelden, opzettelijk onvolledige studenten-
oefeningen en activiteiten waarvoor een browser, spreadsheet, R of Azure-account nodig is.
Deze vereisen verschillende controles. Een geslaagde Python-import of JavaScript-build bewijst
niet dat elke les werkt.

Volg [INSTALLATION.md](INSTALLATION.md) eerst. Gebruik een geïsoleerde Python-omgeving
en het ingecheckte afhankelijkheidsprofiel. Het lokale profiel staat los van het
[Azure Machine Learning SDK-profiel](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Het cloudtraject blijft klassieke tabulaire machinelearning in Azure ML Studio
en SDK v2; het is geen migratie naar een ander AI-platform.

## Uitsluitend Engelstalige inhoud

`scripts/english-manifest.json` identificeert de Engelstalige les- en leverings-
bronnen. `scripts/python-assets.json` classificeert notebooks op rol en uitvoerings-
vereisten. Neem de opgestelde Engelstalige quizcatalogus op onder
`quiz-app/src/assets/translations/en`; sluit alle niet-Engelstalige catalogi uit,
de hoofdmap,/geneste vertaalmappen en `translated_images`.
gegenereerde `artifacts` mappen, zodat lokale validatie-uitvoer
niet wordt meegeteld als lesmateriaal.

Vul studententaken niet in alleen om een geslaagde uitvoering te krijgen. Herstel het
opzettelijk gebrekkige HTML-formulier in de voorbereidingsopdracht niet alsof het de
referentieoplossing is. Wijzig geen gegenereerde vertaalgedeelten in bestanden in de hoofdmap.
Werk bij het toevoegen van een Engelstalig bestand de inventaris en acceptatiecontroles bij.

## Lokale Python-voorbeelden

Voer het volgende uit vanuit de hoofdmap van de repository:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

De voorbeeldtests starten scripts vanuit de hoofdmap van de repository, hun eigen map
en een niet-gerelateerde map; ze controleren betekenisvolle resultaten en zes echte PNG-
bestanden. Ze behandelen ook omgeleide Windows-uitvoer en de vogelworkflow in
interactieve/en niet-interactieve modus. Gegenereerde bestanden blijven in een tijdelijke map.

Het vastgezette profiel is opgelost met Windows en/Python 3.13; afhankelijkheden die alleen voor Windows gelden,
zijn als zodanig gemarkeerd. CI installeert het in nieuwe Linux- en Windows-omgevingen
voor de exacte onderwijsbaseline CPython 3.13.5 en de huidige onderhouds-/releases van 3.12 en 3.13. De oudere baseline is geen aanbeveling voor beveiligingsupdates; zie
releases. De oudere baseline is geen aanbeveling voor beveiligingsupdates; zie
[INSTALLATION.md](INSTALLATION.md). Noteer de werkelijke interpreterversie en het
resultaat van elke taak in plaats van compatibiliteit af te leiden uit een andere lokale uitvoering.
`requirements.in` documenteert directe afhankelijkheidsbereiken; beheerders moeten wijzigingen zorgvuldig oplossen
en testen, in plaats van de hele omgeving te ontpinnen om één pakket te repareren.
Een afzonderlijke Linux-/compatibiliteitstaak voor CPython 3.13.5
werkt alleen pandas bij naar de huidige 3.x-release en voert dezelfde controles uit
zonder het onderwijs-lockbestand te wijzigen. Rapporteer de daadwerkelijke
pandas-versie en het resultaat van die taak afzonderlijk.

## Notebooks in een schone kernel

Valideer eerst de structuur en rapporteer de rol van elk bestand:

```console
python scripts/validate_notebooks.py
```

Voer de beoordeelde lokale Python-referentienotebooks uit:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Gebruik `--only <path-fragment>` voor een gerichte nieuwe uitvoering. De uitvoerder gebruikt de kernel van deze interpreter,
niet een willekeurige door de gebruiker geïnstalleerde Jupyter-kernel. Hij kopieert ondersteunende
bestanden naar een tijdelijke map, voert uit vanuit de in elk notebook opgegeven locatie,
beperkt de uitvoertijd van cellen en schrijft uitgevoerde notebooks plus `notebook-results.json`
buiten de checkout. Uitvoerresultaten worden nooit in de lesbronnen geschreven.

Onverwachte fouten laten de uitvoering mislukken. De opzettelijke
onderwijsuitzondering van de les over gegevensvoorbereiding wordt aangeduid met cel en uitzonderingstype; dit geeft geen toestemming
om alle fouten toe te staan. Installatie-/shellcellen worden geweigerd in het lokale uitvoerings-
pad. Installeer afhankelijkheden voordat je analyses uitvoert.

Rapporteer **geslaagd**, **mislukt**, **geblokkeerd**, **opzettelijke oefening**, of
**geslaagd op structurele controles** nauwkeurig. Een geslaagde structurele controle is geen bewijs van uitvoering.
Cloud- en R-notebookvermeldingen blijven geblokkeerd in de Python-uitvoerder totdat hun
afzonderlijke toegangspoorten zijn doorlopen. `--require-all` geeft een foutmelding als een referentie-
item nog steeds geblokkeerd is; de gebruikelijke lokale opdracht test bewust alleen het
opgegeven lokale bereik.

## Grafieken, R, databases en opdrachten

Controleer na het uitvoeren van een plottingnotebook ook de grafieken, naast de afsluitstatus:
eenheden, labels, aggregaties, legenda's, waarschuwingen over kleine groepen en conclusies moeten
overeenkomen met de gegevens. Alleen een niet-lege afbeelding bewijst niet dat een grafiek correct is.

Volg de [Engelstalige R-handleiding](3-Data-Visualization/R/README.md) in een echte R-
omgeving. Python-resultaten en historische afbeeldingen valideren geen R-code. Voer
voorbeelden waarvoor geen installatie nodig is uit met `Rscript --vanilla`, en inspecteer daarna de gegenereerde grafieken.

Valideer SQL-voorbeelden met nieuwe lokale fixtures en de meegeleverde luchthavendatabase,
inclusief verwachte aantallen joins. Voor spreadsheetoefeningen is een echte spreadsheettoepassing
of compatibele rekenengine nodig; ZIP-integriteit bewijst niet dat formules of grafieken
correct zijn. Schakel werkmapmacro's niet in om een formuleles
te bekijken. Volg voor open analyses de beoordelingsrubriek van elke opdracht
in plaats van identieke conclusies van cursisten te eisen.

### Spreadsheet herberekenen en weergeven

Voor de herhaalbare spreadsheetcontrole moeten LibreOffice Calc en
Poppler-hulpprogramma's (`pdftotext` geïnstalleerd zijn `pdftoppm`). Er worden wegwerpbare kopieën gebruikt van de
financiële werkmap van les 6 en de communicatiewerkmap van les 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

De uitvoerder verwijdert gecachete formule-uitkomsten, laat Calc herberekenen en controleert
de brutowinst- en gemiddeldeberekeningen. Hij wijzigt invoerwaarden in aparte
kopieën om te controleren of formules en grafiekreeksen worden bijgewerkt. Ook rendert hij de
communicatiegrafieken naar PDF en PNG en controleert de verwachte grafieklabels.
Rapporten en wegwerpwerkmappen worden opgeslagen in
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; hashes van de bronwerkmap
moeten ongewijzigd blijven.

Als een engine ontbreekt, wordt afsluitcode 2 teruggegeven en geldt de controle als **geblokkeerd**, in plaats van geslaagd. Een geslaagde headless-
Calc-controle toont compatibele berekening en weergave aan, niet het gedrag van de Microsoft
Excel-interface. Leg apart een Excel-doorloop vast voor het invoeren van formules,
het wijzigen van grafiekgegevens en het bekijken van de resulterende waarden en labels.

### Cosmos DB voor NoSQL

Het optionele Cosmos-profiel staat los van de lokale Python-omgeving:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Deze unittests controleren fixtures, endpointbeperkingen, eigenaarschap van opschoning en
foutafhandeling zonder verbinding te maken met een service. Ze tonen niet aan dat een
emulator of Azure-account werkt.

Voor een bestaande lokale emulator stelt u `COSMOS_KEY` privé in en vertrouwt u het
certificaat via `COSMOS_CA_BUNDLE` indien nodig. Schakel TLS-
verificatie niet uit. Het standaardeindpunt is `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Voor live testen met Azure is bovendien een expliciet geautoriseerd, speciaal hiervoor bestemd
`dsbeg-validate-*` account, een `dsbeg-validation-*` database en `Persons` en
`Tweets` containers met partitioneringssleutel `/id`nodig. Richt deze in via beheer-
API's, gebruik datavlakmachtigingen met de minimaal benodigde scope en stel `COSMOS_ENDPOINT`
privé in op het HTTPS-eindpunt van dat account. Vervang de onderstaande tijdelijke aanduidingen
door de geverifieerde testabonnementsgegevens en database:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

De uitvoerder controleert zes personen, vier personen jonger dan 40, tien tweets en zes
hoofdlettergevoelige treffers voor Microsoft. Hij vereist HTTP 409 voor een dubbel item
en HTTP 400 voor een ongeldige query, en controleert of de fixturebestanden
ongewijzigd zijn. Rapporten bevatten geen inloggegevens of ruwe fouttekst van de provider.

De cloudhulpvoorziening richt het voorbereide account en de/database niet in en verwijdert die ook niet:
de eigenaar van de geautoriseerde resourcegroep moet die testresources verwijderen en de
opschoning controleren, ook na een fout. Het lokale emulatorspoor verwijdert alleen de eigen
tijdelijke database. Ontbrekende afhankelijkheden of opt-invlaggen zijn **geblokkeerd**, en niet
geslaagd. Bewijs van de live NoSQL-SDK is geen bewijs van de emulatorinterface.

## Engelstalige quizzen, website en PDF

Installeer de afhankelijkheden in de hoofdmap en die van de quiz vanuit hun respectievelijke lockbestanden:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Gebruik de Engelstalige validatieopdrachten die in de hoofdmap staan `package.json` voor
catalogus-, lokale-link- en browsercontroles. Voer de lint-,/build- en graaf-
gedragscontroles van les 13 uit in de mappen met de start- en/oplossingsbestanden. Dat een startbestand geen verbindingen heeft
voordat de oefening is voltooid, is opzettelijk; een referentieoplossing die
een verbinding aan het verkeerde personage toewijst, is dat niet.

Voer bij Markdown-wijzigingen het volgende uit:

```console
npm run test:markdown
npm run validate:markdown
```

De kwaliteitscontrole gebruikt de Engelstalige inventaris en omvat ook de
`AGENTS.md`hoofdmap. Ze controleert de kopstructuur, benoemde en gesloten codeblokken,
tabelkolommen, witruimte die nodig is voor leesbare blokken, lege links en lokale
doelen en/ankers. Gegenereerde vertaalblokken worden uitgesloten zonder de
gerapporteerde regelnummers in de bron te verschuiven. Voor de
betekenis van een uitleg, een toegankelijke grafiekbeschrijving of een wetenschappelijke
bewering blijft menselijke beoordeling nodig; een linter kan de feitelijke juistheid niet vaststellen.

De inleidende Python-testsuite voert ook de drie beoordeelde voorbeelden
in `study_guide.md` afzonderlijk uit en controleert hun berekeningen en gedrag bij lege invoer.
Willekeurige shellopdrachten die uit Markdown zijn gekopieerd, worden niet uitgevoerd.

De browseracceptatietests omvatten de eerste en laatste Engelstalige quiz, ongeldige ID's,
scoreberekening en/voltooiing, rechtstreeks herladen en de gedocumenteerde implementatiebasis. Website-
controles omvatten navigatie en representatieve lokale afbeeldingen. Behoud het gedrag van niet-Engelstalige inhoud
zonder de gegenereerde inhoud ervan te bewerken.

Bij PDF-acceptatie moeten alle 20 hoofdstukken, representatieve tekst en
afbeeldingen en linkbestemmingen worden gecontroleerd, niet alleen een `%PDF-` handtekening. Links in een verspreide
PDF mogen geen lokaal checkoutpad van een ontwikkelaar prijsgeven. Gegenereerde PDF's en geïsoleerde
testbuilds zijn geen bronwijzigingen; commit ze niet. Het bestaande bijgehouden
`quiz-app/dist` bestand is een opzettelijke uitzondering: genereer het opnieuw vanuit de definitieve bron
met `npm --prefix quiz-app run build`, en kopieer nooit een bundel uit een andere branch.

## Live toegangspoort voor Azure Machine Learning

Voer de [offlinetests van les 19](5-Data-Science-In-Cloud/19-Azure/README.md)
uit voordat je een cloudtaak aanvraagt. Ze maken echte SDK-entiteiten zonder netwerktoegang
en valideren het bronschema, de deterministische splitsing en de scorepayload.
Ze bewijzen **niet** dat Azure-machtigingen, training, modelregistratie of inferentie werken.

Kies voor live acceptatie expliciet het abonnement, de werkruimte,/de resource-
groep en regio, en controleer vervolgens machtigingen, quota, SKU-beschikbaarheid en budget.
Gebruik een unieke testrun met tags; minimaal aantal trainingsknooppunten nul, maximaal één; begrensde
AutoML-proeven en looptijd; optionele kortstondige, geauthenticeerde HTTPS-inferentie.
Gebruik nooit het endpoint van iemand anders en verzwak geen organisatiebeleid om een
test te laten slagen.

Leg hashes vast van bron en afgeleiden,/model-/en omgevingsversies, bovenliggende/en onderliggende
taak-ID's, eindige evaluatiemaatstaven, de vorm van het scoreantwoord en het verwachte gedrag bij
ongeldige invoer. Voorspellingen zijn geen gegarandeerde labels of medisch advies. Test
de huidige Studio-workflow afzonderlijk van SDK-orkestratie.

De scoreadapter van de les draait in een beoordeelde, geversioneerde externe omgeving,
niet in de lokale SDK-omgeving. Controleer zowel geldige voorspellingen als een ongeldig
verzoek bij de daadwerkelijk geïmplementeerde adapter. De verwachte afwijzing is HTTP 400/422,
of HTTP 424 met de model-foutheader die 400/of 422 aangeeft. Een authenticatie-
fout, SDK-parseerfout of HTTP 404 na het afbreken van de omgeving bewijst niet dat
het invoercontract werkt. Sla het antwoord op voordat je opruimt en noteer de
exacte hash van de scorebron, zodat een latere lokale correctie niet wordt aangezien voor een geslaagde live test.

Annuleer onafgemaakte taken, verwijder alleen de testresources waarvoor toestemming is gegeven
en controleer de opschoning. Opslag, afbeeldingen en logboeken kunnen kosten blijven veroorzaken nadat de rekenkracht
is gestopt. Verwijder een hele resourcegroep alleen als die uitdrukkelijk voor deze
run is bestemd en verwijdering is goedgekeurd. Een bestedingsdoel is geen afgedwongen Azure-
factureringslimiet.

## Automatisering van pull requests

De workflow voor het Engelstalige lesmateriaal wordt uitgevoerd bij wijzigingen aan Engelstalige lessen, ondersteunende
gegevens, voorbeelden, leveringscode en de eigen controles. Alleen vertaalpaden worden
uitgesloten; de opgestelde Engelstalige quizcatalogus wordt expliciet opgenomen.

De workflow controleert Markdown en lokale links, quizzen, browsergedrag, grafiek-
interacties, PDF-levering, Python-voorbeelden en notebooks in een nieuwe kernel. Afzonderlijke
taken testen R en offlinecontracten van de Azure-SDK. De SDK-taak installeert en
controleert de afzonderlijke ML- en Cosmos-profielen en voert de Cosmos-fixture- en
isolatietests uit zonder authenticatie. Eén vergrendelde Linux-/taak met Python 3.13
installeert de echte spreadsheetengine en bewaart het bewijs van herberekening en
weergave, inclusief rapporten van mislukte uitvoeringen.

Workflowscontracttests en een checksum-gepinde actionlint-controle testen de automatisering
zelf. Actions gebruiken onveranderlijke revisies, checkout bewaart geen inloggegevens
en PR-machtigingen zijn alleen-lezen. Gewone PR-uitvoeringen krijgen geen Azure-
inloggegevens en maken geen betaalde cloudresources aan. Live Azure- en geauthenticeerde
portaaldoorlopen blijven afzonderlijk geautoriseerde acceptatiecontroles.

## Bewijs van voltooiing

Noteer de interpreter-,/Node-,/R-,/browser- en/SDK-versies, exacte opdrachten, resultaten, betekenisvolle
controles en resterende blokkades in de pull request of het validatierapport.
Commit geen inloggegevens, privépakket-URL's, abonnementspecifieke configuratie,
uitvoerruis van notebooks of gegenereerde datasets en/modellen.

Voor alle 20 lessen moet een beoordeeld oefenresultaat en een expliciete validatiestatus zijn vastgelegd.
Niet-beschikbare controles voor R, spreadsheets, Studio of live cloud blijven zichtbare
blokkades voor de claim dat de hele cursus volledig werkt, zelfs als de lokale CI slaagt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->