# Vodič za učenje: izgradite samopouzdanje u radu s podacima

Dobro došli! Ne morate razumjeti cijelo područje podatkovne znanosti prije nego što
počnete. Započnite pitanjem koje vam je važno, prođite kroz jedan mali primjer
i iskoristite ono što naučite kako biste postavili bolje pitanje.

Ovaj vam vodič pomaže snaći se u [nastavnom programu od 20 lekcija](README.md#lessons).
On nadopunjuje lekcije, ali ne zamjenjuje njihova objašnjenja,
skupove podataka, kvizove ni zadatke. Tijekom rada vodite vlastite bilješke.

## Uvod

Podatkovna znanost služi se opažanjima za istraživanje pitanja. Primjerice, popis
dnevnih temperatura može vam pomoći opisati tjedan, ali ne može objasniti svaki
razlog zbog kojeg se vrijeme promijenilo. Naučiti razlikovati što podaci pokazuju, a što
ne mogu dokazati, jednako je važno kao i naučiti pisati kod.

Od pitanja i odgovornog korištenja podataka prijeći ćete na pripremu, grafikone
i komunikaciju. Kasnije lekcije predstavljaju usluge u oblaku i strojno
učenje, pri kojem program uči obrasce iz primjera. Najprije isprobajte lokalne
aktivnosti; za početak vam ne treba Azure račun.

## Ciljevi učenja

Cilj je objasniti svoje odluke, a ne samo ponoviti dobiveni rezultat. Koristan
rezultat obuhvaća pitanje, korištene podatke, poduzete korake i ograničenja
vašeg zaključka.

Pomoću sljedećih ciljeva provjerite svoj napredak. Ako vam je neki još nepoznat,
vratite se na pripadajuću lekciju i isprobajte jednostavniji primjer prije nego što nastavite.

- **Postavite korisno pitanje**: Odredite što želite saznati i mogu li vam dostupna
  opažanja pomoći da na to odgovorite.
- **Odgovorno radite s podacima**: Provjerite dopuštenje, privatnost i moguću pristranost,
  odnosno sustavno iskrivljenje podataka ili načina na koji ih tumačite.
- **Pripremite i istražite opažanja**: Pronađite nedostajuće vrijednosti, usporedite skupine i
  odaberite izračune koji odgovaraju pitanju.
- **Jasno objasnite rezultat**: Odaberite prikladan grafikon, navedite njegove mjerne jedinice
  i nemojte tvrditi da povezanost dokazuje uzročno-posljedičnu vezu.
- **Omogućite ponavljanje svojeg rada**: Zabilježite dovoljno informacija da druga osoba može
  ponoviti vaše korake s istim podacima i softverom.

## Osnovna predznanja

Započnite s [vodičem za instalaciju](INSTALLATION.md), a zatim pokrenite jedan od
[uvodnih primjera](examples/README.md). Ti vam mali programi pružaju
priliku da provjerite postavke prije nego što otvorite dulju bilježnicu.

Bilježnica objedinjuje objašnjenja i izvršive ćelije koda. Njezina *jezgra* je
proces koji pokreće kod i pamti vrijednosti između ćelija. Ponovno pokretanje
jezgre i pokretanje ćelija redom pomaže otkriti korake koji slučajno
ovise o ranijem eksperimentu.

- **Osnove Pythona**: Vježbajte pohranjivanje vrijednosti, korištenje popisa stavki i pozivanje
  funkcije, odnosno imenovane operacije koja može primiti ulazne podatke i vratiti
  rezultat. Lekcija 07 nadograđuje te ideje, a ne podučava cijeli Python.
- **Zasebno okruženje**: Koristite Pythonovo okruženje dokumentirano u tečaju,
  skup paketa odvojen od onih u drugim projektima. Slijedite
  podržane verzije i sigurnosnu napomenu u vodiču za instalaciju, umjesto da
  instalirate verzije koje su vam slučajno dostupne.
- **Mjesto za vaš rad**: Bilješke i kopije vježbi čuvajte odvojeno od
  referentnih rješenja. Pri dijeljenju izvedene verzije nemojte objavljivati vjerodajnice, privatne zapise ni generirane
  izlazne podatke.

## Isplanirajte svoj put

Tečaj predlaže deset tjedana, s dvije lekcije tjedno. Shvatite to kao pomoć pri
planiranju, a ne kao rok: statistici ili novom programskom alatu možda će
trebati posvetiti još jednu sesiju učenja.

Tablica navodi mali rezultat kojemu možete težiti u svakoj fazi. Obavite i
aktivnosti iz same lekcije; ove kratke kontrolne točke ne zamjenjuju njezine
zadatke ni smjernice za ocjenjivanje.

| Tjedan | Lekcije | Korisna kontrolna točka |
| --- | --- | --- |
| 1 | [01: Definiranje podatkovne znanosti](1-Introduction/01-defining-data-science/README.md) i [02: Etika](1-Introduction/02-ethics/README.md) | Zapišite pitanje i odredite na koga bi korištenje podataka moglo utjecati. |
| 2 | [03: Definiranje podataka](1-Introduction/03-defining-data/README.md) i [04: Statistika i vjerojatnost](1-Introduction/04-stats-and-probability/README.md) | Opišite vrste vrijednosti u skupu podataka i objasnite jedan sažeti pokazatelj bez uzročno-posljedičnih tvrdnji. |
| 3 | [05: Relacijski podaci](2-Working-With-Data/05-relational-databases/README.md) i [06: N relacijski podaci](2-Working-With-Data/06-non-relational/README.md) | Objasnite kada su povezane tablice ili zapisi u obliku dokumenata prikladni za neko pitanje. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) i [08: Priprema](2-Working-With-Data/08-data-preparation/README.md) | Učitajte tablicu, pregledajte nedostajuće vrijednosti i objasnite odluku o čišćenju podataka. |
| 5 | [09: Količine](3-Data-Visualization/09-visualization-quantities/README.md) i [10: Distribucije](3-Data-Visualization/10-visualization-distributions/README.md) | Usporedite skupine i prikažite raspodjelu mjerenja. |
| 6 | [11: Omjeri](3-Data-Visualization/11-visualization-proportions/README.md) i [12: Povezanosti](3-Data-Visualization/12-visualization-relationships/README.md) | Označite usporedbu dijela i cjeline te objasnite zašto korelacija nije dokaz uzročnosti. |
| 7 | [13: Smislene vizualizacije](3-Data-Visualization/13-meaningful-visualizations/README.md) i [14: Životni ciklus podatkovne znanosti](4-Data-Science-Lifecycle/14-Introduction/README.md) | Odaberite grafikon za određenu publiku i zabilježite izvor podataka. |
| 8 | [15: Analiza](4-Data-Science-Lifecycle/15-analyzing/README.md) i [16: Komunikacija](4-Data-Science-Lifecycle/16-communication/README.md) | Predstavite jedan nalaz s potkrepljujućim dokazima i ograničenjima. |
| 9 | [17: Koncepti oblaka](5-Data-Science-In-Cloud/17-Introduction/README.md) i [18: Strojno učenje bez koda](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Objasnite kada su resursi u oblaku korisni i navedite potrebna dopuštenja, troškove i obveze čišćenja. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) i [20: Primjeri iz stvarnog svijeta](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Razlikujte treniranje (učenja obrazaca) od zaključivanja (korištenja istreniranog modela za predviđanja), i procijenite tvrdnju iz stvarnog svijeta. |

Za alternativni jezik za izradu grafikona,
[program za vizualizaciju podataka u R-u](3-Data-Visualization/R/README.md) obuhvaća lekcije 09–12.
Slijedite njegove zasebne upute za postavljanje; funkcionalno Pythonovo okruženje ne instalira R.

## Uvedite rutinu učenja

Sada imate plan za prolazak kroz tečaj. Rutina koju možete ponavljati olakšava
utvrđivanje proizlazi li poteškoća iz nove ideje, podataka ili vaših postavki.

Isprobajte isti slijed za svaku lekciju. Kvizovi vam pomažu uočiti
što trebate dodatno proučiti; nisu razlog za žurbu ni za uspoređivanje svojeg tempa s
tempom neke druge osobe.

1. **Riješite kviz prije lekcije** i zabilježite nepoznate pojmove.
2. **Čitajte lekciju u kraćim dijelovima**, i objašnjavajte svaku novu ideju vlastitim
   riječima prije nego što kopirate njezin kod.
3. **Pokrenite primjer u dokumentiranom okruženju i radnom direktoriju**.
   Radni direktorij mapa je koja se koristi za razrješavanje relativnih putanja datoteka.
4. **Promijenite jedan ulazni podatak i predvidite rezultat**. Usporedite svoje predviđanje s
   onim što se doista dogodi, a zatim pokušajte riješiti zadatak prije nego što otvorite rješenje.
5. **Riješite kviz nakon lekcije i zapišite kratki osvrt:**: što je uspjelo,
   što vas je iznenadilo i čemu se želite vratiti.

Ponekad je prazna ćelija za vježbu namjerno ostavljena nedovršenom. Poslužite se uputama iz lekcije i
uputama iz [vodiča za provjeru](VALIDATION.md) kako biste razlikovali polaznikov
TODO od referentnog primjera koji bi se trebao pokrenuti bez izmjena.

## Vježbajte na malom izračunu

Prije rada s većim skupom podataka isprobajte izračun koji možete ručno provjeriti.
Tri mase ptica u nastavku predstavljaju **izmišljene vrijednosti za vježbu, izražene u gramima,**, a ne
opažanja iz skupa podataka o pticama u tečaju ni uzorak stvarne populacije.

Pokrenite svaki primjer u zasebnoj Pythonovoj ćeliji. Svaki blok sadrži ulazne podatke koji su mu
potrebni, pa ga možete pokrenuti i samostalno. Najprije ćemo prebrojiti opažanja,
zatim izračunati njihovu srednju vrijednost i naposljetku omogućiti ponovnu upotrebu izračuna.

### 1. korak: prebrojite opažanja

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Uglate zagrade stvaraju *popis*, , uređenu zbirku vrijednosti.
`len` prebrojava njegove stavke, a `print` prikazuje rezultat: `3`. Zamislite to kao
provjeru broja mjerenja na obrascu za bilježenje prije izračuna sažetih vrijednosti.

### 2. korak: izračunajte srednju vrijednost

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Aritmetička *sredina* zbroj je mjerenja podijeljen njihovim brojem.
Ovdje je `20 + 35 + 45` jednako `100`, a `100 / 3` iznosi približno `33.3` grama.
Možete to zamisliti i kao ravnomjernu raspodjelu ukupne mase na tri opažanja.

Program ispisuje `Mean mass: 33.3 g`. Znak `f` ispred navodnika
omogućuje da se vrijednost unutar vitičastih zagrada prikaže u tekstu; `:.1f` prikazuje jedno decimalno
mjesto. Zaokruživanje prikaza ne mijenja pohranjeni izračun.

### 3. korak: ponovno upotrijebite izračun

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` definira funkciju, a `masses` označava popis koji joj je predan prilikom
poziva. `return` vraća izračunatu srednju vrijednost pozivatelju. Rezultat je
i dalje `Mean mass: 33.3 g`, ali sada istu operaciju možete ponovno upotrijebiti s drugim
popisom brojčanih mjerenja u gramima.

`if not masses` provjerava je li popis prazan. U tom slučaju
`raise ValueError(...)` prekida izvođenje uz jasnu poruku umjesto dijeljenja s nulom.
Prazan popis ne znači da je srednja vrijednost nula; znači da se srednja vrijednost ne može izračunati
iz zadanih opažanja.

## Sve zajedno

Ovaj mali primjer slijedi isti obrazac kao i veća analiza: postavite
pitanje, proučite opažanja, provedite prikladan izračun i objasnite
što rezultat znači. Grafikon ili istrenirani model dodaje alate tom postupku;
ne uklanja potrebu za prosudbom.

Ovim ciklusom povežite cjeline tečaja. Dopuštenja, privatnost i moguća
pristranost važni su tijekom cijelog postupka, a neočekivan rezultat može vas vratiti
na izvorno pitanje.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Dijagram je izrađen u Mermaidu, tekstualnom formatu dijagrama koji podržava GitHub.
Ako vaš preglednik prikazuje izvorni tekst umjesto crteža, pratite korake ovim redom:
pitanje, podaci, priprema, analiza, komunikacija, pa novo pitanje.

## Vođena vježba

Prebrojili ste opažanja i izračunali srednju vrijednost. Sada promijenite ulazne podatke
kako biste vidjeli koji dijelovi rezultata ovise o podacima, a koji o njihovu
redoslijedu.

Prije svake promjene predvidite rezultat, a zatim ponovno pokrenite treći primjer.
Zadržite izvorne vrijednosti u bilješkama kako biste mogli usporediti rezultate,
umjesto da ih pokušavate zapamtiti.

1. Dodajte `100` na popis za vježbu. Predvidite hoće li srednja vrijednost porasti ili pasti.
2. Vratite izvorne vrijednosti i promijenite njihov redoslijed u `[45, 20, 35]`. Predvidite
   hoće li promjena redoslijeda promijeniti srednju vrijednost.
3. Isprobajte `mean_mass([])` nakon definiranja funkcije. Pročitajte poruku o pogrešci
   i objasnite zašto bi vraćanje nule bilo pogrešno.
4. Napišite dvije rečenice: jednu koja opisuje izračunatu srednju vrijednost, a drugu
   koja objašnjava zašto ova izmišljena opažanja ne mogu opisivati sve ptice.

Kao sljedeći korak s podacima iz tečaja isprobajte primjere za
[učitavanje i analizu](examples/README.md). Prije tumačenja vrijednosti provjerite izvor podataka,
opise stupaca i mjerne jedinice.

## Objašnjenje rješenja

Nakon što pokušate riješiti vježbu, usporedite svoje zaključivanje s ovim objašnjenjima.
Neočekivan rezultat koristan je dokaz: provjerite ulazne vrijednosti i
operaciju prije nego što pretpostavite da vam treba složenija metoda.

Ista funkcija obrađuje prve dvije promjene jer kao
ulaz prima popis. Treća promjena namjerno provjerava njezinu provjeru praznog ulaza; ta
je pogreška očekivana, a ne znak da je instalacija neispravna.

- **Dodavanje veće vrijednosti opažanja**: Zbroj postaje `200` a broj opažanja
  postaje `4`, pa je srednja vrijednost `50.0 g`. Veća vrijednost može znatno pomaknuti srednju vrijednost,
  što je jedan od razloga zašto treba proučiti i raspodjelu.
- **Promjena redoslijeda**: Zbroj i broj opažanja ostaju `100` i `3`, pa
  prikazana srednja vrijednost ostaje nepromijenjena. `33.3 g`.
- **Uklanjanje svih opažanja**: Funkcija izaziva pogrešku `ValueError` s porukom
  `Provide at least one mass in grams.` Prikupite ili navedite valjana opažanja
  prije izračuna srednje vrijednosti.
- **Objašnjenje ograničenja**: Možete napisati: „Srednja vrijednost ove tri vrijednosti za vježbu
  iznosi približno 33,3 g. Izmišljene su za ovu vježbu, pa ne
  dokazuju kolika je srednja masa bilo koje populacije ptica.”

## Provjera znanja

Zastanite i objasnite ove ideje bez gledanja koda. Ako ih možete objasniti
jednostavnim riječima, to je dobar pokazatelj da vam izračun ima
smisla.

Ako vam odgovor nije jasan, vratite se malom primjeru umjesto da dodajete nove
alate. Svoje zaključivanje možete usporediti s predloženim odgovorima u nastavku.

1. Zašto prazan popis ne bi trebao dati srednju vrijednost nula?
2. Ako dvije mjere imaju tendenciju istodobnog porasta, dokazuje li to da jedna uzrokuje promjenu
   druge?

<details>
<summary>Usporedite svoje zaključivanje</summary>

Prazan popis ne sadrži opažanja. Nula je moguća izmjerena vrijednost,
nije zamjena za nedostajuće dokaze.

Ne. Povezanost može odražavati druge utjecaje, način na koji su opažanja
odabrana ili slučajnost. Utvrđivanje uzročnosti zahtijeva dodatne dokaze i
odgovarajući nacrt istraživanja.

</details>

## Proslavite svoj napredak i odaberite sljedeći korak

Imate plan učenja, rutinu lekcija koju možete ponavljati i mali izračun
koji možete objasniti i prilagoditi. Zadržite te navike kad skupovi podataka postanu veći:
pregledajte ulazne podatke, provjerite postupak i navedite ograničenja rezultata.

Nastavite sa sljedećom lekcijom kurikuluma prije dodavanja još jedne platforme.
Aktivnosti u oblaku zahtijevaju vlastita dopuštenja i čišćenje, a uspješna
lokalna ili automatizirana provjera ne znači da je svaka hostana usluga
dostupna na vašem računu.

- **Produbite znanje o klasičnom strojnom učenju**: Nastavite uz
  [Strojno učenje za početnike](https://github.com/microsoft/ML-For-Beginners)
  ako želite dodatno vježbati odabir i vrednovanje modela.
- **Istražite šire koncepte umjetne inteligencije**: Upotrijebite
  [Umjetna inteligencija za početnike](https://github.com/microsoft/AI-For-Beginners) kako biste proučili
  pristupe koji nadilaze ovaj tečaj znanosti o podacima.
- **Zasebno istražite generativnu umjetnu inteligenciju**: Upotrijebite
  [Generativna umjetna inteligencija za početnike](https://github.com/microsoft/generative-ai-for-beginners)
  za sustave koji generiraju sadržaj. Ova neobavezna nadogradnja ne zamjenjuje
  klasični program tečaja Azure Machine Learning.

Ako neki korak ne funkcionira, pogledajte odjeljak [rješavanje problema](TROUBLESHOOTING.md) ili
[podršku](SUPPORT.md), ili pitajte u
[namjenskom kanalu na Discordu](https://aka.ms/foundry/discord).
Kad zatražite pomoć, navedite lekciju, naredbu,
verzije softvera i poruku o pogrešci, ali uklonite vjerodajnice i osobne podatke.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->