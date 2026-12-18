# Muudatuste logi

See muudatuste logi kajastab õppijatele nähtavaid muudatusi inglise õppekavas ja
selle hooldamiseks kasutatavaid kontrolle. Kui naased kursusele,
alusta uusimast sissekandest.

Õppetundide läbimiseks kasuta [õppejuhendit](study_guide.md).
Korratavate käskude ja iga kontrolli piirangute kohta vaata
[VALIDATION.md](VALIDATION.md). Väljalaskmata kirje ei tähenda, et
muudatused on juba ühendatud või juurutatud.

## Väljalaskmata

Kursust ja seadistamist puudutavad küsimused esitatakse nüüd
[spetsiaalses Discordi kanalis](https://aka.ms/foundry/discord).
Korratavad vead ja funktsioonitaotlused esitatakse endiselt GitHub Issues'is ning turbe
teated jäävad privaatseks, nagu on kirjeldatud failis `SECURITY.md`.

Neid Studio järelparandusi ja valideerimismärkmeid ei kaasatud
allpool kirjeldatud ühendatud värskendusse.

### Studio järelparandused

- **PDF-i küljendus**: Lisati külgveerised ning pealkirjad jäeti kokku järgneva
  sisuga, et eksporditud kursust oleks lihtsam lugeda.
- **Studio sisselogimisjuhised**: Lisati juhised ja kontrollid täieliku brauseri kaudu sisselogimiseks,
  et Studio kasutaks heakskiidetud kontot, selle asemel et eeldada selle CLI-ga sama
  identiteeti.
- **Esitamise valideerimistõendid**: Parandatud reaalajas järelkontroll kinnitas kehtivad
  ja vigased päringud nii SDK kui ka autentitud HTTPS-i kaudu, ning kontrollis piiratud ulatusega puhastamist. Studio kasutajaliidese tõendid jäävad eraldi
  reaalajas esitamise kontrollidest ja võrguühenduseta veakäsitluse regressioonidest.
  Need ei ole osa reaalajas esitamise kontrollidest ega võrguühenduseta veakäsitluse regressioonidest.
- **Studio andmete üleslaadimine**: Parandati ainult CSV-d puudutavaid juhiseid praeguse
  Table (mltable) viisardi jaoks. Laadi üles ainult ettevalmistatud treeningkaust, mis sisaldab
  CSV-faili ja selle `MLTable` lugemisjuhiseid; hoia holdout-andmed kohalikuna.
- **Klassifitseerimise sihtskeem**: Ettevalmistusabiline teisendab nüüd sõnaselgelt
  teisendab `DEATH_EVENT` täisarvuks MLTable'i juhistes. Studio
  lükkas tagasi tuletatud kümnendmurrulised sildid, kuigi nende väärtused olid 0 ja 1.
  Parandus säilitab CSV-baidid ja eraldatud jaotuse; olemasolevad varad
  vajavad uut versiooni, mitte tagavarafailide ülekirjutamist. Studio kinnitas
  parandatud Integer-sihtväärtuse. Läbivaatus valib uuendatud varad uuesti
  ja kontrollib pärast andmete valiku muutmist valideerimisvoldid uuesti.
- **Studio tööde piirangud**: Dokumenteeriti liidese 15-minutiline minimaalne katse
  ajalõpp ja eraldi stacking-juhtelement. SDK viieminutilised katsed ja mõlema koondamismeetodi
  selgesõnaline keelamine moodustavad teistsuguse profiili;
  ei otsingu ajalõpud ega nullist algav klastri miinimum taga kululimiiti.
- **Studio tulemuste ülevaatus**: Ainult navigeerimist tõendavad andmed asendati
  brauseri kaudu esitatud ja lõpetatud katse, segadusmaatriksi tõlgenduse,
  MLflow käitusaja ülevaatuse ja mudeli registreerimisega. Täpsemad juurutusjuhised
  eristavad nüüd Entra/kohandatud hindamise tuge sellest, kas saadaval on
  täpne kureeritud keskkonnaversioon; loendis puuduv versioon nõuab
  selgesõnalist SDK varuvarianti, mitte ülevaatamata uuemat käituskeskkonda.
- **Studio esitamise tõendid**: Studio treenitud mudelit kontrolliti SDK
  ja autentitud HTTPS-i kaudu kehtivate ja vigaste päringutega. Brauseri
  Test-paneel näitas aga võrgutõrget; läbivaatus dokumenteerib selle
  lahendamata kasutajaliidese tee, väitmata, et teenuse kontrollid tõendavad brauseri
  järeldamist või soovitavad nõrgemat autentimist.

## 2026-12-11

Ingliskeelne värskendus ühendati
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
See säilitab senise 20 õppetunniga struktuuri ja klassikalise Azure Machine Learningu
õpitee, uuendades samal ajal näiteid, selgitusi ja valideerimist.

Tõlked ja automaatselt loodud tõlkejaotised ei kuulu sellesse värskendusse.
Olemasolevad õppijaülesanded jäävad ülesanneteks: tahtlikke TODO-sid ei täideta
lihtsalt selleks, et automaatsed kontrollid läbi läheksid.

### Lisati

- **Algajatele mõeldud õppejuhend**: Kümnenädalane õpitee, õppetundide kontrollpunktid, järk-järgult keerukamad
  Pythoni näited, harjutuste selgitused ja valikulised jätkukursused Microsofti
  algajatele.
- **Selgesõnaline valideerimise katvus**: Nimekirjades eristatakse käivitatavaid
  viiteid, harjutuste seadistusi, tühje alustusi ning eraldi R-i/pilveradu.
  Märkmikke käitatakse värsketes tuumades ja tulemused kirjutatakse väljapoole
  väljavõttekausta.
- **Regressioonikontrollid**: Testid hõlmavad sissejuhatavaid skripte, kohalikke SQL-i testandmeid,
  statistikat, pandase andmete ettevalmistust, R-arvutusi, diagramme, viktoriine, brauseri
  marsruute, graafiku käitumist, PDF-i tarnet ja võrguühenduseta Azure SDK lepinguid.
- **Markdowni ja töövoo kvaliteediväravad**: Ainult ingliskeelsed kontrollid hõlmavad dokumentide
  struktuuri ja kohalikke viiteid. PR-kontrollid kontrollivad ka töövoo lepinguid,
  töövoo süntaksit ja brauseri puhastamist tõrke korral.
- **Tegelikud arvutustabelimootori kontrollid**: Ajutiste töövihikute koopiad
  arvutatakse uuesti ning nende diagrammid renderdatakse Linuxi CI-profiilis; muudetud sisenditega
  juhud tuvastavad aegunud valemitulemused ja diagrammide andmeseeriad.
- **Valikuline NoSQL-i valideerimine**: Eraldi Cosmos SDK profiil ja käivitaja kontrollivad
  õppetunni importimisi, päringuid ja tagasilükkamise juhtumeid. PR-id käivitavad ainult võrguühenduseta
  testandmestiku/isoleerimiskontrollid; reaalajas testimiseks on vaja volitatud spetsiaalset
  sihtmärki ja selgesõnaliselt määratud puhastamise eest vastutajat.
- **Korratavad profiilid**: Linuxi ja Windowsi kontrollid hõlmavad Python 3.12 ja 3.13
  ning täpset õpetamisel kasutatavat baastaset 3.13.5, samuti eraldi pandas 3
  ühilduvuskontrolli. Vanem täpne baastase ei tähenda soovitust
  vältida praeguseid turvapaiku.

### Muudeti

- **Klassikalise Azure ML-i õppetunnid**: Aegunud SDK v1 töövoog asendati
  SDK v2 klientide, versioonitud andmesisendite, piiratud AutoML-i tööde ja autentitud
  lõpp-punktilepingutega. Pilveõigused, kvoot, käitusaja piirangud ja
  puhastamine jäeti selgesõnaliseks.
- **Õppimisjuhised**: Uuendati seadistamise, tõrkeotsingu ja õpetajate
  juhiseid, sealhulgas märget, et Dev Containerit pole hoidlasse lisatud,
  praegust viktoriinide arenduskäitumist ja Docsify võrgunõudeid.
- **Tööriistade ja teenuste kontekst**: Ajaloolised ressursid ja
  kasutuselt kõrvaldatud teenused eristati toetatud õpiteedest. Seotud generatiivse tehisintellekti
  materjal on valikuline jätk, mitte klassikalise ML-i asendus.
- **Hooldaja juhised**: Uuendati `AGENTS.md` kirjeldamaks tegelikke
  keskkondi, ainult ingliskeelseid piire, lähtekoodide nimekirju ja valideerimise
  kohustusi.

### Parandati

- **Analüüs ja ettevalmistus**: Parandati statistilisi selgitusi, SQL-i
  näiteid, pandase koondamist,/imputatsiooni käitumist, kalendri käsitlemist ja
  radu, mis sõltusid terminali algsest töökataloogist. Keskmise väärtusega imputatsioon
  selgitab nüüd õigesti veerupõhiseid keskmisi ja täielikult puuduvaid veerge.
- **Andmete tõlgendamine**: Eristati liikide arvukust populatsiooni
  tihedusest, kategooriat „Near Threatened” ohustatud kategooriatest, seost
  põhjuslikkusest ning teksti sentimenti tõenditest inimese vaimse seisundi kohta.
- **Visualiseerimine ja viktoriinid**: Parandati viitegraafiku ühendusi,
  diagrammide tõlgendamist ning mitmetimõistetavaid või valesid ingliskeelseid vastusevariante,
  säilitades viktoriini identifikaatorid ja tahtlikult algseisus olevad failid.
- **Tarnimine**: Aegunud Static Web Apps marsruutimise konfiguratsioon asendati,
  jälgitav viktoriiniväljund ehitati uuesti ja PDF-i/linkide kontrolle tugevdati.
- **Lähtekoodide nimekiri**: Genereeritud kataloogid jäeti välja, `artifacts` et kohalikku
  valideerimisväljundit ei peetaks õppekava lähtefailiks.
- **Esitamise lepingud**: Lisati mudeli signatuurist lähtuv hindamisadapter,
  struktureeritud vastused vigastele päringutele, kontrollitud mudeliartefaktide metaandmed
  ja Azure'i toimingute piiratud ooteajad. Reaalajas tõendid jäävad eraldi
  võrguühenduseta veakäsitluse regressioonidest.

### Turvabaas ja koondamine

- **Turbe eeltingimus**: See töö hõlmab varasemat turvavärskendust
  PR-is [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  sealhulgas `css-what` alistuse. See värskendus on eeltingimus, mitte uus
  turvaparandus, mille see muudatuste logi sisse tõi.
- **Markdowni sõltuvuste ohutus**: Valideerija matemaatikasõltuvus piirati versiooniga
  parandatud KaTeX 0.18.2 ning lisati regressioonikontrollid päritud usaldusseadete jaoks,
  muutmata olemasolevat esiotsa ühilduvusprofiili.
- **Üks värskendus-PR**: Valiti välja täiendavad täiustused PR-ist
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  ja liideti PR-iga #877. Duplikaat suleti, säilitades selle haru ja
  ajaloo.
- **Kaastööliste parandused säilitati**: PR-i kasulik eesmärk
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  autorilt @kmsudhir ja
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  autorilt @aman7052 on kaetud koondatud värskendusega, sealhulgas
  veerupõhise keskmise selgitus. Need PR-id suleti pärast
  ülevaatamist ja kinnitamist asendatutena, säilitades nende harud.

### Valideerimise piirid

- **Kohalikud kontrollid ja reaalajas teenused on eri asjad**: Läbinud järk või
  võrguühenduseta SDK-test ei tõenda Azure'i õigusi, mudeli registreerimist,
  juurutatud järeldamist ega Studio praegust liidest.
- **Arvutustabeli ja brauseri käitumist tuleb käivitades kontrollida**: Töövihiku struktuur
  ei tõenda ümberarvutamist ning edukalt avanev tühi brauserileht ei tõenda,
  et kursuse marsruudid ja interaktsioonid toimivad.
- **Tõendid kehtivad kindla versiooni kohta**: Testitud sissekande jaoks tuleb kirja panna täpsed käsud, tarkvara
  versioonid, tulemused ja lahendamata kontrollid. Kasuta
  PR-i praeguseid tõendeid, mitte ära pea vana edukat käivitust tõendiks
  hilisemate muudatuste kohta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->