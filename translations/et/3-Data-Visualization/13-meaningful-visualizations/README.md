# Tähenduslike visualiseeringute loomine

|![ Sketšmärkme autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Tähenduslikud visualiseeringud – _Sketšmärkme autor [@nitya](https://twitter.com/nitya)_ |

> „Kui andmeid piisavalt kaua piinata, tunnistavad need üles mida tahes” — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Andmeteadlase üks põhioskusi on oskus luua tähenduslik andmevisualiseering, mis aitab vastata küsimustele, mis sul võivad tekkida. Enne andmete visualiseerimist tuleb veenduda, et need on puhastatud ja ette valmistatud, nagu tegid eelmistes õppetundides. Seejärel saad hakata otsustama, kuidas andmeid kõige paremini esitada.

Selles õppetunnis vaatad üle järgmise:

1. Kuidas valida õiget diagrammitüüpi
2. Kuidas vältida eksitavaid diagramme
3. Kuidas värve kasutada
4. Kuidas kujundada diagramme nii, et neid oleks lihtne lugeda
5. Millal animatsioon või 3D aitab ja millal varjab andmeid
6. Kuidas luua loominguline visualiseering

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Vali õige diagrammitüüp

Eelmistes õppetundides katsetasid Matplotlibi ja Seaborniga igasuguste huvitavate andmevisualiseeringute loomist. Üldiselt saad valida [sobiva diagrammitüübi](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) esitatud küsimuse jaoks selle tabeli abil:

| Sinu eesmärk:               | Kasuta:                 |
| -------------------------- | ------------------------------- |
| Näita andmete muutumist ajas | Joondiagramm                            |
| Võrdle kategooriaid         | Tulpdiagramm nullist algava teljega        |
| Võrdle koguseid ja nende osi   | Tulpdiagramm, virntulpdiagramm                |
| Näita seoseid         | Hajuvusdiagramm; kasuta rühmade võrdlemiseks tahke |
| Näita jaotusi         | Histogramm, karpdiagramm, viiuldiagramm          |
| Näita osakaale           | Tulpdiagramm; ühe terviku mõne osa jaoks sektordiagramm, rõngasdiagramm või vahvlidiagramm |

> ✅ Teisenda arvulist teksti sisaldavad väärtused enne joonistamist arvudeks ning kontrolli ühikuid ja puuduvaid väärtusi. Kasuta joont ainult siis, kui vaatluste ühendamisel on tähendus, näiteks ajajadas; kategooriate nimed ei moodusta automaatselt pidevat skaalat.

## Väldi eksitamist

Isegi kui andmeteadlane valib hoolikalt õigete andmete jaoks õige diagrammi, on andmete esitamiseks palju võimalusi, mis aitavad mõnd seisukohta tõestada, sageli andmete enda arvelt. Eksitavate diagrammide ja infograafikute näiteid leidub rohkesti!

[![„Kuidas diagrammid valetavad”, autor Alberto Cairo](../../../../translated_images/et/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klõpsa ülaloleval pildil, et vaadata eksitavaid diagramme käsitlevat konverentsiettekannet

See diagramm pöörab X-telje ümber, et näidata kuupäevade alusel tõe vastandit:

![halb diagramm 1](../../../../translated_images/et/bad-chart-1.93130f495b748bed.webp)

[See diagramm](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) on veelgi eksitavam, sest pilk liigub paremale ja paneb järeldama, et COVID-i juhtumite arv on maakondades aja jooksul vähenenud. Kuupäevi lähemalt vaadates selgub aga, et need on eksitava langustrendi tekitamiseks ümber järjestatud.

![halb diagramm 2](../../../../translated_images/et/bad-chart-2.c20e36dd4e6f617c.webp)

Selles näites kasutatakse värve ja ümberpööratud vertikaaltelge: suuremad surmajuhtumite arvud paiknevad leheküljel madalamal. Nii võib kasv näida kahanemisena. Seaduse märkimine diagrammil ei tõesta iseenesest, et seadus muutuse põhjustas:

![halb diagramm 3](../../../../translated_images/et/bad-chart-3.6865d0afac4108d7.webp)

See kummaline diagramm näitab, kuidas osakaaludega saab manipuleerida, lausa koomilisel moel:

![halb diagramm 4](../../../../translated_images/et/bad-chart-4.68cfdf4011b45447.webp)

Näiline **korrelatsioon** on statistiline seos, mis ei tõesta tähenduslikku põhjuslikku seost. [Näilised korrelatsioonid](https://tylervigen.com/spurious-correlations) illustreerib seda omavahel seostamatute aegridade abil, näiteks lahutuste arvu ja margariini tarbimisega. Redditi rühm kogub samuti [eksitavaid või segadust tekitavaid diagramme](https://www.reddit.com/r/dataisugly/top/?t=all).

Oluline on mõista, kui kergesti võivad eksitavad diagrammid pilku petta. Isegi kui andmeteadlase kavatsused on head, võib sobimatu diagrammitüübi valik, näiteks liiga paljude kategooriatega sektordiagramm, olla eksitav.

## Värv

Eespool toodud „Florida relvavägivalla” diagrammist nägid, kuidas värv võib diagrammidele lisatähenduse anda, eriti juhul, kui neid ei looda selliste teekidega nagu Matplotlib ja Seaborn, millega on kaasas mitmesugused kontrollitud värviteegid ja -paletid. Kui koostad diagrammi käsitsi, uuri veidi [värviteooriat](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Ära tugine ainult värvile. Lisa selged sildid, eristatavad markerikujud või joone stiilid, piisav kontrast ning tekstiline kokkuvõte või andmetabel. Tööriistavihjed peaksid teavet täiendama, mitte asendama seda, mis on nähtav ka hiirega hõljutamata.

Värvide tähendused on kultuuriti ja kontekstiti erinevad; punane ei tähenda alati ohtu ega roheline edu. Selgita tähendusi siltidega, selle asemel et eeldada, et lugejad oskavad neid ise järeldada.

Vali palett vastavalt muutuja tüübile:

| Muutuja | Palett | Näide |
| --- | --- | --- |
| Järjestamata kategooriad | Eristuvad värvid, mis ei viita järjestusele | Linnuliigid |
| Järjestatud arvväärtused | Järjestikpalett: selge heledast tumedani üleminek | Tootmismaht väikesest suureni |
| Väärtused tähendusliku keskpunkti ümber | Lahkneva palett: kaks suunda neutraalsest keskpunktist eemale | Muutus alla või üle nulli |

## Diagrammide kujundamine loetavuse huvides

Diagrammid pole tähenduslikud, kui neid pole võimalik lugeda. Vali suurus, mille puhul sildid on loetavad. Kui kategoorilisel muutujal on palju pikki silte, näiteks osariikide nimed, kasuta horisontaalseid tulpasid või jaga diagramm väiksemateks paneelideks.

Lisa telgedele sildid, vajaduse korral legend ning andmete paremaks mõistmiseks tööriistavihjed.

Kui sildid on pikad, proovi need enne pööramist mitmele reale murda. [Matplotlibi 3D-tööriistakomplekt](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) saab kujutada kolmemõõtmelisi andmeid, kuid perspektiiv võib punkte varjata ja võrdlusi moonutada. Eelista kahemõõtmelist vaadet või väikseid paneele, välja arvatud juhul, kui kolmas mõõde aitab su küsimusele vastata.

![3D-diagrammid](../../../../translated_images/et/3d.0cec12bcc60f0ce7.webp)

## Animatsioon ja 3D-diagrammid

Animatsioon võib aidata lugejatel üleminekut jälgida, kuid võib ka tähelepanu hajutada või võrdluste meeldejätmise raskemaks muuta. Animatsiooni kavandades paku peatamisnuppe, arvesta vähendatud liikumise eelistusega ning lisa staatiline kokkuvõte.

Ajaloolise näitena võib tuua Guardiani loo *Bussed Out*, mis ühendab interaktiivsed kaardid ja diagrammid keritava artikliga, et uurida programme, mille raames paigutatakse kodutust kogevad inimesed ümber Ameerika Ühendriikides. Käsitle seda jutustamise näitena, mitte praeguse teegi seadistamise juhendina.

![inimeste ümberpaigutamine](../../../../translated_images/et/busing.7b9e3b41cd4b981c.webp)

> „Bussed Out: kuidas Ameerika kodutuid ringi liigutab” väljaandest [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualiseeringud: Nadieh Bremer ja Shirley Wu

Kuigi see õppetund ei võimalda nende võimsate visualiseerimisteekide põhjalikku õpetamist, proovi kasutada D3-e Vue.js-i rakenduses ja teeki, et kuvada animatsioonina sotsiaalvõrgustik raamatust „Ohtlikud suhted”.

> *Les Liaisons Dangereuses* (1782), mille autor on Choderlos de Laclos, on **kirjavahetusromaan**: ehk kirjade kaudu jutustatud lugu. Tegelaste hulka kuuluvad Vicomte de Valmont ja Marquise de Merteuil. Saatjate ja adressaatide kaardistamine võimaldab uurida, kes kellega suhtleb, käsitlemata graafikut loo täieliku ülevaatena.

Valmistad veebirakenduse, kasutades [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3-e ja Vue ühilduvusjärku. Üks **sõlm** tähistab tegelast; üks **serv**, ehk ühendus tähistab kirja. Jõusimulatsioon liigutab sõlmi, et kujundada loetav paigutus. Sõlmede lohistamine muudab nende asukohta, mitte kirjavahetuse lähteandmeid. Vahemaad on paigutusvalikud, mitte sõpruse või tähtsuse mõõdikud.

Vanem graafikukomponent on selles harjutuses alles jäetud, mitte esitatud Vue 3 algupärase teostusena. Kasuta projektis olemasolevaid sõltuvusi, mitte ära asenda neid välise õpetuse versioonidega. Animeeritud vaade ei paku täielikku ligipääsetavat alternatiivi: teiste jaoks kohandades lisa saatja ja adressaadi tabel ning tekstiline kokkuvõte.

![liaisons](../../../../translated_images/et/liaisons.7b440b28f6d07ea4.webp)

## Projekt: loo D3.js-i abil võrgustikku kujutav diagramm

> Selle õppetunni kaustas on `solution` kaust, kust leiad valmis projekti võrdluseks.

1. Järgi starter-kausta juurkaustas oleva faili README.md juhiseid. Enne projekti sõltuvuste installimist veendu, et arvutisse on paigaldatud NPM ja Node.js.

2. Ava `starter/src` kaust. Sealt leiad `assets` kausta, kus on .json-fail romaani kõigi kirjadega, nummerdatult ning „to” ja „from” märkega.

3. Täienda koodi failis `components/Nodes.vue` visualiseeringu käivitamiseks. Otsi meetodit nimega `createLinks()` ja lisa järgmine kood.

Koosta vastendus iga tegelase nime ja tema sõlme ID vahel ning loo iga kirja kohta üks serv. Nimede kirjapilt peab täpselt kattuma: andmestikus kasutatakse järjekindlalt nimekuju `Cécile Volanges`, sealhulgas kirjas 1 (mille lähteandmetes oli kirjapilt `Cécile de Volanges`). Enne serva loomist kontrolli mõlemat otsa; kui nimi pole teada, ära kunagi kasuta sõlme null ega eelmise kirja otspunkte.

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

`Map.has` eristab tundmatu nime kehtivast ID-st `0`. Asendamine meetodiga `this.links` hoiab ära ka topeltservade tekkimise graafi uuesti loomisel. Näidis teostuses on see algoritm eraldatud funktsiooni `src/graph.mjs` nii et seda saab testida ilma brauserita. Käivita sellest õppetunni kataloogist käsk `node --test tests/graph.test.mjs`: mõlemad andmestikud peavad andma 15 tegelase vahel 176 õigesti tuvastatud serva. Samade tegelaste vahel korduvad kirjad jäävad eraldi servadeks.

JavaScripti massiivide ja brauseri sündmuste kohta taustateabe saamiseks vaata Microsofti materjali [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). See täiendab visualiseerimisharjutust, mitte ei asenda seda.

Käivita käsk `npm run serve` starter-kaustast ja uuri graafikut. Võrdle mitut serva kirjeandmetega, enne kui võrgustiku põhjal järeldusi teed.

## 🚀 Väljakutse

Avasta internetis eksitavaid visualiseeringuid. Kuidas autor kasutajat eksitab ja kas see on tahtlik? Proovi visualiseeringud parandada, et need näitaksid andmeid õigesti.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Kordamine ja iseseisev õppimine

Siin on mõned artiklid eksitavate andmevisualiseeringute kohta:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Uuri neid ajalooliste varade ja esemete visualiseeringuid:

https://handbook.pubpub.org/

Loe sellest artiklist, kuidas animatsioon võib visualiseeringuid täiustada:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Ülesanne

[Loo oma kohandatud visualiseering](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->