# Naloga iz obdelave podatkov v Pythonu

Pri tej nalogi bomo od vas zahtevali, da nadgradite kodo, ki smo jo začeli razvijati v naših izzivih. Naloga je sestavljena iz dveh delov:

## Modeliranje širjenja bolezni COVID-19

 - [ ] Prikažite štiridnevno razmerje rasti prijavljenih primerov v zvezku za 5–6 držav v primerljivih časovnih obdobjih; označite ga kot približek, ne kot potrjeno oceno Rₜ
 - [ ] Oglejte si, kako sta število smrti in okrevanj povezana s številom okuženih primerov.
 - [ ] Primerjajte časovno zamaknjene krivulje primerov/smrti ter razpravljajte o zamudah pri poročanju in anomalijah. Pojasnite, zakaj na podlagi zbirnih krivulj ni mogoče določiti trajanja bolezni pri posamezniku.
 - [ ] Izračunajte opisno razmerje prijavljenih smrti/prijavljenih primerov z izrecno obravnavo ničel/in manjkajočih vrednosti. Pojasnite, zakaj to ni stopnja smrtnosti med okuženimi ter kako nanjo vplivata nepopolno odkrivanje primerov in spremljanje.

## Analiza člankov o bolezni COVID-19

- [ ] Sestavite matriko sočasnega pojavljanja različnih zdravil in ugotovite, katera zdravila se pogosto pojavljajo skupaj (tj. so omenjena v enem povzetku). Kodo za izdelavo matrike sočasnega pojavljanja zdravil in diagnoz lahko prilagodite.
- [ ] Matriko prikažite s toplotnim zemljevidom.
- [ ] Kot dodatni cilj lahko prikažete sočasno pojavljanje zdravil z uporabo [tetivnega diagrama](https://en.wikipedia.org/wiki/Chord_diagram). [Ta knjižnica](https://pypi.org/project/chord/) vam lahko pomaga narisati tetivni diagram.
- [ ] Kot še en dodatni cilj izluščite odmerke različnih zdravil (kot je **400 mg** v izrazu *jemljite 400 mg klorokina dnevno*) z uporabo regularnih izrazov in sestavite podatkovni okvir, ki prikazuje različne odmerke posameznih zdravil. **Opomba**: upoštevajte številske vrednosti, ki so v besedilu blizu imena zdravila.

## Merila ocenjevanja

Odlično | Zadostno | Potrebne so izboljšave
--- | --- | -- |
Opravi vse štiri naloge s časovnimi vrstami in analizo sočasnega pojavljanja zdravil/ter toplotno karto, navede izvor in omejitve vhodnih podatkov ter preveri smiselne invariance | Opravi vsaj štiri osnovne naloge z berljivimi grafi in navede nekatere omejitve | Manj kot štiri osnovne naloge ali medicinski/vzročni sklepi, ki jih ti podatki ne podpirajo |

Dodatni cilji so neobvezni in za polno število točk niso potrebni. Uporabite privzete sintetične povzetke ali jasno navedeno resnično izdajo zbirke CORD-19; sintetičnih rezultatov nikoli ne predstavljajte kot biomedicinskih ugotovitev.

## Referenčna preverjanja

Za zdravila/pri sočasnem pojavljanju zdravil oblikujte binarno matriko prisotnosti `present = df[medications].gt(0).to_numpy(dtype=int)` in izračunajte `present.T @ present`. Rezultat je velikosti 11 × 11, simetričen in nenegativen, na diagonali pa je število povzetkov, ki omenjajo posamezno zdravilo. Več omemb v enem povzetku šteje samo enkrat.

Pri bolezni COVID-19 mora vsak agregat države/datuma ustrezati vsoti vrstic za njene province. Okna razmerja rasti pustite manjkajoča, kadar so imenovalci nič ali so popravki poročanja negativni. Navedite dejanske datume posnetkov podatkov in ločite zgodovinsko prijavljena števila od trenutnega stanja. Dobra razlaga negotovosti je pomembnejša od vizualno gladke krivulje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->