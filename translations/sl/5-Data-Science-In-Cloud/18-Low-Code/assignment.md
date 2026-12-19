# Načrtujte in ovrednotite eksperiment klasifikacije z malo kode

## Navodila

Uporabite nabor podatkov iz lekcije ali predlagajte licenciran, neoseben tabelarični nabor podatkov.
Opišite ciljno spremenljivko, čas napovedi, vir/licenco, vrste stolpcev in uhajanje podatkov
ter tveganja. Pripravite ločene učne podatke in končne testne podatke ter utemeljite ocenjevalno
metriko in preprosto izhodiščno metodo.

Nastavite (ali, če nimate dostopa, dokumentirajte) omejeno opravilo AutoML v Azure ML Studio:
podatke z različicami, najmanj nič/največ eno učno vozlišče, en sočasen poskus in
izrecne časovne/omejitve poskusov. Dejanska izvedba zahteva odobren delovni prostor, ustrezne vloge,
kvoto in proračun. Zabeležite dejanske ID-je podatkov,/modela,/okolja,/opravila in metrike samo
če ste ga zagnali; sicer te korake označite kot **blokirane**.

Uvedba prek upravljane storitve HTTPS je izbirna in zanjo je treba posebej zagotoviti proračun. Če jo izvedete,
preverite obliko odziva na overjeno zahtevo/in obravnavo nepravilno oblikovanih vhodnih podatkov, ovrednotite
končni nabor za preverjanje brez ponovnega prilagajanja ter preverite omejeno čiščenje. Pojasnite, zakaj
model ni klinično orodje. Ne trdite, da je določen algoritem ali oznaka
zagotovljena.

## Ocenjevalna lestvica

| Merilo | Odlično | Ustrezno | Potrebno izboljšati |
| --- | --- | --- | --- |
| Pogodba o podatkih | Navaja licenco/in vir, preveri shemo in različice, pojasni čas napovedi ter izključeno uhajanje podatkov. | Določi ciljno spremenljivko in preveri večino stolpcev. | Manjka izvor podatkov ali pa vključuje uhajanje/ciljne spremenljivke iz prihodnosti. |
| Eksperiment | Ponovljive omejene nastavitve, utemeljeno preverjanje/na ločenem naboru in izhodiščna metoda; zabeleži dokaze iz dejanske izvedbe ali izrecne ovire. | Opiše ključne nastavitve, vendar spregleda nekatere omejitve ali dokaze. | Uporablja nenadzorovane privzete nastavitve ali si izmisli uspešno izvedbo. |
| Interpretacija | Pojasni metriko, neuravnoteženost, negotovost in nekavzalne razlage. | Poroča o rezultatih z eno omejitvijo. | Zmagovalca na lestvici obravnava kot dokaz varnosti v resničnem svetu. |
| Operacije | Izbirna uvedba je odobrena; zabeleženi so omejeno čiščenje in preostali stroški ali pa je načrt pošteno opisan, vendar ni izveden. | Vključuje čiščenje, vendar spregleda nekatere vire. | Ne upošteva stroškov delujočih virov ali predlaga obsežno brisanje. |

## Dodatno učenje (izbirno)

Preberite Microsoftovo gradivo [Generativna umetna inteligenca za začetnike](https://github.com/microsoft/generative-ai-for-beginners)
in primerjajte ustvarjanje vsebine z napovedovanjem ciljne spremenljivke pri tabelarični klasifikaciji.
Ta ločena tema se tukaj ne ocenjuje in ne zahteva dodatne uvedbe;
ta naloga naj ostane osredotočena na klasični Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->