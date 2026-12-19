# Istraživanje odgovora

Ovo je nastavak [zadatka](../14-Introduction/assignment.md), u kojem smo ukratko pogledali skup podataka. Sada ćemo ga detaljnije proučiti.

Ponavljamo, klijenta zanima: **Daju li putnici žutih taksija u New Yorku vozačima više napojnica zimi ili ljeti?**

Vaš tim nalazi se u fazi [Analize](README.md) životnog ciklusa znanosti o podacima, u kojoj ste zaduženi za istraživačku analizu podataka u skupu podataka. Dobili ste bilježnicu i skup podataka koji sadrži 200 vožnji taksijem iz siječnja i srpnja 2019.

## Upute

U ovom se direktoriju nalaze [bilježnica](assignment.ipynb) i podaci Povjerenstva za [taksi i limuzinske usluge](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Više informacija o podacima potražite u [rječniku skupa podataka](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) i [korisničkom priručniku](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .


Primijenite neke od tehnika iz ove lekcije kako biste samostalno proveli istraživačku analizu podataka u bilježnici (po želji dodajte ćelije) i odgovorite na sljedeća pitanja:

- Koji bi drugi čimbenici u podacima mogli utjecati na iznos napojnice?
- Koji stupci najvjerojatnije neće biti potrebni za odgovor na klijentova pitanja?
- Na temelju dosad dostupnih podataka, pružaju li oni ikakve dokaze o sezonskim obrascima davanja napojnica?


## Rubrika za ocjenjivanje

| Kriterij | Izvrsno | Zadovoljavajuće | Potrebno poboljšati |
| --- | --- | --- | --- |
| Ponovljiva analiza | Bilježnica se pokreće iz ovog direktorija; provjerava 200 redaka, datume, nedostajuće vrijednosti i mjerne jedinice te dokumentira sva filtriranja. | Kod se pokreće i uključuje osnovne sažetke. | Rezultate nije moguće ponoviti ili postupak filtriranja nije objašnjen. |
| Usporedbe | Uspoređuje siječanj i srpanj pomoću sažetaka i označenog grafikona; razlikuje iznos napojnice od njezina postotka i izričito obrađuje vožnje s cijenom od nula. | Prikazuje označenu usporedbu s jednim prikladnim sažetkom. | Uspoređuje neusporedive veličine ili ne navodi jasno mjerne jedinice. |
| Pristranost i čimbenici koji utječu na rezultate | Raspravlja o vrsti plaćanja (gotovinske napojnice se ne bilježe), cijene vožnji/trajanja vožnji i malom, nereprezentativnom uzorku. | Objašnjava barem jedan relevantan čimbenik koji utječe na rezultate ili ograničenje uzorkovanja. | Tretira korelaciju kao dokaz da sezona uzrokuje davanje napojnica. |
| Odgovor | Odgovara na sva tri pitanja uz dokaze i napomenu o nesigurnosti; prihvatljivo je navesti „nema dovoljno dokaza”. | Odgovara na pitanja uz neke dokaze. | Nameće zaključak da je zimi/ili ljeti više napojnica bez potkrepe. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->