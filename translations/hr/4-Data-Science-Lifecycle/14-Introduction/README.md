# Uvod u životni ciklus podatkovne znanosti

|![ Sketchnote izradio [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Uvod u životni ciklus podatkovne znanosti – _Sketchnote izradila [@nitya](https://twitter.com/nitya)_ |

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Ishodi učenja i preduvjeti

Nadovežite se na lekcije 1–8: razlikujte odluke o prikupljanju, obradi i održavanju;
postavljajte mjerljiva pitanja dionicima i procijenite podržava li skup podataka
te ciljeve. Zadatak se služi priloženom CSV datotekom s podacima o taksijima i osnovama pandas biblioteke iz lekcije 7
(ili preglednikom proračunskih tablica). Nije vam potreban račun u oblaku.

Do sada ste vjerojatno shvatili da je podatkovna znanost proces. Taj se proces može podijeliti u 5 faza:

- Prikupljanje
- Obrada
- Analiza
- Komunikacija
- Održavanje


Ova se lekcija usredotočuje na 3 dijela životnog ciklusa: prikupljanje, obradu i održavanje.

![Dijagram životnog ciklusa podatkovne znanosti](../../../../translated_images/hr/data-science-lifecycle.a1e362637503c4fb.webp)
> Fotografija: [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Prikupljanje

Prije početka zadatka upotrijebite Python okruženje tečaja i otvorite
`notebook.ipynb` s ovom mapom lekcije kao radnom mapom. Nije potreban Azure
račun: uzorak podataka o taksijima već je uključen u repozitorij.

Prva je faza životnog ciklusa vrlo važna jer sljedeće faze ovise o njoj. Ona praktički objedinjuje dvije faze: pribavljanje podataka te definiranje svrhe i problema kojima se treba pozabaviti. 
Za definiranje ciljeva projekta potrebno je dublje razumijevanje problema ili pitanja. Najprije trebamo prepoznati i uključiti one kojima je potrebno riješiti problem. To mogu biti dionici u tvrtki ili pokrovitelji projekta koji mogu pomoći utvrditi tko će ili što će imati koristi od projekta te što im je potrebno i zašto. Dobro definiran cilj treba biti mjerljiv i kvantificiran kako bi se odredio prihvatljiv rezultat. 

Pitanja koja podatkovni znanstvenik može postaviti:

-	Je li se netko već bavio ovim problemom? Što je otkriveno?
-	Razumiju li svi uključeni svrhu i cilj?
-	Postoje li nejasnoće i kako ih možemo smanjiti?
-	Koja su ograničenja?
-	Kako bi mogao izgledati konačni rezultat?
-	Koliko su resursa ((vremena, ljudi i računalnih resursa)) dostupni?

Slijedi utvrđivanje, prikupljanje i naposljetku istraživanje podataka potrebnih za postizanje definiranih ciljeva. U ovoj fazi pribavljanja podataka podatkovni znanstvenici moraju procijeniti i količinu i kvalitetu podataka. To zahtijeva određeno istraživanje podataka kako bi se potvrdilo da će prikupljeni podaci omogućiti postizanje željenog rezultata.  

Pitanja koja podatkovni znanstvenik može postaviti o podacima:

-	Koji su mi podaci već dostupni?
-	Tko je vlasnik tih podataka?
-	Koja su pitanja privatnosti? 
-	Imam li dovoljno podataka za rješavanje ovog problema?
-	Jesu li podaci dovoljno kvalitetni za ovaj problem?
-	Ako na temelju tih podataka otkrijem dodatne informacije, trebamo li razmotriti promjenu ili redefiniranje ciljeva?

## Obrada

Faza obrade u životnom ciklusu usredotočena je na otkrivanje obrazaca u podacima i izradu modela. Neke tehnike koje se koriste u fazi obrade zahtijevaju statističke metode za otkrivanje obrazaca. Čovjeku bi to obično bio zamoran zadatak s velikim skupom podataka pa se za ubrzavanje procesa računalima prepušta glavnina posla. U ovoj se fazi također susreću podatkovna znanost i strojno učenje. Kao što ste naučili u prvoj lekciji, strojno učenje proces je izrade modela za razumijevanje podataka. Modeli predstavljaju odnose među varijablama u podacima i pomažu predvidjeti ishode.

U kurikulu ML for Beginners obrađene su uobičajene tehnike koje se koriste u ovoj fazi. Slijedite poveznice da biste saznali više o njima:

- [Klasifikacija](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Razvrstavanje podataka u kategorije radi učinkovitije upotrebe.
- [Klasteriranje](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Grupiranje sličnih podataka.
- [Regresija](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Utvrđivanje odnosa među varijablama radi predviđanja ili prognoziranja vrijednosti.

## Održavanje

Na dijagramu životnog ciklusa možda ste primijetili da se održavanje nalazi između prikupljanja i obrade. Održavanje je kontinuirani proces upravljanja podacima, njihova pohranjivanja i zaštite tijekom projekta te ga treba uzeti u obzir tijekom cijelog projekta. 

### Pohrana podataka

Razmatranja o tome kako i gdje se podaci pohranjuju mogu utjecati na trošak pohrane, kao i na brzinu pristupa podacima. Takve odluke vjerojatno neće donositi samo podatkovni znanstvenik, ali on može odlučivati o načinu rada s podacima na temelju načina na koji su pohranjeni.

Evo nekih aspekata suvremenih sustava za pohranu podataka koji mogu utjecati na te odluke: 

**Lokalno nasuprot vanjskom smještaju nasuprot javnom ili privatnom oblaku**

**Lokalno** znači da se podaci hostaju i njima upravlja na infrastrukturi na lokaciji vaše organizacije; **vanjski smještaj** znači da se podaci hostaju negdje drugdje. Pružatelji javnih usluga u oblaku dijele temeljnu infrastrukturu među korisnicima, a pritom njihove resurse logički odvajaju. I dalje trebate odabrati odgovarajuće regije, kontrole pristupa, postavke zadržavanja i mjere zaštite podataka; upotreba oblaka ne oslobađa vas tih odgovornosti. Privatni oblak služi jednoj organizaciji i može biti hostan lokalno ili izvan njezine lokacije. Te ćete mogućnosti istražiti u [lekcijama o oblaku](../../5-Data-Science-In-Cloud/README.md).

**Hladni nasuprot vrućim podacima**

Pri treniranju modela možda će vam trebati više podataka za treniranje. Ako ste zadovoljni svojim modelom, pristizat će novi podaci koje će model obrađivati. U svakom slučaju, trošak pohrane i pristupa podacima povećavat će se kako ih bude sve više. Odvajanje podataka koji se rijetko upotrebljavaju, poznatih kao hladni podaci, od često korištenih vrućih podataka može biti jeftinija opcija za pohranu, bilo putem hardvera ili softverskih usluga. Ako je potrebno pristupiti hladnim podacima, njihovo dohvaćanje može potrajati malo dulje nego dohvaćanje vrućih podataka.

### Upravljanje podacima

Tijekom rada s podacima možda ćete otkriti da neke podatke treba očistiti tehnikama obrađenima u lekciji posvećenoj [pripremi podataka](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) kako biste izradili točne modele. Kada pristignu novi podaci, bit će potrebno primijeniti neke od istih postupaka kako bi se održala dosljedna kvaliteta. Neki će projekti uključivati automatizirani alat za čišćenje, agregiranje i komprimiranje podataka prije njihova premještanja na konačnu lokaciju. Azure Data Factory primjer je takvog alata.

### Zaštita podataka

Jedan od glavnih ciljeva zaštite podataka jest osigurati da oni koji s njima rade kontroliraju što se prikuplja i u kojem se kontekstu upotrebljava. Zaštita podataka podrazumijeva ograničavanje pristupa samo onima kojima je potreban, pridržavanje lokalnih zakona i propisa te poštivanje etičkih standarda, o čemu se govori u [lekciji o etici](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Evo što tim može učiniti kako bi vodio računa o sigurnosti:

- Potvrditi da su svi podaci šifrirani
- Obavijestiti korisnike o načinu upotrebe njihovih podataka
- Ukloniti pristup podacima osobama koje su napustile projekt 
- Dopustiti samo određenim članovima projekta da mijenjaju podatke


## 🚀 Izazov

Postoje mnoge inačice životnog ciklusa podatkovne znanosti. Pojedini koraci mogu imati različite nazive, a broj faza može se razlikovati, no sve inačice obuhvaćaju iste procese spomenute u ovoj lekciji.

Istražite [životni ciklus procesa Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) i [industrijski standardni proces za rudarenje podataka](https://www.datascience-pm.com/crisp-dm-2/). Navedite 3 sličnosti i razlike između njih.

|Proces Team Data Science Process (TDSP)|Industrijski standardni proces za rudarenje podataka (CRISP-DM)|
|--|--|
|![Životni ciklus podatkovne znanosti tima](../../../../translated_images/hr/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Slika Data Science Process Alliance](../../../../translated_images/hr/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Slika: [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Slika: [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Ponavljanje i samostalno učenje

Primjena životnog ciklusa podatkovne znanosti obuhvaća više uloga i zadataka, pri čemu se neke osobe mogu usredotočiti na određene dijelove pojedinih faza. Proces Team Data Science Process nudi nekoliko resursa koji objašnjavaju koje uloge i zadatke netko može imati u projektu.

* [Uloge i zadaci u procesu Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Izvršavanje zadataka podatkovne znanosti: istraživanje, modeliranje i implementacija](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Zadatak

[Procjena skupa podataka](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->