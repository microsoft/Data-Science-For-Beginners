# Malá štúdia o cukrovke

V tomto zadaní budeme pracovať s malým súborom údajov o pacientoch s cukrovkou prevzatým z [tohto zdroja](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | VEK | POHLAVIE | BMI | TK | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Pokyny

* Otvorte [poznámkový blok zadania](assignment.ipynb) v prostredí Jupyter Notebook
* Dokončite všetky úlohy uvedené v poznámkovom bloku, konkrétne:
   * [ ] Vypočítajte priemerné hodnoty a rozptyl všetkých hodnôt
   * [ ] Vykreslite krabicové grafy pre BMI, BP a Y podľa zaznamenanej kategórie SEX; z tohto kódu nevyvodzujte rodovú identitu
   * [ ] Aké je rozdelenie premenných Age, Sex, BMI a Y?
   * [ ] Otestujte koreláciu medzi rôznymi premennými a progresiou ochorenia (Y)
   * [ ] Pomocou obojstranného Welchovho testu porovnajte priemerné hodnoty Y v dvoch zaznamenaných kategóriách SEX; uveďte štatistiku, hodnotu p a obmedzenia

Spustite z adresára tejto lekcie pomocou koreňového prostredia Pythonu. Pribalený súbor údajov obsahuje **442 riadkov a 11 stĺpcov**. Y je kvantitatívna miera progresie ochorenia po jednom roku. SEX je kategóriálna premenná napriek číselnému kódovaniu, preto jej aritmetický priemer nemá zmysel ako fyzikálna veličina. S5 predstavuje logaritmus triglyceridov v sére a S6 hladinu cukru v krvi.

## Referenčný výsledok

Pozrite si [poznámkový blok s riešením](solution/assignment.ipynb) sa spúšťa z jeho `solution` adresára. BMI a S5 majú spomedzi príznakov najsilnejšie kladné korelácie s Y. Welchov test vracia približne `p = 0.3674`: pri vopred zvolenej hranici 0,05 to predstavuje nedostatočný dôkaz o rozdielnych priemerných hodnotách Y, nie dôkaz o ich rovnosti ani dôkaz o príčinnej súvislosti. Samotné histogramy nedokazujú príslušnosť k určitému rozdeleniu. Toto historické observačné cvičenie nie je lekárskym odporúčaním.
   
## Hodnotiace kritériá

Vynikajúce | Dostatočné | Vyžaduje zlepšenie
--- | --- | -- |
Všetky požadované úlohy sú dokončené, graficky znázornené a vysvetlené | Väčšina úloh je dokončená, vysvetlenia alebo závery z grafov a/získaných hodnôt chýbajú | Dokončené sú len základné úlohy, napríklad výpočet priemeru a/rozptylu a vytvorenie základných grafov; z údajov nie sú vyvodené žiadne závery

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->