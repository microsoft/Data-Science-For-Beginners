# Procjena podataka iz obrasca

Klijent testira [mali obrazac](../../../../2-Working-With-Data/08-data-preparation/index.html) za prikupljanje osnovnih podataka o svojoj bazi klijenata. Donio vam je svoje rezultate kako biste provjerili prikupljene podatke. Možete otvoriti `index.html` stranicu u pregledniku i pogledati obrazac.

Dostavljen vam je [skup CSV zapisa](../../../../data/form.csv) koji sadrži unose iz obrasca i neke osnovne vizualizacije. Klijent je primijetio da neke vizualizacije izgledaju netočno, no nije siguran kako to riješiti. Možete ih istražiti u [bilježnici zadatka](assignment.ipynb).

## Upute

Primijenite tehnike iz ove lekcije kako biste dali preporuke za obrazac koji će omogućiti prikupljanje točnih i dosljednih podataka. 

## Rubrika

Izvrsno | Zadovoljavajuće | Potrebna su poboljšanja
--- | --- | -- |
Prepoznaje nedosljedne vrijednosti saveznih država/i mjeseci te probleme s provjerom valjanosti obrasca, predlaže pristupačna rješenja, čuva izvorne vrijednosti i objašnjava nedostajuće i/dvosmislene unose | Pronalazi barem dva problema i predlaže moguća rješenja, ali ne potkrepljuje ih dokazima ili ne uzima u obzir dvosmislenost | Svaki različit zapis smatra novom kategorijom ili tiho briše/nagađane vrijednosti |

## Referentni pristup

HTML je **namjerno manjkav primjer**, , a ne obrazac za produkcijsku primjenu. Pokrenite bilježnicu zadatka iz ovog direktorija pomoću korijenskog Python okruženja; učitava 10 redaka i 3 stupca iz `data/form.csv`.

Pregledajte jedinstvene `state` i `birth_month` vrijednosti prije čišćenja. Mapirajte provjerene kratice i pune nazive saveznih država na jednu kanonsku vrijednost, normalizirajte razmake/velika i mala slova te provjerite mjesece prema poznatom popisu. Sačuvajte izvorne stupce, označite nerazriješene vrijednosti i usporedite brojčana stanja prije/nakon; ukupni broj kategorija zajedno s nedostajućim unosima i dalje mora odgovarati svih deset redaka. Nemojte izmišljati nečiju saveznu državu ili mjesec rođenja.

Preporučite izričite oznake polja, jasne formate, prikladne padajuće izbornike, pristup tipkovnicom i korisne poruke o pogreškama. Provjera valjanosti u pregledniku poboljšava povratne informacije, ali u stvarnoj se aplikaciji mora ponoviti na poslužitelju. Prikupljajte samo podatke potrebne za jasno navedenu svrhu. Predajte svoje mapiranje, revidirane grafikone i tri obrazložene preporuke za obrazac; nemojte predavati stvarne podatke o klijentima.

## Referentno rješenje izazova u glavnoj bilježnici

Za zasebni završni TODO u `notebook.ipynb`, redak 13 treba zadržati `customer_id=13` i `purchase_amount=150.00`, normalizirati ime u `Diana Prince`, mapirati `U.S.A.` u `USA`, a dob 250 označiti kao nedostajuću dok se ne razjasni. Dodajte ga pomoću `pd.concat` i označite oba podudaranja normaliziranih imena za provjeru; nemojte odbaciti novu kupnju ni pretpostaviti da se ti zapisi odnose na istu osobu. Potpuni odgovor objašnjava svaku transformaciju i zadržava svih 13 ID-jeva.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->