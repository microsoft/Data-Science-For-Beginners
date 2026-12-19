# Jelentéssel bíró vizualizációk készítése

|![ Sketchnote készítője [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/hu/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Jelentéssel bíró vizualizációk – _Sketchnote készítője [@nitya](https://twitter.com/nitya)_ |

> „Ha elég sokáig kínozzuk az adatokat, bármit bevallanak” – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Az adattudósok egyik alapvető készsége, hogy olyan jelentéssel bíró adatvizualizációkat tudjanak létrehozni, amelyek segítenek megválaszolni a felmerülő kérdéseket. Az adatok megjelenítése előtt meg kell győződnöd arról, hogy megtisztítottad és előkészítetted őket, ahogyan a korábbi leckékben is tetted. Ezután eldöntheted, hogyan mutasd be legjobban az adatokat.

Ebben a leckében áttekintjük:

1. Hogyan válaszd ki a megfelelő diagramtípust
2. Hogyan kerüld el a félrevezető diagramokat
3. Hogyan dolgozz a színekkel
4. Hogyan formázd a diagramokat az olvashatóság érdekében
5. Mikor segít az animáció vagy a 3D, és mikor takarja el az adatokat
6. Hogyan készíts kreatív vizualizációt

## [Kvíz az előadás előtt](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Válaszd ki a megfelelő diagramtípust

A korábbi leckékben a ggplot2 és az alap R használatával készítettél diagramokat. Válaszd ki a kérdésedhez [megfelelő diagramtípust](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) az alábbi táblázat segítségével:

| Ezt szeretnéd:               | Ezt használd:                 |
| -------------------------- | ------------------------------- |
| Az időbeli trendek bemutatása | Vonaldiagram                            |
| Kategóriák összehasonlítása         | Oszlopdiagram nulláról induló tengellyel        |
| Összegek és részek összehasonlítása   | Oszlopdiagram, halmozott oszlopdiagram                |
| Kapcsolatok bemutatása         | Szórásdiagram; csoportok összehasonlításához használj facetteket |
| Eloszlások bemutatása         | Hisztogram, dobozdiagram, hegedűdiagram          |
| Arányok bemutatása           | Oszlopdiagram; egy egész néhány részéhez kör-, fánk- vagy waffle diagram |

> ✅ Ábrázolás előtt alakítsd számmá a szövegként tárolt számokat, és ellenőrizd a mértékegységeket, valamint a hiányzó értékeket. Vonalakat csak akkor használj, ha van jelentése a megfigyelések összekötésének, például egy időbeli sorrend esetén; a kategórianevek nem alkotnak automatikusan folytonos skálát.

## Kerüld a félrevezetést

Még ha az adattudós gondosan választja is ki a megfelelő diagramot az adott adatokhoz, sokféleképpen lehet úgy megjeleníteni az adatokat, hogy azok egy állítást támasszanak alá – gyakran maguknak az adatoknak a rovására. Számos példa van félrevezető diagramokra és infografikákra!

[![Alberto Cairo: Hogyan hazudnak a diagramok](../../../../../translated_images/hu/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Kattints a fenti képre a félrevezető diagramokról szóló konferencia-előadásért

Ez a diagram megfordítja az X tengelyt, hogy a dátumok alapján az igazság ellenkezőjét mutassa:

![1. rossz diagram](../../../../../translated_images/hu/bad-chart-1.596bc93425a8ac30.webp)

[Ez a diagram](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) még megtévesztőbb, mert a szem jobbra vándorol, és arra a következtetésre jut, hogy a COVID-esetek száma idővel csökkent a különböző megyékben. Ha azonban alaposan megnézed a dátumokat, kiderül, hogy átrendezték őket, hogy megtévesztő csökkenő tendenciát mutassanak.

![2. rossz diagram](../../../../../translated_images/hu/bad-chart-2.62edf4d2f30f4e51.webp)

Ez a példa színeket és megfordított függőleges tengelyt használ: a magasabb halálozási számok lejjebb jelennek meg az oldalon. Ettől a növekedés csökkenésnek tűnhet. Az, hogy egy törvény mikor lépett hatályba a diagramon, önmagában nem bizonyítja, hogy a törvény okozta a változást:

![3. rossz diagram](../../../../../translated_images/hu/bad-chart-3.e201e2e915a230bc.webp)

Ez a furcsa diagram azt mutatja be, hogyan lehet manipulálni az arányokat – meglehetősen mulatságos eredménnyel:

![4. rossz diagram](../../../../../translated_images/hu/bad-chart-4.8872b2b881ffa96c.webp)

A **hamis korreláció** látszólagos statisztikai összefüggés, amely nem bizonyít érdemi ok-okozati kapcsolatot. [Hamis korrelációk](https://tylervigen.com/spurious-correlations) ezt egymástól független idősorokkal szemlélteti, például a válási arányokkal és a margarin fogyasztásával. Egy Reddit-csoport is gyűjti a [félrevezető vagy zavaros diagramokat](https://www.reddit.com/r/dataisugly/top/?t=all).

Fontos megérteni, milyen könnyen megtévesztheti a szemünket egy félrevezető diagram. Még ha az adattudós jó szándékkal jár is el, egy rossz diagramtípus – például túl sok kategóriát ábrázoló kördiagram – megválasztása félrevezető lehet.

## Színek

A fenti „floridai fegyveres erőszak” diagramon láthattad, hogy a színek további jelentésréteget adhatnak a diagramokhoz, különösen azokhoz, amelyeket nem olyan könyvtárak segítségével készítenek, mint a ggplot2 és a RColorBrewer, amelyek ellenőrzött színkönyvtárakat és palettákat kínálnak. Ha kézzel készítesz diagramot, érdemes egy kicsit tanulmányoznod a [színelméletet](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Ne hagyatkozz kizárólag a színekre. Használj közvetlen feliratokat, jól megkülönböztethető jelölőformákat vagy vonalstílusokat, megfelelő kontrasztot, valamint szöveges összefoglalót vagy adattáblázatot. Az eszköztippek egészítsék ki, ne helyettesítsék az egér fölé húzása nélkül is elérhető információkat.

A színek jelentése kultúránként és kontextusonként változik; a piros nem mindig jelent veszélyt, a zöld pedig nem mindig sikert. Ahelyett, hogy az olvasóktól várnád el a jelentés kikövetkeztetését, magyarázd el címkékkel, mit jelentenek a színek.

Válassz palettát a változó típusának megfelelően:

| Változó | Paletta | Példa |
| --- | --- | --- |
| Rendezetlen kategóriák | Különböző színek, amelyek nem sugallnak sorrendet | Madárfajok |
| Rendezett számértékek | Szekvenciális: egyértelmű világostól sötétig tartó átmenet | Termelés az alacsonytól a magasig |
| Egy jelentéssel bíró középérték körüli értékek | Divergens: két irányú eltérés egy semleges középponttól | Változás nulla alatt vagy felett |

## A diagramok formázása az olvashatóság érdekében

A diagramok nem sokat érnek, ha nem olvashatók. Olyan méretet válassz, amelynél a feliratok jól olvashatók. Ha egy kategorikus változónak sok hosszú címkéje van – például az államok nevei –, használj vízszintes oszlopokat, vagy bontsd a diagramot kisebb panelekre.

Címkézd fel a tengelyeket, szükség esetén adj meg jelmagyarázatot, és az adatok jobb megértése érdekében kínálj eszköztippeket.

Ha a címkék hosszúak, próbáld meg sortöréssel elválasztani őket, mielőtt elforgatnád. Az opcionális [plot3D csomag](https://cran.r-project.org/web/packages/plot3D/index.html) háromdimenziós adatokat is ábrázolhat, de a perspektíva elrejtheti a pontokat és torzíthatja az összehasonlításokat. Inkább kétdimenziós nézetet vagy kisebb paneleket használj, kivéve, ha a harmadik dimenzió választ ad a kérdésedre. Ehhez a leckéhez nem kell telepíteni a plot3D-t.

![3D-s diagramok](../../../../../translated_images/hu/3d.db1734c151eee87d.webp)

## Animációs és 3D-s diagramok megjelenítése

Az animáció segíthet az olvasóknak követni egy változást, de el is terelheti a figyelmet, vagy megnehezítheti az összehasonlítások megjegyzését. Animált diagram készítésekor biztosíts szüneteltetési vezérlőket, tartsd tiszteletben a csökkentett mozgásra vonatkozó beállításokat, és adj statikus összefoglalót is.

Történelmi példa a Guardian *Bussed Out*, című projektje, amely interaktív térképeket és diagramokat kapcsol össze egy görgethető cikkel, hogy bemutassa az Egyesült Államokban a hajléktalanságot megtapasztaló emberek áttelepítésére szolgáló programokat. Ezt történetmesélési példaként kezeld, ne pedig naprakész, könyvtárbeállításokat bemutató útmutatóként.

![áttelepítés](../../../../../translated_images/hu/busing.8157cf1bc89a3f65.webp)

> „Bussed Out: Hogyan mozgatja Amerika a hajléktalanokat” a [Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). A vizualizációkat Nadieh Bremer és Shirley Wu készítette

Bár ez a lecke nem elég átfogó ahhoz, hogy részletesen megtanítsa ezeket a nagy teljesítményű vizualizációs könyvtárakat, próbáld ki a D3-at egy Vue.js-alkalmazásban: egy könyvtár segítségével jelenítsd meg a „Veszedelmes viszonyok” című könyvet animált közösségi hálózatként.

> *Les Liaisons Dangereuses* (1782)Choderlos de Laclos 1782-ben megjelent műve **levélregény**: vagyis levelekben elmesélt történet. Szereplői közé tartozik Valmont vikomtja és Merteuil márkinéja. A feladók és címzettek feltérképezésével felfedezheted, ki kivel levelezik, anélkül, hogy a gráfot a történet teljes ábrázolásának tekintenéd.

Egy webalkalmazást fogsz elkészíteni a következők használatával: [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 és a Vue kompatibilitási buildje. Egy **csomópont** egy szereplőt jelöl; egy **él**, vagy kapcsolat egy levelet jelöl. Az erőszimuláció úgy mozgatja a csomópontokat, hogy az elrendezés jól olvasható legyen. A csomópontok húzással történő mozgatása megváltoztatja a pozíciójukat, de a levelezési adatokat nem. A távolságokat az elrendezés határozza meg; ezek nem a barátság vagy a fontosság mérőszámai.

A régebbi gráfkomponens ehhez a gyakorlathoz maradt meg, nem pedig natív Vue 3-megvalósításként. A külső útmutatók verzióinak behelyettesítése helyett használd a projektben rögzített függőségeket. Az animált nézet nem kínál teljes körű, akadálymentes alternatívát: ha mások számára alakítod át, mellékelj egy feladó–címzett táblázatot és szöveges összefoglalót.

![veszedelmes viszonyok](../../../../../translated_images/hu/liaisons.90ce7360bcf84765.webp)

## Projekt: Hálózatot bemutató diagram készítése D3.js használatával

> Ez az R-es tananyag a JavaScriptes tananyaggal közösen használja a [kezdőcsomagot](../../13-meaningful-visualizations/starter/README.md) és a [megoldást](../../13-meaningful-visualizations/solution/README.md) ; nincsenek külön helyi webalkalmazások.

1. Kövesd a fent hivatkozott, közös kezdőcsomag README-fájljában található utasításokat. A projekt függőségeinek telepítése előtt győződj meg arról, hogy rendelkezel npm-mel és a Node.js egy támogatott verziójával.

2. Nyisd meg `3-Data-Visualization/13-meaningful-visualizations/starter/src`. A mappája `assets` a leveleket tartalmazza sorszámozva, „to” és „from” jelöléssel.

3. Egészítsd ki `createLinks()` a `components/Nodes.vue` lenti megfeleltető táblázat segítségével. A neveknek pontosan egyezniük kell; mindkét adatkészlet következetesen ezt az írásmódot használja `Cécile Volanges` (az eredetileg így írt 1. levelet is beleértve `Cécile de Volanges`).

Készíts megfeleltetést a szereplők nevei és a csomópontazonosítók között, majd hozz létre egy bejegyzést a `links` tömbben minden levélhez. Az ismeretlen neveket utasítsd el, ahelyett hogy csendben rossz szereplőhöz kapcsolnád a levelet:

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

Ellenőrizd a tagságot ezzel: `Map.has`: a csomópontazonosító `0` érvényes, de ismeretlen név esetén hibát kell jelezni, nem pedig az előző levél végpontjait újra felhasználni. Az újraépítéskor cseréld le a tömböt ahelyett, hogy megkettőznéd az éleket. A gráf regressziós parancsát és a 15 csomópontot összekötő, elvárt 176 élt lásd a [közös tananyagban](../../13-meaningful-visualizations/README.md) .

Futtasd a `npm run serve` parancsot a közös kezdőkönyvtárból, majd vizsgáld meg a gráfot. Mielőtt értelmeznéd a hálózatot, vess össze néhány kapcsolatot a levelek adataival.

## 🚀 Kihívás

Böngészd az internetet, és keress félrevezető vizualizációkat. Hogyan vezeti félre a szerző a felhasználót, és vajon szándékosan teszi-e? Próbáld meg kijavítani a vizualizációkat, hogy megmutasd, hogyan kellene kinézniük.

## [Kvíz az előadás után](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Ismétlés és önálló tanulás

Íme néhány cikk a félrevezető adatvizualizációkról:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Fedezd fel ezeket a történelmi tárgyakat és műalkotásokat bemutató vizualizációkat:

https://handbook.pubpub.org/

Olvasd el ezt a cikket arról, hogyan teheti még jobbá az animáció a vizualizációkat:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Feladat

[Készíts saját, egyedi vizualizációt](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->