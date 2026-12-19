# Životni ciklus podatkovne znanosti: analiza

|![ Sketchnote autora [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Životni ciklus podatkovne znanosti: analiza – _Sketchnote autora [@nitya](https://twitter.com/nitya)_ |

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Ishodi učenja i preduvjeti

Upotrijebite Pythonovo okruženje za ovaj kolegij i pokrenite bilježnicu iz ove lekcije u
direktoriju. Nadovezujući se na lekcije 7 i 14, sažet ćete podatke, uzorkovati ih i
postavljati upite; prepoznati nedosljednosti; te objasniti zašto obrasci sami po
sebi ne dokazuju uzročnost ni reprezentativnost.

Analiza u životnom ciklusu podataka istražuje mogu li dostupni podaci pomoći u odgovoru na pitanje. Može otkriti da su potrebni dodatni ili drukčiji dokazi. Ovaj korak može i procijeniti rješava li model predviđeni problem. Ova se lekcija usredotočuje na eksploratornu analizu podataka (EDA): tehnike za otkrivanje značajki, odnosa i ograničenja prije modeliranja.

 Upotrijebit ćemo ogledni skup podataka s [Kagglea](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) kako bismo pokazali kako se to može primijeniti pomoću Pythona i biblioteke Pandas. Ovaj skup podataka sadrži broj pojavljivanja nekih uobičajenih riječi u porukama e-pošte; izvori tih poruka nisu poznati. Upotrijebite [bilježnicu](notebook.ipynb) u ovom direktoriju kako biste pratili primjere.

## Eksploratorna analiza podataka

U fazi prikupljanja u životnom ciklusu podaci se pribavljaju, kao i informacije o problemima i pitanjima kojima se bavimo. No kako znamo da podaci mogu pomoći u postizanju željenog rezultata? 
Prisjetite se da podatkovni znanstvenik pri pribavljanju podataka može postaviti sljedeća pitanja:

-   Imam li dovoljno podataka za rješavanje ovog problema?
-   Jesu li podaci dovoljno kvalitetni za ovaj problem?
-   Ako na temelju tih podataka otkrijem dodatne informacije, trebamo li razmotriti promjenu ili redefiniranje ciljeva?
Eksploratorna analiza podataka postupak je upoznavanja s podacima koji može pomoći u odgovaranju na ta pitanja, kao i u prepoznavanju izazova pri radu sa skupom podataka. Usredotočimo se na neke od tehnika kojima se to postiže.

## Profiliranje podataka, deskriptivna statistika i Pandas

Kako procijeniti imamo li dovoljno podataka za rješavanje ovog problema? Profiliranje podataka može sažeti i prikupiti opće informacije o našem skupu podataka pomoću tehnika deskriptivne statistike. Profiliranje podataka pomaže nam razumjeti što nam je dostupno, a deskriptivna statistika koliko toga imamo na raspolaganju. 

U prethodnim smo lekcijama upotrijebili [`describe()` metodu](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) iz biblioteke pandas za sažimanje numeričkih stupaca. Ona prikazuje broj vrijednosti koje nisu nedostajuće, minimalne i maksimalne vrijednosti, srednje vrijednosti, standardne devijacije i kvantile. Ovi sažeci pomažu vam provjeriti pokrivenost i neuobičajene vrijednosti, ali sami po sebi ne dokazuju da su podaci dovoljni ili reprezentativni.

## Uzorkovanje i postavljanje upita

Istraživanje cijelog velikog skupa podataka može oduzeti mnogo vremena. Uzorak je manji odabir koji nam pomaže pregledati podatke. Veći, dobro osmišljen uzorak može smanjiti slučajnu neizvjesnost, ali sama veličina ne može ispraviti pristranost odabira. Za uopćavanje na populaciju potrebno je razumjeti kako su opažanja odabrana. Bilježnica upotrebljava `random_state=42` kako bi pregled deset redaka bio ponovljiv; to ne znači da je izvor izvornih poruka e-pošte reprezentativan.
Pandas ima [`sample()` funkciju koja je dio njegove biblioteke](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) kojoj možete proslijediti argument kojim određujete koliko nasumičnih uzoraka želite dobiti i upotrijebiti. 

Općenito postavljanje upita nad podacima može vam pomoći odgovoriti na neka općenita pitanja i provjeriti neke pretpostavke. Za razliku od uzorkovanja, upiti vam omogućuju da usmjerite pozornost na određene dijelove podataka o kojima imate pitanja. 
Metoda [`query()` metodu](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtrira **retke** pomoću uvjeta. U bilježnici `email_df.query("the < to")` odabire poruke e-pošte koje sadrže više pojavljivanja riječi „to” nego riječi „the”. Odabir stupaca zasebna je operacija, primjerice `email_df[["the", "to"]]`.

## Istraživanje pomoću vizualizacija

Ne morate čekati da podaci budu temeljito očišćeni i analizirani kako biste počeli izrađivati vizualizacije. Zapravo, vizualni prikaz tijekom istraživanja može pomoći u prepoznavanju obrazaca, odnosa i problema u podacima. Osim toga, vizualizacije omogućuju komunikaciju s osobama koje nisu uključene u upravljanje podacima te pružaju priliku za dijeljenje i razjašnjavanje dodatnih pitanja koja nisu obrađena u fazi prikupljanja. Pogledajte [odjeljak o vizualizacijama](../../3-Data-Visualization/README.md) kako biste saznali više o nekim popularnim načinima vizualnog istraživanja.

## Istraživanje radi prepoznavanja nedosljednosti

Sve teme iz ove lekcije mogu pomoći u prepoznavanju nedostajućih ili nedosljednih vrijednosti, no pandas nudi funkcije za provjeru nekih od njih. [isna() ili isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) mogu se upotrijebiti za provjeru nedostajućih vrijednosti. Važan dio istraživanja takvih vrijednosti u vašim podacima jest utvrditi zašto su uopće takve. To vam može pomoći odlučiti koje [radnje poduzeti da biste ih riješili](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Zadatak

[Istraživanje radi pronalaženja odgovora](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->