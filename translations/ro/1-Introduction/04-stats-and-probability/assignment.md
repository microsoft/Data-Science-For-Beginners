# Studiu restrâns despre diabet

În această temă, vom lucra cu un set de date restrâns despre pacienți cu diabet, preluat de [aici](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instrucțiuni

* Deschideți [caietul temei](assignment.ipynb) într-un mediu Jupyter Notebook
* Finalizați toate sarcinile enumerate în caiet, și anume:
   * [ ] Calculați valorile medii și varianța pentru toate valorile
   * [ ] Reprezentați diagrame boxplot pentru BMI, BP și Y în funcție de categoria SEX înregistrată; nu deduceți identitatea de gen din acest cod
   * [ ] Care este distribuția variabilelor Age, Sex, BMI și Y?
   * [ ] Testați corelația dintre diferitele variabile și progresia bolii (Y)
   * [ ] Utilizați un test Welch bilateral pentru a compara media lui Y între cele două categorii SEX înregistrate; raportați statistica, valoarea p și limitările

Rulați din directorul acestei lecții, folosind mediul Python rădăcină. Setul de date inclus are **442 de rânduri și 11 coloane**. Y este o măsură cantitativă a progresiei bolii după un an. SEX este o variabilă categorială, în ciuda codificării sale numerice, astfel că media sa aritmetică nu reprezintă o mărime fizică semnificativă. S5 reprezintă logaritmul trigliceridelor serice, iar S6 glicemia.

## Rezultatul de referință

Caietul de [soluții](solution/assignment.ipynb) rulează din `solution` directorul său. BMI și S5 au cele mai mari corelații pozitive cu Y dintre caracteristici. Testul Welch returnează aproximativ `p = 0.3674`: la pragul preselectat de 0,05, aceasta nu constituie o dovadă suficientă că mediile lui Y diferă; nu demonstrează că mediile sunt egale și nici nu oferă dovezi privind cauzalitatea. Histogramele, singure, nu demonstrează apartenența la o anumită familie de distribuții. Acest exercițiu observațional istoric nu constituie un sfat medical.
   
## Grilă de evaluare

Excelent | Adecvat | Necesită îmbunătățiri
--- | --- | -- |
Toate sarcinile obligatorii sunt finalizate, ilustrate grafic și explicate | Majoritatea sarcinilor sunt finalizate, dar lipsesc explicațiile sau concluziile desprinse din grafice și/sau/lipsesc valorile obținute | Sunt finalizate doar sarcinile de bază, precum calcularea mediei/varianței și realizarea unor diagrame simple; nu sunt formulate concluzii pe baza datelor

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->