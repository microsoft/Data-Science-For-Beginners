# Malá studie diabetu

V tomto úkolu budeme pracovat s malou datovou sadou pacientů s diabetem převzatou z [zde](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Pokyny

* Otevřete [notebook se zadáním](assignment.ipynb) v prostředí Jupyter Notebook
* Dokončete všechny úkoly uvedené v notebooku, konkrétně:
   * [ ] Vypočítejte průměrné hodnoty a rozptyl všech hodnot
   * [ ] Vykreslete krabicové grafy pro BMI, BP a Y podle zaznamenané kategorie SEX; z tohoto kódu nevyvozujte genderovou identitu
   * [ ] Jaké je rozložení proměnných Age, Sex, BMI a Y?
   * [ ] Otestujte korelaci mezi různými proměnnými a progresí onemocnění (Y)
   * [ ] Pomocí oboustranného Welchova testu porovnejte průměrnou hodnotu Y ve dvou zaznamenaných kategoriích SEX; uveďte testovou statistiku, p-hodnotu a omezení

Spusťte z adresáře této lekce pomocí kořenového prostředí Pythonu. Přiložená datová sada má **442 řádků a 11 sloupců**. Y je kvantitativní ukazatel progrese onemocnění po jednom roce. SEX je navzdory číselnému kódování kategoriální proměnná, takže její aritmetický průměr nemá smysl jako fyzikální veličina. S5 je logaritmus sérových triglyceridů a S6 je hladina cukru v krvi.

## Referenční výsledek

Notebook [s řešením](solution/assignment.ipynb) lze spustit z adresáře `solution` BMI a S5 mají mezi příznaky největší kladnou korelaci s Y. Welchův test vrací přibližně `p = 0.3674`: při předem stanovené hladině 0,05 to není dostatečný důkaz rozdílu průměrných hodnot Y, nejde však o důkaz jejich rovnosti ani o důkaz příčinné souvislosti. Samotné histogramy nedokazují, že data pocházejí z určitého rozdělení. Toto historické observační cvičení nepředstavuje lékařské doporučení.
   
## Hodnoticí kritéria

Výborně | Dostatečně | Je třeba zlepšit
--- | --- | -- |
Všechny požadované úkoly jsou dokončeny, graficky znázorněny a vysvětleny | Většina úkolů je dokončena, vysvětlení nebo závěry z grafů a/nebo získané hodnoty chybějí | Dokončeny jsou pouze základní úkoly, například výpočet průměru/rozptylu a základních grafů; z dat nejsou vyvozeny žádné závěry

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->