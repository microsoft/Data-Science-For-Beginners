# Įvadas į duomenų mokslą Lifecycle

|![ Sketchnote, parengė [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Įvadas į duomenų mokslo gyvavimo ciklą – _Sketchnote sukūrė [@nitya](https://twitter.com/nitya)_ |

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Mokymosi tikslai ir būtinosios žinios

Remdamiesi 1–8 pamokomis, išskirkite duomenų surinkimo, apdorojimo ir priežiūros sprendimus;
užduokite suinteresuotosioms šalims išmatuojamus klausimus; įvertinkite, ar duomenų rinkinys leidžia
į juos atsakyti. Užduotyje naudojamas pateiktas taksi CSV failas ir 7 pamokoje aptarti pagrindiniai „pandas“ įrankiai
(arba skaičiuoklių programa). Debesijos paskyros nereikia.

Šiuo metu tikriausiai jau supratote, kad duomenų mokslas yra procesas. Šį procesą galima suskirstyti į 5 etapus:

- Duomenų surinkimas
- Apdorojimas
- Analizė
- Komunikacija
- Priežiūra


Šioje pamokoje aptariamos 3 gyvavimo ciklo dalys: duomenų surinkimas, apdorojimas ir priežiūra.

![Duomenų mokslo gyvavimo ciklo diagrama](../../../../translated_images/lt/data-science-lifecycle.a1e362637503c4fb.webp)
> Nuotraukos autorius: [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Duomenų surinkimas

Prieš pradėdami užduotį, naudokite kurso „Python“ aplinką ir atidarykite
`notebook.ipynb` šį aplanką kaip darbinį katalogą. „Azure“
paskyros nereikia: taksi pavyzdys jau yra saugykloje.

Pirmasis gyvavimo ciklo etapas yra labai svarbus, nes nuo jo priklauso tolesni etapai. Iš esmės tai du etapai, sujungti į vieną: duomenų gavimas ir tikslo bei spręstinų problemų apibrėžimas. 
Norint apibrėžti projekto tikslus, reikia geriau suprasti problemą ar klausimą. Pirmiausia turime nustatyti ir įtraukti tuos, kurių problemą reikia išspręsti. Tai gali būti įmonės suinteresuotosios šalys arba projekto rėmėjai, galintys padėti nustatyti, kam ar kuo šis projektas bus naudingas ir ko bei kodėl jiems reikia. Gerai apibrėžtas tikslas turi būti išmatuojamas ir kiekybiškai įvertinamas, kad būtų galima nustatyti priimtiną rezultatą. 

Klausimai, kuriuos gali užduoti duomenų mokslininkas:

-	Ar ši problema jau buvo spręsta? Kas buvo išsiaiškinta?
-	Ar visi dalyviai supranta tikslą ir paskirtį?
-	Ar yra neaiškumų ir kaip juos sumažinti?
-	Kokie yra apribojimai?
-	Kaip galėtų atrodyti galutinis rezultatas?
-	Kiek išteklių ((laiko, žmonių, skaičiavimo pajėgumų)) turime?

Toliau reikia nustatyti, surinkti ir galiausiai išnagrinėti duomenis, reikalingus šiems apibrėžtiems tikslams pasiekti. Šiame duomenų gavimo etape duomenų mokslininkai taip pat turi įvertinti duomenų kiekį ir kokybę. Tam reikia šiek tiek išnagrinėti duomenis ir patvirtinti, kad gautų duomenų pakaks norimam rezultatui pasiekti.  

Klausimai apie duomenis, kuriuos gali užduoti duomenų mokslininkas:

-	Kokius duomenis jau galiu naudoti?
-	Kam priklauso šie duomenys?
-	Kokios kyla su privatumu susijusios problemos? 
-	Ar turiu pakankamai duomenų šiai problemai išspręsti?
-	Ar šių duomenų kokybė tinkama šiai problemai spręsti?
-	Jei analizuodamas šiuos duomenis rasiu papildomos informacijos, ar turėtume apsvarstyti galimybę pakeisti arba iš naujo apibrėžti tikslus?

## Apdorojimas

Gyvavimo ciklo apdorojimo etape ieškoma duomenų dėsningumų ir kuriami modeliai. Kai kuriems apdorojimo etapo metodams dėsningumams atskleisti reikia statistinių metodų. Paprastai žmogui būtų nuobodu tai daryti su dideliu duomenų rinkiniu, todėl šį sunkų darbą patikima kompiuteriams, kad procesas vyktų greičiau. Šiame etape susikerta duomenų mokslas ir mašininis mokymasis. Kaip sužinojote pirmoje pamokoje, mašininis mokymasis – tai modelių kūrimo procesas, padedantis suprasti duomenis. Modeliai vaizduoja duomenų kintamųjų ryšius ir padeda numatyti rezultatus.

Šiame etape dažniausiai naudojami metodai aptariami mokymo programoje „ML for Beginners“. Norėdami sužinoti daugiau, sekite nuorodas:

- [Klasifikavimas](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): duomenų skirstymas į kategorijas, kad juos būtų galima naudoti efektyviau.
- [Klasterizavimas](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): duomenų grupavimas į panašias grupes.
- [Regresija](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): kintamųjų ryšių nustatymas, siekiant numatyti arba prognozuoti reikšmes.

## Priežiūra

Gyvavimo ciklo diagramoje galbūt pastebėjote, kad priežiūra yra tarp duomenų surinkimo ir apdorojimo. Priežiūra – tai nuolatinis duomenų valdymo, saugojimo ir apsaugos procesas projekto metu, į kurį reikia atsižvelgti per visą projektą. 

### Duomenų saugojimas

Sprendimai, kaip ir kur saugoti duomenis, gali turėti įtakos saugojimo kainai ir tam, kaip greitai duomenis galima pasiekti. Tokius sprendimus duomenų mokslininkas greičiausiai priims ne vienas, tačiau jam gali tekti rinktis, kaip dirbti su duomenimis, atsižvelgiant į tai, kaip jie saugomi.

Štai keli šiuolaikinių duomenų saugojimo sistemų aspektai, galintys turėti įtakos šiems pasirinkimams: 

**Vietinė infrastruktūra, ne vietinė infrastruktūra, viešasis ar privatusis debesis**

**Vietinė infrastruktūra** reiškia, kad duomenys talpinami ir tvarkomi jūsų organizacijos vietoje esančioje infrastruktūroje; **ne vietinė infrastruktūra** reiškia, kad duomenys talpinami kitur. Viešojo debesies paslaugų teikėjai dalijasi bendra infrastruktūra, tačiau logiškai atskiria klientų išteklius. Vis tiek reikia pasirinkti tinkamus regionus, prieigos kontrolės priemones, saugojimo trukmės nustatymus ir duomenų apsaugos priemones; naudojimasis debesija neatleidžia nuo šių pareigų. Privatusis debesis skirtas vienai organizacijai ir gali būti vietinis arba ne vietinis. Šiuos pasirinkimus aptarsite [debesijos pamokose](../../5-Data-Science-In-Cloud/README.md).

**Retai ir dažnai naudojami duomenys**

Mokant modelius gali prireikti daugiau mokymo duomenų. Jei modelis jus tenkina, vis tiek gausite daugiau duomenų, kad jis galėtų atlikti savo paskirtį. Bet kuriuo atveju, kaupiant vis daugiau duomenų, jų saugojimo ir pasiekimo išlaidos didės. Retai naudojamų duomenų, vadinamų šaltaisiais, atskyrimas nuo dažnai pasiekiamų karštųjų duomenų gali būti pigesnis duomenų saugojimo būdas, naudojant aparatinės ar programinės įrangos paslaugas. Jei reikia pasiekti šaltuosius duomenis, jų gavimas gali užtrukti šiek tiek ilgiau nei karštųjų duomenų.

### Duomenų tvarkymas

Dirbdami su duomenimis galite pastebėti, kad dalį jų reikia išvalyti, taikant pamokoje apie [duomenų paruošimą](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) aptartus metodus, kad būtų galima kurti tikslius modelius. Gavus naujų duomenų, kokybės nuoseklumui palaikyti reikės kai kurių tų pačių veiksmų. Kai kuriuose projektuose prieš perkeliant duomenis į galutinę vietą naudojamas automatinis įrankis, skirtas duomenims valyti, agreguoti ir glaudinti. Vienas iš tokių įrankių yra „Azure Data Factory“.

### Duomenų apsauga

Vienas iš pagrindinių duomenų apsaugos tikslų – užtikrinti, kad su jais dirbantys asmenys galėtų kontroliuoti, kokie duomenys renkami ir kokiame kontekste jie naudojami. Duomenų apsauga apima prieigos suteikimą tik tiems, kuriems jos reikia, vietos įstatymų ir taisyklių laikymąsi bei etikos normų paisymą, kaip aptarta [etikos pamokoje](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Štai keli dalykai, kurių komanda gali imtis rūpindamasi saugumu:

- Įsitikinti, kad visi duomenys yra užšifruoti
- Informuoti klientus, kaip naudojami jų duomenys
- Atšaukti prieigą prie duomenų iš projekto pasitraukusiems asmenims 
- Leisti keisti duomenis tik tam tikriems projekto nariams


## 🚀 Iššūkis

Duomenų mokslo gyvavimo ciklo variantų yra daug: kiekvieno etapo pavadinimas ir etapų skaičius gali skirtis, tačiau juose bus tie patys šioje pamokoje aptarti procesai.

Susipažinkite su [„Team Data Science Process“ gyvavimo ciklu](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) ir [tarpšakiniu duomenų gavybos standartiniu procesu](https://www.datascience-pm.com/crisp-dm-2/). Įvardykite 3 jų panašumus ir skirtumus.

|„Team Data Science Process“ (TDSP)|Tarpšakinis duomenų gavybos standartinis procesas (CRISP-DM)|
|--|--|
|![„Team Data Science“ gyvavimo ciklas](../../../../translated_images/lt/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![„Data Science Process Alliance“ paveikslėlis](../../../../translated_images/lt/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Paveikslėlio autorius: [„Microsoft“](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Paveikslėlio autorius: [„Data Science Process Alliance“](https://www.datascience-pm.com/crisp-dm-2/) |

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Apžvalga ir savarankiškas mokymasis

Taikant duomenų mokslo gyvavimo ciklą atliekama daug užduočių, kurias vykdo įvairūs vaidmenys; kai kurie jų gali būti atsakingi už konkrečias kiekvieno etapo dalis. „Team Data Science Process“ pateikia keletą išteklių, kuriuose paaiškinama, kokie vaidmenys ir užduotys gali būti projekte.

* [„Team Data Science Process“ vaidmenys ir užduotys](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Duomenų mokslo užduočių vykdymas: tyrinėjimas, modeliavimas ir diegimas](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Užduotis

[Duomenų rinkinio įvertinimas](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->