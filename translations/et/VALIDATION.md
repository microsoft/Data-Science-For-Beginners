# Ingliskeelse kursuse valideerimine

Kursus sisaldab käivitatavaid viitenäiteid, tahtlikult lõpetamata õppija
harjutusi ja tegevusi, milleks on vaja brauserit, arvutustabelit, R-i või Azure’i kontot.
Neid tuleb kontrollida erinevalt. Pythoni edukas importimine või JavaScripti järk
ei tõesta, et kõik õppetunnid töötavad.

Järgi esmalt faili [INSTALLATION.md](INSTALLATION.md) . Kasuta eraldatud Pythoni keskkonda
ja hoidlasse lisatud sõltuvusprofiili. Kohalik profiil on eraldi
[Azure Machine Learningu SDK profiilist](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Pilveõpe jääb Azure ML Studios ja SDK v2-s klassikaliseks tabelandmete masinõppeks,
mitte üleminekuks mõnele teisele tehisintellekti platvormile.

## Ainult ingliskeelne ulatus

`scripts/english-manifest.json` tuvastab ingliskeelse õppetunni ja selle tarne
allikad. `scripts/python-assets.json` liigitab märkmikud rolli ja käivitamise
nõuete järgi. Kaasa autori koostatud ingliskeelne viktoriinide kataloog kausta
`quiz-app/src/assets/translations/en`alla; välista kõik mitteingliskeelsed kataloogid,
juurkausta/pesastatud tõlkekataloog ning `translated_images`.
loodud `artifacts` kataloogid, et kohalikku valideerimisväljundit
ei loetaks õppekava allikmaterjaliks.

Ära täida õpilaste TODO-sid ainult selleks, et käivitamine edukalt läbiks. Ära paranda
ettevalmistusülesande tahtlikult vigast HTML-vormi nii, nagu oleks see
viitelahendus. Ära muuda juurkausta failides loodud tõlkejaotisi.
Ingliskeelse vara lisamisel uuenda selle inventari ja vastuvõtukontrolle.

## Kohalikud Pythoni näited

Käivita hoidla juurkataloogist:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Näitetestid käivitavad skriptid hoidla juurkataloogist, oma kataloogist
ja sõltumatust kataloogist; need kontrollivad sisukaid tulemusi ja kuut tegelikku PNG
faili. Samuti testitakse Windowsi ümbersuunatud väljundit ja linnu töövoo
interaktiivset/ning mitteinteraktiivset režiimi. Loodud failid jäävad ajutisse kataloogi.

Lukustatud profiil lahendati Windowsis/Pythoni versiooniga 3.13; ainult Windowsis kasutatavad sõltuvused
on vastavalt märgistatud. CI installib selle puhtasse Linuxi ja Windowsi keskkonda
täpse õppetöö baastaseme CPython 3.13.5 ning praeguste versioonide 3.12/ja 3.13 hooldusväljaannete jaoks. Vanem baastase ei ole turvauuenduse soovitus; vaata faili
hooldusväljaannete jaoks. Vanem baastase ei ole turvauuenduse soovitus; vaata faili
[INSTALLATION.md](INSTALLATION.md). Märgi tegelik interpretaatori versioon ja
iga töö tulemus, selle asemel et järeldada ühilduvust teistsuguse kohaliku käivituse põhjal.
`requirements.in` dokumenteerib otseste sõltuvuste versioonivahemikud; hooldajad peaksid muudatused lahendama
ja neid teadlikult testima, mitte kogu keskkonna versioonipiiranguid eemaldama, et parandada
ühte paketti. Selles õppeprofiilis on pandas 2.3 lukustatud. Eraldi Linuxi/CPython 3.13.5
ühilduvustöö uuendab ainult pandas’e praegusele 3.x väljalaskele ning käivitab
samad kontrollid õppe lukustusfaili muutmata. Teata selle töö tegelikust
pandas’e versioonist ja tulemusest eraldi.

## Värske tuumaga märkmikud

Valideeri esmalt struktuur ja teata iga vara roll:

```console
python scripts/validate_notebooks.py
```

Käivita ülevaadatud kohalikud Pythoni viitemärkmikud:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Kasuta `--only <path-fragment>` kitsamaks korduskäivituseks. Käivitaja kasutab selle interpretaatori
tuuma, mitte suvalist kasutaja installitud Jupyteri tuuma. See kopeerib tugivarad
ajutisse kataloogi, käivitab märkmikud igaühe deklareeritud asukohast,
piirab lahtrite käitusaega ning salvestab käivitatud märkmikud ja `notebook-results.json`
väljapoole lähtekoodihoidlat. See ei kirjuta käitamise väljundeid õppetundide lähtefailidesse.

Ootamatud vead põhjustavad käivituse nurjumise. Andmete ettevalmistamise õppetunni tahtlik
õpetlik erand tuvastatakse lahtri ja eranditüübi järgi; see ei anna luba
lubada kõiki vigu. Installimise/käsulahtrid kohalikus käitusteekonnas tagasi lükatakse. Enne analüüsi käivitamist installi sõltuvused.
teekonnas tagasi lükatakse. Enne analüüsi käivitamist installi sõltuvused.

Teata täpselt **läbitud**, **nurjunud**, **blokeeritud**, **tahtliku harjutuse**, või
**struktuurikontrolli läbimise** tulemuse kohta. Struktuurikontrolli läbimine ei tõenda käivitamist.
Pilve- ja R-märkmikud jäävad Pythoni käivitajas blokeerituks, kuni nende
eraldi kontrollväravad on läbitud. `--require-all` annab veateate, kui viitekirje
on endiselt blokeeritud; tavaline kohalik käsk kontrollib teadlikult ainult oma
deklareeritud kohalikku ulatust.

## Diagrammid, R, andmebaasid ja ülesanded

Pärast diagrammide loomise märkmiku käivitamist vaata üle nii diagrammid kui ka väljumisolek:
ühikud, sildid, koondamine, legendid, hõredate rühmade hoiatused ja järeldused peavad
andmetega sobima. Ainuüksi mittetühi pildifail ei tõenda, et diagramm on õige.

Järgi [ingliskeelset R-i juhendit](3-Data-Visualization/R/README.md) päris R-i
keskkonnas. Pythoni tulemused ja vanad pildid ei valideeri R-koodi. Käivita
installimist mittevajavad näited käsuga `Rscript --vanilla`ja vaata loodud diagrammid üle.

Valideeri SQL-i näiteid värskete kohalike testandmete ja kaasasoleva lennujaama
andmebaasiga, sealhulgas eeldatavate ühendamiste arvudega. Arvutustabeli harjutused vajavad päris
arvutustabelirakendust või ühilduvat arvutusmootorit; ZIP-arhiivi terviklikkus ei
tõenda valemite ega diagrammide õigsust. Ära luba valemiteemalise õppetunni ülevaatamiseks
töövihiku makrosid. Avatud analüüsi puhul järgi iga ülesande hindamisjuhendit,
selle asemel et nõuda õppijatelt identseid järeldusi.

### Arvutustabeli ümberarvutamine ja renderdamine

Korratav arvutustabeli kontroll nõuab installitud LibreOffice Calci ja
Poppleri tööriistu (`pdftotext` ning `pdftoppm`). Kasutatakse õppetunni 6 finantsandmete töövihiku ja õppetunni 16 suhtluse töövihiku
ajutisi koopiaid:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Käivitaja eemaldab valemite vahemällu salvestatud vastused, palub Calcil arvutused uuesti teha ja kontrollib
brutokasumi ning keskmise arvutusi. See muudab sisendväärtusi eraldi
koopiates, et kontrollida valemite ja diagrammide andmeseeriate uuenemist. Samuti renderdab see
suhtlusdiagrammid PDF-i ja PNG-na ning kontrollib eeldatavaid diagrammisilte.
Aruanded ja ajutised töövihikud salvestatakse kausta
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; lähte-töövihikute
räsi väärtused peavad jääma samaks.

Puuduva arvutusmootori korral tagastatakse väljumiskood 2 ja kontroll on **blokeeritud,**, mitte läbitud. Peata režiimis tehtud
Calci läbimine tõendab ühilduvat arvutamist ja renderdamist, mitte Microsoft
Exceli kasutajaliidese käitumist. Valemite sisestamiseks, diagrammiandmete
muutmiseks ning saadud väärtuste ja siltide jälgimiseks salvesta eraldi Exceli läbikäik.

### Cosmos DB for NoSQL

Valikuline Cosmosi profiil on kohalikust Pythoni keskkonnast eraldi:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Need ühiktestid kontrollivad testandmeid, lõpp-punktide piiranguid, koristuse omandiõigust ja
veakäsitlust teenusega ühendust loomata. Need ei tõenda, et
emulaator või Azure’i konto töötab.

Olemasoleva kohaliku emulaatori puhul määra `COSMOS_KEY` privaatselt ja usalda selle
sertifikaati aadressil `COSMOS_CA_BUNDLE` vajaduse korral. Ära lülita TLS-i
kontrolli välja. Vaikimisi lõpp-punkt on `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Azure’i reaalajas testimiseks on lisaks vaja selgesõnaliselt volitatud spetsiaalset
`dsbeg-validate-*` kontot, `dsbeg-validation-*` andmebaasi ja `Persons` ning
`Tweets` partitsioonivõtmega konteinereid `/id`. Loo need haldusliideste kaudu,
kasuta andmetasandil minimaalse ulatusega õigusi ja määra `COSMOS_ENDPOINT`
privaatselt selle konto HTTPS-lõpp-punktile. Asenda alltoodud kohatäitjad
kontrollitud testimise tellimuse ja andmebaasiga:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Käivitaja kontrollib kuut inimest, alla 40-aastast nelja inimest, kümmet säutsu ja kuut
tõstutundlikku Microsofti vastet. See nõuab duplikaatüksuse korral HTTP 409 ja
vigase päringu korral HTTP 400 ning kontrollib, et testandmete failid
poleks muutunud. Aruanded ei sisalda identimisteavet ega teenusepakkuja toorest veateksti.

Pilveabiline ei loo ettevalmistatud konto/andmebaasi ega kustuta seda:
volitatud ressursirühma omanik peab need testiressursid eemaldama ja kinnitama
koristamise ka pärast tõrget. Kohaliku emulaatori töövoog eemaldab ainult enda
ajutise andmebaasi. Puuduvate sõltuvuste või lubavate lippude puudumisel on kontroll **blokeeritud,**, mitte
läbitud. NoSQL-i SDK reaalajas tõendid ei tõenda emulaatori kasutajaliidese toimimist.

## Ingliskeelsed viktoriinid, veebisait ja PDF

Installi juurkausta ja viktoriini sõltuvused nende vastavatest lukustusfailidest:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Kasuta juurkaustas loetletud ingliskeelseid valideerimiskäske `package.json` jaoks
kataloogi-, kohalike linkide ja brauserikontrollide jaoks. Käivita õppetunni 13 lintimine,/ehitamine ja graafiku
käitumiskontrollid selle alg- ja/lahenduskataloogides. Algseis, kus enne harjutuse lõpetamist puuduvad servad, on
tahtlik; viitelahendus, mis määrab serva valele tähemärgile, ei ole.
tahtlik; viitelahendus, mis määrab serva valele tähemärgile, ei ole.

Markdowni muudatuste puhul käivita:

```console
npm run test:markdown
npm run validate:markdown
```

Kvaliteedikontroll kasutab ingliskeelset inventari ja hõlmab ka juurkausta
`AGENTS.md`. See kontrollib pealkirjade struktuuri, sildistatud ja suletud koodiplokke,
tabeliveerge, loetavate plokkide jaoks vajalikku tühikute kasutust, tühje linke ja kohalikke
sihtkohti ning/ankruid. Loodud tõlkeblokid jäetakse välja, muutmata seejuures
teatatud lähteridade numbreid. Selgituse tähenduse, diagrammi ligipääsetava kirjelduse või
teadusliku väite puhul on siiski vaja inimülevaatust; linter ei saa tõendada
faktilist täpsust.

Sissejuhatava Pythoni testikomplekt käivitab ka kolm ülevaadatud näidet
kaustas `study_guide.md` eraldi ja kontrollib nende arvutusi ning tühja sisendi
käsitlemist. See ei käivita Markdownist kopeeritud suvalisi shell-käske.

Brauseri vastuvõtukontroll hõlmab esimest ja viimast ingliskeelset viktoriini, vigaseid ID-sid,
punktiarvestust,/lõpetamist, otsest uuesti laadimist ja dokumenteeritud juurutuse baasteed. Veebisaidi
kontrollid hõlmavad navigeerimist ja valitud kohalikke pilte. Säilita mitteingliskeelne
käitumine selle loodud sisu muutmata.

PDF-i vastuvõtukontroll peab hõlmama kõiki 20 peatükki, valitud teksti ja
pilte ning linkide sihtkohti, mitte üksnes `%PDF-` allkirja. Levitatava
PDF-i lingid ei tohi paljastada arendaja kohalikku hoidla teed. Loodud PDF-id ja eraldatud
testjärgud ei ole lähtekoodi muudatused; ära lisa neid sissekandesse. Olemasolev jälgitav
`quiz-app/dist` fail on tahtlik erand: loo see uuesti lõplikust lähtekoodist
käsuga `npm --prefix quiz-app run build`, ära kunagi kopeeri teisest harust pärit paketti.

## Azure Machine Learningu reaalajas kontrollvärav

Käivita [õppetunni 19 võrguühenduseta testid](5-Data-Science-In-Cloud/19-Azure/README.md)
enne pilvetöö taotlemist. Need loovad tegelikke SDK olemusi võrguühenduseta
ja valideerivad lähteandmete skeemi, deterministliku jaotuse ning hindamise andmesisu.
Need **ei** tõenda Azure’i õigusi, treenimist, mudeli registreerimist ega järelduste tegemist.

Reaalajas vastuvõtukontrolliks vali selgesõnaliselt tellimus, tööruumi/ressursi
rühm ja piirkond ning kontrolli siis õigusi, kvooti, SKU saadavust ja eelarvet.
Kasuta ainulaadset sildistatud testkäivitust; treenimissõlmede miinimum null, maksimum üks; piiratud
AutoML-i katsed ja käitusaeg; valikuline lühiajaline autentitud HTTPS-järeldusteenus.
Ära kunagi kasuta kellegi teise lõpp-punkti ega leevenda organisatsiooni eeskirju selleks, et
test edukalt läbiks.

Salvesta lähteandmete ja tuletatud andmete räsid, andmete,/mudeli,/keskkonna versioonid, ülem-/ja alam-
tööde ID-d, lõplikud hindamismõõdikud, hindamispäringu vastuse struktuur ning vigase
sisendi eeldatav käitumine. Ennustused ei ole garanteeritud sildid ega kliiniline nõuanne. Testi
praegust Studio töövoogu SDK juhtimisest eraldi.

Õppetunni hindamisadapter töötab ülevaadatud, versioonitud kaugkeskkonnas,
mitte kohalikus SDK keskkonnas. Kontrolli tegeliku juurutatud adapteri puhul nii kehtivaid ennustusi kui ka vigast
päringut. Eeldatav tagasilükkamine on HTTP 400/422,
või HTTP 424, kus mudeli vea päis tuvastab vastuse 400/422. Autentimise
tõrge, SDK parsingu erand või HTTP 404 pärast teenuse mahavõtmist ei tõenda, et
sisendileping toimib. Salvesta vastus enne koristamist ja märgi üles
hindamislähtekoodi täpne räsi, et hilisemat kohalikku parandust ei peetaks ekslikult reaalajas läbimiseks.

Tühista lõpetamata tööd, eemalda ainult volitatud testiressursid
ja kontrolli koristamise õnnestumist. Salvestusruum, tõmmised ja logid võivad endiselt arvet kasvatada pärast seda, kui arvutus
on peatunud. Kustuta terve ressursirühm ainult siis, kui see oli selgesõnaliselt pühendatud sellele
käivitusele ja selle kustutamine kiideti heaks. Kulueesmärk ei ole Azure’i jõustatud
arvelduspiir.

## Tõmbetaotluste automatiseerimine

Ingliskeelse õppekava töövoog käivitub ingliskeelsete õppetundide, tugiteabe,
näidete, tarnekoodi ja selle enda kontrollide muudatuste korral. Ainult tõlget puudutavad teed
jäetakse välja, kuid autori koostatud ingliskeelne viktoriinide kataloog lisatakse selgesõnaliselt.

Töövoog kontrollib Markdowni ja kohalikke linke, viktoriine, brauseri käitumist, graafiku
interaktsioone, PDF-i tarnet, Pythoni näiteid ja värske tuumaga märkmikke. Eraldi
tööd testivad R-i ja Azure’i SDK võrguühenduseta lepinguid. SDK töö installib ja
kontrollib eraldi ML-i ja Cosmose profiile ning käivitab Cosmose testandmete ja
isolatsiooni testid autentimiseta. Üks lukustatud Linuxi/Pythoni 3.13
töö installib päris arvutustabelimootori ja säilitab selle ümberarvutamise ning
renderdamise tõendid, sealhulgas nurjunud käivituste aruanded.

Töövoo lepingu testid ja kontrollsummaga seotud actionlint kontrollivad automatiseerimist
ennast. Tegevused kasutavad muutumatuid versioone, checkout ei säilita identimisteavet
ning tõmbetaotluste õigused on kirjutuskaitstud. Tavalised tõmbetaotluste käivitused ei saa Azure’i
identimisteavet ega loo tasulisi pilveressursse. Azure’i reaalajas kontrollid ja autentitud
portaali läbikäigud jäävad eraldi volitatud vastuvõtukontrollideks.

## Valmimise tõendid

Märgi interpretaatori,/Node’i,/R-i,/brauseri ja/SDK versioonid, täpsed käsud, tulemused, sisukad
kontrollväited ja allesjäänud takistused tõmbetaotlusesse või valideerimisaruandesse.
Ära lisa sissekandesse identimisteavet, privaatseid paketiaadresse, tellimuspõhist seadistust,
käivitatud märkmike müra ega loodud andmestikke/või mudeleid.

Kõigi 20 õppetunni kohta peab olema ülevaadatud harjutuse tulemus ja selgesõnaline valideerimisolek.
Kättesaamatud R-i, arvutustabeli, Studio või pilve reaalajas kontrollid jäävad nähtavateks
takistusteks väitele, et kogu kursus „töötab täielikult”, isegi kui kohalik CI läbib.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->