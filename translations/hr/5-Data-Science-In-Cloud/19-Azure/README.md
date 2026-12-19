# Znanost o podacima u oblaku: Azure Machine Learning SDK v2

## Uvod

U 18. lekciji upotrijebili ste Azure Machine Learning Studio za opis
eksperimenta treniranja. Ovdje isti klasični zadatak tablične klasifikacije opisujete u
Pythonu. Platforma je i dalje **Azure Machine Learning**, a ne druga
usluga umjetne inteligencije.

Počnite lokalno: možete provjeriti podatke i stvoriti SDK objekte bez prijave
i trošenja novca. Treniranje i neobavezna implementacija zasebni su, izričito
odobreni koraci. **Izvanmrežne provjere ne dokazuju da posao u oblaku ili krajnja točka
rade.**

[Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Ciljevi učenja

Povezat ćete faze prikupljanja, analize i održavanja životnog ciklusa s
verzioniranim resursima Azure ML-a. Verzija je imenovana snimka koja omogućuje
utvrđivanje ulaznih podataka koji su proizveli rezultat.

Na kraju ćete moći pripremiti podjelu koja uzima u obzir curenje podataka, opisati ograničeni AutoML
posao, pratiti podrijetlo podataka/posla/okruženja/modela te objasniti kako testirati i
ukloniti neobaveznu upravljanu krajnju točku s autentifikacijom.

## Temeljni pojmovi

Ciljna varijabla `DEATH_EVENT` znači **smrt tijekom praćenja među pacijentima sa zatajenjem
srca**. Ne znači srčani udar ni nastup zatajenja srca. Ovaj
mali povijesni skup podataka služi za učenje, a ne za dijagnozu, trijažu ili liječenje.
Različita razdoblja praćenja i odabrana populacija ograničavaju mogućnost generalizacije.

Iz prediktora izostavljamo `time` (trajanje praćenja) jer ono nije poznato u
predloženom početnom trenutku predviđanja. Njegovo uklanjanje ne pretvara ovu vježbu
u validirani klinički model. U [18. lekciji](../18-Low-Code/README.md) potražite
značenja značajki, podatke o izvoru i odgovarajuće postavke u Studiju.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Pripremite lokalno okruženje

Za bilježnice upotrijebite Python okruženje kolegija. Instalirajte dodatni
[profil za oblak](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) u izolirano okruženje, a ne u
okruženje koje pokreće produkcijsku aplikaciju. Python 3.10–3.13 ispunjava
zahtjeve tih klijentskih paketa; daljinski upravljano okruženje za treniranje AutoML-a
zasebno je okruženje.

Stabilna javna izdanja provjerena **11. prosinca 2026.** su
`azure-ai-ml==1.35.2` i `azure-identity==1.27.1`. „SDK v2” označava generaciju API-ja;
verzija paketa `1.x` ne **čini** ga SDK-om v1. Više se ne upotrebljava povučeni
`azureml.core`/`azureml-sdk` pristup. Nemojte kopirati njegove primjere za `AutoMLConfig`,
`AciWebservice` ili `Model.deploy` u ovu bilježnicu.

Iz `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Ovi testovi stvaraju i serijaliziraju stvarne SDK entitete uz blokiranu mrežnu komunikaciju.
Također odbacuju neispravne ulazne podatke za predviđanje. Ne provode autentifikaciju, ne šalju
poslove i ne provjeravaju dopuštenja za uslugu.

### Nabavite i pripremite podatke

Preuzmite [ZIP arhivu UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
i izdvojite `heart_failure_clinical_records_dataset.csv` u `artifacts/source`.
Iste bajtove možete nabaviti i iz [Kaggleova zrcala kolegija](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Nemojte prenositi osobne podatke pacijenata. Bajtovi izvora provjereni su prema ovom SHA-256 sažetku:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Skripta [za pripremu](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) provjerava ovaj kontrolni zbroj, 13 izvornih
stupaca, konačne numeričke vrijednosti, 299 redaka i broj ciljnih vrijednosti (203 nule, 96 jedinica).
Drugačiju preuzetu datoteku treba istražiti, a ne prešutno prihvatiti kao verziju 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Zapisuje 239 redaka za treniranje i 60 izdvojenih redaka, datoteku `MLTable` pokraj svakog CSV-a,
`request.json` i `data-manifest.json`. MLTable opisuje kako čitati tablicu.
Svaka datoteka izričito pretvara `DEATH_EVENT` u cijeli broj: CSV tekst ne
deklarira vrste stupaca, a Studio odbacuje izvedene decimalne ciljne vrijednosti za
klasifikaciju. Ova uputa za čitanje ne mijenja vrijednosti u CSV-u.
SDK prenosi mapu samo kada izričito registrirate podatke.

Podjela upotrebljava početnu vrijednost 42 unutar svake ciljne klase, uz 19 pozitivnih testnih slučajeva.
Taj testni skup nemojte upotrebljavati pri odabiru modela. Pripremljene CSV datoteke sadrže 11 početnih
prediktora i ciljnu varijablu; nijedna ne sadrži `time`.

### Otvorite bilježnice

Pokrenite [vođenu bilježnicu](notebook.ipynb) iz direktorija ove lekcije. Ona počinje
sintetičkim ulazom isključivo radi testiranja formata zahtjeva, a ne radi simuliranja kliničkih
dokaza. Pokrenite [referentnu bilježnicu](solution/notebook.ipynb) iz `solution`;
ona izričito pronalazi pomoćni modul i artefakte u nadređenom direktoriju.

Sve referentne sklopke za oblak prema zadanim su postavkama postavljene na `False`. Ostavite ih isključenima dok se
ne ispuni sljedeći uvjet. Nemojte upotrebljavati „Run all” nakon omogućavanja operacija u oblaku.

## 2. Odobrite malo treniranje

Upotrijebite postojeći, izričito odobreni radni prostor Azure ML-a. Prije prijave dogovorite njegovu pretplatu,
grupu resursa, regiju, dopuštenja koja je odobrio administrator, CPU kvotu i
novčani proračun. Bilježnica nikada ne stvara radni prostor ni
ne dodjeljuje uloge. Od administratora zatražite samo potrebne operacije nad podacima/poslovima,
računalnim resursima i (prema potrebi) krajnjim točkama radnog prostora, a ne pristup s ulogom Owner na razini cijele pretplate.

Nakon odobrenja autentificirajte se pomoću Azure CLI-ja na svojem računalu i odaberite
odobrenu pretplatu. Referentna bilježnica upotrebljava `AzureCliCredential` kako bi
koristila tu namjernu prijavu umjesto pokušaja s nepovezanim vjerodajnicama. Postavite
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` i
`AZUREML_TRAINING_SKU` u svojoj lokalnoj ljusci. Ti su identifikatori konfiguracija,
a ne tajne; nikada ne stavljajte tokene ni vjerodajnice u bilježnicu.

SKU treba odabrati promišljeno nakon provjere dostupnosti u regiji, memorije,
cijene i kvote. CPU veličina kao što je `Standard_DS3_v2` primjer je, a ne
jamstvo kapaciteta ili fiksne cijene.

| Postavka | Zadana vrijednost kolegija | Razlog |
| --- | --- | --- |
| Čvorovi za treniranje | Najmanje 0, najviše 1 | Smanjenje broja neaktivnih računalnih resursa za treniranje. |
| Smanjenje nakon neaktivnosti | 120 sekundi | Izbjegavanje stalno uključenog minimalnog čvora. |
| Istodobnost pokušaja | 1 | Ograničavanje istodobnog treniranja. |
| Vremensko ograničenje AutoML-a / vremensko ograničenje pokušaja | 20 / 5 minuta | Ograničavanje pretraživanja; koristan model nije zajamčen. |
| Pokušaji / podskupovi za validaciju | 3 / 3 | Malo pretraživanje s unakrsnom validacijom samo na podacima za treniranje. |
| Ansambl / poslovi objašnjivosti | U početku onemogućeno | Izbjegavanje dodatnog rada izvan glavnog vremenskog ograničenja. |
| Računalna instanca za bilježnicu | Nije potrebna | Lokalna orkestracija umjesto najma dodatnog VM-a. |
| Mrežna implementacija | Isključena | Dodijeljeni resursi za inferenciju mogu se naplaćivati čak i kada miruju. |

Vremenska ograničenja nisu novčani limit: čekanje u redu/dodjela resursa, pohrana i čišćenje mogu
produljiti proteklo vrijeme. Referentna bilježnica dodatno otkazuje nedovršeni posao treniranja
nakon 30-minutnog razdoblja lokalnog praćenja. Pratite Cost Management i
posao u Studiju; prekid veze s bilježnicom **ne** otkazuje udaljeni posao.

## 3. Izgradite, pregledajte i pratite posao

Pomoćni modul gradi posao bez slanja u Azure. Počnite s malim objektom:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Referentna bilježnica registrira pripremljenu mapu kao izričito verzionirani MLTable,
a zatim prosljeđuje vraćeni ID resursa ovoj funkciji. Upotrebljava klasifikaciju,
`AUC_weighted` i trostruku unakrsnu validaciju. AUC mjeri rangiranje preko
pragova; nije kalibrirana vjerojatnost za pojedinca ni kliničko odobrenje.
Pregledajte i odziv po klasama, matricu zabune i ograničenja populacije.

Nakon što nadređeni posao ima status **Completed** upotrijebite Studijev odjeljak **Models + child jobs** za pregled
odabranog pokušaja. Zabilježite točan naziv njegova podređenog posla i konačnu primarnu metriku
između 0 i 1. Nemojte odabirati na temelju rezultata izdvojenog testnog skupa.
Referentna bilježnica namjerno traži da pregledate taj podređeni posao umjesto uvođenja
drugog lokalnog AutoML/MLflow izvršnog okruženja.

U odjeljku **Outputs + logs**, provjerite sadrži li mapa `outputs/mlflow-model` datoteku
`MLmodel`, potpis modela i njegov `conda.yaml`. Bilježnica registrira
tu mapu, a ne nagađanu pickle datoteku, uz izričit naziv i verziju modela.
Zatim preuzima registrirani model putem API-ja za resurse modela i provjerava
potpis značajki, lokaciju datoteke ovisnosti i sažetke datoteka bez
deserijalizacije modela. Time se izbjegava i `jobs.download()`, koji interno poziva
nepodržano dohvaćanje podređenog posla za neka AutoML izvršavanja.
Provjerava se je li odabrani posao dovršeni podređeni posao naveden pod ovim nadređenim poslom.
Neki podređeni AutoML poslovi mogu se izlistati putem SDK-a, ali se ne mogu dohvatiti pomoću
`jobs.get(child_name)`. Referentna bilježnica koristi popis, a ne to nepodržano
dohvaćanje. Ako popis izostavlja okruženje, kopirajte razriješenu
verzioniranu referencu **Environment** odabranog posla iz Studija u `REVIEWED_ENVIRONMENT_ID`.
Nemojte je zamijeniti nagađanom verzijom ili oznakom `latest` .

Referentna bilježnica traži tu točnu verziju okruženja u njegovu registru ili u
trenutačnom radnom prostoru; ispravno oblikovan, ali nepostojeći ID nije dovoljan.
Bilježi razriješeni ID okruženja i njegovo podrijetlo zajedno s ID-ovima podataka,
nadređenog posla, podređenog posla i modela u `lineage.json`. Sačuvajte definiciju
okruženja, generirani kod za treniranje i datoteke ovisnosti modela uz
dokumentaciju o izvršavanju. Ne tvrdi se da je ručno pregledana referenca okruženja
automatski izvedena iz SDK-a.

Referentna bilježnica odbija prebrisati postojeći `lineage.json`. Prije pokretanja
novog izvršavanja dovršite i provjerite čišćenje, a zatim sačuvajte tu potvrdu pod ID-om
izvršavanja u direktoriju dokumentacije. Nikada nemojte ukloniti nedovršenu potvrdu samo kako biste zaobišli
ovu provjeru; ona vam omogućuje pronalaženje resursa nakon neuspjele sesije bilježnice.

AutoML odabire svoje upravljano okruženje za treniranje; lokalno fiksirana verzija SDK-a ne
fiksira to udaljeno izvršno okruženje. Nemojte ga zamijeniti izmišljenom slikom „latest”.
Za strogu ponovljivost ponovnog treniranja pregledajte izvezeni kod za treniranje i
razriješeno okruženje prije izgradnje zasebnog naredbenog posla.

## 4. Neobavezna upravljana HTTPS inferencija i čišćenje

Referentna bilježnica povezuje registrirani MLflow `python_function` model s
[izričitim adapterom za predviđanje](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) i razriješenim okruženjem
za treniranje. Za ovaj AutoML primjer upotrijebite odgovarajuće okruženje koje održava Microsoft
i provjerite podržava li izvezeni model i poslužitelj
za inferenciju. Nemojte izmišljati oznaku slike ni instalirati pakete u neprovjerenu
izgradnju spremnika.

Ovo je dokumentirani postupak prilagođenog predviđanja, a ne automatsko generiranje okruženja
bez pisanja koda. Adapter jednom učitava provjereni model, čita nazive njegovih značajki
iz potpisa modela, provjerava zahtjeve i vraća numeričke oznake klasa.
Ne instalira pakete. Samo navođenje okruženja za treniranje ne
dokazuje da će se automatski generirani spremnik za inferenciju pokrenuti.

Provjerite [rezervaciju kvote za upravljanu krajnju točku](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
a ne samo broj jezgri jednog VM-a. Za SKU-ove na koje se odnosi rezerva od 20 % instanci,
jedna instanca nakon zaokruživanja naviše zahtijeva kvotu za dvije. Stoga je četverojezgrenom SKU-u DS3_v2
tijekom validacije trebalo osam dostupnih jezgri u obitelji, a ne šest. Odaberite
odobreni SKU koji zadovoljava i memorijske potrebe izvršavanja i stvarnu kvotu;
nemojte zaobilaziti ovu provjeru ni pretpostaviti da će manja instanca uvijek raditi.

Pomoćni modul ponovno provjerava sažetke preuzetih artefakata prije implementacije. Provjerite
potpis modela prije slanja pripremljenog `input_data` JSON-a. Omotnica
generirane skripte za predviđanje `Inputs` predstavlja **drugačiji** ugovor.

Uz zasebno odobrenu kvotu/proračun za posluživanje, postavite `AZUREML_SERVING_SKU` i
omogućite implementaciju. Upravljana krajnja točka koristi autentifikaciju Microsoft Entra
(`aad_token`), jednu instancu i HTTPS. Identitet koji poziva također treba
odgovarajuće dopuštenje za predviđanje na krajnjoj točki. Nemojte onemogućavati provjeru TLS-a ni
ispisivati bearer tokene. Bilježnica provjerava HTTPS URI za predviđanje, poziva
određenu implementaciju i provjerava jedan rezultat 0/1 po ulazu. Nikada ne jamči
određene oznake. Zahtjevi kojima nedostaju stupci moraju pasti na validaciji; Azure može
izravno vratiti HTTP 400/422 ili HTTP 424 sa zaglavljem pogreške modela koje navodi
400/422. Neuspjesi autentifikacije nisu uspješni testovi neispravnog ulaza.
Kada implementacija ne uspije, pomoćni modul pokušava lokalno spremiti dijagnostičke zapisnike
prije čišćenja. Čuvajte ih kao povjerljive podatke. Neuspješno pokretanje spremnika zahtijeva dijagnostiku
izvršnog okruženja, a ne slabiju autentifikaciju ni pretpostavku da je uzrok kvota.

Jednom upotrijebite izdvojene oznake kako biste izvijestili o točnosti i odzivu po klasama,
uključujući osnovnu vrijednost većinske klase i malu veličinu testnog skupa. Opetovano
podešavanje prema ovom testnom skupu pretvorilo bi ga u još jedan validacijski skup. Neobavezna
objašnjenja modela zahtijevaju dodatni rad i objašnjavaju prilagođeni model, a ne uzročnost.

Pokrenite izričito potvrđeno čišćenje referentne bilježnice čak i nakon neuspjeha. Ono
briše samo krajnju točku i klaster za treniranje s jedinstvenim nazivima
i oznakama vlasništva ovog izvršavanja. Brisanjem krajnje točke uklanjaju se njezine implementacije. Potvrdite brisanje
i u Studiju provjerite aktivne poslove, čvorove i sve zasebno stvorene računalne
instance. Resursi modela/podataka, preneseni blobovi, slike u registru i zapisnici mogu
ostati i stvarati troškove. Arhiviranje resursa ne znači brisanje njegovih pohranjenih
bajtova. Cijelu grupu resursa izbrišite samo zasebno odobrenim
postupkom čišćenja namjenskih resursa, a ne ovom bilježnicom.

Azure ML [meko brisanje radnog prostora](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
može zadržati metapodatke i rezervirati naziv izbrisanog radnog prostora 14 dana. Uklanjanje
grupe resursa ne znači da se naziv može odmah ponovno upotrijebiti. Za zasebno
odobreni jednokratni radni prostor razmotrite trajno brisanje **prije** uklanjanja
njegove grupe resursa; nikada nemojte trajno izbrisati postojeći/zajednički radni prostor kako biste zaobišli sukob
naziva.

## Povežimo sve

lokalne provjere sheme/API&#45;ja i,
tek nakon odobrenog izvršavanja, rezultate usluge uživo&#46; Zabilježite ih odvojeno&#46;
Zajedno čuvajte hash izvora, hashove izvedenih podjela, točan ID sredstva/okruženja/i posla,
metrike, potpis modela, oblik odgovora i potvrdu o čišćenju&#46;

11&#46; prosinca 2026&#46; izolirane provjere klasičnog Azure ML&#45;a dovršile su registraciju podataka,
sva tri ograničena ispitivanja AutoML&#45;a, registraciju modela i provjeru pet
preuzetih datoteka modela&#46; Eksplicitni adapter za bodovanje implementiran je na DS2_v2
instanci s razriješenim okruženjem koje je pripremio Microsoft i vratio je 60
numeričkih predviđanja putem autentificirane HTTPS krajnje točke&#46;

Točnost na izdvojenom skupu iznosila je **70%**, u usporedbi s **68.3%** većinskom klasom
kao osnovnom linijom&#46; Odziv za klasu smrti iznosio je samo **36.8%**; odziv za klasu koja nije smrt bio je
**85.4%**. AUC unakrsne validacije pri treniranju od **0.7738** druga je metrika
izračunata na drugim redcima&#46; Ovi rezultati na maloj kohorti nisu klinička validacija&#46;

Prva provjera neispravnog zahtjeva otkrila je pogrešku pri raščlanjivanju pogrešaka SDK&#45;a jer
je adapter vratio niz pogreške umjesto objekta s kodom i
porukom&#46; Nakon tog ispravka, ograničena naknadna provjera uživo potvrdila je i poziv SDK&#45;a
i izravni autentificirani HTTPS&#46; Oba su vratila ista 60 predviđanja
za valjani unos&#46; Zahtjevi s nedostajućim stupcem i prevelikim cijelim brojem vratili su
HTTP 424 sa statusom modela 400 i strukturiranom `InvalidRequest` pogreškom&#46; Ovdje
424 označava da je model odbio unos; riječ je o očekivanim provjerama odbijanja,
a ne o uspješnim predviđanjima ili neuspjesima autentifikacije&#46;

Naknadna provjera ponovno je upotrijebila provjereni model i točno unaprijed izrađeno okruženje, bez
ponovnog treniranja, a hash izvornog koda za bodovanje podudarao se s objavljenim adapterom&#46; Krajnja točka
i namjenski radni prostor uklonjeni su, a nepostojanje grupe resursa neovisno je
provjereno&#46; Raniji neuspjesi pri pokretanju spremnika i zbog kvote posluživanja
i dalje su stvarni povijesni neuspjesi, a ne očekivani negativni testovi&#46;

Zaseban cjelovit obilazak u pregledniku naknadno je izradio verzionirano sredstvo za treniranje,
dovršio ograničeni posao poslan putem Studija i pregledao njegove metrike,
matricu zabune, pet datoteka MLflowa i metapodatke izvođenja&#46; Pobjednički
VotingEnsemble registriran je putem Studija&#46; Njegov AUC unakrsne validacije bio je
**0.7644**; nemojte taj posao zamijeniti s gore procijenjenim modelom RandomForest treniranim putem SDK&#45;a&#46;
Pogledajte [obilazak u lekciji 18](../18-Low-Code/README.md#putting-it-together)
za konfiguraciju korisničkog sučelja i tumačenje&#46;

Napredni čarobnjak za krajnju točku prikazao je autentifikaciju Entra i prilagođeno bodovanje,
ali njegov odabir pripremljenih okruženja nije prikazao razriješenu verziju modela&#46;
Stranica verzioniranog registra ostala je dostupna&#46; Odobrena zamjenska opcija putem SDK&#45;a
implementirala je upravo to okruženje i neizmijenjeni adapter s modelom
registriranim putem Studija&#46; Poziv SDK&#45;a i autentificirani HTTPS ponovno su vratili
60 podudarnih predviđanja, a oba slučaja neispravnog unosa vratila su HTTP 424 sa
statusom modela 400 i `InvalidRequest`.

Za ovaj model treniran putem Studija točnost na izdvojenom skupu iznosila je **71.67%** u odnosu na
istu **68.33%** osnovnu liniju&#46; Odziv za klasu smrti iznosio je **26.32%** i odziv za klasu koja nije smrt
iznosio je **92.68%**. Veća točnost nije značila i bolje prepoznavanje
klase smrti&#46; Ovi rezultati pripadaju zasebnom izvođenju VotingEnsemblea,
a ne ranijem modelu RandomForest treniranom putem SDK&#45;a&#46; AUC na izdvojenom skupu nije izračunat na temelju
prikupljenih oznaka klasa&#46;

Izvorna kartica **Test** u Studiju pojavila se nakon dovršetka implementacije&#46; Njezin
zahtjev za jedan redak, pokrenut korisnikom, prikazao je poruku **Neuspješno testiranje modela&#58; mrežna pogreška**,
iako je isti zahtjev uspio putem autentificiranog HTTPS&#45;a&#46; Stoga izvođenje predviđanja u pregledniku
nije provjereno; uspjeh usluge ne poništava neuspjeh korisničkog sučelja&#46;
Nemojte neprimjetno mijenjati izvođenje, onemogućavati autentifikaciju ni oslabljivati
zaštitu preglednika&#46; Sačuvajte potvrde o ograničenom čišćenju za svako izvođenje; konačni
troškovi oblaka još nisu provjereni&#46;

## Vrijeme za vježbu

Dovršite [zadatak](assignment.md)&#46; Bez pristupa Azureu predajte lokalne
provjere i pregledanu specifikaciju posla te izričito označite blokirane korake uživo&#46;
To su korisni dokazi, a ne tvrdnja da je model implementiran&#46;

Usporedite svoje objašnjenje klasifikacije i evaluacije s Microsoftovim
[lekcijama o klasifikaciji u sklopu ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Ovaj dodatni materijal o klasičnom strojnome učenju ne zamjenjuje platformu Azure ML&#46;

Ako kasnije poželite izrađivati aplikacije generativne umjetne inteligencije, Microsoftov
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
neobavezna je, zasebna putanja učenja&#46; Njezini modeli i tijekovi rada za aplikacije
nisu zamjena za eksperiment klasičnog Azure ML SDK v2 iz ove lekcije&#46;

## Vodič kroz rješenje

Referentna [bilježnica](solution/notebook.ipynb) odvaja pripremu, treniranje,
odabir,/registraciju, implementaciju i čišćenje&#46; Pročitajte ćeliju s objašnjenjem
prije nego što omogućite svaki korak&#46; Pomoćna funkcija dijeli se s vođenom bilježnicom, pa
se njihove sheme sadržaja i sigurne postavke poslova ne mogu neovisno razići&#46;

Očekivani lokalni rezultati su 239/redaka za treniranje i 60/redaka za testiranje, bez ciljnih/stupaca za naknadnu provjeru
u zahtjevima te uspješni izvanmrežni testovi&#46; Pobjednici, metrike i oznake predviđanja uživo
ovise o izvođenju; neuspjehe i nedostupnu kvotu potrebno je prijaviti&#46;

## Provjera znanja

1. Zašto isključivanje značajke `time` smanjuje curenje informacija u vrijeme predviđanja, ali ne dokazuje kliničku valjanost?
2. Koji troškovi mogu ostati i nakon što neaktivni klaster za treniranje prijeđe na nultu minimalnu veličinu?

## Sažetak poglavlja

Povezali ste ugovor o podacima s ograničenim, verzioniranim tijekovima rada AutoML&#45;a i saznali
gdje prestaju lokalni dokazi&#46; Sljedeće, lekcija 20 istražuje kako propitivati dokaze
u primjenama u stvarnom svijetu&#46;

[Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Izvori i pregled verzija

Pregledano 11&#46; prosinca 2026&#46;&#58;

- [Povijest izdanja Azure ML&#45;a](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) i [Povijest izdanja Azure Identityja](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)&#58; trenutačne stabilne verzije klijenta navedene su iznad; neobjavljena izdanja nisu namijenjena instalaciji&#46;
- [Izdanja PyYAML&#45;a](https://github.com/yaml/pyyaml/releases)&#58; prikvačeni parser čita izvezene metapodatke modela pomoću `safe_load`; profil nije potpuna zaključana datoteka svih tranzitivnih ovisnosti&#46;
- [Konfiguriranje AutoML&#45;a pomoću SDK&#45;a v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)&#58; MLTable, klasifikacija i ograničenja&#46;
- [Službeni primjer tabličnog AutoML&#45;a](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)&#58; podređeni poslovi i generirani artefakti; njegov skup podataka razlikuje se od našega&#46;
- [Vodič za upravljanu krajnju točku MLflowa](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)&#58; registrirani modeli, bodovanje bez koda i eksplicitno prilagođeno bodovanje te `input_data`.
- [Autentifikacija krajnje točke](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) i [dozvole radnog prostora](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Obavijest o podršci za SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1)&#58; podrška je završila 30&#46; lipnja 2026&#46;; to ne znači da je svaki postojeći posao v1 prestao s izvođenjem&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->