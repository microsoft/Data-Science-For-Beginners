# Vrednotenje podatkov iz obrazca

Stranka je preizkušala [kratek obrazec](../../../../2-Working-With-Data/08-data-preparation/index.html) za zbiranje osnovnih podatkov o svoji bazi strank. Svoje ugotovitve vam je predala, da preverite zbrane podatke. Odprete lahko `index.html` stran v brskalniku in si ogledate obrazec.

Na voljo imate [nabor podatkov z zapisi CSV](../../../../data/form.csv) ki vsebujejo vnose iz obrazca in nekaj osnovnih vizualizacij. Stranka je opozorila, da so nekatere vizualizacije videti napačne, vendar ne ve, kako jih popraviti. Raziščete jih lahko v [zvezku z nalogo](assignment.ipynb).

## Navodila

Uporabite tehnike iz te lekcije in pripravite priporočila za obrazec, da bo zajemal točne in dosledne podatke. 

## Merila ocenjevanja

Odlično | Ustrezno | Potrebne so izboljšave
--- | --- | -- |
Prepozna nedosledno zapisane zvezne države/mesece in težave z validacijo obrazca, predlaga dostopne rešitve, ohrani izvirne vrednosti in pojasni manjkajoče/dvoumne vnose | Najde vsaj dve težavi in predlaga verjetne rešitve, vendar ne navede dokazov ali ne obravnava dvoumnosti | Vsak različen zapis obravnava kot novo kategorijo ali brez opozorila izbriše/ugibane vrednosti |

## Referenčni pristop

HTML je **namenoma pomanjkljiv primer**, in ni namenjen uporabi kot obrazec v produkciji. Zvezek z nalogo zaženite iz tega imenika z uporabo korenskega okolja Python; naloži 10 vrstic in 3 stolpce iz `data/form.csv`.

Preverite edinstvene `state` in `birth_month` vrednosti pred čiščenjem. Preverjene okrajšave in polna imena zveznih držav preslikajte v eno kanonično vrednost, normalizirajte presledke/in velikost črk ter mesece preverite glede na znan seznam. Ohranite izvirne stolpce, označite nerazrešene vrednosti in primerjajte število pred/čiščenjem in po njem; skupno število kategorij in manjkajočih vnosov mora še vedno znašati vseh deset vrstic. Ne ugibajte o zvezni državi ali mesecu rojstva osebe.

Priporočite izrecne oznake polj, jasne oblike zapisa, ustrezne izbirne kontrolnike, dostop s tipkovnico in uporabna sporočila o napakah. Validacija v brskalniku izboljša povratne informacije, vendar jo je treba v dejanski aplikaciji ponoviti na strežniku. Zbirajte samo podatke, potrebne za določen namen. Predložite preslikavo, popravljene grafikone in tri utemeljena priporočila za obrazec; ne predložite resničnih podatkov o strankah.

## Referenca za izziv v glavnem zvezku

Za ločeno končno nalogo TODO v `notebook.ipynb`, naj vrstica 13 ohrani `customer_id=13` in `purchase_amount=150.00`, ime normalizirajte v `Diana Prince`, preslikajte `U.S.A.` v `USA`in starost 250 označite kot manjkajočo do razjasnitve. Dodajte jo z `pd.concat` in oba vnosa z normaliziranim ujemanjem imena označite za pregled; novega nakupa ne zavrzite in ne predpostavljajte, da zapisa predstavljata isto osebo. Popoln odgovor pojasni vsako pretvorbo in ohrani vseh 13 ID-jev.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->