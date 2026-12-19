# Ændringslog

Denne ændringslog registrerer ændringer i det engelsksprogede pensum, der er synlige for kursister, samt
kontrollerne, der bruges til at vedligeholde det. Begynd med den nyeste post, hvis du
vender tilbage til kurset.

Brug [studievejledningen](study_guide.md).
Brug
[VALIDATION.md](VALIDATION.md)En ikke-udgivet post betyder ikke, at
ændringerne allerede er blevet flettet ind eller udrullet.

## Ikke udgivet

Spørgsmål om kurset og opsætningen stilles nu i den
[dedikerede Discord-kanal](https://aka.ms/foundry/discord).
Reproducerbare fejl og funktionsønsker hører fortsat til i GitHub Issues, og sikkerheds
rapporter forbliver private som beskrevet i `SECURITY.md`.

Disse opfølgende rettelser i Studio og valideringsnoter var ikke med i
den flettede opdatering nedenfor.

### Opfølgning på Studio

- **PDF-layout**: Tilføjet sidemargener og sørget for, at overskrifter holdes sammen med det efterfølgende
  indhold for at gøre det eksporterede kursus lettere at læse.
- **Vejledning til Studio-login**: Tilføjet vejledning til login i en fuld browser samt kontroller
  af, at Studio bruger den godkendte konto i stedet for at antage, at den deler CLI-identitet.
  identitet.
- **Valideringsbeviser for servering**: En korrigeret liveopfølgning bekræftede gyldige
  og fejlformede anmodninger via både SDK'et og godkendt HTTPS, og bekræftede, at afgrænset oprydning fungerer. Dokumentation fra Studios brugergrænseflade holdes adskilt fra disse
  livekontroller af servering og de offline-regressionstests af fejlhåndtering.
  livekontroller af servering og de offline-regressionstests af fejlhåndtering.
- **Dataoverførsel til Studio**: Rettede anvisningerne, der kun gælder CSV, til den aktuelle
  Table (mltable) -guide. Upload kun den klargjorte træningsmappe, der indeholder
  CSV-filen og dens `MLTable` læsevejledning; behold holdout-data lokalt.
- **Målskema for klassifikation**: Forberedelseshjælpeprogrammet
  konverterer nu udtrykkeligt `DEATH_EVENT` til et heltal i MLTable-anvisningerne. Studio
  afviste automatisk udledte decimallabels, selvom deres værdier var 0 og 1.
  Rettelsen bevarer CSV-bytene og det tilbageholdte datasplit; eksisterende aktiver
  skal have en ny version i stedet for at få overskrevet de underliggende filer. Studio bekræftede
  det korrigerede heltalsmål. Gennemgangen genvælger også opdaterede aktiver
  og kontrollerer valideringsfoldene igen efter ændring af datavalget.
- **Jobgrænser i Studio**: Dokumenterede grænsefladens minimumsgrænse på 15 minutter for prøveperiodens
  timeout og dens separate kontrol til stacking. SDK'ets prøveperioder på fem minutter og
  udtrykkelige deaktivering af begge ensemblemetoder udgør en anden profil;
  hverken søgetimeouts eller en klynge uden minimumsgrænse garanterer et udgiftsloft.
- **Gennemgang af Studio-resultater**: Erstattede dokumentation, der kun viste navigation, med et
  færdiggjort eksperiment indsendt via browseren, fortolkning af forvekslingsmatrix,
  inspektion af MLflow-kørsel og modelregistrering. De avancerede anvisninger til udrulning
  skelner nu mellem Entras/understøttelse af brugerdefineret scoring og tilgængeligheden
  af en præcis version af et kurateret miljø; en version, der ikke er angivet, kræver den
  udtrykkelige SDK-fallback, ikke en nyere køretid, der ikke er blevet gennemgået.
- **Dokumentation for servering i Studio**: Verificerede den Studio-trænede model via SDK'et
  og godkendt HTTPS med gyldige og fejlformede anmodninger. Browserens
  Test-panel viste i stedet en netværksfejl; gennemgangen dokumenterer denne
  uafklarede vej i brugergrænsefladen uden at hævde, at servicekontroller beviser browserbaseret
  inferens eller foreslå svagere godkendelse.

## 2026-12-11

Opdateringen af det engelske indhold blev flettet ind i
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Den bevarer den eksisterende struktur med 20 lektioner og sporet for klassisk Azure Machine Learning,
mens eksempler, forklaringer og validering opdateres.

Oversættelser og genererede oversættelsesafsnit er ikke omfattet af denne opdatering.
Eksisterende øvelser for kursister forbliver øvelser: tilsigtede TODO'er udfyldes ikke
blot for at få automatiserede kontroller til at bestå.

### Tilføjet

- **En studievejledning for begyndere**: Et forløb på ti uger, kontrolpunkter for lektionerne, trinvist opbyggede
  Python-eksempler, forklaringer til øvelser og valgfrie opfølgende Microsoft-kurser for
  begyndere.
- **Udtrykkelig valideringsdækning**: Fortegnelser skelner mellem eksekverbare
  referencer, opsætninger til øvelser, tomme startprojekter og separate R/Cloud-forløb.
  Notebook-afvikling bruger friske kerner og skriver resultater uden for
  arbejdskopien.
- **Regressionstests**: Testene dækker introduktionsscripts, lokale SQL-fixtures,
  statistik, pandas-forberedelse, R-beregninger, diagrammer, quizzer, browserruter,
  graffunktionalitet, PDF-levering og offlinekontrakter for Azure SDK.
- **Kvalitetsporte for Markdown og workflows**: Kontroller, der kun gælder engelsk, dækker dokumentstruktur
  og lokale referencer. PR-kontroller verificerer også workflowkontrakter,
  workflowsyntaks og oprydning i browseren ved fejl.
- **Kontroller med ægte regnearksmotor**: Midlertidige kopier af projektmapper
  genberegnes, og deres diagrammer gengives i en Linux-CI-profil; tilfælde med ændrede input
  opdager forældede formelresultater og diagramserier.
- **Valgfri NoSQL-validering**: En separat Cosmos SDK-profil og kørselsproces kontrollerer
  lektionens importer, forespørgsler og afvisningstilfælde. PR'er kører kun de offline
  kontroller af isolering af/fixtures; liveafprøvning kræver et godkendt, dedikeret
  mål og et udtrykkeligt ansvar for oprydning.
- **Reproducerbare profiler**: Linux- og Windows-kontroller dækker Python 3.12, 3.13
  og det præcise undervisningsgrundlag 3.13.5, med en separat kompatibilitetskontrol for pandas 3
  Den ældre, præcise basisversion er ikke en anbefaling om at
  undgå aktuelle sikkerhedsrettelser.

### Ændret

- **Lektioner i klassisk Azure ML**: Erstattede den forældede SDK v1-arbejdsgang med
  SDK v2-klienter, versionsstyrede datainput, afgrænsede AutoML-job og godkendte
  endpointkontrakter. Bevarede tydeligheden om cloudtilladelser, kvoter, grænser for køretid og
  oprydning.
- **Læringsvejledning**: Opdaterede anvisninger til opsætning, fejlfinding og undervisere,
  herunder at der ikke findes en Dev Container i projektet,
  den aktuelle funktionalitet til udvikling af quizzer og Docsifys netværksbehov.
- **Kontekst for værktøjer og tjenester**: Skelnede historiske ressourcer og
  udgåede tjenester fra understøttede læringsforløb. Beslægtet materiale om generativ AI
  er en valgfri fortsættelse, ikke en erstatning for klassisk ML.
- **Vejledning til vedligeholdere**: Opdaterede `AGENTS.md` for at beskrive de faktiske
  miljøer, afgrænsningerne for kun-engelsk indhold, kildefortegnelserne og validerings
  ansvarsområderne.

### Rettet

- **Analyse og forberedelse**: Rettede statistiske forklaringer, SQL
  eksempler, pandas-aggregering,/imputeringsadfærd, kalenderhåndtering og
  stier, der afhang af terminalens startmappe. Gennemsnitsimputering
  forklarer nu korrekt kolonnevise gennemsnit og helt manglende kolonner.
- **Fortolkning af data**: Skelnede mellem artsantal og bestandstæthed,
  mellem kategorien næsten truet og truede kategorier, mellem sammenhæng og
  årsagssammenhæng og mellem tekstsentiment og evidens om en persons mentale tilstand.
- **Visualisering og quizzer**: Rettede forbindelser i referencegrafer,
  diagramfortolkning og tvetydige eller forkerte engelske facit, samtidig med at
  quizidentifikatorerne og den tilsigtede starttilstand blev bevaret.
- **Levering**: Erstattede den forældede routingkonfiguration for Static Web Apps,
  genopbyggede det versionsstyrede quizoutput og styrkede kontrollen af PDF-/links.
- **Kildeoversigt**: Udelukkede genererede `artifacts` mapper, så lokalt
  valideringsoutput ikke forveksles med pensumkilder.
- **Kontrakter for servering**: Tilføjede en scoringsadapter, der tager højde for modelsignaturer,
  strukturerede svar på ugyldige anmodninger, verificerede metadata for modelartefakter
  og afgrænsede ventetider for Azure-handlinger. Livebeviser holdes adskilt fra
  offline-regressionstestene af fejlhåndtering.

### Sikkerhedsgrundlag og konsolidering

- **Sikkerhedsmæssig forudsætning**: Dette arbejde omfatter den tidligere sikkerhedsopdatering
  i [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  herunder `css-what` tilsidesættelsen. Denne opdatering er en forudsætning, ikke en ny
  sikkerhedsrettelse, der indføres med denne ændringslog.
- **Sikkerhed for Markdown-afhængigheder**: Afgrænsede validatorens matematikafhængighed til
  den rettede KaTeX 0.18.2 og tilføjede regressionstests for nedarvede tillidsindstillinger
  uden at ændre den eksisterende kompatibilitetsprofil for frontend.
- **Én opdaterings-PR**: Udvalgte supplerende forbedringer fra
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  blev indarbejdet i #877. Dubletten blev lukket, mens dens gren og
  historik blev bevaret.
- **Bidragyderrettelser bevaret**: Den nyttige hensigt med
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  fra @kmsudhir og
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  fra @aman7052 er dækket af den konsoliderede opdatering, herunder forklaringen af
  kolonnevise gennemsnit. Disse PR'er blev lukket som overflødige efter
  gennemgang og bekræftelse, og deres grene blev bevaret.

### Valideringens begrænsninger

- **Lokale kontroller og live-tjenester er forskellige ting**: En build, der består, eller en
  offline SDK-test fastslår ikke, at Azure-tilladelser, modelregistrering,
  udrullet inferens eller den aktuelle Studio-grænseflade fungerer.
- **Regneark og browseradfærd skal afprøves ved kørsel**: Projektmappens struktur er
  ikke bevis på genberegning, og en tom browserside, der vises uden fejl, er ikke
  bevis på, at kursusruter og interaktioner fungerer.
- **Beviser gælder for en bestemt revision**: Registrer præcise kommandoer, software
  versioner, resultater og uafklarede kontroller for den testede commit. Brug
  den aktuelle dokumentation i PR'en i stedet for at betragte en tidligere grøn kørsel som bevis
  for senere ændringer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->