# Zadatak iz obrade podataka u Pythonu

U ovom zadatku doradit ćete kod čiji smo razvoj započeli u našim izazovima. Zadatak se sastoji od dva dijela:

## Modeliranje širenja bolesti COVID-19

 - [ ] Prikažite omjer rasta prijavljenog broja slučajeva tijekom četiri dana za 5–6 zemalja na usporedivim datumima; označite ga kao zamjenski pokazatelj, a ne kao provjerenu procjenu Rₜ
 - [ ] Pogledajte kako su broj smrtnih slučajeva i oporavaka povezani s brojem zaraženih slučajeva.
 - [ ] Usporedite pomaknute krivulje broja slučajeva/i smrtnih slučajeva te raspravite o kašnjenjima u prijavljivanju i anomalijama. Objasnite zašto se iz ukupnih krivulja ne može utvrditi trajanje bolesti pojedinca.
 - [ ] Izračunajte opisni omjer prijavljenih smrtnih slučajeva/i prijavljenih slučajeva uz izričito/postupanje s nulama i nedostajućim vrijednostima. Objasnite zašto taj omjer nije stopa smrtnosti među zaraženima te kako nepotpuno otkrivanje slučajeva i praćenje utječu na njega.

## Analiza radova o bolesti COVID-19

- [ ] Izradite matricu istodobnog pojavljivanja različitih lijekova i pogledajte koji se lijekovi često pojavljuju zajedno (tj. spomenuti u jednom sažetku). Možete prilagoditi kod za izradu matrice istodobnog pojavljivanja lijekova i dijagnoza.
- [ ] Vizualizirajte ovu matricu pomoću toplinske karte.
- [ ] Kao dodatni izazov, vizualizirajte istodobno pojavljivanje lijekova pomoću [dijagrama tetiva](https://en.wikipedia.org/wiki/Chord_diagram). [Ova biblioteka](https://pypi.org/project/chord/) može vam pomoći izraditi dijagram tetiva.
- [ ] Kao još jedan dodatni izazov, izdvojite doze različitih lijekova (kao što je **400 mg** u izrazu *uzimati 400 mg klorokina dnevno*) pomoću regularnih izraza i izradite podatkovni okvir koji prikazuje različite doze različitih lijekova. **Napomena**: uzmite u obzir numeričke vrijednosti koje se u tekstu nalaze blizu naziva lijeka.

## Kriteriji ocjenjivanja

Izvrsno | Zadovoljavajuće | Potrebno poboljšati
--- | --- | -- |
Dovršena su četiri zadatka s vremenskim nizovima i toplinska karta istodobnog pojavljivanja lijekova/prikazani su izvorni podaci i ograničenja te su provjerene smislene invarijante | Dovršena su najmanje četiri temeljna zadatka, uz čitljive grafikone i neka navedena ograničenja | Manje od četiri temeljna zadatka ili medicinski/uzročni zaključci koje ti podaci ne potkrepljuju |

Dodatni izazovi nisu obvezni i nisu potrebni za maksimalan broj bodova. Upotrijebite zadane sintetičke sažetke ili jasno navedeno stvarno izdanje CORD-19; nikada nemojte sintetičke rezultate prikazivati kao biomedicinske nalaze.

## Referentne provjere

Za lijekove/izradite binarnu matricu prisutnosti za njihovo istodobno pojavljivanje `present = df[medications].gt(0).to_numpy(dtype=int)` i izračunajte `present.T @ present`. Rezultat je matrica dimenzija 11 × 11, simetrična je i nenegativna, a njezina dijagonala jednaka je broju sažetaka u kojima se spominje svaki lijek. Ponavljana spominjanja u jednom sažetku računaju se samo jednom.

Za bolest COVID-19, agregat za svaku zemlju prema/datumu mora biti jednak zbroju redaka za njezine pokrajine. Ostavite prozore omjera rasta kao nedostajuće kada su nazivnici nula ili su korekcije prijavljenih podataka negativne. Navedite stvarne datume snimke podataka i razlikujte povijesne prijavljene brojke od trenutačnog stanja. Dobro objašnjenje neizvjesnosti važnije je od vizualno glatke krivulje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->