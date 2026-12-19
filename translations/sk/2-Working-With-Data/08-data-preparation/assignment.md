# Vyhodnocovanie údajov z formulára

Klient testuje [malý formulár](../../../../2-Working-With-Data/08-data-preparation/index.html) na zhromaždenie základných údajov o svojej zákazníckej základni. Svoje zistenia vám predložil na overenie zhromaždených údajov. Formulár si môžete pozrieť tak, že otvoríte `index.html` stránku v prehliadači.

Dostali ste [množinu údajov so záznamami CSV](../../../../data/form.csv) obsahujúcu záznamy z formulára aj niekoľko základných vizualizácií. Klient upozornil, že niektoré vizualizácie vyzerajú nesprávne, no nevie, ako ich opraviť. Môžete si ich prezrieť v [zošite k zadaniu](assignment.ipynb).

## Pokyny

Pomocou techník z tejto lekcie navrhnite úpravy formulára, ktoré zabezpečia zaznamenávanie presných a konzistentných údajov. 

## Hodnotiace kritériá

Vynikajúce | Dostatočné | Vyžaduje zlepšenie
--- | --- | -- |
Identifikuje nekonzistentné štáty/a mesiace, problémy s overovaním formulára, navrhuje prístupné riešenia, zachováva pôvodné hodnoty a vysvetľuje chýbajúce/a nejednoznačné záznamy | Nájde aspoň dva problémy a navrhne vierohodné riešenia, ale chýbajú dôkazy alebo postup pri nejednoznačných hodnotách | Každý odlišný zápis považuje za novú kategóriu alebo potichu odstráni/odhadované hodnoty |

## Referenčný postup

HTML je **zámerne chybná ukážka**, a nie formulár určený na nasadenie v produkcii. Spustite zošit k zadaniu z tohto adresára pomocou koreňového prostredia Pythonu; načíta 10 riadkov a 3 stĺpce z `data/form.csv`.

Skontrolujte jedinečné `state` a `birth_month` hodnoty pred čistením. Namapujte overené skratky a úplné názvy štátov na jednu kanonickú hodnotu a normalizujte medzery/a veľkosť písmen; overte mesiace podľa zoznamu známych hodnôt. Zachovajte pôvodné stĺpce, označte nevyriešené hodnoty a porovnajte počty pred/a po úpravách; súčet kategórií a chýbajúcich záznamov musí stále predstavovať všetkých desať riadkov. Nevymýšľajte štát ani mesiac narodenia danej osoby.

Odporučte jednoznačné označenia polí, jasne uvedené formáty, vhodné výberové ovládacie prvky, ovládanie pomocou klávesnice a užitočné chybové hlásenia. Overovanie v prehliadači zlepšuje spätnú väzbu, no v skutočnej aplikácii ho treba zopakovať na serveri. Zhromažďujte iba údaje potrebné na dosiahnutie jasne stanoveného účelu. Odovzdajte svoje mapovanie, upravené grafy a tri zdôvodnené odporúčania týkajúce sa formulára; neodovzdávajte skutočné údaje o zákazníkoch.

## Referenčné riešenie úlohy v hlavnom notebooku

V samostatnej záverečnej úlohe TODO v súbore `notebook.ipynb`má riadok 13 zachovať `customer_id=13` a `purchase_amount=150.00`normalizovať meno na `Diana Prince`namapovať `U.S.A.` na `USA`a označiť vek 250 ako chýbajúci, kým sa neobjasní. Pripojte ho pomocou `pd.concat` a označte obe zhody normalizovaného mena na kontrolu; nevyraďujte nový nákup a nepredpokladajte, že oba záznamy sa týkajú tej istej osoby. Úplná odpoveď vysvetľuje každú transformáciu a zachováva všetkých 13 identifikátorov.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->