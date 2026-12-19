# Ponovljiv eksperiment Azure ML SDK v2

## Navodila

Uporabite podatke o srčnem popuščanju iz lekcije ali predlagajte drug licenciran tabelarični
klasifikacijski nabor podatkov z izrecno določeno ciljno spremenljivko in časom napovedi. Ne uporabljajte
zasebnih pacientovih zapisov. Pripravite podatkovni slovar, vir/licenco/kontrolno vsoto,
učno/testno razdelitev in utemeljitev izključitve uhajanja podatkov.

Zaženite lokalne preizkuse sheme/in koristnega tovora ter sestavite opravilo AutoML SDK v2 z
izrecnimi različicami podatkov, validacijsko metriko in omejenimi nastavitvami časa/računanja.
Pojasnite, kako bi primerjali rezultate s preprosto osnovno metodo. Končni testni nabor ohranite
zunaj izbire modela.

Samo z odobrenim delovnim prostorom, dovoljenji, kvoto in proračunom zaženite učenje in
registrirajte izbrani model. Zabeležite zgoščene vrednosti vira/in razdelitve, različico podatkov, ID-je nadrejenega
in podrejenih opravil, razrešeno različico okolja, metriko in različico modela.
Izbirna upravljana uvedba HTTPS zahteva ločeno odobritev proračuna ter veljavna
preverjanja zahtevka/in odgovora ter dokazila o omejenem čiščenju. Pojasnite omejitve modela;
ne trdite, da gre za klinični napovedni sistem ali da so oznake zagotovljene.

Če nimate dostopa, predložite lokalna dokazila in vsak korak v živo označite kot **blokiran**.
Iskrena oddaja brez povezave lahko izpolni učna merila, vendar ne pomeni
sprejema v oblak. Primerjajte svoje delo z [referenčno rešitvijo](solution/notebook.ipynb).

## Ocenjevalna lestvica

| Merilo | Odlično | Zadostno | Potrebno izboljšati |
| --- | --- | --- | --- |
| Zasnova/vrednotenja podatkov | Navaja licenco in kontrolno vsoto; utemeljuje značilke, čas napovedi, razdelitev, metriko in osnovno metodo. | Opredeli ciljno spremenljivko in razdelitev ter navede nekatere omejitve. | Uhaja ciljna/ali prihodnja informacija oziroma manjka izvor podatkov. |
| Ponovljivost/SDK | Uporablja SDK v2, izrecne različice ter uspešno opravljene lokalne preizkuse sheme/in API-ja; beleži sledljivost v živo ali jasno označi blokirane korake. | Sestavi veljavno opravilo in zabeleži večino vhodnih podatkov. | Uporablja zastarele API-je ali trdi, da so bili neizvedeni koraki uspešno opravljeni. |
| Interpretacija | Pojasni negotovost, neravnovesje razredov in uporabo zadržanega nabora, ne da bi zagotavljal rezultate. | Poroča o rezultatih in navede omejitev. | Metrike razvrščanja obravnava kot dokaz klinične veljavnosti ali vzročnosti. |
| Stroški/in operacije | Uporablja učenje z nič minutami, omejeno iskanje, izbirno streženje in potrdilo o omejenem čiščenju (ali izrecen načrt čiščenja, ki ni bil izveden). | Opiše računske vire in čiščenje, vendar spregleda preostale stroške. | Ne upošteva plačljivih virov ali predlaga obsežno brisanje. |

## Izbirno nadaljnje učenje

Microsoftov [program Generativna umetna inteligenca za začetnike](https://github.com/microsoft/generative-ai-for-beginners)
ponuja ločeno pot za izdelavo aplikacij. Kot neocenjeno bralno vajo
primerjajte vprašanja o vrednotenju iz njega z metrikami te klasifikacijske naloge in
zadržanim testnim naborom. Poteka dela Azure ML SDK v2 ne nadomestite in ne uvedite
dodatnih virov za to primerjavo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->