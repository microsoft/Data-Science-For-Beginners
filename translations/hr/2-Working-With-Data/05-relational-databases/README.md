# Rad s podacima: relacijske baze podataka

|![ Sketchnote autora [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Rad s podacima: relacijske baze podataka – _Sketchnote autora [@nitya](https://twitter.com/nitya)_ |

Vjerojatno ste u prošlosti koristili proračunsku tablicu za pohranu informacija. Imali ste skup redaka i stupaca, pri čemu su retci sadržavali informacije (ili podatke), a stupci su opisivali informacije (koje se ponekad nazivaju metapodacima). Relacijska baza podataka temelji se na ovom osnovnom načelu stupaca i redaka u tablicama, što vam omogućuje raspoređivanje informacija u više tablica. Tako možete raditi sa složenijim podacima, izbjeći dupliciranje i fleksibilnije istraživati podatke. Istražimo koncepte relacijske baze podataka.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Sve počinje tablicama

U srži relacijske baze podataka nalaze se tablice. Kao i proračunska tablica, tablica je skup stupaca i redaka. Redak sadrži podatke ili informacije s kojima želimo raditi, primjerice naziv grada ili količinu oborina. Stupci opisuju podatke koje pohranjuju.

Započnimo istraživanje izradom tablice za pohranu informacija o gradovima. Možemo početi njihovim nazivom i državom. Te bismo podatke mogli pohraniti u tablicu ovako:

| Grad     | Država       |
| -------- | ------------- |
| Tokio    | Japan         |
| Atlanta  | Sjedinjene Američke Države |
| Auckland | Novi Zeland   |

Primijetite da nazivi stupaca **Grad** i **Država** opisuju pohranjene podatke, a svaki redak sadrži informacije o jednom gradu.

## Nedostaci pristupa s jednom tablicom

Vjerojatno vam se gornja tablica čini prilično poznatom. Dodajmo u našu bazu podataka u nastajanju još neke podatke – godišnju količinu oborina (u milimetrima). Usredotočit ćemo se na 2018., 2019. i 2020. godinu. Kad bismo ih dodali za Tokio, to bi moglo izgledati ovako:

| Grad  | Država | Godina | Količina |
| ----- | ------- | ---- | ------ |
| Tokio | Japan   | 2020 | 1690   |
| Tokio | Japan   | 2019 | 1874   |
| Tokio | Japan   | 2018 | 1445   |

Što primjećujete u našoj tablici? Možda ste primijetili da stalno iznova ponavljamo naziv grada i države. To može zauzeti prilično mnogo prostora za pohranu, a uglavnom nije potrebno imati više kopija. Tokio ipak ima samo jedan naziv koji nas zanima.

Dobro, pokušajmo nešto drugo. Dodajmo novi stupac za svaku godinu:

| Grad     | Država       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokio    | Japan         | 1445 | 1874 | 1690 |
| Atlanta  | Sjedinjene Američke Države | 1779 | 1111 | 1683 |
| Auckland | Novi Zeland   | 1386 | 942  | 1176 |

Time se izbjegava dupliciranje redaka, ali pojavljuje se nekoliko drugih poteškoća. Morali bismo mijenjati strukturu tablice svaki put kad se pojavi nova godina. Osim toga, kako se količina podataka povećava, godine u stupcima otežat će dohvaćanje i izračunavanje vrijednosti.

Zato su nam potrebne višestruke tablice i odnosi među njima. Razdvajanjem podataka možemo izbjeći dupliciranje i fleksibilnije raditi s njima.

## Koncepti odnosa

Vratimo se našim podacima i odlučimo kako ih želimo razdvojiti. Znamo da želimo pohraniti naziv i državu naših gradova pa će vjerojatno biti najbolje da ih smjestimo u jednu tablicu.

| Grad     | Država       |
| -------- | ------------- |
| Tokio    | Japan         |
| Atlanta  | Sjedinjene Američke Države |
| Auckland | Novi Zeland   |

No prije nego što izradimo sljedeću tablicu, trebamo smisliti kako ćemo upućivati na svaki grad. Potreban nam je neki oblik identifikatora, ID-a ili (u terminologiji baza podataka) primarnog ključa. Primarni ključ vrijednost je kojom se identificira određeni redak u tablici. Iako bi se mogao temeljiti na samoj vrijednosti (primjerice, mogli bismo upotrijebiti naziv grada), gotovo uvijek bi trebao biti broj ili neki drugi identifikator. Ne želimo da se ID ikad promijeni jer bi se time prekinuo odnos. U većini ćete slučajeva vidjeti da je primarni ključ ili ID automatski generiran broj.

> ✅ Primarni ključ često se skraćuje kao PK

### cities

| city_id | Grad     | Država       |
| ------- | -------- | ------------- |
| 1       | Tokio    | Japan         |
| 2       | Atlanta  | Sjedinjene Američke Države |
| 3       | Auckland | Novi Zeland   |

> ✅ U ovim je tablicama svaki `city_id` primarni ključ: mora biti jedinstven i ne smije biti null. Indeks pandas DataFramea, koji će biti predstavljen kasnije, nije automatski primarni ključ; pandas dopušta duplicirane oznake indeksa, osim ako ih ne provjerite ili ograničite.

Nakon što smo izradili tablicu cities, pohranimo podatke o oborinama. Umjesto da ponavljamo potpuni opis svakog grada, možemo upotrijebiti njegov ID. Ovdje svakom zapisu o oborinama dodjeljujemo `rainfall_id` primarni ključ. Primarni ključ može se sastojati i od nekoliko stupaca: za jedno godišnje mjerenje po gradu, `(city_id, year)` može biti jedinstvena kombinacija.

### rainfall

| rainfall_id | city_id | Godina | Količina |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Primijetite stupac **city_id** u novostvorenoj tablici **rainfall** . Taj stupac sadrži vrijednosti koje upućuju na ID-ove u tablici **cities** . U terminologiji relacijskih baza podataka to se naziva **stranim ključem**; ; riječ je o primarnom ključu iz druge tablice. Možete ga jednostavno smatrati referencom ili pokazivačem. **city_id** 1 upućuje na Tokio.

> [!NOTE] 
> Strani ključ često se skraćuje kao FK

## Dohvaćanje podataka

Budući da su naši podaci razdvojeni u dvije tablice, možda se pitate kako ih dohvatiti. Ako koristimo relacijsku bazu podataka kao što su MySQL, SQL Server ili Oracle, možemo se poslužiti jezikom koji se zove Structured Query Language ili SQL. SQL (ponekad se izgovara „sequel”) standardni je jezik za dohvaćanje i izmjenu podataka u relacijskoj bazi podataka.

Za dohvaćanje podataka upotrebljavate naredbu `SELECT`. U svojoj osnovi, njome **select** odabirete stupce koje želite vidjeti **from** tablicu u kojoj se oni nalaze. Ako želite prikazati samo nazive gradova, možete upotrijebiti sljedeće:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` služi za navođenje stupaca, a `FROM` za navođenje tablica.

> [!NOTE] 
> Sintaksa SQL-a ne razlikuje velika i mala slova, što znači da `select` i `SELECT` znače isto. No, ovisno o vrsti baze podataka koju koristite, u nazivima stupaca i tablica može se razlikovati velika i mala slova. Zato je najbolje da se u programiranju prema svemu uvijek odnosite kao da se velika i mala slova razlikuju. Uobičajeno je da se ključne riječi u SQL upitima pišu velikim slovima.

Gornji upit prikazat će sve gradove. Zamislimo da želimo prikazati samo gradove na Novom Zelandu. Potreban nam je neki oblik filtra. SQL ključna riječ za to je `WHERE`, odnosno „gdje je nešto istinito”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Ishodi učenja i preduvjeti

Koristeći se gore predstavljenim tablicama, odabirat ćete stupce, filtrirati retke i spajati zapise pomoću ključeva. Za čitanje nisu potrebni račun ni poslužitelj baze podataka. Za zadatak upotrijebite priloženu datoteku SQLite i lokalni SQLite klijent; referentni upiti objašnjavaju očekivani broj zapisa i one koji se ne podudaraju.

## Spajanje podataka

Dosad smo dohvaćali podatke iz jedne tablice. Sada želimo povezati podatke iz tablica **cities** i **rainfall**. To se postiže tako da ih *spojimo* međusobno. Time ćete zapravo stvoriti spoj između dviju tablica i povezati vrijednosti iz jednog stupca svake tablice.

U našem ćemo primjeru povezati stupac **city_id** u tablici **rainfall** sa stupcem **city_id** u tablici **cities**. Time će se količina oborina povezati s odgovarajućim gradom. Vrsta spajanja koju ćemo izvesti zove se *unutarnje* spajanje, što znači da se neće prikazati retci koji se ne podudaraju ni s jednim retkom iz druge tablice. U našem slučaju svaki grad ima podatke o oborinama pa će se prikazati sve.

Dohvatimo količinu oborina za 2019. godinu za sve naše gradove.

To ćemo učiniti u nekoliko koraka. Prvi je korak spojiti podatke tako da navedemo stupce koji će činiti spoj – **city_id** kao što je prethodno istaknuto.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Istaknuli smo dva stupca koja želimo odabrati i činjenicu da tablice želimo spojiti prema stupcu **city_id**. Sada možemo dodati naredbu `WHERE` za filtriranje tako da ostanu samo podaci za 2019. godinu.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Sažetak

Relacijske baze podataka temelje se na razdvajanju informacija u više tablica, koje se zatim ponovno povezuju radi prikaza i analize. To omogućuje veliku fleksibilnost pri izvođenju izračuna i drugim obradama podataka. Upoznali ste osnovne koncepte relacijske baze podataka i način spajanja dviju tablica.

## 🚀 Izazov

Na internetu su dostupne brojne relacijske baze podataka. Podatke možete istražiti primjenom vještina koje ste dosad naučili.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Ponavljanje i samostalno učenje

Dostupno je nekoliko resursa na stranici [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) koji će vam pomoći da nastavite istraživati SQL i koncepte relacijskih baza podataka

- [Opišite koncepte relacijskih podataka](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Počnite postavljati upite pomoću Transact-SQL-a](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL je inačica SQL-a)
- [Sadržaji o SQL-u na Microsoft Learnu](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Zadatak

[Prikaz podataka o zračnim lukama](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->