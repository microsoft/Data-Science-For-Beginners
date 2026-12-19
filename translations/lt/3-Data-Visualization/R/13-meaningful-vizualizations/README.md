# Prasmingų vizualizacijų kūrimas

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/lt/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Prasmingos vizualizacijos – _eskizas, sukurtas [@nitya](https://twitter.com/nitya)_ |

> „Jei pakankamai ilgai kankinsite duomenis, jie prisipažins bet ką“ – [Ronaldas Coase’as](https://en.wikiquote.org/wiki/Ronald_Coase)

Vienas iš pagrindinių duomenų mokslininko įgūdžių – gebėjimas sukurti prasmingą duomenų vizualizaciją, padedančią atsakyti į jums rūpimus klausimus. Prieš vizualizuodami duomenis, turite įsitikinti, kad jie išvalyti ir paruošti, kaip tai darėte ankstesnėse pamokose. Tada galite pradėti spręsti, kaip geriausia pateikti duomenis.

Šioje pamokoje aptarsite:

1. Kaip pasirinkti tinkamą diagramos tipą
2. Kaip išvengti klaidinančių diagramų
3. Kaip dirbti su spalvomis
4. Kaip parinkti diagramų stilių, kad jas būtų lengva skaityti
5. Kada animacija ar 3D padeda, o kada užgožia duomenis
6. Kaip sukurti kūrybišką vizualizaciją

## [Testas prieš pamoką](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Pasirinkite tinkamą diagramos tipą

Ankstesnėse pamokose diagramoms kurti naudojote ggplot2 ir bazinę R. Pasirinkite [tinkamo tipo diagramą](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) pagal klausimą, į kurį norite atsakyti, naudodamiesi šia lentele:

| Jums reikia:               | Naudokite:                 |
| -------------------------- | ------------------------------- |
| Parodyti duomenų tendencijas laikui bėgant | Linijinę diagramą                            |
| Palyginti kategorijas         | Stulpelinę diagramą su nuline pradine riba        |
| Palyginti bendrą kiekį ir jo dalis   | Stulpelinę arba sudėtinę stulpelinę diagramą                |
| Parodyti sąryšius         | Sklaidos diagramą; grupėms palyginti naudokite atskirus skydelius |
| Parodyti pasiskirstymus         | Histogramą, dėžutės arba smuiko diagramą          |
| Parodyti proporcijas           | Stulpelinę diagramą; kelioms visumos dalims – skritulinę, žiedo arba vaflinę diagramą |

> ✅ Prieš braižydami konvertuokite skaitines reikšmes, pateiktas kaip tekstas, į skaičius ir patikrinkite matavimo vienetus bei trūkstamas reikšmes. Linijas naudokite tik tada, kai stebėjimų sujungimas turi prasmę, pavyzdžiui, laiko sekoje; kategorijų pavadinimai savaime nesudaro tolydžios skalės.

## Venkite klaidinti

Net jei duomenų mokslininkas kruopščiai pasirenka tinkamą diagramą tinkamiems duomenims, yra daugybė būdų pateikti duomenis taip, kad jie įrodytų tam tikrą mintį, dažnai pačių duomenų sąskaita. Klaidinančių diagramų ir infografikų pavyzdžių gausu!

[![Alberto Cairo knyga „How Charts Lie“](../../../../../translated_images/lt/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Spustelėkite aukščiau esantį vaizdą ir peržiūrėkite konferencijos pranešimą apie klaidinančias diagramas

Šioje diagramoje X ašis apversta, kad pagal datą būtų parodyta priešinga tiesai:

![bloga diagrama 1](../../../../../translated_images/lt/bad-chart-1.596bc93425a8ac30.webp)

[Ši diagrama](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) dar klaidingesnė, nes žvilgsnis krypsta į dešinę ir leidžia daryti išvadą, kad laikui bėgant COVID atvejų skaičius įvairiose apygardose mažėjo. Iš tikrųjų, atidžiau pažvelgę į datas, pastebėsite, kad jos buvo pertvarkytos taip, kad susidarytų klaidinantis mažėjimo įspūdis.

![bloga diagrama 2](../../../../../translated_images/lt/bad-chart-2.62edf4d2f30f4e51.webp)

Šiame pavyzdyje naudojamos spalvos ir apversta vertikalioji ašis: didesnis mirčių skaičius rodomas žemiau puslapyje. Dėl to didėjimas gali atrodyti kaip mažėjimas. Vien tai, kad diagramoje nurodytas įstatymo priėmimo laikas, neįrodo, jog įstatymas sukėlė pokytį:

![bloga diagrama 3](../../../../../translated_images/lt/bad-chart-3.e201e2e915a230bc.webp)

Ši keista diagrama rodo, kaip galima manipuliuoti proporcijomis – ir tai atrodo išties juokingai:

![bloga diagrama 4](../../../../../translated_images/lt/bad-chart-4.8872b2b881ffa96c.webp)

Tariama **koreliacija** – tai, regis, egzistuojantis statistinis ryšys, kuris neįrodo prasmingo priežastinio ryšio. [Tariamos koreliacijos](https://tylervigen.com/spurious-correlations) Tai iliustruoja nesusijusios laiko eilutės, pavyzdžiui, skyrybų rodikliai ir margarino vartojimas. „Reddit“ grupė taip pat renka [klaidinančias arba painias diagramas](https://www.reddit.com/r/dataisugly/top/?t=all).

Svarbu suprasti, kaip lengvai klaidinančios diagramos gali apgauti akis. Net jei duomenų mokslininko ketinimai geri, netinkamo diagramos tipo pasirinkimas, pavyzdžiui, skritulinė diagrama su pernelyg daug kategorijų, gali klaidinti.

## Spalvos

Aukščiau pateiktoje „Floridos smurto su šaunamaisiais ginklais“ diagramoje matėte, kaip spalvos gali suteikti diagramoms papildomą prasmės sluoksnį, ypač jei jos sukurtos nenaudojant tokių bibliotekų kaip ggplot2 ir RColorBrewer, kuriose yra įvairių patikrintų spalvų bibliotekų ir palečių. Jei diagramą kuriate rankomis, šiek tiek pasidomėkite [spalvų teorija](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Nepasikliaukite vien spalva. Pridėkite tiesiogines etiketes, aiškiai atskiriamas žymeklių formas ar linijų stilius, pakankamą kontrastą ir tekstinę santrauką arba duomenų lentelę. Patarimai užvedus žymeklį turėtų papildyti, o ne pakeisti informaciją, kuri pasiekiama ir neužvedus žymeklio.

Spalvų reikšmės skiriasi priklausomai nuo kultūros ir konteksto; raudona ne visada reiškia pavojų, o žalia – sėkmę. Paaiškinkite spalvų reikšmes etiketėmis, o ne tikėkitės, kad skaitytojai jas atspės.

Pasirinkite paletę pagal turimo kintamojo tipą:

| Kintamasis | Paletė | Pavyzdys |
| --- | --- | --- |
| Nerikiuotos kategorijos | Skirtingos spalvos, nenurodančios eiliškumo | Paukščių rūšys |
| Rikiuotos skaitinės reikšmės | Nuosekli: aiškus perėjimas nuo šviesios prie tamsios spalvos | Gamybos apimtis nuo mažos iki didelės |
| Reikšmės aplink prasmingą vidurio tašką | Diverguojanti: dvi kryptys nuo neutralaus centro | Pokytis žemiau arba aukščiau nulio |

## Diagramų stiliaus pritaikymas, kad jas būtų lengva skaityti

Diagramas sunku suprasti, jei jos neįskaitomos. Pasirinkite tokį dydį, kad etiketės būtų įskaitomos. Jei kategorinis kintamasis turi daug ilgų etikečių, pavyzdžiui, valstijų pavadinimų, naudokite horizontalias stulpelines diagramas arba padalykite diagramą į mažesnius skydelius.

Pažymėkite ašis, prireikus pateikite legendą ir pridėkite patarimus užvedus žymeklį, kad duomenis būtų lengviau suprasti.

Jei etiketės ilgos, prieš pasukdami pabandykite jas perkelti į kelias eilutes. Pasirenkamas [plot3D paketas](https://cran.r-project.org/web/packages/plot3D/index.html) gali braižyti trimačius duomenis, tačiau perspektyva gali paslėpti taškus ir iškreipti palyginimus. Rinkitės dvimatį vaizdą arba mažus skydelius, nebent trečiasis matmuo padeda atsakyti į jūsų klausimą. Šioje pamokoje plot3D diegti nereikia.

![3D diagramos](../../../../../translated_images/lt/3d.db1734c151eee87d.webp)

## Animacija ir 3D diagramų atvaizdavimas

Animacija gali padėti skaitytojams sekti pokyčius, tačiau ji taip pat gali blaškyti dėmesį arba apsunkinti palyginimų įsiminimą. Kurdami animuotą diagramą, įtraukite pristabdymo valdiklius, atsižvelkite į sumažinto judesio nuostatas ir pateikite statišką santrauką.

Istorinis pavyzdys – „The Guardian“ projektas *Bussed Out*, kuriame interaktyvūs žemėlapiai ir diagramos derinami su slenkamu straipsniu, nagrinėjančiu programas, pagal kurias benamystę patiriantys žmonės perkeliami po Jungtines Valstijas. Vertinkite tai kaip pasakojimo pavyzdį, o ne kaip dabartinės bibliotekos sąrankos vadovą.

![pervežimas autobusais](../../../../../translated_images/lt/busing.8157cf1bc89a3f65.webp)

> „Bussed Out: How America Moves its Homeless“ iš [„The Guardian“](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Vizualizacijų autorės – Nadieh Bremer ir Shirley Wu

Šioje pamokoje nepakanka vietos išsamiai išmokyti naudotis šiomis galingomis vizualizavimo bibliotekomis, tačiau galite išbandyti D3 Vue.js programėlėje ir, naudodami biblioteką, atvaizduoti knygą „Dangerous Liaisons“ kaip animuotą socialinį tinklą.

> *„Les Liaisons Dangereuses“* (1782), Choderlos de Laclos kūrinys (1782), yra **epistolinis romanas**: – laiškais pasakojama istorija. Tarp veikėjų yra vikontas de Valmontas ir markizė de Merteuil. Atvaizduodami siuntėjus ir gavėjus galite tyrinėti, kas su kuo bendrauja, tačiau nelaikykite grafiko išsamiu istorijos atpasakojimu.

Sukursite žiniatinklio programėlę naudodami [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 ir su Vue suderinamą versiją. Grafiko **mazgas** žymi veikėją, o **briauna**, arba briauna žymi laišką. Jėgų simuliacija išdėsto mazgus taip, kad išdėstymą būtų lengva skaityti. Vilkdami mazgus keičiate jų vietą, o ne pradinius susirašinėjimo duomenis. Atstumai yra išdėstymo pasirinkimai, o ne draugystės ar svarbos matas.

Senesnis grafiko komponentas paliktas šiai užduočiai atlikti, o ne pateikiamas kaip natyvus Vue 3 sprendimas. Naudokite projekte jau nurodytas priklausomybes, o ne keiskite jas versijomis iš išorinio vadovo. Animuotas vaizdas nepateikia išsamios prieinamos alternatyvos: pritaikydami jį kitiems, įtraukite siuntėjo ir gavėjo lentelę bei tekstinę santrauką.

![liaisons](../../../../../translated_images/lt/liaisons.90ce7360bcf84765.webp)

## Projektas: sukurkite tinklo diagramą naudodami D3.js

> Šiame R kurse naudojami tie patys „JavaScript“ [pradinis projektas](../../13-meaningful-visualizations/starter/README.md) ir [sprendimas](../../13-meaningful-visualizations/solution/README.md) kaip ir Python kurse; atskirų vietinių žiniatinklio programėlių nėra.

1. Vykdykite instrukcijas, pateiktas pirmiau susietame bendro pradinio projekto README faile. Prieš diegdami projekto priklausomybes įsitikinkite, kad turite npm ir palaikomą Node.js versiją.

2. Atidarykite `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Jo `assets` aplanke yra sunumeruoti laiškai su anotacijomis „to“ ir „from“.

3. Užpildykite `createLinks()` jį `components/Nodes.vue` naudodami toliau pateiktą atitikmenų lentelę. Vardai turi tiksliai sutapti; abiejuose duomenų rinkiniuose nuosekliai naudojama `Cécile Volanges` (įskaitant 1-ąjį laišką, kurio pradinė rašyba buvo `Cécile de Volanges`).

Sukurkite veikėjų vardų ir mazgų ID atitikmenų lentelę, tada masyve `links` sukurkite po vieną įrašą kiekvienam laiškui. Neatpažintų vardų atveju praneškite klaidą, užuot tyliai priskyrę laišką netinkamam veikėjui:

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Narystę patikrinkite naudodami `Map.has`: mazgo ID `0` yra tinkamas, tačiau nežinomas vardas turi sukelti klaidą, o ne panaudoti ankstesnio laiško galinius taškus. Kuriant iš naujo, masyvas pakeičiamas, o ne papildomas pasikartojančiomis briaunomis. Žr. [bendroje pamokoje](../../13-meaningful-visualizations/README.md) pateiktą grafiko regresijos komandą ir tikėtiną rezultatą – 176 briaunas ir 15 mazgų.

Paleiskite `npm run serve` iš bendro pradinio projekto katalogo ir patikrinkite grafiką. Prieš aiškindami tinklą, palyginkite kelias briaunas su laiškų įrašais.

## 🚀 Iššūkis

Patyrinėkite internetą ir raskite klaidinančių vizualizacijų. Kaip autorius apgauna naudotoją ir ar tai daroma tyčia? Pabandykite pataisyti vizualizacijas, kad jos atrodytų taip, kaip turėtų.

## [Testas po pamokos](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Apžvalga ir savarankiškas mokymasis

Štai keli straipsniai apie klaidinančią duomenų vizualizaciją:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Patyrinėkite šias istorinių objektų ir artefaktų vizualizacijas:

https://handbook.pubpub.org/

Perskaitykite šį straipsnį apie tai, kaip animacija gali pagerinti jūsų vizualizacijas:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Užduotis

[Sukurkite savo tinkintą vizualizaciją](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->