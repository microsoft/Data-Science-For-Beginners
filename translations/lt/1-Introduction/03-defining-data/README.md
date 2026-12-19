# Duomenų apibrėžimas

|![ Sketchnote autorius [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Duomenų apibrėžimas - _Sketchnote autorius [@nitya](https://twitter.com/nitya)_ |

Duomenis sudaro faktai, stebėjimai ir matavimai, naudojami klausimams nagrinėti ir pagrįstiems sprendimams priimti. Vienas **duomenų taškas** yra vienas stebėjimas arba reikšmė **duomenų rinkinyje**, kuris yra susijusių duomenų rinkinys. Duomenų rinkiniai gali būti skirtingų formatų ir struktūrų, priklausomai nuo jų šaltinio ir paskirties. Pavyzdžiui, mėnesio pajamos gali būti pateiktos skaičiuoklėje, o išmanusis laikrodis gali įrašyti širdies ritmo matavimus JavaScript Object Notation formatu (**JSON**), t. y. tekstiniu formatu, skirtu pavadintoms reikšmėms ir įdėtiniams objektams. Viename duomenų rinkinyje gali būti kelių tipų duomenų.

Ši pamoka orientuota į duomenų identifikavimą ir klasifikavimą pagal jų savybes ir šaltinius.

## Mokymosi tikslai ir būtinosios žinios

Po įvadinių pamokų klasifikuosite duomenų pateikimo formas, atskirsite kiekybinius dydžius nuo kategorijų kodų ir tyrėjo požiūriu paaiškinsite, kuo skiriasi pirminiai ir antriniai duomenys. Programuoti nereikės. Mokykitės pagrįsti klasifikaciją, o ne įsiminti failų plėtinius.

## [Priešpaskaitos testas](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Kaip aprašomi duomenys

### Žali duomenys

Neapdoroti duomenys – tai duomenys, išsaugoti tokiu pavidalu, kokiu buvo surinkti, prieš pritaikant analizėje naudojamas transformacijas. Jie jau gali turėti struktūrą: pirminis jutiklio CSV eksportas vis tiek yra neapdoroti duomenys. Prieš keisdami duomenis, patikrinkite šaltinio formatą, matavimo vienetus ir trūkstamas reikšmes, o originalo kopiją išsaugokite. Struktūrizuoti, pusiau struktūrizuoti ir nestruktūrizuoti nusako duomenų organizavimo būdą, o ne tai, ar jie buvo analizuoti.

### Kiekybiniai duomenys

Kiekybiniai duomenys yra skaitinės stebėsenos duomenų rinkinyje ir paprastai gali būti analizuojami, matuojami ir naudojami matematiškai. Pavyzdžiai: šalies gyventojų skaičius, asmens ūgis arba įmonės ketvirčio pajamos. Papildoma analize kiekybiniai duomenys gali būti naudojami sezoniniams Oro kokybės indekso (AQI) tendencijoms atrasti arba įvertinti eismo srauto piko valandas įprastą darbo dieną.

### Kokybiniai duomenys

Kokybiniai duomenys apibūdina kategorijas arba savybes, o ne kiekius. Kategorijas galima objektyviai užfiksuoti (automobilio modelį) arba subjektyviai (asmens nuomonę). Telefono numeris yra identifikatorius, o ne kiekis: telefono numerių vidurkis neturi prasmės. Identifikatorius saugokite kaip eilutes, kad būtų išsaugoti nuliai pradžioje ir tarptautiniai prefiksai. Laiko žymos yra laikiniai duomenys: skirtumai tarp laiko žymų gali nurodyti trukmę. Laisvo teksto komentarai yra kokybinis turinys, bet nebūtinai priklauso fiksuotam kategorijų rinkiniui.

### Struktūrizuoti duomenys

Struktūruoti duomenys atitinka apibrėžtą schemą, dažniausiai sudarytą iš eilučių ir stulpelių. Kiekvienas stulpelis turi įvardytą reikšmę ir numatytą tipą. Tikrinimo taisyklės padeda užtikrinti naudingas reikšmes: telefono numerio laukui gali būti reikalaujama tarptautinio prefikso ir tinkamo skaitmenų skaičiaus, o reikšmė saugoma kaip tekstas, kad būtų išsaugoti `+` ir pradiniai nuliai. Taisyklė turėtų atitikti paskirtį ir žmones, kuriuos apibūdina duomenys, o ne daryti prielaidą, kad visų šalių formatas yra vienodas.

Vienas struktūrizuotų duomenų privalumų yra tas, kad jie gali būti susieti su kitais struktūrizuotais duomenimis. Tačiau, kadangi duomenys sukurti taip, kad būtų organizuoti pagal tam tikrą tvarką, bendri jos struktūros pakeitimai gali būti sudėtingi. Pavyzdžiui, pridėti el. pašto stulpelį, kuris negali būti tuščias klientų skaičiuoklėje reiškia, kad reikės spręsti, kaip šias reikšmes pridėti prie esamų duomenų eilučių.

Struktūrizuotų duomenų pavyzdžiai: nuosekliai lentelės formatu sudaryta skaičiuoklė, reliacinė lentelė arba eksportuotos banko operacijos su fiksuota schema. Telefono numeris yra lauko reikšmė, o ne duomenų rinkinio struktūra; nuskenuotas banko sąskaitos išrašas yra vaizdas, o ne lentelė, kol jo turinys neišgaunamas.

### Nestruktūrizuoti duomenys

Nestruktūrizuotas turinys tiesiogiai netelpa į fiksuotą laukų lentelę. Pavyzdžiai: kliento komentaro tekstas, garso įrašas ar nuotrauka. Šie failai vis tiek turi techninius formatus ir kodavimo taisykles; „nestruktūrizuotas“ nereiškia „neturintis jokios struktūros“.

Norėdami analizuoti šį turinį kaip lentelę, pirmiausia galite išskirti požymius, pavyzdžiui, žodžių skaičių ar vaizdų matmenis. Išsaugokite originalų turinį ir dokumentuokite, kaip šie požymiai buvo gauti. Jutiklio įrašas su įvardytais temperatūros ir slėgio laukais paprastai yra struktūrizuotas arba pusiau struktūrizuotas, net jei kai kurių reikšmių trūksta arba jos neteisingos.

Nestruktūrizuotų duomenų pavyzdžiai: teksto failai, žinutės, vaizdo įrašai

### Pusiau struktūrizuoti duomenys

Pusiau struktūrizuoti duomenys turi savybių, kurios sudaro struktūrizuotų ir nestruktūrizuotų duomenų derinį. Jie paprastai nesilaiko eilučių ir stulpelių formato, bet yra organizuoti taip, kad laikomi struktūrizuotais ir gali turėti nustatytą formatą ar taisyklių rinkinį. Struktūra skiriasi priklausomai nuo šaltinių nuo aiškiai apibrėžtos hierarchijos iki lankstesnės, leidžiančios lengvai integruoti naują informaciją. Metaduomenys yra indikatoriai, padedantys nuspręsti, kaip duomenys organizuojami ir saugomi, jų pavadinimai skiriasi priklausomai nuo duomenų tipo. Dažniausi metaduomenų pavadinimai yra žymos, elementai, objektai ir atributai. Pavyzdžiui, tipinė el. laiško žinutė turi temą, turinį ir gavėjų sąrašą, kurį galima suorganizuoti pagal siuntėją ar laiką.

Pusiau struktūruotų duomenų pavyzdžiai: HTML ir įdėtasis JavaScript Object Notation (JSON). CSV failas su nuosekliais stulpeliais paprastai yra struktūruoti lenteliniai duomenys; JSON dokumentas taip pat gali atitikti griežtą schemą. Klasifikuokite faktinį atvaizdavimą ir laukus, o ne vien failo plėtinį. Viename duomenų rinkinyje kartu gali būti kiekybinės reikšmės, kategoriniai identifikatoriai ir nestruktūruoti komentarai.

## Duomenų šaltiniai

Duomenų šaltinis yra vieta, kurioje duomenys buvo sukurti arba gauti. **Pirminiai duomenys** renkami tiesiogiai šiuo metu atliekamam tyrėjo tyrimui; **antriniai duomenys** buvo surinkti anksčiau arba kito asmens ir naudojami pakartotinai. Skirtumas priklauso nuo to, kas užduoda klausimą ir kodėl duomenys buvo surinkti, o ne nuo to, ar jie gauti per API, ar iš failo. Atogrąžų miškų stebėjimai gali būti pirminiai lauko tyrimų komandai ir antriniai kitai komandai, kuri juos naudoja pakartotinai.

Duomenų bazės yra įprastas šaltinis ir remiasi duomenų bazių valdymo sistema, kurioje naudotojai naudoja užklausas duomenų tyrimui. Failai kaip duomenų šaltiniai gali būti garso, vaizdo ir vaizdo įrašų failai, taip pat skaičiuoklės, tokios kaip Excel. Interneto šaltiniai yra dažna vieta duomenų talpinimui, kur galima rasti duomenų bazes ir failus. Programavimo sąsajos (APIs) leidžia programuotojams kurti būdus dalintis duomenimis su išoriniais naudotojais per internetą, o interneto duomenų nuskaitymas (web scraping) ištraukia duomenis iš tinklalapio. [Pamokos Darbas su Duomenimis](../../../../../../../../../2-Working-With-Data) orientuotos į įvairių duomenų šaltinių naudojimą.

## Išvada

Šioje pamokoje sužinojome:

- Kas yra duomenys
- Kaip aprašomi duomenys
- Kaip klasifikuojami ir kategorizuojami duomenys
- Kur galima rasti duomenų

## 🚀 Iššūkis

Naudokite Kaggle [duomenų rinkinių paieškos įrankį](https://www.kaggle.com/datasets) kad rastumėte 3–5 duomenų rinkinius. Patikrinkite kiekvieno duomenų rinkinio licenciją ir prieigos reikalavimus, tada klasifikuokite tikrąjį turinį:

- Kurie laukai yra kiekybiniai, kokybiniai ar laikiniai? Duomenų rinkinyje gali būti visų trijų tipų laukų.
- Ar duomenys yra struktūrizuoti, nestruktūrizuoti ar pusiau struktūrizuoti?

## [Po paskaitos testas](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Peržiūra ir savarankiškas mokymasis

- Ši Microsoft Learn dalis, pavadinta [Duomenų formatų identifikacija](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text), aprašo struktūrizuotus, pusiau struktūrizuotus ir nestruktūrizuotus duomenis.

## Užduotis

[Duomenų rinkinių klasifikavimas](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->