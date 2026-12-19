# Prasmingų vizualizacijų kūrimas

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Prasmingos vizualizacijos – _Vizualinę konspektą sukūrė [@nitya](https://twitter.com/nitya)_ |

> „Jei pakankamai ilgai kankinsi duomenis, jie prisipažins bet ką“ – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Vienas iš pagrindinių duomenų mokslininko įgūdžių – gebėjimas kurti prasmingas duomenų vizualizacijas, padedančias atsakyti į jums rūpimus klausimus. Prieš vizualizuodami duomenis įsitikinkite, kad jie išvalyti ir paruošti, kaip darėte ankstesnėse pamokose. Tada galite spręsti, kaip geriausiai pateikti duomenis.

Šioje pamokoje aptarsite:

1. kaip pasirinkti tinkamą diagramos tipą
2. kaip išvengti klaidinančių diagramų
3. kaip naudoti spalvas
4. kaip sukurti lengvai įskaitomas diagramas
5. kada animacija ar 3D padeda, o kada užgožia duomenis
6. kaip sukurti kūrybišką vizualizaciją

## [Testas prieš pamoką](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Pasirinkite tinkamą diagramos tipą

Ankstesnėse pamokose išbandėte, kaip kurti įvairias įdomias duomenų vizualizacijas naudojant Matplotlib ir Seaborn diagramoms braižyti. Paprastai galite pasirinkti [tinkamą diagramos tipą](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) savo klausimui, vadovaudamiesi šia lentele:

| Jums reikia:               | Naudokite:                 |
| -------------------------- | ------------------------------- |
| Parodyti duomenų tendencijas laikui bėgant | Linijinę diagramą                            |
| Palyginti kategorijas         | Stulpelinę diagramą su nuline pradine reikšme        |
| Palyginti sumas ir jų dalis   | Stulpelinę arba sudėtinę stulpelinę diagramą                |
| Parodyti sąryšius         | Sklaidos diagramą; grupėms palyginti naudokite atskirus skydelius |
| Parodyti pasiskirstymus         | Histogramą, dėžutės arba smuiko diagramą          |
| Parodyti proporcijas           | Stulpelinę diagramą; kelioms visumos dalims – skritulinę, žiedo arba vaflinę diagramą |

> ✅ Prieš braižydami paverskite skaičių tekstą skaičiais ir patikrinkite matavimo vienetus bei trūkstamas reikšmes. Linijas naudokite tik tada, kai stebėjimų sujungimas turi prasmę, pavyzdžiui, laiko eilutėje; kategorijų pavadinimai savaime nesudaro tolydžios skalės.

## Venkite klaidinti

Net jei duomenų mokslininkas kruopščiai parenka tinkamą diagramą tinkamiems duomenims, yra daugybė būdų pateikti duomenis taip, kad jie patvirtintų tam tikrą požiūrį, dažnai pačių duomenų sąskaita. Klaidinančių diagramų ir infografikų pavyzdžių netrūksta!

[![Alberto Cairo knyga „Kaip meluoja diagramos“](../../../../translated_images/lt/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Spustelėkite aukščiau esantį paveikslėlį ir peržiūrėkite pranešimą apie klaidinančias diagramas

Šioje diagramoje X ašis apversta, kad pagal datą būtų parodyta priešinga tiesai informacija:

![bloga diagrama 1](../../../../translated_images/lt/bad-chart-1.93130f495b748bed.webp)

[Ši diagrama](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) dar klaidinančiau pateikia duomenis: akis krypsta į dešinę, todėl galima padaryti išvadą, kad laikui bėgant COVID atvejų įvairiose apygardose sumažėjo. Tačiau atidžiau pažvelgę į datas pamatysite, kad jos pertvarkytos taip, jog susidarytų klaidinantis mažėjimo įspūdis.

![bloga diagrama 2](../../../../translated_images/lt/bad-chart-2.c20e36dd4e6f617c.webp)

Šiame pavyzdyje naudojamos spalvos ir apversta vertikalioji ašis: didesnis mirčių skaičius vaizduojamas žemiau. Dėl to padidėjimas gali atrodyti kaip sumažėjimas. Vien tai, kad diagramoje pažymėtas įstatymo priėmimo laikas, neįrodo, jog įstatymas sukėlė pokytį:

![bloga diagrama 3](../../../../translated_images/lt/bad-chart-3.6865d0afac4108d7.webp)

Ši keista diagrama rodo, kaip galima manipuliuoti proporcijomis – išties juokingai:

![bloga diagrama 4](../../../../translated_images/lt/bad-chart-4.68cfdf4011b45447.webp)

Tariama **koreliacija** yra statistinis sąryšis, kuris neįrodo prasmingo priežastinio ryšio. [Tariamos koreliacijos](https://tylervigen.com/spurious-correlations) tai iliustruoja nesusijusiomis laiko eilutėmis, pavyzdžiui, skyrybų dažniu ir margarino vartojimu. „Reddit“ grupėje taip pat kaupiamos [klaidinančios ar painios diagramos](https://www.reddit.com/r/dataisugly/top/?t=all).

Svarbu suprasti, kaip lengvai klaidinančios diagramos gali apgauti akį. Net jei duomenų mokslininko ketinimai geri, netinkamai pasirinktas diagramos tipas, pavyzdžiui, skritulinė diagrama su pernelyg daug kategorijų, gali klaidinti.

## Spalvos

Aukščiau pateiktoje „Florida gun violence“ diagramoje matėte, kaip spalvos gali suteikti diagramoms papildomą prasmės sluoksnį, ypač jei jos kuriamos ne naudojant tokias bibliotekas kaip Matplotlib ir Seaborn, kuriose yra įvairių patikrintų spalvų bibliotekų ir palečių. Jei diagramą kuriate rankomis, šiek tiek pasidomėkite [spalvų teorija](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Nepasikliaukite vien spalvomis. Naudokite tiesiogines etiketes, aiškiai atskiriamas žymeklių formas ar linijų stilius, pakankamą kontrastą ir tekstinę santrauką arba duomenų lentelę. Patarimai užvedus žymeklį turėtų papildyti, o ne pakeisti informaciją, kurią galima matyti ir neužvedus žymeklio.

Spalvų reikšmės skiriasi priklausomai nuo kultūros ir konteksto; raudona ne visada reiškia pavojų, o žalia – sėkmę. Paaiškinkite spalvų reikšmes etiketėmis, o ne tikėkitės, kad skaitytojai jas patys supras.

Pasirinkite turimo kintamojo tipui tinkamą paletę:

| Kintamasis | Paletė | Pavyzdys |
| --- | --- | --- |
| Nerikiuojamos kategorijos | Skirtingos spalvos, nenurodančios eiliškumo | Paukščių rūšys |
| Rikiuojamos skaitinės reikšmės | Nuoseklioji: aiškus perėjimas nuo šviesios prie tamsios spalvos | Gamybos apimtis nuo mažos iki didelės |
| Reikšmės apie reikšmingą vidurio tašką | Dvikryptė: dvi kryptys nuo neutralaus centro | Pokytis žemiau arba aukščiau nulio |

## Diagramų formatavimas, kad jas būtų lengva skaityti

Diagramos nėra prasmingos, jei jų neįmanoma perskaityti. Pasirinkite tokį dydį, kad etiketės būtų įskaitomos. Jei kategorinis kintamasis turi daug ilgų etikečių, pavyzdžiui, valstijų pavadinimų, naudokite horizontalias juostas arba suskaidykite diagramą į mažesnius skydelius.

Pažymėkite ašis, prireikus pateikite legendą ir pridėkite patarimų, kad duomenis būtų lengviau suprasti.

Jei etiketės ilgos, pabandykite jas perkelti į kelias eilutes, o ne pasukti. [Matplotlib 3D įrankių rinkinys](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) gali braižyti trimačius duomenis, tačiau perspektyva gali paslėpti taškus ir iškreipti palyginimus. Jei trečioji dimensija nepadeda atsakyti į jūsų klausimą, geriau rinkitės dvimatį vaizdą arba mažus atskirus skydelius.

![3D diagramos](../../../../translated_images/lt/3d.0cec12bcc60f0ce7.webp)

## Animacija ir 3D diagramos

Animacija gali padėti skaitytojams stebėti pokyčius, bet taip pat gali blaškyti arba apsunkinti palyginimų įsiminimą. Kurdami animuotą diagramą, numatykite pristabdymo valdiklius, atsižvelkite į sumažinto judesio nuostatas ir pateikite statinę santrauką.

Istorinis pavyzdys – „The Guardian“ projektas *„Bussed Out“*, kuriame interaktyvūs žemėlapiai ir diagramos derinami su slenkamuoju straipsniu, siekiant išnagrinėti programas, pagal kurias benamiai perkeliami į kitas Jungtinių Valstijų vietas. Laikykite tai pasakojimo pavyzdžiu, o ne šiuolaikiniu bibliotekos konfigūravimo vadovu.

![pervežimas autobusais](../../../../translated_images/lt/busing.7b9e3b41cd4b981c.webp)

> „Bussed Out: How America Moves its Homeless“ („Autobusais išvežami: kaip Amerika perkelia benamius“), paskelbtas [„The Guardian“](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Vizualizacijas kūrė Nadieh Bremer ir Shirley Wu

Šioje pamokoje nepakanka laiko išsamiai išmokyti naudotis šiomis galingomis vizualizavimo bibliotekomis, tačiau išbandykite D3 Vue.js programėlėje ir naudokite biblioteką, kad knygą „Dangerous Liaisons“ pavaizduotumėte kaip animuotą socialinį tinklą.

> *„Les Liaisons Dangereuses“* (1782), Choderlos de Laclos romanas (1782), yra **epistolinis romanas**: – laiškais papasakota istorija. Tarp veikėjų yra vikontas de Valmontas ir markizė de Merteuil. Atvaizduodami siuntėjus ir gavėjus galite tyrinėti, kas su kuo bendrauja, tačiau nelaikykite grafiko išsamiu istorijos atpasakojimu.

Sukursite žiniatinklio programėlę naudodami [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 ir su Vue suderinamą versiją. Grafiko **mazgas** žymi veikėją, o **briauna**, arba kraštinė žymi laišką. Jėgų simuliacija perkelia mazgus, kad išdėstymas būtų įskaitomas. Vilkdami mazgus keičiate jų padėtį, o ne pradinius susirašinėjimo duomenis. Atstumai yra išdėstymo pasirinkimas, o ne draugystės ar svarbos matas.

Senesnis grafiko komponentas paliktas šiam pratimui, o ne pateikiamas kaip vietinis Vue 3 įgyvendinimas. Naudokite projekte nurodytas priklausomybes, o ne keiskite jas išorinio vadovo versijomis. Animacinis vaizdas nepateikia visavertės prieinamos alternatyvos: pritaikydami jį kitiems, pridėkite siuntėjo ir gavėjo lentelę bei tekstinę santrauką.

![liaisons](../../../../translated_images/lt/liaisons.7b440b28f6d07ea4.webp)

## Projektas: sukurkite tinklo diagramą naudodami D3.js

> Šios pamokos aplanke yra `solution` aplankas, kuriame rasite užbaigtą projektą kaip pavyzdį.

1. Vadovaukitės README.md failo, esančio pradinio aplanko šakniniame kataloge, instrukcijomis. Prieš diegdami projekto priklausomybes įsitikinkite, kad kompiuteryje įdiegti NPM ir Node.js.

2. Atidarykite `starter/src` aplanką. Jame rasite `assets` aplanką su .json failu, kuriame sunumeruoti visi romano laiškai ir pažymėti siuntėjas bei gavėjas.

3. Užbaikite kodą faile `components/Nodes.vue` kad įgalintumėte vizualizaciją. Suraskite metodą, pavadintą `createLinks()` ir pridėkite šį kodą.

Sukurkite atitikmenų lentelę, kurioje kiekvieno veikėjo vardas susiejamas su jo mazgo ID, tada sukurkite po vieną briauną kiekvienam laiškui. Vardai turi tiksliai sutapti: duomenų rinkinyje nuosekliai naudojamas `Cécile Volanges`, įskaitant 1-ąjį laišką (kurio pradiniame šaltinyje buvo rašoma `Cécile de Volanges`). Prieš kurdami briauną patikrinkite abu galinius mazgus; jei vardas neatpažįstamas, niekada nepakeiskite jo nuliniu mazgu ir nenaudokite ankstesnio laiško galinių mazgų.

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

`Map.has` leidžia atskirti neatpažintą vardą nuo galiojančio ID `0`. Pakeitus `this.links` taip pat išvengiama pasikartojančių briaunų, jei grafikas kuriamas iš naujo. Pavyzdiniame sprendime šis algoritmas išskirtas į `src/graph.mjs` kad jį būtų galima išbandyti be naršyklės. Šiame pamokos kataloge paleiskite `node --test tests/graph.test.mjs`: abu duomenų rinkiniai turi pateikti 176 teisingai atpažintas briaunas tarp 15 veikėjų. Pasikartojantys tų pačių veikėjų laiškai lieka atskiromis briaunomis.

Jei norite papildomos informacijos apie JavaScript masyvus ir naršyklės įvykius, peržiūrėkite „Microsoft“ medžiagą [Žiniatinklio kūrimas pradedantiesiems](https://github.com/microsoft/Web-Dev-For-Beginners). Ji papildo vizualizavimo pratimą, bet jo nepakeičia.

Paleiskite `npm run serve` iš pradinio katalogo ir peržiūrėkite grafiką. Prieš aiškindami tinklą, palyginkite kelias jo briaunas su laiškų įrašais.

## 🚀 Iššūkis

Pakeliaukite po internetą ir atraskite klaidinančių vizualizacijų. Kaip autorius apgauna naudotoją ir ar tai daroma tyčia? Pabandykite pataisyti vizualizacijas, kad jos atrodytų taip, kaip turėtų.

## [Testas po pamokos](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Apžvalga ir savarankiškas mokymasis

Štai keli straipsniai apie klaidinančią duomenų vizualizaciją:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Patyrinėkite šias istorinių vertybių ir artefaktų vizualizacijas:

https://handbook.pubpub.org/

Perskaitykite šį straipsnį apie tai, kaip animacija gali pagerinti jūsų vizualizacijas:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Užduotis

[Sukurkite savo vizualizaciją](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->