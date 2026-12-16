# Ändringslogg

Den här ändringsloggen dokumenterar ändringar som riktar sig till deltagare i den engelska kursplanen och
kontrollerna som används för att underhålla den. Börja med den senaste posten om du
återvänder till kursen.

För en väg genom lektionerna kan du använda [studiehandledningen](study_guide.md).
För reproducerbara kommandon och begränsningarna för varje kontroll kan du använda
[VALIDATION.md](VALIDATION.md). En opublicerad post innebär inte att
ändringarna redan har slagits samman eller distribuerats.

## Ej publicerat

Frågor om kursen och installationen ställs nu i
[den särskilda Discord-kanalen](https://aka.ms/foundry/discord).
Reproducerbara buggar och funktionsförfrågningar hör fortfarande hemma i GitHub Issues, och säkerhets
rapporter förblir privata enligt beskrivningen i `SECURITY.md`.

De här uppföljande korrigeringarna för Studio och valideringsanteckningarna ingick inte i
den sammanslagna uppdateringen nedan.

### Uppföljning för Studio

- **PDF-layout**: Sidmarginaler har lagts till och rubriker hålls ihop med efterföljande
  innehåll för att göra den exporterade kursen mer lättläst.
- **Vägledning för inloggning i Studio**: Vägledning för inloggning i en fullständig webbläsare och kontroller har lagts till
  för att säkerställa att Studio använder det godkända kontot, i stället för att anta att det delar CLI-identitet.
  identitet.
- **Valideringsunderlag för modellservering**: En korrigerad uppföljning av den aktiva tjänsten bekräftade giltiga
  och felaktiga förfrågningar via både SDK och autentiserad HTTPS, med verifierad begränsad rensning. Underlag från Studios användargränssnitt hålls separat från dessa
  kontroller av aktiv modellservering och från regressionstesterna för felhantering offline.
  kontroller.
- **Dataöverföring till Studio**: De CSV-baserade instruktionerna för den aktuella guiden har korrigerats
  Tabell (mltable) guiden. Ladda endast upp den förberedda träningsmappen som innehåller
  CSV-filen och dess `MLTable` läsinstruktioner; behåll holdout-data lokalt.
- **Målschemat för klassificering**: Förberedelsehjälparen
  konverterar nu uttryckligen `DEATH_EVENT` till ett heltal i MLTable-instruktionerna. Studio
  avvisade decimaletiketter som härleddes automatiskt, trots att värdena var 0 och 1.
  Korrigeringen bevarar CSV-byten och den undanhållna delmängden; befintliga tillgångar
  behöver en ny version i stället för att de bakomliggande filerna skrivs över. Studio bekräftade
  det korrigerade målet av typen Integer. Genomgången väljer också uppdaterade tillgångar på nytt
  och kontrollerar valideringsvikningarna igen efter ändringar av datavalet.
- **Jobbgränser i Studio**: Gränssnittets minsta tidsgräns på 15 minuter för provkörningar
  och den separata kontrollen för stacking har dokumenterats. SDK:ns provkörningar på fem minuter och
  uttryckliga inaktivering av båda ensemblemetoderna utgör en annan profil;
  varken tidsgränser för sökningar eller ett kluster med minsta storlek noll garanterar ett utgiftstak.
- **Granskning av resultat i Studio**: Navigeringsbaserat underlag har ersatts med ett
  slutfört experiment som skickats in via webbläsaren, tolkning av förväxlingsmatrisen,
  granskning av MLflow-körningen och modellregistrering. De avancerade distributions
  instruktionerna skiljer nu mellan stöd för anpassad poängsättning i Entra/och tillgången till en exakt version av en utvald miljö; en version som inte finns med i listan kräver
  den uttryckliga SDK-reservlösningen, inte en nyare körmiljö som inte har granskats.
  körmiljö.
- **Underlag för modellservering i Studio**: Modellen som tränats i Studio har verifierats via SDK
  och autentiserad HTTPS med giltiga och felaktiga förfrågningar. Webbläsarens
  Test-panel visade i stället ett nätverksfel; genomgången dokumenterar den här
  olösta vägen i användargränssnittet utan att hävda att tjänstekontroller bevisar webbläsar
  inferens eller förespråka svagare autentisering.

## 2026-12-11

Den engelska uppdateringen slogs samman den
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Den behåller den befintliga strukturen med 20 lektioner och det klassiska Azure Machine Learning
spåret, samtidigt som exempel, förklaringar och validering uppdateras.

Översättningar och genererade översättningsavsnitt ingår inte i den här uppdateringen.
Befintliga övningar för deltagare förblir övningar: avsiktliga TODO-kommentarer fylls inte i
bara för att automatiska kontroller ska godkännas.

### Tillagt

- **En studiehandledning för nybörjare**: En tioveckorsplan, kontrollpunkter för lektionerna, gradvis mer avancerade
  Python-exempel, förklaringar till övningar och valfria fortsättningskurser från Microsoft för
  nybörjare.
- **Uttrycklig valideringstäckning**: Inventeringar skiljer mellan körbara
  referenser, övningsmiljöer, tomma startprojekt och separata sökvägar för/R i molnet.
  Körning av notebook-filer använder nya kärnor och skriver resultat utanför
  utcheckningen.
- **Regressionstester**: Tester täcker introduktionsskript, lokala SQL-fixturer,
  statistik, pandas-förberedelser, R-beräkningar, diagram, frågesporter, webbläsar
  rutter, grafbeteende, PDF-leverans och Azure SDK-kontrakt offline.
- **Kvalitetsgrindar för Markdown och arbetsflöden**: Kontroller som endast gäller engelska granskar dokumentens
  struktur och lokala referenser. PR-kontroller verifierar också arbetsflödeskontrakt,
  arbetsflödessyntax och rensning av webbläsaren vid fel.
- **Kontroller med en riktig kalkylbladsmotor**: Tillfälliga kopior av arbetsböcker
  beräknas om och deras diagram återges i en Linux-profil för CI; fall med ändrade indata
  upptäcker inaktuella formelresultat och diagramserier.
- **Validering av NoSQL vid behov**: En separat Cosmos SDK-profil och körmiljö kontrollerar
  lektionens importer, frågor och avvisningsfall. PR:ar kör endast kontroller för isolering av den offlinebaserade
  fixturen/; testning mot en aktiv tjänst kräver ett auktoriserat, särskilt
  mål och ett uttryckligt ansvar för rensning.
- **Reproducerbara profiler**: Kontroller i Linux och Windows omfattar Python 3.12, 3.13
  och den exakta undervisningsbaslinjen 3.13.5, samt en separat kompatibilitetskontroll för pandas 3
  Den äldre, exakta baslinjen är ingen rekommendation att
  undvika aktuella säkerhetsuppdateringar.

### Ändrat

- **Klassiska Azure ML-lektioner**: Det föråldrade arbetsflödet för SDK v1 har ersatts med
  SDK v2-klienter, versionshanterade datainmatningar, begränsade AutoML-jobb och autentiserade
  slutpunktskontrakt. Behörigheter i molnet, kvoter, gränser för körmiljöer och
  rensning har gjorts tydliga.
- **Vägledning för lärande**: Instruktioner för installation, felsökning och lärare har uppdaterats,
  inklusive information om att ingen Dev Container finns incheckad,
  hur frågesportutvecklingen fungerar i nuläget och Docsifys nätverksbehov.
- **Verktygs- och tjänstekontext**: Historiska resurser och
  avvecklade tjänster har skilts från utbildningsvägar som stöds. Relaterat material om generativ AI
  är en valfri fortsättning, inte en ersättning för klassisk ML.
- **Vägledning för underhållare**: Uppdaterad `AGENTS.md` för att beskriva de faktiska
  miljöerna, gränserna för engelskspråkigt innehåll, källinventeringarna och validerings
  ansvaret.

### Åtgärdat

- **Analys och förberedelser**: Statistiska förklaringar och SQL
  exempel har korrigerats, liksom pandas-aggregering,/beteendet vid imputering, kalenderhantering och
  sökvägar som var beroende av vilken katalog terminalen startades från. Imputering med medelvärde
  förklarar nu korrekt medelvärden per kolumn och helt saknade kolumner.
- **Tolkning av data**: Antal arter har skilts från populationstäthet,
  nära hotad från hotade kategorier, samband från
  orsakssamband och textsentiment från belägg för en persons sinnestillstånd.
- **Visualisering och frågesporter**: Referensgrafförbindelser har korrigerats, liksom
  diagramtolkning och tvetydiga eller felaktiga engelska svarsalternativ, samtidigt som
  frågeidentifierare och det avsiktliga startläget har bevarats.
- **Leverans**: Den föråldrade routningskonfigurationen för Static Web Apps har ersatts,
  det versionshanterade frågesportsresultatet har byggts om och kontrollerna av PDF-/länkar har stärkts.
- **Källinventering**: Genererade `artifacts` kataloger har uteslutits så att lokala
  valideringsresultat inte förväxlas med kursmaterialets källor.
- **Kontrakt för modellservering**: En poängsättningsadapter som tar hänsyn till modellsignaturer har lagts till,
  liksom strukturerade svar på ogiltiga förfrågningar, verifierade metadata för modellartefakter
  och begränsade väntetider för Azure-åtgärder. Underlag från aktiva tjänster hålls åtskilt från
  regressionstesterna för felhantering offline.

### Säkerhetsbaslinje och konsolidering

- **Säkerhetsförutsättning**: Det här arbetet omfattar den tidigare säkerhetsuppdateringen
  i [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  inklusive `css-what` åsidosättningen. Den uppdateringen är en förutsättning, inte en ny
  säkerhetskorrigering som införs i den här ändringsloggen.
- **Säkerhet för Markdown-beroenden**: Validerarens beroende av matematikbiblioteket har begränsats till
  den korrigerade KaTeX 0.18.2, och regressionstester för ärvda trust-inställningar har lagts till
  utan att ändra den befintliga kompatibilitetsprofilen för frontend.
- **En uppdaterings-PR**: Utvalda kompletterande förbättringar från
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  införlivades i #877. Dubbletten stängdes och dess gren och
  historik bevarades.
- **Bidragsgivares korrigeringar behållna**: Den användbara avsikten med
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  från @kmsudhir och
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  från @aman7052 omfattas av den konsoliderade uppdateringen, inklusive
  förklaringen av medelvärde per kolumn. Dessa PR:ar stängdes som ersatta efter
  granskning och bekräftelse, och deras grenar bevarades.

### Valideringens begränsningar

- **Lokala kontroller och aktiva tjänster är olika saker**: Ett godkänt bygge eller
  ett SDK-test offline bekräftar inte Azure-behörigheter, modellregistrering,
  distribuerad inferens eller det aktuella Studio-gränssnittet.
- **Kalkylblads- och webbläsarbeteende måste köras**: Arbetsbokens struktur
  bevisar inte att beräkningarna har uppdaterats, och en tom webbläsarsida som visas utan fel bevisar inte
  att kursens rutter och interaktioner fungerar.
- **Underlag gäller en viss revision**: Anteckna exakta kommandon, programvaru
  versioner, resultat och olösta kontroller för den testade incheckningen. Använd
  PR:ens aktuella underlag i stället för att se en äldre lyckad körning som bevis
  för senare ändringar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->