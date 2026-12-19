# Duomenų mokslo gyvavimo ciklas: analizyzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Duomenų mokslo gyvavimo ciklas: analizė – _Sketchnote sukūrė [@nitya](https://twitter.com/nitya)_ |

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Mokymosi tikslai ir būtinosios žinios

Naudokite kurso Python aplinką ir paleiskite šios pamokos užrašinę
kataloge. Remdamiesi 7 ir 14 pamokomis, apibendrinsite, atrinksite ir
teiksite duomenų užklausas; nustatysite neatitikimus ir paaiškinsite, kodėl dėsningumai savaime neįrodo priežastinio ryšio ar reprezentatyvumo.
patys savaime nenustato priežastinio ryšio ar reprezentatyvumo.

Duomenų gyvavimo ciklo analizės etape nagrinėjama, ar turimi duomenys gali padėti atsakyti į klausimą. Gali paaiškėti, kad reikia daugiau ar kitokių įrodymų. Šiame etape taip pat galima įvertinti, ar modelis sprendžia numatytą problemą. Šioje pamokoje daugiausia dėmesio skiriama tiriamajai duomenų analizei (TDA): metodams, padedantiems prieš modeliavimą aptikti ypatybes, ryšius ir apribojimus.

 Naudosime pavyzdinį duomenų rinkinį iš [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) ir parodysime, kaip jį analizuoti naudojant Python ir Pandas biblioteką. Šiame duomenų rinkinyje pateikiami kai kurių dažnai el. laiškuose pasitaikančių žodžių skaičiai; laiškų šaltiniai yra anoniminiai. Naudokite [užrašinę](notebook.ipynb) šiame kataloge ir sekite pamoką.

## Tiriamoji duomenų analizė

Duomenų gyvavimo ciklo duomenų surinkimo etape duomenys gaunami, taip pat apibrėžiamos nagrinėjamos problemos ir klausimai. Tačiau kaip žinoti, ar duomenys padės pasiekti galutinį rezultatą? 
Prisiminkite, kad duomenų mokslininkas, gavęs duomenis, gali užduoti šiuos klausimus:

-   Ar turiu pakankamai duomenų šiai problemai išspręsti?
-   Ar duomenų kokybė tinkama šiai problemai spręsti?
-   Jei iš šių duomenų sužinosiu papildomos informacijos, ar turėtume apsvarstyti galimybę pakeisti arba iš naujo apibrėžti tikslus?
Tiriamoji duomenų analizė – tai duomenų pažinimo procesas. Ji gali padėti atsakyti į šiuos klausimus ir nustatyti iššūkius, kylančius dirbant su duomenų rinkiniu. Aptarkime kelis šiam tikslui naudojamus metodus.

## Duomenų profiliavimas, aprašomoji statistika ir Pandas

Kaip įvertinti, ar turime pakankamai duomenų šiai problemai išspręsti? Taikant duomenų profiliavimo metodus, galima apibendrinti ir surinkti bendro pobūdžio informaciją apie duomenų rinkinį, pasitelkiant aprašomąją statistiką. Duomenų profiliavimas padeda suprasti, kokių duomenų turime, o aprašomoji statistika – kiek jų turime. 

Ankstesnėse pamokose naudojome pandas [`describe()` metodą](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) skaitiniams stulpeliams apibendrinti. Jis pateikia netrūkstamų reikšmių skaičių, mažiausias ir didžiausias reikšmes, vidurkius, standartinius nuokrypius ir kvantilius. Šios suvestinės padeda įvertinti duomenų aprėptį ir neįprastas reikšmes, tačiau pačios savaime neįrodo, kad duomenų pakanka arba kad jie yra reprezentatyvūs.

## Atranka ir užklausos

Didelio duomenų rinkinio nagrinėjimas gali užtrukti. Imtis – tai mažesnė duomenų dalis, padedanti juos apžiūrėti. Didesnė, gerai suplanuota imtis gali sumažinti atsitiktinį neapibrėžtumą, tačiau vien imties dydis negali pašalinti atrankos paklaidos. Norint apibendrinti rezultatus visai populiacijai, reikia suprasti, kaip buvo atrinkti stebiniai. Užrašinėje naudojama `random_state=42` kad dešimties eilučių peržiūra būtų pakartojama; tai nereiškia, kad pirminis el. laiškų šaltinis yra reprezentatyvus.
Pandas bibliotekoje yra [`sample()` funkcija](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) kuriai galite nurodyti, kiek atsitiktinių imčių norite gauti ir naudoti. 

Bendrosios duomenų užklausos gali padėti atsakyti į bendro pobūdžio klausimus ir patikrinti turimas prielaidas. Skirtingai nei imčių atranka, užklausos leidžia sutelkti dėmesį į konkrečias duomenų dalis, dėl kurių kyla klausimų. 
Metodas [`query()` metodas](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtruoja **eilutes** pagal sąlygą. Užrašinėje `email_df.query("the < to")` atrinkami el. laiškai, kuriuose žodis „to“ pasitaiko dažniau nei „the“. Stulpeliai pasirenkami atskira operacija, pavyzdžiui, `email_df[["the", "to"]]`.

## Tyrinėjimas naudojant vizualizacijas

Prieš pradėdami kurti vizualizacijas, neprivalote laukti, kol duomenys bus visiškai išvalyti ir išanalizuoti. Tiesą sakant, vizualus duomenų pateikimas tyrinėjimo metu gali padėti nustatyti dėsningumus, ryšius ir duomenų problemas. Be to, vizualizacijos leidžia perduoti informaciją žmonėms, kurie nedalyvauja tvarkant duomenis, taip pat suteikia galimybę pasidalyti klausimais, kurie nebuvo aptarti duomenų surinkimo etape, ir juos patikslinti. Daugiau informacijos rasite [vizualizacijų skyriuje](../../3-Data-Visualization/README.md) ir sužinosite apie kelis populiarius vizualinio tyrinėjimo būdus.

## Neatitikimų nustatymas tyrinėjant duomenis

Visos šioje pamokoje aptariamos temos gali padėti nustatyti trūkstamas arba nenuoseklias reikšmes, o Pandas bibliotekoje yra funkcijų, skirtų kai kurioms iš jų patikrinti. [isna() arba isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) gali padėti patikrinti, ar trūksta reikšmių. Tyrinėjant tokias reikšmes svarbu išsiaiškinti, kodėl jos atsirado. Tai gali padėti nuspręsti, kokių [veiksmų imtis joms išspręsti](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Užduotis

[Atsakymų paieška](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->