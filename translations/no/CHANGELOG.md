# Endringslogg

Denne endringsloggen dokumenterer endringer for elever i det engelske pensumet og
kontrollene som brukes til å vedlikeholde det. Begynn med den nyeste oppføringen hvis du
kommer tilbake til kurset.

For en rute gjennom leksjonene kan du bruke [studieveiledningen](study_guide.md).
For reproduserbare kommandoer og begrensningene ved hver kontroll kan du bruke
[VALIDATION.md](VALIDATION.md). En upublisert oppføring betyr ikke at
endringene allerede er slått sammen eller distribuert.

## Ikke utgitt

Spørsmål om kurs og oppsett bruker nå
[den dedikerte Discord-kanalen](https://aka.ms/foundry/discord).
Reproduserbare feil og forespørsler om funksjoner hører fortsatt hjemme i GitHub Issues, mens sikkerhets
rapporter fortsatt holdes private, som beskrevet i `SECURITY.md`.

Disse korrigeringene og valideringsmerknadene etter Studio ble ikke inkludert i
den sammenslåtte oppdateringen nedenfor.

### Oppfølging etter Studio

- **PDF-oppsett**: La til sidemarger og sørget for at overskrifter står sammen med det påfølgende
  innholdet for å gjøre det eksporterte kurset lettere å lese.
- **Veiledning for Studio-pålogging**: La til veiledning for pålogging i full nettleser og kontroller
  som bekrefter at Studio bruker den godkjente kontoen, i stedet for å anta at den deler CLI-
  identiteten.
- **Validering av tjenestebevis**: En korrigert oppfølging av live-tjenesten bekreftet gyldige
  og feilformede forespørsler både gjennom SDK-et og autentisert HTTPS, med
  bekreftet opprydding innenfor avgrenset omfang. Bevis fra Studio-brukergrensesnittet holdes atskilt fra disse
  kontrollene av live-tjenesten og regresjonstestene for feilhåndtering uten nett.
- **Dataopplasting i Studio**: Korrigerte instruksjonene som bare gjelder CSV, for den nåværende
  Tabell (mltable) veiviseren. Last bare opp den klargjorte treningsmappen som inneholder
  CSV-filen og dens `MLTable` leseinstruksjoner; behold holdout-data lokalt.
- **Skjema for klassifiseringsmål**: Hjelpefunksjonen for klargjøring
  konverterer nå eksplisitt `DEATH_EVENT` til et heltall i MLTable-instruksjonene. Studio
  avviste utledede desimaltallsetiketter selv om verdiene var 0 og 1.
  Korrigeringen bevarer CSV-bytene og holdout-inndelingen; eksisterende ressurser
  trenger en ny versjon i stedet for at de underliggende filene overskrives. Studio bekreftet
  det korrigerte heltallsmålet. Gjennomgangen velger også oppdaterte ressurser på nytt
  og kontrollerer valideringsfoldene på nytt etter at datautvalget er endret.
- **Jobbgrenser i Studio**: Dokumenterte grensesnittets minste tidsavbrudd på 15 minutter for prøvekjøring
  og den separate kontrollen for stacking. SDK-ets prøvekjøringer på fem minutter og
  eksplisitte deaktivering av begge ensemblemetodene utgjør en annen profil;
  verken søketidsavbrudd eller en klynge med null som minimum garanterer en utgiftsgrense.
- **Inspeksjon av Studio-resultater**: Erstattet dokumentasjon som bare viste navigering, med en
  fullført nettleserinnsendt eksperiment, tolkning av forvekslingsmatrise,
  inspeksjon av MLflow-kjøretid og modellregistrering. De avanserte instruksjonene for distribusjon
  skiller nå mellom Entra-støtte for/tilpasset poengberegning og tilgjengelighet
  av en nøyaktig versjon av et kuratert miljø; en versjon som ikke er oppført, krever den
  eksplisitte SDK-reserven, ikke en nyere kjøretid som ikke er gjennomgått.
- **Dokumentasjon av Studio-tjenesten**: Verifiserte Studio-trent modell gjennom SDK-et
  og autentisert HTTPS med gyldige og feilformede forespørsler. Nettleserens
  Test-panel viste i stedet en nettverksfeil; gjennomgangen dokumenterer denne
  uløste brukergrensesnittbanen uten å hevde at tjenestekontroller beviser nettleserbasert
  inferens eller foreslå svakere autentisering.

## 2026-12-11

Den engelske oppdateringen ble slått sammen i
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Den beholder den eksisterende strukturen med 20 leksjoner og det klassiske Azure Machine Learning-
sporet, samtidig som eksempler, forklaringer og validering oppdateres.

Oversettelser og genererte oversettelsesavsnitt er ikke en del av denne oppdateringen.
Eksisterende elevoppgaver forblir oppgaver: tilsiktede TODO-er fylles ikke ut
bare for å få automatiserte kontroller til å bestå.

### Lagt til

- **En studieveiledning for nybegynnere**: En rute over ti uker, kontrollpunkter for leksjoner, progressive
  Python-eksempler, forklaringer på øvelser og valgfrie videregående Microsoft-kurs for
  nybegynnere.
- **Eksplisitt valideringsdekning**: Oversiktene skiller mellom kjørbare
  referanser, oppsett for øvelser, tomme startprosjekter og separate R/skybaner.
  Kjøring av notatbøker bruker nye kjerner og skriver resultater utenfor
  arbeidskopien.
- **Regresjonskontroller**: Tester dekker introduksjonsskript, lokale SQL-fixtures,
  statistikk, pandas-klargjøring, R-beregninger, diagrammer, quizer, nettleser
  ruter, grafatferd, PDF-levering og Azure SDK-kontrakter uten nett.
- **Kvalitetsporter for Markdown og arbeidsflyter**: Kontroller som bare gjelder engelsk, dekker dokument
  struktur og lokale referanser. PR-kontroller verifiserer også arbeidsflytkontrakter,
  arbeidsflytsyntaks og opprydding i nettleseren ved feil.
- **Kontroller med ekte regnearkmotor**: Kopier av arbeidsbøker som kan forkastes,
  beregnes på nytt, og diagrammene gjengis i en Linux CI-profil; tilfeller med endrede inndata
  avdekker utdaterte formelresultater og diagramserier.
- **Validering av NoSQL ved behov**: En separat Cosmos SDK-profil og kjører kontrollerer
  importene, spørringene og avvisningstilfellene i leksjonen. PR-er kjører bare isolasjonskontrollene
  for fixture-data/uten nett; live-testing krever et autorisert, dedikert
  mål og tydelig ansvar for opprydding.
- **Reproduserbare profiler**: Kontroller på Linux og Windows dekker Python 3.12, 3.13
  og det nøyaktige undervisningsgrunnlaget 3.13.5, med en separat kontroll av
  kompatibilitet med pandas 3. Det eldre, nøyaktige grunnlaget er ingen anbefaling om å
  unngå gjeldende sikkerhetsoppdateringer.

### Endret

- **Klassiske Azure ML-leksjoner**: Erstattet den utdaterte SDK v1-arbeidsflyten med
  SDK v2-klienter, versjonsstyrte datainndata, avgrensede AutoML-jobber og autentiserte
  endepunktkontrakter. Beholdt tydelig informasjon om skytillatelser, kvoter, kjøretidsgrenser og
  opprydding.
- **Læringsveiledning**: Oppdaterte oppsett-, feilsøkings- og lærer-
  instruksjoner, inkludert at det ikke finnes en Dev Container i depotet,
  gjeldende utviklingsatferd for quizer og nettverksbehovene til Docsify.
- **Kontekst for verktøy og tjenester**: Skilte historiske ressurser og
  avviklede tjenester fra støttede læringsbaner. Beslektet generativt KI-
  materiale er en valgfri fortsettelse, ikke en erstatning for klassisk ML.
- **Veiledning for vedlikeholdere**: Oppdatert `AGENTS.md` for å beskrive de faktiske
  miljøene, grensene for innhold som bare gjelder engelsk, kildeoversiktene og validerings-
  ansvaret.

### Rettet

- **Analyse og klargjøring**: Korrigerte statistiske forklaringer, SQL-
  eksempler, pandas-aggregering,/imputeringsatferd, kalenderhåndtering og
  baner som var avhengige av startkatalogen i terminalen. Gjennomsnittsimputering
  forklarer nå korrekt gjennomsnitt per kolonne og kolonner som mangler alle verdier.
- **Tolkning av data**: Skilte mellom artsantall og befolkningstetthet,
  nær truet og truede kategorier, sammenheng og
  årsakssammenheng, samt tekstsentiment og bevis om en persons mentale tilstand.
- **Visualisering og quizer**: Korrigerte forbindelser i referansegrafer,
  tolkning av diagrammer og tvetydige eller feilaktige engelske fasitsvar, samtidig som
  quizidentifikatorer og den tilsiktede starttilstanden ble bevart.
- **Levering**: Erstattet utdatert rutingskonfigurasjon for Static Web Apps,
  bygget det sporede quizresultatet på nytt og styrket kontrollene av PDF-/lenker.
- **Kildeoversikt**: Utelot genererte `artifacts` kataloger, slik at lokal
  valideringsutdata ikke forveksles med pensumkilden.
- **Tjenestekontrakter**: La til en poengberegningsadapter som tar hensyn til modellsignatur,
  strukturerte svar på ugyldige forespørsler, verifiserte metadata for modellartefakter
  og avgrensede ventetider for Azure-operasjoner. Live-bevis holdes atskilt fra
  regresjonstestene for feilhåndtering uten nett.

### Sikkerhetsgrunnlag og konsolidering

- **Sikkerhetsforutsetning**: Dette arbeidet omfatter den tidligere sikkerhetsoppdateringen
  i [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  inkludert `css-what` overstyringen. Denne oppdateringen er en forutsetning, ikke en ny
  sikkerhetsrettelse som introduseres av denne endringsloggen.
- **Sikkerhet for Markdown-avhengigheter**: Avgrenset validatorens matteavhengighet til
  oppdaterte KaTeX 0.18.2 og la til regresjonskontroller for nedarvede tillitsinnstillinger,
  uten å endre den eksisterende kompatibilitetsprofilen for frontend.
- **Én oppdaterings-PR**: Valgte ut komplementære forbedringer fra
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  ble innarbeidet i #877. Duplikatet ble lukket, og grenen og
  historikken ble bevart.
- **Bidragsyternes rettelser ble beholdt**: Den nyttige hensikten med
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  fra @kmsudhir og
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  fra @aman7052 dekkes av den konsoliderte oppdateringen, inkludert
  forklaringen av gjennomsnitt per kolonne. Disse PR-ene ble lukket som erstattet etter
  gjennomgang og bekreftelse, og grenene deres ble bevart.

### Valideringsgrenser

- **Lokale kontroller og live-tjenester er forskjellige ting**: Et vellykket bygg eller en
  SDK-test uten nett dokumenterer ikke Azure-tillatelser, modellregistrering,
  distribuert inferens eller det gjeldende Studio-grensesnittet.
- **Regneark- og nettleseratferd må kjøres for å verifiseres**: Arbeidsbokens struktur er
  ikke bevis på ny beregning, og en vellykket tom nettleserside er ikke
  bevis på at kursrutene og interaksjonene fungerer.
- **Bevis gjelder for en bestemt revisjon**: Registrer nøyaktige kommandoer, programvare-
  versjoner, resultater og uløste kontroller for den testede innleveringen. Bruk
  PR-ens gjeldende dokumentasjon i stedet for å behandle en eldre grønn kjøring som bevis
  for senere redigeringer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->