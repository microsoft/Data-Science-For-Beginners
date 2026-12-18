# Tähenduslike visualiseeringute loomine

|![ Visandmärkme autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/et/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Tähenduslikud visualiseeringud – _Visandmärkme autor [@nitya](https://twitter.com/nitya)_ |

> „Kui andmeid piisavalt kaua piinata, tunnistavad need mida tahes” — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Andmeteadlase üks põhioskusi on oskus luua tähenduslik andmete visualiseering, mis aitab vastata küsimustele, mis sul võivad tekkida. Enne andmete visualiseerimist tuleb veenduda, et need on puhastatud ja ette valmistatud, nagu tegid varasemates õppetundides. Seejärel saad hakata otsustama, kuidas andmeid kõige paremini esitada.

Selles õppetunnis vaatad üle järgmise:

1. Kuidas valida sobiv diagrammitüüp
2. Kuidas vältida eksitavaid diagramme
3. Kuidas värvidega töötada
4. Kuidas kujundada diagramme nii, et neid oleks lihtne lugeda
5. Millal animatsioon või 3D aitab ning millal see andmeid varjab
6. Kuidas luua loominguline visualiseering

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Vali sobiv diagrammitüüp

Varasemates õppetundides kasutasid diagrammide loomiseks ggplot2 ja R-i baastööriistu. Vali [sobiv diagrammitüüp](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) esitatava küsimuse jaoks, kasutades seda tabelit:

| Sul on vaja:               | Kasuta:                 |
| -------------------------- | ------------------------------- |
| Näidata andmete muutumist ajas | Joondiagrammi                            |
| Võrrelda kategooriaid         | Nullist algava teljega tulpdiagrammi        |
| Võrrelda kogusummasid ja nende osi   | Tulpdiagrammi või virnastatud tulpdiagrammi                |
| Näidata seoseid         | Punktdiagrammi; kasuta rühmade võrdlemiseks tahke |
| Näidata jaotusi         | Histogrammi, kastdiagrammi või viiuldiagrammi          |
| Näidata osakaale           | Tulpdiagrammi; ühe terviku väheste osade puhul sektordiagrammi, rõngasdiagrammi või vahvlidiagrammi |

> ✅ Teisenda tekstina esitatud arvud enne joonistamist numbriteks ning kontrolli ühikuid ja puuduvaid väärtusi. Kasuta joondiagrammi ainult siis, kui vaatluste ühendamisel on tähendus, näiteks ajajärjestuse puhul; kategooriate nimed ei moodusta automaatselt pidevat skaalat.

## Väldi eksitamist

Isegi kui andmeteadlane valib hoolikalt õigete andmete jaoks sobiva diagrammi, on andmeid võimalik esitada mitmel moel nii, et need toetaksid kindlat väidet, sageli andmete endi arvelt. Eksitavaid diagramme ja infograafikuid on palju näiteid!

[![Alberto Cairo „Kuidas diagrammid valetavad”](../../../../../translated_images/et/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klõpsa ülaloleval pildil, et vaadata eksitavaid diagramme käsitlevat konverentsiettekannet

Selle diagrammi X-telg on pööratud vastupidiseks, et kuupäevade põhjal näidata tõele vastupidist:

![halb diagramm 1](../../../../../translated_images/et/bad-chart-1.596bc93425a8ac30.webp)

[See diagramm](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) on veelgi eksitavam, sest pilk liigub paremale ja järeldab, et COVID-i juhtumite arv on eri maakondades aja jooksul vähenenud. Tegelikult selgub kuupäevi lähemalt uurides, et need on eksitava langustrendi loomiseks ümber järjestatud.

![halb diagramm 2](../../../../../translated_images/et/bad-chart-2.62edf4d2f30f4e51.webp)

Selles näites kasutatakse värve ja ümberpööratud vertikaaltelge: suuremad surmajuhtumite arvud paistavad lehe alaosas. Nii võib tõus näida langusena. Seaduse kehtestamise aeg diagrammil ei tõesta iseenesest, et seadus muutuse põhjustas:

![halb diagramm 3](../../../../../translated_images/et/bad-chart-3.e201e2e915a230bc.webp)

See kummaline diagramm näitab, kuidas osakaaludega saab manipuleerida, lausa naeruväärse tulemuseni:

![halb diagramm 4](../../../../../translated_images/et/bad-chart-4.8872b2b881ffa96c.webp)

Näiline **korrelatsioon** on statistiline seos, mis ei tõesta tähenduslikku põhjuslikku seost. [Näilised korrelatsioonid](https://tylervigen.com/spurious-correlations) illustreerib seda omavahel seostamata aegridadega, näiteks lahutuste arvu ja margariini tarbimisega. Redditi grupp kogub samuti [eksitavaid või segadust tekitavaid diagramme](https://www.reddit.com/r/dataisugly/top/?t=all).

Oluline on mõista, kui kergesti võivad eksitavad diagrammid pilku petta. Isegi heade kavatsustega andmeteadlane võib eksitada, valides sobimatu diagrammitüübi, näiteks esitades liiga palju kategooriaid sektordiagrammil.

## Värvid

Eespool olevast „Florida relvavägivalla” diagrammist nägid, kuidas värv võib anda diagrammidele lisatähenduse, eriti juhul, kui need pole loodud teekidega, nagu ggplot2 ja RColorBrewer, millega on kaasas mitmesugused kontrollitud värviteegid ja paletid. Kui koostad diagrammi käsitsi, uuri veidi [värviteooriat](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Ära toetu ainult värvile. Lisa otse diagrammile sildid, eristatavad markerikujud või joone stiilid, piisav kontrastsus ning tekstiline kokkuvõte või andmetabel. Kohtspikrid peaksid teavet täiendama, mitte asendama teavet, mis on kättesaadav ka hiirega osutamata.

Värvide tähendused erinevad kultuuriti ja kontekstiti; punane ei tähenda alati ohtu ega roheline alati edu. Selgita värvide tähendust siltidega, mitte ära eelda, et lugejad selle ise ära arvavad.

Vali palett vastavalt muutuja tüübile:

| Muutuja | Palett | Näide |
| --- | --- | --- |
| Järjestamata kategooriad | Eristuvad värvid, mis ei viita järjestusele | Linnuliigid |
| Järjestatud arvväärtused | Järjestikpalett: selge üleminek heledast tumedani | Toodang väikesest suureni |
| Väärtused tähendusliku keskpunkti ümber | Lahkneva palett: kaks suunda neutraalsest keskpunktist eemale | Muutus alla või üle nulli |

## Diagrammide kujundamine loetavuse huvides

Diagrammid pole tähenduslikud, kui neid pole võimalik lugeda. Vali suurus, mille puhul sildid jäävad loetavaks. Kui kategoorilisel muutujal on palju pikki silte, näiteks osariikide nimed, kasuta horisontaalseid tulpasid või jaga diagramm väiksemateks paneelideks.

Lisa telgedele sildid, vajaduse korral legend ning andmete paremaks mõistmiseks kohtspikrid.

Kui sildid on pikad, proovi need enne pööramist mitmele reale murda. Valikuline [plot3D pakett](https://cran.r-project.org/web/packages/plot3D/index.html) võimaldab kujutada kolmemõõtmelisi andmeid, kuid perspektiiv võib punkte varjata ja võrdlusi moonutada. Eelista kahemõõtmelist vaadet või väikeseid paneele, välja arvatud juhul, kui kolmas mõõde aitab su küsimusele vastata. Selle õppetunni jaoks pole vaja paketti plot3D installida.

![3D-diagrammid](../../../../../translated_images/et/3d.db1734c151eee87d.webp)

## Animatsioon ja 3D-diagrammid

Animatsioon võib aidata lugejatel muutust jälgida, kuid võib ka tähelepanu hajutada või muuta võrdlused raskemini meeldejäävaks. Animeeritud diagrammi kujundamisel lisa pausimisnupud, arvesta vähendatud liikumise eelistustega ning paku staatilist kokkuvõtet.

Ajaloolise näitena võib tuua Guardiani artikli *Bussed Out*, mis ühendab interaktiivsed kaardid ja diagrammid keritava artikliga, et uurida programme, mille käigus viiakse kodutuid inimesi ümber Ameerika Ühendriikide. Käsitle seda jutustava visualiseerimise näitena, mitte ajakohase teegipaigaldamise juhendina.

![kodutute bussiga ümberpaigutamine](../../../../../translated_images/et/busing.8157cf1bc89a3f65.webp)

> „Bussed Out: Kuidas Ameerika kodutuid ümber paigutab” väljaandest [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualiseeringute autorid: Nadieh Bremer ja Shirley Wu

Kuigi selles õppetunnis pole võimalik neid võimsaid visualiseerimisteeke põhjalikult õpetada, proovi D3 kasutamist Vue.js-i rakenduses, kasutades teeki raamatu „Ohtlikud suhted” animeeritud suhtlusvõrgustikuna kujutamiseks.

> *Les Liaisons Dangereuses* (1782), Choderlos de Laclose’i teos, on **epistolaarromaan**: ehk kirjade kaudu jutustatud lugu. Selle tegelaste hulka kuuluvad vikont de Valmont ja markiis de Merteuil. Saatjate ja saajate kaardistamine võimaldab uurida, kes kellega suhtleb, käsitlemata graafi loo täieliku ülevaatena.

Lood veebirakenduse, kasutades [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 ja Vue ühilduvusjärku. Üks **sõlm** esindab tegelast; üks **link**, ehk serv esindab kirja. Jõusimulatsioon paigutab sõlmed loetavasse paigutusse. Sõlmede lohistamine muudab nende asukohti, mitte kirjavahetuse alusandmeid. Kaugused on paigutuse valikud, mitte sõpruse või tähtsuse mõõdikud.

Vanemat graafikomponenti kasutatakse selles harjutuses, mitte Vue 3 loomuliku teostusena. Kasuta projekti sisse salvestatud sõltuvusi, selle asemel et asendada need välise õpetuse versioonidega. Animeeritud vaade ei paku täielikku ligipääsetavat alternatiivi: teiste jaoks kohandamisel lisa saatja-saaja tabel ja tekstiline kokkuvõte.

![liaisons](../../../../../translated_images/et/liaisons.90ce7360bcf84765.webp)

## Projekt: loo D3.js-i abil võrku kujutav diagramm

> Selle R-i õpperaja puhul kasutatakse JavaScripti õpperajaga samu [stardifaile](../../13-meaningful-visualizations/starter/README.md) ja [lahendust](../../13-meaningful-visualizations/solution/README.md) ; eraldi kohalikke veebirakendusi pole.

1. Järgi ülal lingitud ühise stardiprojekti README-faili juhiseid. Enne projekti sõltuvuste installimist veendu, et sul on npm ja toetatud Node.js-i versioon.

2. Ava `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Selle kaust sisaldab kirju, mis on nummerdatud ning mille juures on märgitud „kellele” ja „kellelt”. `assets` kaust sisaldab kirju, mis on nummerdatud ning mille juures on märgitud „kellele” ja „kellelt”.

3. Täida `createLinks()` failis `components/Nodes.vue` allolevat otsingutabelit kasutades. Nimed peavad täpselt kattuma; mõlemad andmestikud kasutavad järjekindlalt kirjapilti `Cécile Volanges` (sealhulgas kirja 1 puhul, mille algne kirjapilt oli `Cécile de Volanges`).

Koosta tegelaste nimedest sõlmede ID-dele vastendav otsingutabel, seejärel loo massiivi `links` iga kirja jaoks üks kirje. Tundmatud nimed tuleb tagasi lükata, mitte ühendada kirja vaikselt vale tegelasega:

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

Kontrolli kuuluvust, kasutades `Map.has`: sõlme ID `0` on kehtiv, kuid tundmatu nimi peab põhjustama vea, mitte kasutama uuesti eelmise kirja otspunkte. Massiivi uuesti koostamisel asendatakse see, mitte ei dubleerita servi. Graafi regressioonikäsu ja 15 sõlme ning 176 lingi eeldatava arvu kohta vaata [ühist õppetundi](../../13-meaningful-visualizations/README.md) .

Käivita `npm run serve` ühise stardiprojekti kataloogist ja uuri graafi. Võrdle enne võrgustiku tõlgendamist mitut linki kirjetega.

## 🚀 Väljakutse

Avasta internetis ringi vaadates eksitavaid visualiseeringuid. Kuidas autor kasutajat eksitab ja kas see on tahtlik? Proovi visualiseeringuid parandada, et näidata, millised need peaksid olema.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Kordamine ja iseseisev õppimine

Siin on mõned artiklid, mida lugeda eksitava andmete visualiseerimise kohta:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Uuri neid ajalooliste esemete ja artefaktide visualiseeringuid:

https://handbook.pubpub.org/

Loe seda artiklit selle kohta, kuidas animatsioon võib visualiseeringuid täiustada:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Ülesanne

[Loo oma kohandatud visualiseering](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->