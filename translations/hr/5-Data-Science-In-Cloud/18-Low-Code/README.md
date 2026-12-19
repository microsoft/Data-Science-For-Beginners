# Znanost o podacima u oblaku: način rada s malo koda/i bez koda

## Uvod

Vježbali ste prikupljanje, analizu i priopćavanje podataka. Sada primijenite te
iste odluke u **Azure Machine Learning Studio** kako biste konfigurirali klasični eksperiment AutoML-a s
tabličnim podacima. AutoML isprobava algoritme i postavke; vi i dalje
odlučujete jesu li podaci, cilj i evaluacija primjereni.

Lokalnu pripremu moguće je dovršiti bez računa za Azure. Za treniranje i
neobaveznu implementaciju koriste se plaćeni resursi i potrebno je izričito odobrenje.
Stvaranje podataka, ograničeno treniranje, pregled rezultata i registracija modela
provjereni su u pregledniku. Neobavezno posluživanje prošlo je provjere SDK-a i HTTPS-a,
ali je ploča Test u pregledniku prijavila mrežnu pogrešku. Implementacija i
zapis provjere u nastavku objašnjavaju to ograničenje. Oznake sučelja mogu se razlikovati; koristite
povezane službene vodiče i zabilježite razlike umjesto da nagađate tijekom
plaćene operacije.

[Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Ciljevi učenja

Opisat ćete problem klasifikacije, pregledati verzionirani podatkovni resurs,
konfigurirati malu pretragu AutoML-a i protumačiti rezultate provjere valjanosti. Te
vještine primjenjuju se i na tijek rada s Python SDK-om v2 na istoj platformi u 19. lekciji.

Naučit ćete i razlikovati treniranje od neobaveznog zaključivanja te voditi
zapis o čišćenju. Uspješno izvršena radnja u sučelju ne dokazuje da je model
siguran ili koristan za predviđenu populaciju.

## Temeljni pojmovi

Jedan **eksperiment** objedinjuje povezane zadatke treniranja. Jedan **zadatak** predstavlja pojedinačno pokretanje,
a njegovi **podređeni zadaci** predstavljaju pokuse kojima se testiraju različiti modeli. Jedan **podatkovni
resurs** imenuje skup podataka i njegovu verziju kako biste poslije mogli pratiti ulazne podatke.

U našem se primjeru koristi povijesni skup podataka Heart Failure Clinical Records.
`DEATH_EVENT` predstavlja smrt tijekom praćenja kod pacijenata koji su već imali zatajenje srca
—ne srčani udar i ne nastanak zatajenja srca. Ovo je samo vježba za učenje,
a ne usluga za medicinsko predviđanje. Razdoblja praćenja razlikuju se,
kohorta je mala, a vježba binarne klasifikacije ne zamjenjuje analizu preživljenja
ni kliničku validaciju.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Razumijevanje i priprema podataka

Najprije odlučite koji bi podaci bili dostupni u trenutku predviđanja. Za ovu
vježbu koristimo početna mjerenja i isključujemo trajanje praćenja `time`.
Uključivanje mjerenja koje postaje poznato tek poslije predstavlja **curenje
podataka**: zbog kojeg rezultati provjere valjanosti mogu izgledati boljima, a da pritom ne pomognu stvarnom predviđanju.

Izvorni CSV sadrži ovih 13 stupaca. Zadržite numeričke binarne stupce kao 0/1;
nemojte ih proizvoljno pretvarati u nizove znakova ili Booleove vrijednosti JSON-a između
treniranja i zaključivanja.

| Stupac | Značenje / jedinice |
| --- | --- |
| `age` | Dob u godinama |
| `anaemia` | Smanjenje broja crvenih krvnih stanica ili hemoglobina, kodirano kao 0/1 |
| `creatinine_phosphokinase` | Razina enzima CPK, mcg/L prema opisu izvora |
| `diabetes` | Pokazatelj dijabetesa, 0/1 |
| `ejection_fraction` | Postotak krvi koji srce izbaci pri svakom stezanju |
| `high_blood_pressure` | Pokazatelj hipertenzije, 0/1 |
| `platelets` | Trombociti, tisuće po/mL prema opisu izvora |
| `serum_creatinine` | Kreatinin u serumu, mg/dL |
| `serum_sodium` | Natrij u serumu, mEq/L |
| `sex` | Binarno kodiranje spola u izvoru; nemojte ga tumačiti kao sveobuhvatnu definiciju roda |
| `smoking` | Pokazatelj pušenja, 0/1 |
| `time` | Razdoblje praćenja u danima; isključite ga iz početnih prediktora |
| `DEATH_EVENT` | Smrt tijekom praćenja, 0/1; cilj, nikad ulazna značajka |

Koristite [skup podataka UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([ZIP datoteku za preuzimanje](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Zrcalna lokacija na [Kaggleu](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
alternativni je izvor samo ako se CSV podudara s kontrolnim zbrojem u nastavku.
Zadržite atribuciju prema [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
i navedite izvor: Chicco i Jurman (2020), *Strojno učenje može predvidjeti
preživljenje pacijenata sa zatajenjem srca samo na temelju kreatinina u serumu i ejekcijske
frakcije*. Izvorna klinička kohorta opisana je u povezanoj
dokumentaciji skupa podataka. Naslov rada ne predstavlja kliničku preporuku.

Provjereni izvor sadrži **299 redaka, 203 nule i 96 jedinica ciljne varijable**. SHA-256 vrijednost CSV-a
je:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Slijedite [upute za lokalnu pripremu iz 19. lekcije](../19-Azure/README.md#acquire-and-prepare-the-data)
kako biste dobili točnu podjelu na 239 redaka za treniranje i/60 redaka za testiranje. Pokretanje tog malog lokalnog
pomoćnog alata neobavezna je priprema za ovu lekciju s malo koda, a ne treniranje putem Azure SDK-a.
Predavač može polaznicima koji žele potpuno raditi samo u sučelju dati pripremljene mape i manifest.
Nemojte neprimjetno zamijeniti skup podataka neprovjerenim
skupom podataka.

Prenesite samo `artifacts/train` mapu. Ona sadrži `records.csv`, s 11
početnih prediktora i `DEATH_EVENT`, te datoteku `MLTable` . `MLTable` je mala
tekstna datoteka s uputama za čitanje: navodi CSV datoteku i određuje njezin razdjelnik,
kodiranje, zaglavlja i cjelobrojni tip podataka za `DEATH_EVENT`. Tekst CSV-a ne sadrži
tipove stupaca. Bez izričite pretvorbe u cjelobrojni tip, Studio može zaključiti da su oznake decimalne
i odbaciti ih za klasifikaciju, čak i kad je svaka vrijednost 0 ili 1.
Tijek rada **Table (mltable)** u Studiju zahtijeva tu datoteku uz podatke;
samo prenošenje CSV-a nije dovoljno.

Provjerite sadrži li ova mapa samo te dvije datoteke i je li `time` uklonjen iz CSV-a.
Zadržite `artifacts/test/records.csv` i `request.json` lokalno
za završnu evaluaciju. U testnom skupu ima 19 pozitivnih slučajeva. Nemojte prenijeti cijelu mapu
artifacts jer bi se u njoj pomiješali retci za treniranje i testiranje.

## 2. Konfiguriranje malog eksperimenta u Studiju

Prije otvaranja Studija dogovorite postojeći radni prostor, pretplatu i/grupu
resursa, regiju, dopuštenja koja je odobrio administrator, kvotu CPU-a, novčani proračun
i osobu odgovornu za čišćenje. Nemojte stvarati radni prostor ni tražiti široku ulogu vlasnika
samo da biste zaobišli pogrešku s dopuštenjima. Ponuda pretplate ili kredit ne
jamče da će ovaj eksperiment biti besplatan.

Prijavite se u [Azure Machine Learning Studio](https://ml.azure.com) tek nakon
dobivenog odobrenja. U [službenom vodiču za rad bez koda](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
opisani su zasloni za stvaranje zadatka, no koristi se **drugačiji skup podataka**. Neki od
primjera implementacije na toj stranici još opisuju posluživanje putem ACI-ja s/onemogućenom autentifikacijom;
nemojte ovdje koristiti te postavke **Naša neobavezna implementacija umjesto toga slijedi**. aktualni vodič za upravljane krajnje točke MLflowa.
Za interaktivnu prijavu koristite uobičajeni preglednik i dovršite sve zahtjeve za Windows Hello,

sigurnosni ključ ili višefaktorsku autentifikaciju u njemu. Provjerite
Profil **i** Promijeni **direktorij
kako bi preglednik koristio odobreni račun, direktorij i pretplatu.** Autentifikacija putem Azure CLI-ja zasebna je: aktivna CLI sesija ne potvrđuje
koji račun Studio koristi.
Odaberite odobreni radni prostor. Idite na

1. Izrada → Automatizirani ML → Novi **zadatak automatiziranog ML-a
   U provjerenom čarobnjaku postavke su grupirane pod**. Način **treniranja
   Osnovne postavke**, **Vrsta zadatka i podaci**, **Postavke zadatka**, **Računalni resursi**,
   **i** Pregled **Ako se pojavi upit za odabir metode, odaberite automatizirano treniranje.**. U odjeljku
2. Osnovne postavke **imenujte eksperiment, primjerice**, te zadatku dodijelite jedinstveno ime i zabilježite ga. `heart-failure-education`
   U odjeljku
3. Vrsta zadatka i podaci **odaberite**, Klasifikacija **Za novi resurs**. odaberite
   Stvori **i nazovite ga** . Ako to ime `heart-failure-baseline-studio`već postoji, ostavite otvoren čarobnjak zadatka i otvorite popis
   Podaci **radnog prostora u drugoj kartici preglednika. Odaberite postojeći resurs i kliknite**
   Nova verzija
   **umjesto stvaranja duplikata s istim imenom. U oba slučaja zadržite** Table
   **mltable (kao njegov tip, a zatim odaberite)** Iz lokalnih datoteka **Odaberite odobreno spremište podataka, zatim**.
4. Prenesi mapu **i odaberite samo** . Njegov
   `artifacts/train`mora upućivati na `MLTable` s razdjelnikom `./records.csv` zarez, kodiranjem UTF-8, zaglavljima u prvom retku i pretvorbom u cjelobrojni tip za
   ; pomoćni alat za pripremu zapisuje te postavke. Provjerite jesu li obje
   `DEATH_EVENT`datoteke prenesene i ostavite isključenu opciju
   Zamijeni ako već postoji
   **. Ovaj tijek rada koristi** upute za čitanje, a ne zaseban zaslon za format CSV-a. `MLTable`
   Pregledajte i izradite podatkovni resurs. Novi resurs počinje verzijom
5. ; ispravak `1`stvara novu verziju. Zabilježite njegov tip, ID i verziju. Vratite se u čarobnjak zadatka,
   kliknite
   Osvježi **na popisu podataka i izričito ponovno odaberite resurs:** samo osvježavanje može zadržati prethodni odabir. Nemojte prebrisati datoteke
   koje podržavaju raniju verziju. Drugačije ime sprječava zamjenu s resursom iz 19. lekcije
   MLTable. Provjerite sadrži li izvorna datoteka 239 redaka
   `heart-failure-baseline-train:1` i 12 numeričkih stupaca, obje klase ciljne varijable i nema
   , a zatim pregledajte `time`stupce koje Studio očitava prije treniranja.
   Odaberite
6. kao ciljnu varijablu i provjerite prikazuje li Studio cjelobrojni `DEATH_EVENT` tip, a ne
   Decimal **Odaberite**. AUCWeighted **kao primarnu metriku** Naziv u SDK-u:
   (. Odaberite `AUC_weighted`)unakrsnu provjeru s k podskupova **i postavite** Broj unakrsnih provjera
   **na** Promjenom odabira podataka može se **3**. ponovno postaviti ovo polje, zato ga provjerite prije slanja. Ostavite
   Testni podaci **kao** None
   **nemojte koristiti izdvojenu testnu datoteku za odabir modela.**; Otvorite
7. Prikaži dodatne postavke konfiguracije **Poništite odabir**. Objašnjenje najboljeg **modela
   i** Omogući slaganje ansambla **Isključite**. Koristi sve podržane **modele
   pa odaberite**, LogisticRegression **i** RandomForest **u odjeljku** Dopušteni modeli
   **Neobavezno polje**. Oznaka pozitivne klase **ostavite** praznim radi
   automatskog odabira. To je postavka modela, a ne polje za prijavu: zatvorite
   prijedloge upravitelja lozinki i uklonite automatski unesene podatke računa.
   Spremite te postavke. Zabilježite ekvivalentni popis blokiranih modela ako
   sučelje nudi tu mogućnost.
8. Proširite odjeljak **Ograničenja**. Postavite **Maksimalan broj pokušaja** na **3**, **Maksimalan broj istodobnih pokušaja**
   na **1**, **Maksimalan broj čvorova** na **1**, **Vremensko ograničenje eksperimenta (u minutama)** na **20**
   a **vremensko ograničenje iteracije (u minutama)** na **15**. Provjereno sučelje Studija
   odbija vremenska ograničenja iteracije kraća od 15 minuta; nemojte u ovo polje kopirati
   ograničenje od pet minuta iz primjera SDK-a. Prije nastavka provjerite postoje li poruke za provjeru valjanosti
   uz polja.
9. Odaberite odobreni CPU **računalni klaster**, s najmanje **0**, i najviše **1** čvorova,
   te postavite **120 sekundi** prije automatskog smanjivanja kapaciteta u mirovanju. Nemojte koristiti trajno pokrenutu
   računalnu instancu ni neprovjerene zadane postavke poslužiteljskog računalstva bez poslužitelja. SKU odaberite
   tek nakon provjere memorije, cijene, regionalnog kapaciteta i kvote.
10. Prije odabira opcije **Pošalji zadatak treniranja**. pregledajte sve postavke. Ako aktualno sučelje ne može
    prikazati ograničenja, zaustavite se prije slanja i upotrijebite izričitu konfiguraciju SDK-a v2
    iz 19. lekcije umjesto prihvaćanja neograničenih zadanih postavki.

Provjereno sučelje Studija nudi prekidač za slaganje, ali ne i zaseban prekidač za glasovanje.
Obje metode kombiniraju istrenirane modele; samo isključivanje slaganja ne
dokazuje da je glasovanje isključeno. Zadatak ansambla glasovanja može dodati posao nakon
pokušaja pretrage. Profil SDK-a iz 19. lekcije izričito isključuje obje metode i
koristi vremenska ograničenja pokušaja od pet minuta. Odaberite profil koji odgovara vašem odobrenom
proračunu, umjesto da te dvije konfiguracije smatrate istovjetnima.

Pratite zadatak i troškove. Ako je zadatak nedovršen nakon 30 minuta ukupnog trajanja, otkažite ga
u Studiju, provjerite je li otkazivanje dovršeno, a zatim očistite resurse. Vremenska ograničenja pretrage nisu
čvrsta gornja granica potrošnje: dodjela resursa, objašnjenja i druge operacije mogu povećati trajanje
i troškove. Moguće je da mali proračun opravdano ne bude dovoljan za uspješan model.

## 3. Pregledajte rezultat, a ne samo ljestvicu

Nakon što nadređeni zadatak prijeđe u stanje **Dovršeno**, otvorite **Modeli i podređeni zadaci** i pregledajte
metriku odabranog pokušaja u odjeljku **Metrike**. Zabilježite ID-jeve nadređenog i podređenog zadatka, verziju podataka za treniranje,
verziju razriješenog okruženja, metriku i metodu provjere valjanosti.
Pregledajte matricu zabune i odziv za pojedine klase, kao i AUC.

„Najbolji” znači najbolji među isprobanim pokušajima prema toj metrici — ne i najbolji mogući,
nepristran ili klinički valjan model. Objašnjenja značajki opisuju ponašanje prilagođenog modela,
a ne uzročno-posljedične odnose. Generiranje objašnjenja neobavezan je
zadatak s zasebnim proračunom.

U odjeljku **Izlazi i zapisnici**, odabranog podređenog zadatka pronađite mapu MLflow modela
koja sadrži `MLmodel`, njegov potpis, `conda.yaml`, `python_env.yaml`,
`requirements.txt` i spremljeni model. Pročitajte metapodatke okruženja izvođenja, kao i
nazive značajki; okruženje izvođenja treniranja odvojeno je od vašeg lokalnog
okruženja Pythona.

Na alatnoj traci podređenog zadatka otvorite **Više naredbi → Registriraj model**. Odaberite imenovani
izlaz koji sadrži tu mapu, potvrdite **MLflow** kao tip i unesite naziv i verziju
modela. Pregledajte prije nego što odaberete **Registriraj**. Otvorite poveznicu za uspjeh i provjerite podudaraju li se tip, verzija i
poveznica „Stvorio zadatak” **modela s odabranim podređenim zadatkom.** Ako artefakti nedostaju, istražite zadatak umjesto da odaberete neki drugi
.
nasumični pickle. Usporedite sa
[službenim vodičem za registraciju](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Neobavezna implementacija putem HTTPS-a i čišćenje

Možete dovršiti lekciju bez ostavljanja pokrenute web-usluge.
Implementacija je neobavezna i ima zasebnu kvotu/dozvola/i proračunsko ograničenje.
Upravljane mrežne instance mogu se naplaćivati čak i kada nema dolaznih zahtjeva.

Da biste isprobali izvođenje **Krajnje točke → Krajnje točke u stvarnom vremenu → Stvori** i odaberite
registrirani model MLflow. Odaberite **Više mogućnosti** umjesto da odmah
pošaljete ploču za brzu implementaciju: zadana je opcija bila potvrđena za tri instance.
U odjeljku **Krajnja točka**, odaberite jedinstveni naziv, **Upravljano** računanje i **Microsoft Entra
na temelju tokena (Azure AD)** provjeru autentičnosti (`aad_token`). Provjerite ima li prijavljeni
identitet dozvolu za bodovanje. Prije slanja pregledajte postavke implementacije i računalnih resursa,
uključujući točno jednu odobrenu instancu za posluživanje.

Implementacija MLflowa bez koda može iz modela generirati okruženje za bodovanje.
Pregledajte njegove ovisnosti i odobrene izvore paketa u svojoj organizaciji prije
nego što dopustite izgradnju. Lekcija 19 umjesto toga pruža razriješeno okruženje koje je pripremio Microsoft,
s izričitim adapterom za bodovanje, te provjerava preuzete artefakte
modela.

Korak **Kod + okruženje** naprednog čarobnjaka sadrži prekidač **Prilagodite okruženje
i skriptu za bodovanje** Za taj izričiti put odaberite
[adapter za bodovanje iz lekcije 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) i točnu kuriranu verziju
okruženja zabilježenu za model. Nemojte zamijeniti najnovijom verzijom iz izbornika. U provjerenom sučelju
bila je navedena stavka `ai-ml-automl:65` , ali
filtriranje prema razriješenoj verziji modela `41` nije prikazalo rezultate. Stranica
registra verzija i referenca SDK-a i dalje su bile dostupne. Ako čarobnjak ne nudi potrebnu
verziju ili postavke provjere autentičnosti, zaustavite se prije
**implementacije** i uz odobrenje upotrijebite izričitu konfiguraciju SDK-a iz lekcije 19; nemojte
onemogućiti provjeru autentičnosti ni izgraditi nepregledano zamjensko okruženje.

Zabilježite je li implementacija stvorena putem Studija ili SDK-a. Zatim provjerite
stvarno okruženje za posluživanje i potpis modela u odnosu na zahtjev s 11 značajki.
Pričekajte da implementacija dosegne stanje **Uspješno**; u provjerenom sučelju
nije prikazano **Testiraj** dok se implementacija još stvarala. Otvorite **Testiraj**,
izričito odaberite željenu implementaciju i zalijepite pripremljeni `request.json`.
Ovaj kraći primjer prikazuje istu strukturu s jednim retkom:

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

Gornji je redak sintetički i služi samo za prikaz oblika. Nikada nemojte uključivati ciljnu
ni naknadnu vrijednost trajanja u zahtjev. Ova `input_data` struktura odgovara posluživanju MLflowa bez koda
i adapteru iz lekcije 19; za druge prilagođene skripte može biti potreban
drukčiji format. Provjerite počinje li URI
krajnje točke s **HTTPS-om**, i ostavite provjeru TLS-a uključenu; nikada nemojte
lijepiti vjerodajnice u spremljenu bilježnicu.

Odaberite **Testiraj** i pregledajte stvarni odgovor. Ako ploča prikazuje
**Mrežna pogreška**, nemojte tu poruku smatrati predviđanjem niti mijenjati
provjeru autentičnosti, TLS ili zaštitu preglednika kako biste je uklonili. Zabilježite
pogrešku preglednika odvojeno od svih autoriziranih provjera putem SDK-a/i HTTPS-a. Tijekom
provjere je zahtjev s jednim retkom iz rezerviranog skupa za testiranje uspješno prošao putem
autentificiranog HTTPS-a, no isti je zahtjev u Studiju prikazao
**Neuspješno testiranje modela: mrežna pogreška**.

Očekujte jednu oznaku klase po retku, a ne zajamčeni `[true, false]` niz. Vrijednost nula
znači da je prilagođeni model odabrao klasu „nije zabilježena smrt tijekom praćenja”;
to ne potvrđuje da je osoba sigurna ili da neće doživjeti srčani udar. Upotrijebite
stvarne oznake iz izdvojenog skupa jednom za izvješćivanje o točnosti, odzivu i osnovnoj
vrijednosti većinske klase. Dokumentirajte nesigurnost umjesto podešavanja prema konačnom skupu za testiranje.

Nakon testiranja — ili neuspjele implementacije — izbrišite **samo krajnju točku i implementacije**
ovog zadatka. Otkažite nedovršene poslove, izbrišite namjenski klaster za treniranje
i zaustavite/izbrišite sve zasebno stvorene računalne instance. Provjerite da tih naziva
više nema i da nijedan čvor ne radi. Zabilježite potvrdu čišćenja. Preneseni
podaci, imovina modela, pohrana, slike registra i zapisnici mogu se i dalje naplaćivati;
arhiviranje imovine ne briše njezine bajtove. Za brisanje cijele grupe resursa
potrebna je zasebna potvrda da svi resursi pripadaju ovom zadatku.
Zadržavanje nakon mekog brisanja u Azure ML-u može rezervirati uklonjeni naziv radnog prostora; upotrijebite
novi naziv za novi jednokratni zadatak umjesto oporavka ili trajnog brisanja
radnog prostora čije vlasništvo niste provjerili.

## Objedinjavanje

Studio i SDK v2 izražavaju iste odluke o strojnome učenju, čak i kada se njihovi čarobnjaci za podatkovne resurse
razlikuju. Zajedno čuvajte izvorni sažetak podataka, manifest pripremljene podjele i točne
ID-jeve resursa/verzije, posla,/okruženja,/ID-jeve modela, evaluaciju i čišćenje.

Dana 11. prosinca 2026. cjeloviti vodič kroz preglednik prenio je pripremljene podatke
za treniranje, stvorio ispravljenu verziju resursa s cjelobrojnim ciljem i poslao jedan ograničeni
posao u Studiju. Dovršen je za približno 12 minuta. Ploča s rezultatima sadržavala je dva
pokušaja RandomForesta i jedan pobjednički VotingEnsemble, s unakrsnom validacijom
ponderirani AUC **0.7644**. Metrike pobjednika, datoteke MLflowa i metapodaci izvođenja
pregledani su prije registracije putem Studija.

Sirova matrica zabune objedinila je tri validacijska pregiba. Retci su stvarne
oznake, a stupci predviđene oznake:

| Stvarna klasa | Predviđeno 0 | Predviđeno 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

Za klasu 1, **odziv** predstavlja udio pronađenih stvarnih pozitivnih primjera:
`38 / (39 + 38)`, odnosno **49.35%**. To je korisno upozorenje da se
model ne procjenjuje samo na temelju AUC-a. Ti brojevi opisuju retke unakrsne validacije za treniranje,
a ne izdvojeni testni skup od 60 redaka. Omjeri izračunati iz objedinjenih brojeva mogu se i
razlikovati od prosjeka metrika po pregibu u Studiju.

Čarobnjak za krajnje točke pregledan je zasebno: autentifikacija Entra i prilagođena
skripta za bodovanje bile su dostupne, ali točno kurirano okruženje nije bilo navedeno.
Odobreni rezervni postupak putem SDK-a implementirao je model registriran u Studiju s adapterom
kolegija i točnim okruženjem. Poziv SDK-a i autentificirani HTTPS vratili su
istih 60 predviđanja za izdvojeni skup. Zahtjevi s nedostajućim stupcima i prevelikim cijelim brojevima
odbijeni su s HTTP 424 i statusom modela 400 te nisu ubrojeni kao predviđanja.

Na tom netaknutom izdvojenom skupu točnost je iznosila **71.67%**, u usporedbi s **68.33%**
osnovnom vrijednošću većinske klase. Odziv za klasu smrti iznosio je **26.32%** (5 od 19 slučajeva);
odziv za klasu bez smrti iznosio je **92.68%** (38 od 41). Riječ je o različitim redcima i
metrikama od onih u gornjim rezultatima unakrsne validacije. Prikupljene su samo oznake
klasa, pa AUC za izdvojeni skup nije izračunat.

Izvorna kartica Test pregledana je nakon implementacije. Zahtjev koji je pokrenuo
korisnik prikazao je poruku **Neuspješno testiranje modela: mrežna pogreška**, pa izvođenje putem preglednika ostaje
neprovjereno unatoč uspješnim provjerama usluge. To ne znači da je implementacija bila
isključivo putem korisničkog sučelja ni da je sučelje uspješno funkcioniralo od početka do kraja. Pogledajte lekciju 19 za rezultate
modela treniranog zasebnim SDK-om. I dalje je potrebno provjeriti vlastitu kvotu, dozvole, kompatibilnost
okruženja, implementaciju, troškove i čišćenje; prethodna
provjera nije jamstvo ni klinička validacija.

## Vrijeme za vježbu

Dovršite [zadatak](assignment.md). Ako pristup oblaku nije dostupan, predajte
ugovor o podacima i komentirani plan konfiguracije, uz izričito označene blokirane
korake uživo; nemojte izmišljati snimke zaslona ni metrike.

Za dodatnu pozadinu o klasičnom strojnom učenju pogledajte Microsoftov nastavni plan
[Uvod u strojno učenje: klasifikacija](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
On nadopunjuje koncepte evaluacije, ali ne mijenja platformu ove lekcije.

Za zasebnu neobaveznu temu istražite Microsoftov tečaj
[Uvod u generativnu umjetnu inteligenciju](https://github.com/microsoft/generative-ai-for-beginners).
Njegove lekcije o aplikacijama generativne umjetne inteligencije ne zamjenjuju ovaj klasični eksperiment u Azure ML
Studiju niti dodaju zahtjeve zadatku.

## Vodič kroz rješenje

Usporedite svoju konfiguraciju s tablicom i ograničenim postavkama posla u
[lekciji 19](../19-Azure/README.md). Referentni primjer uključuje provjere lokalnih zahtjeva
i neobavezan, zaštićen tijek rada u Azureu. Drugačiji pobjednički algoritam ili
predviđanje samo po sebi nije pogreška.

Umjesto toga provjerite jesu li ciljne/značajke ispravne, je li testni skup izdvojen,
jesu li metrike konačne, je li porijeklo zabilježeno i je li čišćenje provjereno. Nedostatak kvote
ili neuspješno treniranje treba iskreno dokumentirati.

## Provjera znanja

1. Zašto mjerenje tijekom praćenja treba izostaviti iz osnovnog predviđanja?
2. Zašto visok AUC validacije ne dokazuje kliničku korisnost?

## Sažetak poglavlja

Povezali ste odluke o skupu podataka s tijekom rada AutoML-a u Studiju i naučili
razlikovati mali obrazovni eksperiment od operativnog sustava. U
sljedećoj ćete lekciji iste odluke izraziti pomoću podržanog SDK-a v2.

[Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Pregled i samostalno učenje

Izvori pregledani 11. prosinca 2026.:

- [Konfiguriranje AutoML-a](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Upravljane krajnje točke MLflowa i format ulaza](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Autentifikacija mrežnih krajnjih točaka](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [Skup podataka UCI i navođenje izvora](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Starije snimke zaslona u repozitoriju povijesni su prikazi, a ne dokaz
trenutačnog ponašanja sučelja. Ne tvrdi se da se Azure Container Instances povlači iz upotrebe;
ovaj se kolegij sada odlučuje za autentificirane upravljane krajnje točke.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->