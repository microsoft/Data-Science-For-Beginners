# Wijzigingslogboek

Dit wijzigingslogboek legt wijzigingen voor cursisten vast in het Engelstalige curriculum en
de controles die worden gebruikt om het te onderhouden. Begin bij de nieuwste vermelding als je
terugkeert naar de cursus.

Gebruik voor een route door de lessen de [studiegids](study_guide.md).
Gebruik voor reproduceerbare opdrachten en de beperkingen van elke controle
[VALIDATION.md](VALIDATION.md). Een vermelding van iets dat nog niet is uitgebracht, betekent niet dat de
wijzigingen al zijn samengevoegd of uitgerold.

## Nog niet uitgebracht

Vragen over de cursus en de installatie gebruiken nu het
[aparte Discord-kanaal](https://aka.ms/foundry/discord).
Reproduceerbare bugs en functieverzoeken blijven in GitHub Issues, en beveiligings
meldingen blijven privé, zoals beschreven in `SECURITY.md`.

Deze aanvullende correcties voor Studio en validatienotities waren niet opgenomen in
de hieronder samengevoegde vernieuwing.

### Aanvullingen voor Studio

- **PDF-opmaak**: Zijmarges toegevoegd en koppen bij de bijbehorende
  inhoud gehouden om de leesbaarheid van de geëxporteerde cursus te verbeteren.
- **Instructies voor aanmelden bij Studio**: Uitgebreide instructies en controles voor aanmelden in een volledige browser toegevoegd,
  zodat Studio het goedgekeurde account gebruikt in plaats van ervan uit te gaan dat het de CLI-
  identiteit deelt.
- **Validatiebewijs voor model-serving**: Een gecorrigeerde live-controle bevestigde geldige
  en onjuist gevormde aanvragen via zowel de SDK als geauthenticeerde HTTPS, waarbij
  werd gecontroleerd of de opschoning beperkt bleef tot de juiste scope. Bewijs uit de Studio-gebruikersinterface staat los van deze
  controles van live-serving en de regressies voor offline foutafhandeling.
- **Gegevens uploaden naar Studio**: De instructies voor alleen CSV gecorrigeerd voor de huidige
  Table (mltable) wizard. Upload alleen de voorbereide trainingsmap met
  de CSV en de bijbehorende `MLTable` leesinstructies; houd holdoutgegevens lokaal.
- **Doelschema voor classificatie**: De voorbereidingshelper
  converteert nu expliciet `DEATH_EVENT` naar een geheel getal in de MLTable-instructies. Studio
  weigerde afgeleide decimale labels, ook al waren hun waarden 0 en 1.
  De correctie behoudt de CSV-bytes en de afgescheiden holdoutset; bestaande assets
  hebben een nieuwe versie nodig in plaats van overschreven onderliggende bestanden. Studio bevestigde
  het gecorrigeerde Integer-doel. De walkthrough selecteert ook bijgewerkte assets opnieuw
  en controleert de validatiefolds opnieuw nadat de gegevensselectie is gewijzigd.
- **Taaklimieten in Studio**: De minimale time-out van 15 minuten voor proefversies in de interface
  gedocumenteerd, evenals de afzonderlijke instelling voor stacking. Proefversies van vijf minuten in de SDK en
  het expliciet uitschakelen van beide ensemblemethoden vormen een ander profiel;
  noch time-outs voor zoekopdrachten, noch een cluster met een minimum van nul garanderen een bestedingslimiet.
- **Resultaten inspecteren in Studio**: Bewijs dat alleen op navigatie was gericht vervangen door een
  voltooid experiment dat via de browser is ingediend, interpretatie van de verwarringsmatrix,
  inspectie van de MLflow-runtime en modelregistratie. De geavanceerde implementatie-
  instructies maken nu onderscheid tussen ondersteuning voor aangepast scoren met Entra/en de beschikbaarheid
  van een exacte versie van een samengestelde omgeving; voor een niet-vermelde versie is de
  expliciete SDK-terugvaloptie nodig, niet een niet-beoordeelde nieuwere runtime.
- **Bewijs voor serving in Studio**: Het in Studio getrainde model gecontroleerd via de SDK
  en geauthenticeerde HTTPS met geldige en onjuist gevormde aanvragen. In het browsertabblad
  Test werd in plaats daarvan een netwerkfout weergegeven; de walkthrough beschrijft deze
  onopgeloste route in de gebruikersinterface zonder te beweren dat servicecontroles browser-
  inferentie bewijzen of zwakkere authenticatie aan te raden.

## 2026-12-11

De Engelse vernieuwing is samengevoegd in
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
De bestaande structuur van 20 lessen en het klassieke Azure Machine Learning-
traject blijven behouden, terwijl voorbeelden, uitleg en validatie zijn bijgewerkt.

Vertalingen en gegenereerde vertaalgedeelten vallen buiten deze vernieuwing.
Bestaande oefeningen voor cursisten blijven oefeningen: opzettelijke TODO's zijn niet ingevuld
alleen maar om geautomatiseerde controles te laten slagen.

### Toegevoegd

- **Een studiegids voor beginners**: Een traject van tien weken, controlepunten per les, stapsgewijze
  Python-voorbeelden, uitleg bij oefeningen en optionele vervolgcursussen van Microsoft
  voor beginners.
- **Expliciete validatiedekking**: Inventarissen maken onderscheid tussen uitvoerbare
  verwijzingen, instellingen voor oefeningen, lege startbestanden en afzonderlijke R-/cloudtrajecten.
  Notebooks worden uitgevoerd met nieuwe kernels en schrijven resultaten buiten de
  checkout.
- **Regressiecontroles**: Tests omvatten inleidende scripts, lokale SQL-fixtures,
  statistiek, pandas-voorbereiding, R-berekeningen, grafieken, quizzen, browser-
  routes, grafiekgedrag, PDF-levering en offline contracten voor de Azure-SDK.
- **Kwaliteitscontroles voor Markdown en workflows**: Controles die uitsluitend op Engels zijn gericht, controleren de document-
  structuur en lokale verwijzingen. PR-controles controleren ook workflowcontracten,
  workflowsyntaxis en browseropschoning bij fouten.
- **Controles met een echte spreadsheet-engine**: Tijdelijke kopieën van werkmappen worden
  opnieuw berekend en de grafieken ervan worden weergegeven in een Linux-CI-profiel; gevallen met gewijzigde invoer
  detecteren verouderde formuleresultaten en grafiekreeksen.
- **Opt-in NoSQL-validatie**: Een afzonderlijk Cosmos-SDK-profiel en een runner controleren
  de imports, query's en afwijzingsgevallen van de les. PR's voeren alleen de offline
  isolatiecontroles met fixtures uit;/voor live tests is een geautoriseerd, specifiek
  doelsysteem nodig, evenals expliciet eigenaarschap van de opschoning.
- **Reproduceerbare profielen**: Linux- en Windows-controles omvatten Python 3.12, 3.13
  en de exacte lesbaseline 3.13.5, met een afzonderlijke compatibiliteitscontrole voor pandas 3.
  De oudere exacte baseline is geen aanbeveling om
  actuele beveiligingspatches te vermijden.

### Gewijzigd

- **Klassieke Azure ML-lessen**: De verouderde SDK v1-workflow vervangen door
  SDK v2-clients, versiebeheerste gegevensinvoer, begrensde AutoML-taken en geauthenticeerde
  endpointcontracten. Cloudmachtigingen, quota, runtimebeperkingen en
  opschoning zijn expliciet gehouden.
- **Leerbegeleiding**: Installatie-, probleemoplossings- en docent-
  instructies bijgewerkt, waaronder de afwezigheid van een ingecheckte Dev Container,
  het huidige gedrag bij quizontwikkeling en de netwerkvereisten van Docsify.
- **Context van tools en services**: Historische resources en
  uitgefaseerde services onderscheiden van ondersteunde leertrajecten. Verwant generatief AI-
  materiaal is een optioneel vervolg, geen vervanging voor klassieke ML.
- **Richtlijnen voor beheerders**: Bijgewerkt `AGENTS.md` om de werkelijke
  omgevingen, grenzen voor Engelstalige inhoud, broninventarissen en validatie-
  verantwoordelijkheden te beschrijven.

### Opgelost

- **Analyse en voorbereiding**: Statistische uitleg en SQL-
  voorbeelden gecorrigeerd, evenals pandas-aggregatie,/imputatiegedrag, kalenderverwerking en
  paden die afhankelijk waren van de beginmap van de terminal. Bij imputatie met het gemiddelde
  worden nu gemiddelden per kolom en volledig ontbrekende kolommen correct toegelicht.
- **Interpretatie van gegevens**: Aantallen soorten onderscheiden van populatie-
  dichtheid, Bijna Bedreigd van bedreigde categorieën, samenhang van
  oorzakelijkheid en tekstsentiment van bewijs over iemands mentale toestand.
- **Visualisaties en quizzen**: Verbindingen in referentiegrafieken gecorrigeerd, evenals
  grafiekinterpretaties en dubbelzinnige of onjuiste Engelstalige antwoordsleutels, met behoud van
  quiz-ID's en de opzettelijke beginstatus.
- **Levering**: Verouderde routeringsconfiguratie voor Static Web Apps vervangen,
  de bijgehouden quizuitvoer opnieuw opgebouwd en controles van PDF-/links versterkt.
- **Broninventaris**: Gegenereerde `artifacts` mappen uitgesloten, zodat lokale
  validatie-uitvoer niet wordt aangezien voor bronmateriaal van het curriculum.
- **Serving-contracten**: Een scoreadapter toegevoegd die rekening houdt met de modelhandtekening,
  gestructureerde reacties op ongeldige aanvragen, geverifieerde metadata van modelartefacten
  en begrensde wachttijden voor Azure-bewerkingen. Live bewijs blijft gescheiden van
  de regressies voor offline foutafhandeling.

### Beveiligingsbasis en samenvoeging

- **Beveiligingsvereiste**: Dit werk omvat de eerdere beveiligingsupdate
  in [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  inclusief de `css-what` override. Die update is een vereiste, geen nieuwe
  beveiligingsfix die door dit wijzigingslogboek is geïntroduceerd.
- **Veiligheid van Markdown-afhankelijkheden**: De math-afhankelijkheid van de validator beperkt tot
  gepatchte KaTeX 0.18.2 en regressiecontroles toegevoegd voor overgenomen trust-
  instellingen, zonder het bestaande compatibiliteitsprofiel van de frontend te wijzigen.
- **Eén vernieuwings-PR**: Geselecteerde aanvullende verbeteringen uit
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  zijn opgenomen in #877. De dubbele PR is gesloten, met behoud van de branch en
  de geschiedenis.
- **Bijdragen van anderen behouden**: De nuttige bedoeling van
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  door @kmsudhir en
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  door @aman7052 wordt behandeld in de samengevoegde vernieuwing, inclusief de
  uitleg over het gemiddelde per kolom. Deze PR's zijn na beoordeling en bevestiging
  gesloten als vervangen, met behoud van hun branches.

### Grenzen van validatie

- **Lokale controles en live services zijn verschillend**: Een geslaagde build of
  offline SDK-test bewijst niet dat er Azure-machtigingen zijn, dat modellen zijn geregistreerd,
  dat inferentie is uitgerold of dat de huidige Studio-interface werkt.
- **Spreadsheet- en browsergedrag moeten daadwerkelijk worden getest**: De structuur van een werkmap
  bewijst niet dat deze opnieuw is berekend, en een geslaagde lege browserpagina bewijst niet
  dat de cursusroutes en interacties werken.
- **Bewijs hoort bij een revisie**: Leg exacte opdrachten, software-
  versies, resultaten en onopgeloste controles vast voor de geteste commit. Gebruik het
  actuele bewijs van de PR en behandel een oudere geslaagde run niet als bewijs
  voor latere bewerkingen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->