# Sodos pelnas

## Instrukcijos

Šioje [Coca-Cola Co. skaičiuoklėje](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) trūksta kai kurių skaičiavimų. Pirmiausia atidarykite atskirą kopiją programoje „Excel“ arba „LibreOffice Calc“. Pagrindinės atimties operacijos ir `AVERAGE` palaikomos abiejose programose, nors formatavimas gali skirtis. Makrokomandas palikite išjungtas; šiame pratime jų nereikia.

Jūsų užduotis:

1. Apskaičiuokite 2015, 2016, 2017 ir 2018 finansinių metų bendrąjį pelną
    - Bendrasis pelnas = grynosios veiklos pajamos − parduotų prekių savikaina
1. Apskaičiuokite visų bendrojo pelno reikšmių vidurkį. Pabandykite tai atlikti naudodami funkciją.
    - Vidurkis = bendrojo pelno reikšmių suma, padalyta iš finansinių metų skaičiaus (10)
    - Dokumentacija apie funkciją [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Duomenų šaltinio autorystė: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Vertinimo kriterijai

Puikiai | Pakankamai | Reikia tobulinti
--- | --- | -- |
Visos keturios trūkstamos pelno reikšmės apskaičiuotos naudojant formules, dešimties metų vidurkio formulė nurodo dešimt skaitinių pelno reikšmių, o vienas rezultatas patikrintas nepriklausomai | Pelno ir vidurkio reikšmės teisingos, tačiau trūksta formulių arba nepriklausomos patikros | Trūksta metų, atimtis atlikta neteisingai arba vidurkis apskaičiuotas netinkamam diapazonui |

## Pavyzdinis metodas

Kiekvienų finansinių metų stulpelyje įveskite `=<revenue cell>-<cost cell>` eilutėje „Gross Profit“, tada užpildykite ketverių trūkstamų metų langelius. Suvestinei naudokite `=AVERAGE(<ten gross-profit cells>)` ir patikrinkite, ar diapazone yra dešimt skaičių, o ne etikečių ar tuščių langelių. Pasirinkite užpildytą langelį ir patikrinkite, ar nuorodos nurodo **tuos pačius metus**. `SUM` iš tų dešimties pelno reikšmių, padalyta iš 10, turėtų sutapti su `AVERAGE`.

Pridėtoje darbaknygėje įveskite `=I4-I5` į `I6` ir užpildykite iki `L6`. Tikėtinos pelno reikšmės (mln. USD) yra **26,812**, **25,398**, **22,155**, ir **20,086**. Apskaičiuojant `C8`, `=AVERAGE(C6:L6)` gaunama **25 061,2 mln. USD**. Patikrinkite `=SUM(C6:L6)/10` nepriklausomai. Šios reikšmės apibūdina 2009–2018 finansinius metus, o ne dabartinę įmonės finansinę padėtį.

Išsaugokite atskirą užpildytą darbaknygę ir pateikite keturias pelno reikšmes, dešimties metų vidurkį, formulių nuorodas bei ekrano kopiją arba prieinamą teksto eksportą. Sėkmingas ZIP archyvo atidarymas nepatvirtina, kad formulės perskaičiuotos.

Kad prižiūrėtojai galėtų pakartotinai atlikti patikras, vykdykite `python 2-Working-With-Data/tests/validate_spreadsheets.py` (kai įdiegti „LibreOffice Calc“ ir „Poppler“ (`pdftotext` ir `pdftoppm`) ). Programa užbaigia ir perskaičiuoja laikinas kopijas, pakeičia vieną pajamų įvesties reikšmę, kad patikrintų, ar priklausomi rezultatai atnaujinami, ir atskirai patikrina 16 pamokos diagramos pavyzdį. Ataskaitos ir sugeneruoti failai išsaugomi aplanke `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Ši „Calc“ patikra be grafinės sąsajos negarantuoja suderinamumo su „Excel“ sąsaja ir neužpildo besimokančiojo pradinės darbaknygės.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->