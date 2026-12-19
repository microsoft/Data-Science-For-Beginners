# Ponovljiv eksperiment s Azure ML SDK v2

## Upute

Upotrijebite podatke o zatajenju srca iz lekcije ili predložite drugi licencirani tablični
skup podataka za klasifikaciju s izričito definiranim ciljem i vremenom predviđanja. Nemojte koristiti
privatne zdravstvene kartone pacijenata. Pripremite rječnik podataka, izvor/licencu/kontrolni zbroj,
skup za treniranje/testni skup i obrazloženje isključivanja curenja podataka.

Pokrenite lokalne testove/sheme i sadržaja zahtjeva te sastavite AutoML posao SDK-a v2 s
izričitim verzijama podataka, metrikom validacije i ograničenim postavkama/vremena izračuna.
Objasnite kako biste usporedili rezultate s jednostavnom početnom osnovom. Završni testni skup držite
izvan odabira modela.

Samo uz odobreni radni prostor, dopuštenja, kvotu i proračun pokrenite treniranje i
registrirajte odabrani model. Zabilježite izvor/sažete vrijednosti sažetaka podjele, verziju podataka, ID-jeve nadređenog
i podređenog posla, razriješenu verziju okruženja, metriku i verziju modela.
Neobavezna implementacija upravljanog HTTPS-a zahtijeva zasebno odobrenje proračuna, valjane
provjere/zahtjeva i odgovora te dokaze o ograničenom čišćenju. Objasnite ograničenja modela;
nemojte tvrditi da je riječ o kliničkom sustavu za predviđanje ili zajamčenim oznakama.

Bez pristupa predajte lokalne dokaze i označite svaki aktivni korak kao **blokiran**.
Iskrena predaja izrađena izvan mreže može zadovoljiti kriterije učenja; to nije
prihvaćanje u oblaku. Usporedite svoj rad s [referentnim rješenjem](solution/notebook.ipynb).

## Rubrika

| Kriterij | Izvrsno | Zadovoljavajuće | Potrebno poboljšati |
| --- | --- | --- | --- |
| Podaci/dizajn evaluacije | Navodi licencu i kontrolni zbroj; obrazlaže značajke, vrijeme predviđanja, podjelu, metriku i početnu osnovu. | Definira cilj i podjelu uz navođenje nekih ograničenja. | Dolazi do curenja cilja/ili budućih informacija, odnosno nema podrijetla podataka. |
| SDK/ponovljivost | Koristi SDK v2, izričite verzije i uspješno prolazi lokalne provjere sheme/i API-ja; bilježi aktivno podrijetlo ili jasno označava blokirane korake. | Sastavlja valjan posao i bilježi većinu ulaznih podataka. | Koristi zastarjele API-je ili tvrdi da su neizvršeni koraci uspješno prošli. |
| Tumačenje | Objašnjava neizvjesnost, neravnotežu klasa i upotrebu izdvojenog skupa bez jamčenja rezultata. | Prikazuje rezultate uz navođenje ograničenja. | Tretira metrike rangiranja kao kliničku valjanost ili uzročnost. |
| Troškovi/poslovanje | Koristi treniranje uz minimalne troškove, ograničeno pretraživanje, neobavezno posluživanje i potvrdu o ograničenom čišćenju (ili izričit plan čišćenja koji nije izvršen). | Opisuje izračun i čišćenje, ali zanemaruje preostale troškove. | Ostavlja plaćene resurse bez obračuna ili predlaže široko brisanje. |

## Dodatno učenje (neobavezno)

Microsoftov [Generativni AI za početnike](https://github.com/microsoft/generative-ai-for-beginners)
nudi zaseban put za izradu aplikacija. Kao neocjenjivanu vježbu čitanja,
usporedite njegova pitanja za evaluaciju s metrikama ovog klasifikacijskog zadatka i
izdvojenim testnim skupom. Nemojte zamijeniti tijek rada Azure ML SDK v2 niti implementirati
dodatne resurse za ovu usporedbu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->