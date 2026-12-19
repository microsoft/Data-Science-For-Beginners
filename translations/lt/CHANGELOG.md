# Pakeitimų žurnalas

Šiame pakeitimų žurnale aprašomi mokiniams skirti anglų kalbos mokymo programos pakeitimai ir
patikros, naudojamos jai prižiūrėti. Jei grįžtate prie kurso, pradėkite nuo naujausio įrašo,
o tada tęskite kursą.

Jei norite pasirinkti mokymosi kelią, naudokitės [mokymosi vadovu](study_guide.md).
Jei reikia atkuriamų komandų ir informacijos apie kiekvienos patikros ribas, naudokitės
[VALIDATION.md](VALIDATION.md). Neišleistas įrašas nereiškia, kad
pakeitimai jau buvo sujungti arba įdiegti.

## Dar neišleista

Kurso ir sąrankos klausimams dabar skirtas
[specialus „Discord“ kanalas](https://aka.ms/foundry/discord).
Apie atkuriamas klaidas ir funkcijų užklausas toliau pranešama „GitHub Issues“, o saugumo
pranešimai ir toliau lieka privatūs, kaip aprašyta `SECURITY.md`.

Šie papildomi Studio pataisymai ir validavimo pastabos nebuvo įtraukti į
toliau aprašytą sujungtą atnaujinimą.

### Papildomi Studio pataisymai

- **PDF maketas**: Pridėtos paraštės šonuose, o antraštės paliekamos kartu su toliau pateikiamu
  turiniu, kad eksportuotas kursas būtų lengviau skaitomas.
- **Prisijungimo prie Studio gairės**: Pridėtos išsamios prisijungimo per visą naršyklės langą gairės ir patikros,
  užtikrinančios, kad Studio naudoja patvirtintą paskyrą, o ne daroma prielaida, jog ji turi tą patį CLI
  naudotojo tapatybės kontekstą.
- **Aptarnavimo validavimo įrodymai**: Patikslintas papildomas tiesioginės aplinkos patikrinimas patvirtino galiojančių
  ir netinkamai suformuotų užklausų apdorojimą per SDK ir autentifikuotą HTTPS, o apribotos apimties išvalymas buvo patikrintas. Studio naudotojo sąsajos įrodymai lieka atskirti nuo šių
  tiesioginio aptarnavimo patikrų ir neprisijungus atliekamų klaidų apdorojimo regresinių patikrų.
  Tiesioginio aptarnavimo patikrų.
- **Duomenų įkėlimas į Studio**: Pataisytos tik CSV formato instrukcijos, skirtos dabartiniam
  Table (mltable) vedliui. Įkelkite tik paruoštą mokymo aplanką, kuriame yra
  CSV failas ir jo `MLTable` skaitymo instrukcijos; kontrolinius duomenis palikite vietoje.
- **Klasifikavimo tikslinio kintamojo schema**: Duomenų paruošimo pagalbinė priemonė dabar aiškiai
  konvertuoja `DEATH_EVENT` į sveikąjį skaičių pagal MLTable instrukcijas. Studio
  atmetė automatiškai nustatytas dešimtaines žymas, nors jų reikšmės buvo 0 ir 1.
  Pataisymas išsaugo CSV baitus ir atidėtąjį duomenų poaibį; esami ištekliai
  turi būti pateikti kaip nauja versija, o ne perrašant juos pagrindžiančius failus. Studio patvirtino
  pataisytą Integer tikslinį kintamąjį. Apžvalgoje taip pat iš naujo pasirenkami atnaujinti ištekliai
  ir, pakeitus duomenų pasirinkimą, dar kartą patikrinami validavimo skaidiniai.
- **Studio darbo apribojimai**: Aprašytas sąsajoje taikomas mažiausias 15 minučių bandomojo darbo
  laiko limitas ir atskiras stekinimo valdiklis. SDK penkių minučių bandomieji darbai ir
  aiškus abiejų ansamblio metodų išjungimas yra kitas nustatymų profilis;
  nei paieškos laiko limitai, nei nulinis minimalus klasterio dydis negarantuoja išlaidų ribos.
- **Studio rezultatų peržiūra**: Vietoj vien navigacijos įrodymų pateiktas
  užbaigtas eksperimentas, pateiktas per naršyklę, painiavos matricos interpretacija,
  MLflow vykdymo aplinkos peržiūra ir modelio registravimas. Išplėstinio diegimo
  instrukcijose dabar atskiriamas Entra/pasirinktinio vertinimo palaikymas nuo tikslios kuruojamos aplinkos versijos
  prieinamumo; jei versija nepateikta sąraše, reikia aiškiai naudoti SDK pakaitinį variantą, o ne neperžiūrėtą naujesnę vykdymo aplinką.
  Aiškiai nurodytas SDK pakaitinis variantas, o ne neperžiūrėta naujesnė vykdymo aplinka.
- **Studio aptarnavimo įrodymai**: Per SDK ir autentifikuotą HTTPS patikrintas Studio parengtas modelis, naudojant galiojančias
  ir netinkamai suformuotas užklausas. Naršyklės
  Test skydelyje vietoj to buvo rodoma tinklo klaida; apžvalgoje aprašytas šis
  neišspręstas naudotojo sąsajos veikimo kelias, neteigant, kad paslaugos patikros įrodo naršyklėje atliekamą
  išvadų pateikimą, ir nesiūlant silpnesnio autentifikavimo.

## 2026-12-11

Angliškosios versijos atnaujinimas buvo sujungtas
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Jis išlaiko esamą 20 pamokų struktūrą ir klasikinį Azure Machine Learning
mokymosi kelią, kartu atnaujindamas pavyzdžius, paaiškinimus ir validavimą.

Vertimai ir automatiškai sugeneruoti vertimų skyriai į šį atnaujinimą neįtraukti.
Esami mokinių pratimai ir toliau lieka pratimais: tyčia palikti TODO įrašai neužpildomi
vien tam, kad būtų sėkmingai įvykdytos automatinės patikros.

### Pridėta

- **Pradedančiųjų mokymosi vadovas**: Dešimties savaičių mokymosi kelias, pamokų kontroliniai taškai, nuosekliai sudėtingėjantys
  Python pavyzdžiai, pratimų paaiškinimai ir pasirenkami tęstiniai „Microsoft“
  kursai pradedantiesiems.
- **Aiški validavimo aprėptis**: Inventoriuose atskiriamos vykdomos
  nuorodos, pratimų sąrankos, tušti pradiniai failai ir atskiri R/debesijos keliai.
  Užrašinės vykdomos naudojant naujus branduolius, o rezultatai įrašomi už
  kodo saugyklos ribų.
- **Regresinės patikros**: Testai apima įvadinius scenarijus, vietinius SQL duomenų rinkinius,
  statistiką, pandas paruošimą, R skaičiavimus, diagramas, viktorinas, naršyklės
  maršrutus, grafų veikimą, PDF pateikimą ir neprisijungus tikrinamas Azure SDK sutartis.
- **Markdown ir darbo eigos kokybės patikros**: Tik anglų kalba atliekamos patikros apima dokumento
  struktūrą ir vietines nuorodas. PR patikromis taip pat tikrinamos darbo eigos sutartys,
  darbo eigos sintaksė ir naršyklės išvalymas klaidos atveju.
- **Patikros naudojant tikrą skaičiuoklių programą**: Laikinos darbaknygių kopijos
  perskaičiuojamos, o jų diagramos atvaizduojamos Linux CI profilyje; pakeistų įvesčių
  atvejais aptinkami pasenę formulių rezultatai ir diagramų duomenų sekos.
- **Pasirenkamas NoSQL validavimas**: Atskiras Cosmos SDK profilis ir vykdyklė tikrina
  pamokos importus, užklausas ir atmetimo atvejus. PR vykdomos tik neprisijungus atliekamos
  bandomųjų duomenų rinkinio/izoliavimo patikros; tiesioginiams bandymams reikia patvirtinto specialiai tam skirto
  tikslo ir aiškiai nustatytos atsakomybės už išvalymą.
- **Atkuriami profiliai**: Linux ir Windows patikros apima Python 3.12, 3.13
  ir tikslią 3.13.5 mokymo versiją, taip pat atskirą pandas 3
  suderinamumo patikrą. Senesnė tiksli versija nereiškia rekomendacijos
  vengti dabartinių saugumo pataisų.

### Pakeista

- **Klasikinės Azure ML pamokos**: Pasenusi SDK v1 darbo eiga pakeista
  SDK v2 klientais, versijuotomis duomenų įvestimis, ribotais AutoML darbais ir autentifikuotų
  galinių punktų sutartimis. Aiškiai nurodyti debesijos leidimai, kvotos, vykdymo aplinkos apribojimai ir
  išvalymas.
- **Mokymosi gairės**: Atnaujintos sąrankos, trikčių šalinimo ir mokytojų
  instrukcijos, įskaitant informaciją apie tai, kad saugykloje nėra Dev Container,
  dabartinį viktorinų kūrimo veikimą ir Docsify tinklo poreikius.
- **Įrankių ir paslaugų kontekstas**: Atskirti istoriniai ištekliai ir
  nebenaudojamos paslaugos nuo palaikomų mokymosi kelių. Susijusi generatyvinio DI
  medžiaga yra pasirenkamas tęsinys, o ne klasikinio ML pakaitalas.
- **Prižiūrėtojų gairės**: Atnaujinta `AGENTS.md` taip, kad aprašytų faktines
  aplinkas, tik anglų kalba taikomas ribas, šaltinių inventorius ir validavimo
  atsakomybes.

### Pataisyta

- **Analizė ir paruošimas**: Pataisyti statistiniai paaiškinimai, SQL
  pavyzdžiai, pandas agregavimo/ir trūkstamų reikšmių įrašymo elgsena, kalendoriaus apdorojimas bei
  keliai, kurie priklausė nuo to, kuriame kataloge buvo atidarytas terminalas. Dabar teisingai paaiškinama, kad trūkstamos reikšmės užpildomos kiekvieno stulpelio vidurkiu, o visiškai tušti stulpeliai apdorojami atskirai.
  Dabar teisingai paaiškinama, kad trūkstamos reikšmės užpildomos kiekvieno stulpelio vidurkiu, o visiškai tušti stulpeliai apdorojami atskirai.
- **Duomenų interpretavimas**: Atskirtas rūšių skaičius nuo populiacijos
  tankio, Near Threatened kategorija nuo nykstančių kategorijų, sąsaja nuo
  priežastingumo ir teksto nuotaikos analizė nuo įrodymų apie asmens psichikos būklę.
- **Vizualizacija ir viktorinos**: Pataisytos nuorodų grafiko jungtys,
  diagramų interpretacija ir dviprasmiški arba neteisingi angliški atsakymų variantai, kartu
  išsaugant viktorinų identifikatorius ir tyčia paliekamą pradinę būseną.
- **Pateikimas**: Pasenusi Static Web Apps maršrutizavimo konfigūracija pakeista,
  iš naujo sugeneruota sekama viktorinų išvestis ir sustiprintos PDF/nuorodų patikros.
- **Šaltinio inventorius**: Neįtraukti sugeneruoti `artifacts` katalogai, kad vietinės
  tikrinimo išvestis nebūtų palaikyta mokymo programos šaltiniu.
- **Aptarnavimo sutartys**: Pridėtas įvertinimo adapteris, atsižvelgiantis į modelio parašą,
  struktūrizuoti netinkamų užklausų atsakymai, patikrinti modelio artefaktų metaduomenys
  ir apribotas Azure operacijų laukimo laikas. Tiesioginiai įrodymai atskirti nuo
  neprisijungus vykdomų klaidų apdorojimo regresinių testų.

### Saugumo pagrindas ir konsolidavimas

- **Saugumo prielaida**: Į šį darbą įtrauktas ankstesnis saugumo naujinimas
  iš [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  įskaitant `css-what` perrašymą. Šis naujinimas yra būtina sąlyga, o ne nauja
  saugumo pataisa, įtraukta į šį pakeitimų žurnalą.
- **Markdown priklausomybės saugumas**: Apribota validatoriaus matematinė priklausomybė iki
  pataisytos KaTeX 0.18.2 versijos ir pridėti regresiniai patikrinimai paveldėtiems patikimumo
  nustatymams, nekeičiant esamo sąsajos suderinamumo profilio.
- **Vienas atnaujinimo PR**: Pasirinkti vienas kitą papildantys patobulinimai iš
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  buvo įtraukti į #877. Pasikartojantis PR uždarytas, išsaugant jo šaką ir
  istoriją.
- **Išsaugoti bendradarbių pataisymai**: Naudingas sumanymas
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  iš @kmsudhir ir
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  iš @aman7052 įgyvendintas konsoliduotame atnaujinime, įskaitant
  stulpelių vidurkio paaiškinimą. Po peržiūros ir patvirtinimo šie PR buvo uždaryti kaip pakeisti naujesniais,
  išsaugant jų šakas.

### Patvirtinimo ribos

- **Vietiniai patikrinimai ir tiesioginės paslaugos skiriasi**: Sėkmingas kūrimas arba
  neprisijungus vykdomas SDK testas nepatvirtina Azure teisių, modelio registracijos,
  įdiegtos išvados ar dabartinės Studio sąsajos.
- **Skaičiuoklių ir naršyklės veikimą reikia patikrinti vykdant**: Darbaknygės struktūra
  neįrodo perskaičiavimo, o sėkmingai atvertas tuščias naršyklės puslapis neįrodo,
  kad kurso maršrutai ir sąveikos veikia.
- **Įrodymai taikomi konkrečiai revizijai**: Užfiksuokite tikslias komandas, programinės įrangos
  versijas, rezultatus ir neišspręstus patikrinimus testuotam pakeitimui. Naudokite
  dabartinius PR įrodymus, o ne laikykite senesnį sėkmingą vykdymą įrodymu
  vėlesniems pakeitimams.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->