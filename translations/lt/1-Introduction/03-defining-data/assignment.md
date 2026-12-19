# Duomenų rinkinių klasifikavimas

## Nurodymai

Vykdydami šios užduoties nurodymus, nustatykite ir klasifikuokite duomenis, kiekvienam iš šių duomenų tipų pasirinkdami po vieną:

**Struktūros tipai**: Struktūrizuoti, pusiau struktūrizuoti arba nestruktūrizuoti

**Reikšmių tipai**: Kokybiniai arba kiekybiniai 

**Šaltinio tipai**: Pirminiai arba antriniai

Nurodykite, kieno perspektyvą taikote ir kuriuos laukus klasifikuojate. Kiekvieną pasirinkimą pagrįskite vienu sakiniu; mišrūs laukai ir pagrįstos alternatyvos yra priimtini. Vien failo plėtinys atsakymo nenulemia.

1. Įmonė buvo įsigyta ir dabar turi patronuojančiąją įmonę. Duomenų mokslininkai iš patronuojančiosios įmonės gavo klientų telefono numerių skaičiuoklę. 

Struktūros tipas:

Reikšmės tipas: 

Šaltinio tipas: 

---

2. Išmanusis laikrodis rinko jo dėvėtojo širdies ritmo duomenis, o neapdoroti duomenys pateikti JSON formatu.

Struktūros tipas:

Reikšmės tipas: 

Šaltinio tipas: 

---

3. Darbuotojų nuotaikų darbo vietoje apklausos duomenys, saugomi CSV faile. 

Struktūros tipas:

Reikšmės tipas: 

Šaltinio tipas: 

---

4. Astrofizikai naudojasi kosminio zondo surinktais galaktikų duomenų bazės duomenimis. Duomenyse nurodytas planetų skaičius kiekvienoje galaktikoje.

Struktūros tipas:

Reikšmės tipas: 

Šaltinio tipas: 

---

5. Asmeninių finansų programėlė naudoja API, kad prisijungtų prie naudotojo finansinių sąskaitų ir apskaičiuotų jo grynąjį turtą. Visos operacijos pateikiamos eilutėmis ir stulpeliais, panašiai kaip skaičiuoklėje.

Struktūros tipas:

Reikšmės tipas: 

Šaltinio tipas: 

## Vertinimo kriterijai

Puikiai | Pakankamai | Reikia tobulinti
--- | --- | -- |
Suklasifikuoja visus penkis scenarijus, paaiškina laukų tipus ir tyrėjo perspektyvą bei pagrindžia dviprasmiškus atvejus | Pateikia pagrįstas klasifikacijas ir priežastis bent trims scenarijams | Pateikia nepagrįstas etiketes arba aptaria mažiau nei tris scenarijus |

## Pagrindimo pavyzdžiai

1. **Klientų telefono numeriai**: struktūrizuota skaičiuoklė; kokybiniai identifikatoriai; duomenis gaunantiems analitikams – antriniai. Skaičiavimai su telefono numeriais neturi prasmės.
2. **Laikrodžio rodmenys**: pusiau struktūrizuotas JSON (arba struktūrizuoti, jei taikoma fiksuota schema); kiekybinis širdies ritmas ir laiko žymos; dėvėtojui, renkančiam rodmenis šiam tyrimui, – pirminiai, o juos pakartotinai naudojančiam tyrėjui – antriniai.
3. **Nuotaikų apklausa**: struktūrizuotas CSV; ranginės kategorijos vertinimo skalėms ir kokybiniai laisvo teksto atsakymai. Rezultatus reikia analizuoti pagrįstai, o ne manyti, kad atstumai tarp kategorijų yra vienodi. Apklausą vykdančiai komandai duomenys yra pirminiai, o pakartotinai juos naudojant – antriniai.
4. **Galaktikų duomenų bazė**: struktūrizuota lentelė; kiekybiniai skaičiai ir kokybiniai galaktikų identifikatoriai; duomenis rinkusios misijos tyrimui – pirminiai, o kitiems analitikams – antriniai. Ar matavimai iš tiesų pagrindžia nurodytą planetų skaičių, yra atskiras duomenų kokybės klausimas.
5. **Finansų programėlė**: struktūrizuota operacijų lentelė, kurioje pateikiamos kiekybinės sumos, kokybiniai sąskaitų identifikatoriai ir datos. Programėlės analizei duomenys paprastai yra antriniai, nes operacijas surinko bankas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->