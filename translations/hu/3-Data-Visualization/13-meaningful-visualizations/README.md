# Értelmes adatvizualizációk készítése

|![ Sketchnote készítette: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Értelmes adatvizualizációk – _Sketchnote készítette: [@nitya](https://twitter.com/nitya)_ |

> „Ha elég sokáig kínozzuk az adatokat, bármit bevallanak.” – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Az adattudósok egyik alapvető készsége, hogy képesek olyan értelmes adatvizualizációt készíteni, amely segít megválaszolni a felmerülő kérdéseket. Az adatok vizualizálása előtt meg kell győződnie arról, hogy megtisztította és előkészítette őket, ahogyan azt a korábbi leckékben tette. Ezután eldöntheti, hogyan mutassa be legjobban az adatokat.

Ebben a leckében áttekinti:

1. a megfelelő diagramtípus kiválasztását
2. a félrevezető diagramok elkerülését
3. a színekkel való munkát
4. a diagramok olvashatóságot szolgáló formázását
5. hogy mikor hasznos az animáció vagy a 3D, és mikor takarja el az adatokat
6. egy kreatív vizualizáció elkészítését

## [Lecke előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Válassza ki a megfelelő diagramtípust

A korábbi leckékben a Matplotlib és a Seaborn segítségével különféle érdekes adatvizualizációk elkészítésével kísérletezett. Általában az alábbi táblázat segítségével választhatja ki a [megfelelő diagramtípust](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) az Ön által feltett kérdéshez:

| Ezt szeretné:               | Ezt használja:                 |
| -------------------------- | ------------------------------- |
| Az adatok időbeli alakulásának bemutatása | Vonaldiagram                            |
| Kategóriák összehasonlítása         | Oszlopdiagram, nulla alapvonallal        |
| Összegek és részek összehasonlítása   | Oszlopdiagram, halmozott oszlopdiagram                |
| Kapcsolatok bemutatása         | Pontdiagram; csoportok összehasonlításához használjon kis többszörös ábrákat |
| Eloszlások bemutatása         | Hisztogram, dobozdiagram, hegedűdiagram          |
| Arányok bemutatása           | Oszlopdiagram; egy egész néhány részének bemutatására kördiagram, fánkdiagram vagy gofradiagram |

> ✅ Ábrázolás előtt alakítsa a számokat tartalmazó szöveget számokká, és ellenőrizze a mértékegységeket és a hiányzó értékeket. Csak akkor használjon vonalakat a megfigyelések összekötésére, ha ennek jelentése van, például egy időbeli sorrend esetén; a kategórianevek nem alkotnak automatikusan folytonos skálát.

## Kerülje a félrevezetést

Még ha az adattudós gondosan választja is ki az adatokhoz illő diagramot, számos módja van annak, hogy az adatokat egy állítás bizonyítására alkalmasnak tűnő módon jelenítsük meg, gyakran maguknak az adatoknak a rovására. Sok példa akad félrevezető diagramokra és infografikákra!

[![Hogyan hazudnak a diagramok – Alberto Cairo](../../../../translated_images/hu/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Kattintson a fenti képre, ha meg szeretné nézni a félrevezető diagramokról szóló konferencia-előadást

Ez a diagram megfordítja az X tengelyt, hogy a dátumok alapján az igazság ellentétét mutassa:

![rossz diagram 1](../../../../translated_images/hu/bad-chart-1.93130f495b748bed.webp)

[Ez a diagram](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) még félrevezetőbb, mert a szem jobbra haladva arra a következtetésre jut, hogy a COVID-esetek száma idővel csökkent a különböző megyékben. Ha azonban alaposabban megnézi a dátumokat, kiderül, hogy átrendezték őket, hogy a csökkenő trend látszatát keltsék.

![rossz diagram 2](../../../../translated_images/hu/bad-chart-2.c20e36dd4e6f617c.webp)

Ez a példa színeket és fordított függőleges tengelyt használ: a nagyobb halálozási értékek lejjebb jelennek meg az oldalon. Ettől a növekedés csökkenésnek tűnhet. Az, hogy egy törvényt feltüntetnek a diagramon, önmagában nem bizonyítja, hogy a törvény okozott változást:

![rossz diagram 3](../../../../translated_images/hu/bad-chart-3.6865d0afac4108d7.webp)

Ez a furcsa diagram mulatságos hatással szemlélteti, hogyan lehet manipulálni az arányokat:

![rossz diagram 4](../../../../translated_images/hu/bad-chart-4.68cfdf4011b45447.webp)

A **hamis korreláció** látszólagos statisztikai összefüggés, amely nem bizonyít érdemi ok-okozati kapcsolatot. [A hamis korrelációk](https://tylervigen.com/spurious-correlations) ezt egymástól független idősorokkal szemlélteti, például a válási arányokkal és a margarin fogyasztásával. Egy Reddit-csoport is gyűjti a [félrevezető vagy zavaros diagramokat](https://www.reddit.com/r/dataisugly/top/?t=all).

Fontos megérteni, milyen könnyen megtéveszthető a szem a félrevezető diagramokkal. Még ha az adattudós szándéka jó is, egy rossz diagramtípus, például túl sok kategóriát bemutató kördiagram kiválasztása félrevezető lehet.

## Színek

A fenti „Florida gun violence” diagramon láthatta, hogy a színek további jelentésréteget adhatnak a diagramokhoz, különösen azokhoz, amelyek nem a Matplotlibhez és a Seabornhoz hasonló, ellenőrzött színkönyvtárakat és palettákat kínáló könyvtárakkal készülnek. Ha kézzel készít diagramot, érdemes egy kicsit tanulmányoznia a [színelméletet](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Ne hagyatkozzon kizárólag a színekre. Használjon közvetlen feliratokat, jól megkülönböztethető jelölőalakzatokat vagy vonalstílusokat, megfelelő kontrasztot, valamint szöveges összefoglalót vagy adattáblázatot. Az eszköztippek egészítsék ki, ne helyettesítsék a rámutatás nélkül is elérhető információkat.

A színek jelentése kultúránként és helyzetenként változik; a piros nem mindig veszélyt, a zöld pedig nem mindig sikert jelent. A megfeleltetést feliratokkal magyarázza el, ahelyett hogy arra számítana, hogy az olvasók maguktól kitalálják.

Válasszon az adata változótípusának megfelelő palettát:

| Változó | Paletta | Példa |
| --- | --- | --- |
| Sorrend nélküli kategóriák | Eltérő színek, amelyek nem sugallnak sorrendet | Madárfajok |
| Rendezett számértékek | Szekvenciális: egyértelmű világostól sötétig tartó átmenet | Termelés alacsonytól magasig |
| Értékek egy jelentős középérték körül | Kétirányú: két irányban eltérő értékek egy semleges középponttól | Változás nulla alatt vagy fölött |

## A diagramok formázása az olvashatóságért

A diagramok nem értelmezhetők, ha nem olvashatók. Olyan méretet válasszon, amelynél a feliratok jól olvashatók. Ha egy kategorikus változónak sok hosszú felirata van, például az államok nevei, használjon vízszintes oszlopokat, vagy ossza a diagramot kisebb panelekre.

Címkézze meg a tengelyeket, szükség esetén adjon jelmagyarázatot, és az adatok jobb megértéséhez biztosítson eszköztippeket.

Ha hosszúak a feliratok, próbálja meg sortöréssel tagolni őket, mielőtt elforgatná. [A Matplotlib 3D-eszközkészlete](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) képes háromdimenziós adatokat ábrázolni, de a perspektíva elrejthet pontokat és torzíthatja az összehasonlításokat. Inkább kétdimenziós nézetet vagy kisebb paneleket használjon, kivéve, ha a harmadik dimenzió segít megválaszolni a kérdését.

![3D-s diagramok](../../../../translated_images/hu/3d.0cec12bcc60f0ce7.webp)

## Animáció és 3D-s diagramok megjelenítése

Az animáció segíthet az olvasóknak követni egy változást, de el is terelheti a figyelmet, vagy megnehezítheti az összehasonlítások megjegyzését. Animált diagram tervezésekor biztosítson szüneteltetési vezérlőket, vegye figyelembe a csökkentett mozgásra vonatkozó beállításokat, és adjon statikus összefoglalót is.

Történelmi példa a Guardian *Buszoztatás*, című anyaga, amely interaktív térképeket és diagramokat kombinál egy görgethető cikkel, hogy bemutassa az Egyesült Államokban a hajléktalanságot megtapasztaló embereket átköltöztető programokat. Ezt történetmesélési példaként kezelje, ne egy aktuális könyvtárbeállítási útmutatóként.

![buszoztatás](../../../../translated_images/hu/busing.7b9e3b41cd4b981c.webp)

> „Buszoztatás: hogyan költözteti Amerika a hajléktalanokat” – [a Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). A vizualizációkat Nadieh Bremer és Shirley Wu készítette

Ez a lecke nem ad elég teret ahhoz, hogy részletesen bemutassa ezeket a hatékony vizualizációs könyvtárakat, de próbálja ki a D3-at egy Vue.js-alkalmazásban: egy könyvtár segítségével jelenítse meg animált közösségi hálózatként a „Veszedelmes viszonyok” című könyvet.

> *Veszedelmes viszonyok* (1782)című műve, amelyet Choderlos de Laclos írt, egy **levélregény**: vagyis levelekben elmesélt történet. Szereplői közé tartozik de Valmont vikomt és de Merteuil márkiné. A feladók és címzettek feltérképezésével megvizsgálhatja, ki kivel kommunikál, anélkül hogy a gráfot a történet teljes leírásának tekintené.

Egy webalkalmazást fog elkészíteni a következők használatával: [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), a D3 és a Vue kompatibilitási buildje. Egy **csomópont** egy szereplőt jelöl; egy **kapcsolat**, vagy él egy levelet jelöl. Az erőszimuláció úgy mozgatja a csomópontokat, hogy olvasható elrendezést hozzon létre. A csomópontok húzásával megváltozik a helyzetük, de a levelezés alapjául szolgáló adatok nem. A távolságok az elrendezésből adódnak, nem a barátság vagy a fontosság mérőszámai.

A régebbi gráfkomponenst a feladat miatt tartottuk meg; nem tekintjük natív Vue 3-megvalósításnak. Külső oktatóanyagokból származó verziók helyett a projektben rögzített függőségeket használja. Az animált nézet nem biztosít teljes körű, akadálymentes alternatívát: ha mások számára alakítja át, mellékeljen feladó–címzett táblázatot és szöveges összefoglalót.

![veszedelmes viszonyok](../../../../translated_images/hu/liaisons.7b440b28f6d07ea4.webp)

## Projekt: Készítsen hálózatot bemutató diagramot a D3.js segítségével

> Ez a leckemappa tartalmaz egy `solution` mappát, amelyben megtalálja az elkészült projektet referenciaként.

1. Kövesse a kezdőmappa gyökerében található README.md fájl utasításait. A projekt függőségeinek telepítése előtt győződjön meg róla, hogy az NPM és a Node.js fut a számítógépén.

2. Nyissa meg a `starter/src` mappát. Találni fog benne egy `assets` mappát, amelyben a regény összes levele egy .json fájlban található, megszámozva, „to” és „from” jelöléssel.

3. Egészítse ki a kódot a `components/Nodes.vue` fájlban a vizualizáció engedélyezéséhez. Keresse meg a `createLinks()` nevű metódust, és adja hozzá a következő kódot.

Készítsen leképezést, amely minden szereplő nevét a csomópontazonosítójához rendeli, majd hozzon létre egy kapcsolatot minden levélhez. A neveknek pontosan egyezniük kell: az adatkészlet következetesen ezt használja `Cécile Volanges`, az 1. levélben is (az eredeti helyesírása pedig `Cécile de Volanges`). Él létrehozása előtt ellenőrizze mindkét végpontot; ismeretlen név esetén soha ne helyettesítse azt a nulla csomóponttal, és ne használja újra az előző levél végpontjait.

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

`Map.has` megkülönbözteti az ismeretlen nevet az érvényes azonosítótól `0`. A `this.links` használata az ismétlődő éleket is megakadályozza a gráf újjáépítésekor. A referenciamegoldás ezt az algoritmust a `src/graph.mjs` fájlba helyezi ki, így böngésző nélkül is tesztelhető. Futtassa a következő parancsot ebből a leckekönyvtárból: `node --test tests/graph.test.mjs`: mindkét adatkészletnek 15 szereplő között 176 helyesen azonosított kapcsolatot kell eredményeznie. Ugyanazon szereplők közötti ismétlődő levelek külön élek maradnak.

A JavaScript-tömbökkel és böngészőeseményekkel kapcsolatos kiegészítő háttéranyagért tekintse meg a Microsoft [Kezdőknek szóló webfejlesztés](https://github.com/microsoft/Web-Dev-For-Beginners)című anyagát. Ez kiegészíti, de nem helyettesíti a vizualizációs feladatot.

Futtassa a `npm run serve` parancsot a kezdőkönyvtárból, és vizsgálja meg a gráfot. Értelmezés előtt vesse össze a kapcsolatokat több levél adataival.

## 🚀 Kihívás

Barangoljon az interneten, és keressen félrevezető vizualizációkat. Hogyan vezeti félre a szerző a felhasználót, és szándékos-e ez? Próbálja meg kijavítani a vizualizációkat, hogy helyesen mutassák az adatokat.

## [Lecke utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Ismétlés és önálló tanulás

Íme néhány cikk a félrevezető adatvizualizációkról:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Fedezze fel ezeket a történelmi javakat és műtárgyakat bemutató vizualizációkat:

https://handbook.pubpub.org/

Olvassa el ezt a cikket arról, hogyan teheti hatásosabbá az animáció a vizualizációkat:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Feladat

[Készítse el saját egyéni vizualizációját](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->