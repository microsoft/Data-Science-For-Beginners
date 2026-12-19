# Majhna študija sladkorne bolezni

V tej nalogi bomo delali z majhnim naborom podatkov o bolnikih s sladkorno boleznijo, pridobljenim iz [tega vira](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Navodila

* Odprite [zvezek z nalogo](assignment.ipynb) v okolju Jupyter Notebook
* Opravite vse naloge, navedene v zvezku, in sicer:
   * [ ] Izračunajte povprečne vrednosti in varianco vseh vrednosti
   * [ ] Narišite škatlaste diagrame za BMI, BP in Y glede na zabeleženo kategorijo SEX; iz te kode ne sklepajte o spolni identiteti
   * [ ] Kakšna je porazdelitev spremenljivk Age, Sex, BMI in Y?
   * [ ] Preverite korelacijo med različnimi spremenljivkami in napredovanjem bolezni (Y)
   * [ ] Z dvostranskim Welchovim testom primerjajte povprečje Y med dvema zabeleženima kategorijama SEX; navedite testno statistiko, vrednost p in omejitve

Zaženite iz tega učnega imenika z uporabo korenskega okolja Python. Priloženi nabor podatkov vsebuje **442 vrstic in 11 stolpcev**. Y je kvantitativna mera napredovanja bolezni po enem letu. SEX je kategorična spremenljivka kljub številčnemu kodiranju, zato njeno aritmetično povprečje nima smiselne fizične razlage. S5 je logaritem serumskih trigliceridov, S6 pa krvni sladkor.

## Referenčni izid

Zvezek z [rešitvijo](solution/assignment.ipynb) se zažene iz svojega `solution` BMI in S5 imata med značilkami najmočnejši pozitivni korelaciji z Y. Welchov test vrne približno `p = 0.3674`: pri vnaprej izbranem pragu 0,05 to ni zadosten dokaz, da se povprečji Y razlikujeta; to ne dokazuje, da sta povprečji enaki, in ni dokaz vzročnosti. Histogrami sami po sebi ne dokazujejo, da podatki sledijo določeni družini porazdelitev. Ta zgodovinska opazovalna vaja ni klinični nasvet.
   
## Ocenjevalna rubrika

Odlično | Ustrezno | Potrebne so izboljšave
--- | --- | -- |
Vse zahtevane naloge so dokončane, grafično ponazorjene in pojasnjene | Večina nalog je dokončanih, manjkajo razlage ali ugotovitve iz grafov in/ali pridobljene vrednosti manjkajo | Dokončane so le osnovne naloge, kot je izračun povprečja/variance in osnovni grafi; iz podatkov niso izpeljani nobeni sklepi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->