# Procjena skupa podataka

Klijent se obratio vašem timu za pomoć u istraživanju sezonskih navika potrošnje korisnika taksija u New Yorku.

Žele znati: **Daju li putnici žutih taksija u New Yorku vozačima veće napojnice zimi ili ljeti?**

Vaš je tim u fazi [Prikupljanja](README.md#capturing) životnog ciklusa znanosti o podacima i vi ste zaduženi za obradu skupa podataka. Dostavljene su vam bilježnica i [podaci](../../../../data/taxi.csv) koje trebate istražiti.

U ovom se direktoriju nalazi [bilježnica](notebook.ipynb) koja koristi Python za učitavanje podataka o vožnjama žutim taksijem od [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Datoteku s podacima o taksijima možete otvoriti i u uređivaču teksta ili programu za proračunske tablice kao što je Excel.

## Upute

- Procijenite mogu li podaci u ovom skupu podataka pomoći odgovoriti na pitanje.
- Istražite katalog [NYC Open Data](https://data.cityofnewyork.us/browse). Utvrdite dodatni skup podataka koji bi potencijalno mogao pomoći odgovoriti na klijentovo pitanje.
- Napišite tri pitanja koja biste postavili klijentu kako biste pojasnili problem.

Pogledajte [rječnik podataka](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) i [korisnički vodič](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) za više informacija.

## Rubrika

| Kriterij | Izvrsno | Zadovoljavajuće | Potrebno poboljšanje |
| --- | --- | --- | --- |
| Prikladnost podataka | Provjerava datume, jedinice, nedostajuće vrijednosti i uzorak od 200 redaka; razlikuje taj uzorak od svih vožnji u New Yorku. Objašnjava da zabilježene napojnice ne uključuju napojnice u gotovini. | Provjerava datume i relevantne stupce; utvrđuje barem jedno ograničenje. | Pretpostavlja da uzorak predstavlja sve vožnje, bez provjere. |
| Dodatni dokazi | Navodi dodatni skup podataka i objašnjava njegove ključeve za spajanje, obuhvat i kako bi pomogao odgovoriti na pitanje. | Navodi relevantan skup podataka i njegovu svrhu. | Ne navodi izvor ili vezu s pitanjem. |
| Pitanja za dionike | Postavlja tri različita pitanja koja obuhvaćaju značenje pojma „više” (iznos ili postotak), populaciju/vremensko razdoblje i odluku koju treba donijeti. | Postavlja tri relevantna pitanja koja se djelomično preklapaju. | Postavlja manje od tri relevantna pitanja. |
| Zaključak | Obrazlaže je li potrebno više dokaza, ne tvrdeći da postoji uzročni sezonski učinak. | Donosi zaključak uz navođenje ograničenja. | Navodi sezonskog pobjednika bez potkrepljenja. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->