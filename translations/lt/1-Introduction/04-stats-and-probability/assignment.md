# Nedidelis diabeto tyrimas

Atlikdami šią užduotį dirbsime su nedideliu diabetu sergančių pacientų duomenų rinkiniu, paimtu iš [čia](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instrukcijos

* Atidarykite [užduoties bloknotą](assignment.ipynb) Jupyter bloknotų aplinkoje
* Atlikite visas bloknote nurodytas užduotis, būtent:
   * [ ] Apskaičiuokite visų reikšmių vidurkius ir dispersijas
   * [ ] Pavaizduokite BMI, BP ir Y dėžutines diagramas pagal užregistruotą SEX kategoriją; iš šio kodo nenustatinėkite lytinės tapatybės
   * [ ] Koks yra kintamųjų Age, Sex, BMI ir Y pasiskirstymas?
   * [ ] Patikrinkite skirtingų kintamųjų ir ligos progresavimo koreliaciją (Y)
   * [ ] Dvipusiu Welcho testu palyginkite vidutinį Y tarp dviejų užregistruotų SEX kategorijų; nurodykite testo statistiką, p reikšmę ir apribojimus

Paleiskite iš šio pamokos katalogo, naudodami pagrindinę Python aplinką. Pridėtame duomenų rinkinyje yra **442 eilutės ir 11 stulpelių**. Y yra kiekybinis ligos progresavimo rodiklis po vienerių metų. Nors SEX užkoduotas skaičiais, jis yra kategorinis kintamasis, todėl jo aritmetinis vidurkis nėra prasmingas fizikinis dydis. S5 yra logaritmuotas trigliceridų kiekis serume, o S6 – cukraus kiekis kraujyje.

## Atskaitos rezultatas

Sprendimo [bloknotas](solution/assignment.ipynb) paleidžiamas iš jo `solution` katalogo. Tarp požymių BMI ir S5 turi didžiausias teigiamas koreliacijas su Y. Welcho testo rezultatas yra maždaug `p = 0.3674`: pasirinkus 0,05 ribą, to nepakanka įrodymams, kad vidutinis Y skiriasi; tai neįrodo, kad vidurkiai yra vienodi, ir nėra priežastingumo įrodymas. Vien histogramos neįrodo, kad duomenys priklauso tam tikrai pasiskirstymo šeimai. Šis istorinis stebėjimo tyrimas nėra klinikinė rekomendacija.
   
## Vertinimo kriterijai

Puikiai | Pakankamai | Reikia tobulinti
--- | --- | -- |
Atliktos visos reikalaujamos užduotys, jos grafiškai iliustruotos ir paaiškintos | Atlikta dauguma užduočių, tačiau trūksta paaiškinimų arba grafikų įžvalgų ir/arba gautų reikšmių | Atliktos tik pagrindinės užduotys, pavyzdžiui, vidurkio skaičiavimas/dispersijos skaičiavimas ir pagrindinių diagramų sudarymas; duomenimis pagrįstų išvadų nepateikta

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->