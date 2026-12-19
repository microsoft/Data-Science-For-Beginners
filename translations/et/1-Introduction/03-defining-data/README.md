# Andmete määratlemine

|![ Sketchnote autorilt [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Andmete määratlemine - _Sketchnote autorilt [@nitya](https://twitter.com/nitya)_ |

Andmed koosnevad faktidest, tähelepanekutest ja mõõtmistest, mida kasutatakse küsimuste uurimiseks ja teadlike otsuste toetamiseks. Üks **andmepunkt** on üks vaatlus või väärtus **andmestikus**, seotud andmete kogumis. Andmestikel on nende allikast ja eesmärgist olenevalt erinevad vormingud ja struktuurid. Näiteks võib kuutulu olla arvutustabelis, samas kui nutikell võib salvestada südame löögisageduse mõõtmisi JavaScript Object Notationi (**JSON**), nimetatud väärtuste ja pesastatud objektide esitamiseks mõeldud tekstivormingus. Üks andmestik võib sisaldada mitut tüüpi andmeid.

See õppetund keskendub andmete tuvastamisele ja klassifitseerimisele nende omaduste ja allikate alusel.

## Õpieesmärgid ja eeldused

Pärast sissejuhatavaid õppetunde oskad liigitada andmeesitusi, eristada arvulisi väärtusi kategooriakoodidest ning selgitada uurija vaatenurgast esmaste ja teiseste andmete erinevust. Programmeerimisoskust pole vaja. Harjuta liigituse põhjendamist, mitte faililaiendite päheõppimist.

## [Eelkolleegiumi viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Kuidas andmeid kirjeldatakse

### Toorandmed

Toorandmed on andmed, mida säilitatakse kogutud kujul, enne analüüsis kasutatavate teisenduste tegemist. Neil võib juba olla struktuur: sensori algne CSV-eksport on endiselt toorandmed. Enne andmete muutmist kontrollige lähteandmete vormingut, ühikuid ja puuduvaid väärtusi ning säilitage originaalkoopia. Struktureeritud, poolstruktureeritud ja struktureerimata kirjeldavad andmete korraldust, mitte seda, kas neid on analüüsitud.

### Kvanitatiivsed andmed

Kvantitatiivsed andmed on arvulised vaatlused andmekogus, mida tavaliselt saab analüüsida, mõõta ja kasutada matemaatiliselt. Näiteks kvantitatiivsed andmed võivad olla: riigi rahvaarv, inimese pikkus või ettevõtte kvartalitulu. Mõne täiendava analüüsiga võiks kvantitatiivseid andmeid kasutada õhukvaliteedi indeks (AQI) hooajaliste trendide avastamiseks või tipptunni liikluse tõenäosuse hindamiseks tüüpilisel tööpäeval.

### Kvalitatiivsed andmed

Kvalitatiivsed andmed kirjeldavad kategooriaid või omadusi, mitte koguseid. Kategooriaid saab objektiivselt registreerida (auto mudel) või subjektiivselt (inimese arvamus). Telefoninumber on tunnus, mitte kogus: telefoninumbrite keskmistamisel pole mõistlikku tähendust. Salvestage tunnused stringidena, et säilitada alguses olevad nullid ja rahvusvahelised suunakoodid. Ajatemplid on ajalised andmed: ajatemplite vahelised erinevused võivad mõõta kestusi. Vabatekstilised kommentaarid on kvalitatiivne sisu, kuid ei pruugi moodustada kindlat kategooriate komplekti.

### Struktureeritud andmed

Struktureeritud andmed järgivad kindlaksmääratud skeemi, tavaliselt ridade ja veergude kujul. Igal veerul on nimetatud tähendus ja eeldatav tüüp. Valideerimisreeglid aitavad tagada kasulikud väärtused: telefoninumbri väli võib nõuda rahvusvahelist suunakoodi ja sobivat numbrite arvu, samal ajal kui väärtuse tekstina salvestamine aitab säilitada `+` ja alguses olevaid nulle. Reegel peaks sobima eesmärgi ja andmetes esindatud inimestega, mitte eeldama, et kõigi riikide vorming on sama.

Struktureeritud andmete eelis on see, et neid saab organiseerida selliselt, et neid saab siduda teiste struktureeritud andmetega. Kuid kuna andmed on mõeldud korraldatud kindlal viisil, võib üldise struktuuri muutmine nõuda palju vaeva. Näiteks kui lisada klienditabelisse e-posti veerg, mis ei tohi olla tühi, tuleb välja mõelda, kuidas neid väärtusi juba olemasolevatele ridadele lisada.

Näiteid struktureeritud andmetest: järjepidevalt tabelikujuline arvutustabel, relatsiooniline tabel või kindla skeemiga eksporditud pangatehingud. Telefoninumber on välja väärtus, mitte andmestiku struktuur; skannitud pangaväljavõte on pilt, mitte tabel, kuni selle sisu pole eraldatud.

### Struktureerimata andmed

Struktureerimata sisu ei mahu otseselt kindla väljadega tabelisse. Näiteks võib see olla kliendi kommentaar, helisalvestis või foto. Nendel failidel on endiselt tehnilised vormingud ja kodeerimisreeglid; „struktureerimata” ei tähenda „struktuurita”.

Selle sisu tabelina analüüsimiseks võite kõigepealt eraldada tunnuseid, näiteks sõnade arvu või piltide mõõtmeid. Säilitage algne sisu ja dokumenteerige, kuidas need tunnused tuletati. Nimega temperatuuri- ja rõhuväljadega andurikirje on tavaliselt struktureeritud või poolstruktureeritud, isegi kui mõned väärtused puuduvad või on vigased.

Näited struktureerimata andmetest: tekstifailid, tekstisõnumid, videofailid

### Poolstruktureeritud andmed

Poolstruktureeritud andmed omavad omadusi, mis ühendavad struktureeritud ja struktureerimata andmeid. Need ei järgi tavaliselt ridade ja veergude formaati, kuid on organiseeritud selliselt, mida peetakse struktureerituks ja võivad järgida kindlat formaati või reeglistikku. Struktuur võib allikate lõikes varieeruda, ulatudes hästi määratletud hierarhiast kuni paindlikuma vormini, mis võimaldab lihtsat uue info integreerimist. Metaandmed on näitajad, mis aitavad otsustada, kuidas andmeid korraldatakse ja salvestatakse ning neil on erinevaid nimetusi sõltuvalt andmetüübist. Levinumad metaandmete nimetused on sildid, elemendid, üksused ja atribuudid. Näiteks tüüpilisel e-kirjal on teema, sisu ja adressaadid ning see võib olla organiseeritud selle järgi, kes ja millal selle saatis.

Poolstruktureeritud andmete näited: HTML ja pesastatud JavaScript Object Notation (JSON). Ühtsete veergudega CSV on tavaliselt struktureeritud tabelandmed; JSON-dokument võib samuti vastata rangele skeemile. Klassifitseeri tegelik esitusviis ja väljad, mitte ainult faililaiend. Üks andmestik võib sisaldada koos kvantitatiivseid väärtusi, kategoorilisi tunnuseid ja struktureerimata kommentaare.

## Andmeallikad

Andmeallikas on koht, kus andmed loodi või saadi. **Primaarandmed** kogutakse otseselt uurija praeguse uuringu jaoks; **sekundaarsed andmed** koguti varem või kellegi teise poolt ja kasutatakse uuesti. Eristus sõltub sellest, kes küsimuse esitab ja miks andmeid koguti, mitte sellest, kas need saabusid API või faili kaudu. Vihmametsa vaatlused võivad olla primaarandmed välitööde uurimisrühma jaoks ja sekundaarsed andmed teisele rühmale, kes neid taaskasutab.

Andmebaasid on levinud allikad ja kasutavad andmebaasi haldussüsteemi andmete majutamiseks ja hooldamiseks, kus kasutajad saavad andmeid uurida päringute ehk käskude kaudu. Failid kui allikad võivad olla audio-, pildi- ja videofailid ning tabelarvutusfailid nagu Excel. Internetiallikad on tavalised koha andmete majutamiseks, kus leidub nii andmebaase kui ka faile. Rakendusliideste programmeerimisliidesed ehk API-d võimaldavad programmeerijatel luua viise, kuidas jagada andmeid väliskasutajatega interneti kaudu, samas kui veebilehitsemine võimaldab andmeid veebilehelt eraldada. [Andmetega töötamise õppetunnid](../../../../../../../../../2-Working-With-Data) keskenduvad erinevate allikate kasutamisele.

## Kokkuvõte

Selles õppetunnis õppisime:

- Mis on andmed
- Kuidas andmeid kirjeldatakse
- Kuidas andmed klassifitseeritakse ja kategoriseeritakse
- Kust andmeid leida võib

## 🚀 Väljakutse

Kasuta Kaggle'i [andmestiku otsingutööriista](https://www.kaggle.com/datasets) 3–5 andmestiku leidmiseks. Kontrolli iga andmestiku litsentsi ja juurdepääsunõudeid ning seejärel liigita selle tegelik sisu:

- Millised väljad on kvantitatiivsed, kvalitatiivsed või ajalised? Andmestik võib sisaldada kõiki kolme.
- Kas andmed on struktureeritud, struktureerimata või poolstruktureeritud?

## [Pärast loengut viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Ülevaade & Iseteemaks

- See Microsoft Learn moodul, pealkirjaga [Andmeformaatide tuvastamine](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text), sisaldab detailset ülevaadet struktureeritud, poolstruktureeritud ja struktureerimata andmetest.

## Kodutöö

[Andmekogude klassifitseerimine](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->