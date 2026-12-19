# Malo istraživanje dijabetesa

U ovom ćemo zadatku raditi s malim skupom podataka o pacijentima s dijabetesom preuzetim s [ovdje](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Upute

* Otvorite [bilježnicu sa zadatkom](assignment.ipynb) u okruženju Jupyter Notebook
* Dovršite sve zadatke navedene u bilježnici, i to:
   * [ ] Izračunajte srednje vrijednosti i varijance za sve vrijednosti
   * [ ] Prikažite kutijaste dijagrame za BMI, BP i Y prema zabilježenoj kategoriji SEX; nemojte zaključivati o rodnom identitetu na temelju ove oznake
   * [ ] Kakva je raspodjela varijabli Age, Sex, BMI i Y?
   * [ ] Ispitajte korelaciju između različitih varijabli i napredovanja bolesti (Y)
   * [ ] Provedite dvostrani Welchov test za usporedbu srednje vrijednosti Y u dvjema zabilježenim kategorijama SEX; navedite statistiku, p-vrijednost i ograničenja

Pokrenite iz direktorija ove lekcije koristeći korijensko Pythonovo okruženje. Priloženi skup podataka ima **442 retka i 11 stupaca**. Y je kvantitativna mjera napredovanja bolesti nakon jedne godine. SEX je kategorijska varijabla unatoč brojčanom kodiranju, stoga njezina aritmetička sredina nema smisleno fizičko značenje. S5 je logaritam serumskih triglicerida, a S6 je šećer u krvi.

## Referentni ishod

Ova [bilježnica s rješenjem](solution/assignment.ipynb) pokreće se iz svojeg `solution` direktorija. BMI i S5 imaju najveće pozitivne korelacije s Y među značajkama. Welchov test daje približno `p = 0.3674`: uz unaprijed odabrani prag od 0,05, to nije dovoljno dokaza za razliku u srednjim vrijednostima Y, ali ne dokazuje da su srednje vrijednosti jednake niti pruža dokaz o uzročnosti. Sami histogrami ne dokazuju pripadnost određenoj obitelji raspodjela. Ova povijesna opservacijska vježba nije klinički savjet.
   
## Kriteriji ocjenjivanja

Izvrsno | Zadovoljavajuće | Potrebno poboljšanje
--- | --- | -- |
Svi su obvezni zadaci dovršeni, grafički prikazani i objašnjeni | Većina je zadataka dovršena, ali nedostaju objašnjenja ili zaključci iz grafova i/ili dobivenih vrijednosti | Dovršeni su samo osnovni zadaci, poput izračuna srednje vrijednosti/varijance i izrade osnovnih grafikona; nisu izvedeni zaključci iz podataka

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->