# Prikaz podataka o zračnim lukama

Dobili ste [bazu podataka](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) izrađenu na [SQLiteu](https://sqlite.org/index.html) koja sadrži informacije o zračnim lukama. Shema je prikazana u nastavku. Upotrijebit ćete [proširenje SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) u [Visual Studio Codeu](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) za prikaz informacija o zračnim lukama različitih gradova.

## Upute

Za početak zadatka trebat ćete obaviti nekoliko koraka. Trebat ćete instalirati neke alate i preuzeti oglednu bazu podataka.

### Postavljanje sustava

Za rad s bazom podataka možete upotrijebiti Visual Studio Code i proširenje SQLite.

1. Otvorite [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) i slijedite upute za instalaciju Visual Studio Codea
1. Instalirajte proširenje [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) prema uputama na stranici proširenja na Marketplaceu

### Preuzimanje i otvaranje baze podataka

Zatim ćete preuzeti i otvoriti bazu podataka.

1. Preuzmite [datoteku baze podataka s GitHuba](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) i spremite je u direktorij
1. Otvorite Visual Studio Code
1. Otvorite bazu podataka u proširenju SQLite tako da odaberete **Ctl-Shift-P** (ili **Cmd-Shift-P** na Macu) i upišete `SQLite: Open database`
1. Odaberite **Odaberi bazu podataka iz datoteke** i otvorite prethodno preuzetu datoteku **airports.db** datoteku
1. Nakon otvaranja baze podataka (na zaslonu se neće pojaviti nikakva promjena), stvorite novi prozor za upite tako da odaberete **Ctl-Shift-P** (ili **Cmd-Shift-P** na Macu) i upišete `SQLite: New query`

Kada se otvori, novi prozor za upite možete upotrijebiti za pokretanje SQL naredbi nad bazom podataka. Za pokretanje upita nad bazom podataka možete upotrijebiti naredbu **Ctl-Shift-Q** (ili **Cmd-Shift-Q** na Macu) .

> [!NOTE] 
> Dodatne informacije o proširenju SQLite potražite u [dokumentaciji](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Shema baze podataka

Shema baze podataka njezin je dizajn i struktura tablica. Baza podataka **airports** ima dvije tablice, `cities`, koja sadrži popis gradova u Ujedinjenom Kraljevstvu i Irskoj, i `airports`, koja sadrži popis svih zračnih luka. Budući da neki gradovi mogu imati više zračnih luka, za pohranu tih podataka izrađene su dvije tablice. U ovoj ćete vježbi upotrijebiti spajanja za prikaz podataka o različitim gradovima.

| Gradovi           |
| ---------------- |
| id (PK, integer) |
| grad (text)      |
| država (text)   |

| Zračne luke                         |
| -------------------------------- |
| id (PK, integer)                 |
| naziv (text)                      |
| šifra (text)                      |
| city_id (FK na id u tablici **Gradovi**) |

## Zadatak

Izradite upite koji vraćaju sljedeće podatke:

1. sve nazive gradova u tablici `Cities` gradova
1. sve gradove u Irskoj u tablici `Cities` gradova
1. sve nazive zračnih luka zajedno s gradom i državom
1. sve zračne luke u Londonu u Ujedinjenom Kraljevstvu

## Kriteriji ocjenjivanja

| Izvrsno | Zadovoljavajuće | Potrebno poboljšati |
| --------- | -------- | ----------------- |
| Četiri izvršiva upita samo za čitanje vraćaju tražene stupce i ispravne retke; objašnjavaju zračne luke bez podudaranja | Najmanje tri upita funkcioniraju, ali spajanja ili tumačenje zahtijevaju pojašnjenje | Manje od tri točna upita ili spajanje bez odgovarajućeg ključa |

## Referentni upiti i provjere

U repozitoriju je već uključena datoteka `airports.db`; nakon kloniranja nije je potrebno preuzimati. Uređivač koji podržava SQLite ili Pythonova standardna biblioteka `sqlite3` mogu je lokalno pretraživati. Nemojte uređivati bazu podataka kako bi se brojke podudarale.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

Za priloženu verziju očekujte **170**, **16**, **180** i **6** redaka. Postoji 181 zračna luka, ali jedna nema odgovarajući grad; unutarnje spajanje izostavlja je. Pronađite je pomoću `LEFT JOIN` i `WHERE cities.id IS NULL`. Spajanje može povećati i broj redaka ako ključevi nisu jedinstveni, stoga uvijek provjerite ključeve umjesto da pretpostavljate kako tablice imaju jednak broj redaka.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->