# Bevezetés a felhőalapú adattudományba

|![ Vázlatrajz készítője: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Adattudomány a felhőben: Bevezetés – _Vázlatrajz készítője: [@nitya](https://twitter.com/nitya)_ |


Ebben a leckében megismered a felhő alapelveit, majd azt, hogy miért lehet érdekes felhőszolgáltatásokat használnod adattudományi projektjeid futtatásához. Néhány példát is megnézünk felhőben futtatott adattudományi projektekre. 


## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Mi az a felhő?

A felhő vagy felhőalapú számítástechnika az interneten keresztül elérhető infrastruktúrán üzemeltetett, használatalapú díjazású számítástechnikai szolgáltatások széles körének biztosítását jelenti. A szolgáltatások közé tartoznak többek között a tárolási, adatbázis-, hálózati, szoftveres, elemzési és intelligens megoldások. 

A nyilvános, a privát és a hibrid felhőt általában a következőképpen különböztetjük meg: 

* Nyilvános felhő: egy külső felhőszolgáltató tulajdonában és üzemeltetésében áll, amely az interneten keresztül teszi elérhetővé számítási erőforrásait a nyilvánosság számára. 
* Privát felhő: olyan felhőalapú számítástechnikai erőforrásokra utal, amelyeket kizárólag egyetlen vállalat vagy szervezet használ, és amelyek szolgáltatásait, illetve infrastruktúráját privát hálózaton tartják fenn. 
* Hibrid felhő: összekapcsolja a privát felhőt vagy a helyszíni infrastruktúrát a nyilvános felhő szolgáltatásaival, így a szervezetek maguk választhatják meg, hol legyenek az egyes munkaterhelések és adatok.

A felhőalapú számítástechnikai szolgáltatások többsége három kategóriába sorolható: infrastruktúra mint szolgáltatás (IaaS), platform mint szolgáltatás (PaaS) és szoftver mint szolgáltatás (SaaS).

* Infrastruktúra mint szolgáltatás (IaaS): a felhasználók informatikai infrastruktúrát bérelnek, például szervereket és virtuális gépeket (VM-eket), tárhelyet, hálózatokat és operációs rendszereket 
* Platform mint szolgáltatás (PaaS): a felhasználók szoftveralkalmazások fejlesztéséhez, teszteléséhez, üzembe helyezéséhez és kezeléséhez bérelnek környezetet. Nem kell foglalkozniuk a fejlesztéshez szükséges mögöttes infrastruktúra – a szerverek, a tárhely, a hálózat és az adatbázisok – beállításával vagy kezelésével. 
* Szoftver mint szolgáltatás (SaaS): a felhasználók igény szerint, jellemzően előfizetéses alapon férnek hozzá szoftveralkalmazásokhoz az interneten keresztül. Nem kell foglalkozniuk az alkalmazás üzemeltetésével és kezelésével, a mögöttes infrastruktúrával, illetve a karbantartással, például a szoftverfrissítésekkel és a biztonsági javításokkal. 

A legnagyobb felhőszolgáltatók közé tartozik az Amazon Web Services, a Google Cloud Platform és a Microsoft Azure.

A felelősség megoszlik: még akkor is, ha a szolgáltató kezeli a szervereket és a szoftverek
frissítéseit, neked kell gondoskodnod a megfelelő adathozzáférési engedélyekről, a hozzáférés-vezérlésről,
a konfigurációról és az adatmegőrzéssel kapcsolatos döntésekről. A használatalapú díjazás nem jelent költési korlátot.
A tárhelyért és a létrehozott következtetési végpontért akkor is fizetni kellhet, ha éppen nem fut tanítási
feladat.

## Miért válasszuk a felhőt az adattudományhoz? 

A fejlesztők és az informatikai szakemberek számos okból választják a felhő használatát, többek között az alábbiak miatt:

* Innováció: közvetlenül beépítheted az alkalmazásaidba a felhőszolgáltatók által létrehozott innovatív szolgáltatásokat, így bővítheted az alkalmazásaid képességeit.
* Rugalmasság: csak az általad igénybe vett szolgáltatásokért fizetsz, és széles kínálatból választhatsz. Általában használatarányosan fizetsz, és a változó igényeidhez igazíthatod a szolgáltatásokat. 
* Költségkeret: nem kell kezdeti beruházást fordítanod hardver és szoftver beszerzésére, illetve helyszíni adatközpontok létrehozására és működtetésére; csak azért fizetsz, amit használsz. 
* Skálázhatóság: az erőforrásaid a projekt igényeihez igazíthatók. Ez azt jelenti, hogy az alkalmazásaid a külső körülményekhez alkalmazkodva bármikor több vagy kevesebb számítási kapacitást, tárhelyet és sávszélességet használhatnak. 
* Hatékonyság: az üzleti tevékenységedre összpontosíthatsz, és nem kell olyan feladatokra időt fordítanod, amelyeket más is elvégezhet, például az adatközpontok kezelésére. 
* Megbízhatóság: a felhőalapú számítástechnika számos lehetőséget kínál az adatok folyamatos biztonsági mentésére, és katasztrófa-helyreállítási terveket is készíthetsz, hogy vállalkozásod és szolgáltatásaid válsághelyzetben is működjenek.
* Biztonság: olyan irányelvekből, technológiákból és vezérlőeszközökből profitálhatsz, amelyek erősítik a projekted biztonságát. 

 Íme néhány a leggyakoribb okok közül, amelyek miatt az emberek a felhőszolgáltatások használata mellett döntenek. Most, hogy jobban értjük, mi a felhő, és melyek a legfontosabb előnyei, nézzük meg közelebbről az adattudósok és az adatokkal dolgozó fejlesztők feladatait, valamint azt, hogyan segíthet nekik a felhő az előttük álló kihívások leküzdésében: 

* Nagy mennyiségű adat tárolása: ahelyett, hogy nagyméretű szervereket vásárolnál, kezelnél és védenél, közvetlenül a felhőben tárolhatod az adataidat olyan megoldásokkal, mint az Azure Cosmos DB, az Azure SQL Database és az Azure Data Lake Storage.
* Adatintegráció végrehajtása: az adatintegráció az adattudomány fontos része, amely lehetővé teszi, hogy az adatgyűjtéstől eljuss a cselekvésig. A felhőben elérhető adatintegrációs szolgáltatásokkal különböző forrásokból gyűjthetsz, alakíthatsz át és egyesíthetsz adatokat egyetlen adattárházban, például a Data Factory használatával. 
* Adatok feldolgozása: a nagy mennyiségű adat feldolgozásához jelentős számítási kapacitás szükséges, és nem mindenkinek van ehhez elegendően nagy teljesítményű gépe. Ezért választják sokan azt, hogy közvetlenül a felhő hatalmas számítási kapacitását használják megoldásaik futtatására és üzembe helyezésére. 
* Adatelemzési szolgáltatások használata: az olyan felhőszolgáltatások, mint az Azure Synapse Analytics, az Azure Stream Analytics és az Azure Databricks, segítenek az adatokból hasznosítható ismereteket nyerni. 
* Gépi tanulási és adatinformációs szolgáltatások használata: ahelyett, hogy mindent a nulláról kezdenél, igénybe veheted a felhőszolgáltató által kínált gépi tanulási algoritmusokat, például az AzureML szolgáltatást. Emellett olyan kognitív szolgáltatásokat is használhatsz, mint a beszéd szöveggé és a szöveg beszéddé alakítása, a számítógépes látás és mások.

## Tanulási célok és előfeltételek

Az adatéletciklusra építve magyarázd el, mikor hasznos a távoli számítási kapacitás/és tárhely,
hasonlítsd össze a felhőszolgáltatások felelősségi köreit és költségeit, és határozd meg, mikor elegendő a helyi
elemzés. Ez egy olvasmányokra és kutatásra épülő/lecke: nincs szükség fiókra, üzembe helyezésre
vagy fizetős erőforrásokra. A következő két lecke az Azure Machine Learninggel és a hagyományos táblázatos gépi tanulással
foglalkozik.

## Példák felhőalapú adattudományra 

Tegyük kézzelfoghatóbbá mindezt néhány példa áttekintésével. 
 
### Közösségi média hangulatelemzése valós időben

Ez egy korábbi architektúra szemléltető ábrája, nem végrehajtható gyakorlat. A tananyag
felülvizsgálatának időpontjában (2026. december 11-én), az élő X-/Twitter-adatokhoz külön
ellenőrzött API-hozzáférésre, a felhasználási feltételek, az adatvédelem és/a hozzájárulás kérdésének mérlegelésére, valamint díjfizetésre lehet szükség. Az Azure streamelési
erőforrások is költségekkel járhatnak. Ehhez a lecke kutatási
feladatához ne hozz létre ilyen erőforrásokat; a megoldás megvitatásához használj megfelelő licenccel rendelkező statikus mintát.

Kezdjünk egy olyan példával, amelyet gyakran tanulmányoznak azok, akik most ismerkednek a gépi tanulással: a közösségi médiában megjelenő bejegyzések valós idejű hangulatelemzésével. 

Tegyük fel, hogy egy híroldalt üzemeltetsz, és élő adatok segítségével szeretnéd megérteni, milyen tartalmak érdekelhetik az olvasóidat. Ehhez létrehozhatsz egy programot, amely valós időben elemzi a Twitter-bejegyzések hangulatát az olvasóid számára releváns témákban. 

A vizsgált fő mutatók közé tartozik az egyes témákhoz kapcsolódó tweetek száma ((hashtagek)) és a hangulat, amelyet a megadott témákat elemző eszközök segítségével határoznak meg. 

A projekt létrehozásához szükséges lépések a következők: 

* Hozz létre egy eseményközpontot a Twitterről érkező adatfolyam fogadásához 
* Állíts be és indíts el egy Twitter-kliensalkalmazást, amely meghívja a Twitter Streaming API-kat 
* Hozz létre egy Stream Analytics-feladatot 
* Add meg a feladat bemenetét és lekérdezését 
* Hozz létre egy kimeneti célt, és add meg a feladat kimenetét 
* Indítsd el a feladatot 

A teljes folyamat megtekintéséhez nézd meg a [dokumentációt](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Tudományos cikkek elemzése

Nézzünk egy másik példát: ezt a projektet [Dmitry Soshnikov](http://soshnikov.com), a tananyag egyik szerzője készítette. 

Dmitry egy, a COVID-dal kapcsolatos tudományos cikkeket elemző eszközt hozott létre. A projekt áttekintésével megtudhatod, hogyan készíthetsz olyan eszközt, amely tudományos cikkekből nyer ki információkat és ismereteket, segíti a kutatókat, hogy nagy cikkgyűjteményekben hatékonyan eligazodjanak.

Nézzük meg a folyamat egyes lépéseit: 

* Információk kinyerése és előfeldolgozása a következővel: [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* A feldolgozás párhuzamosításához használd az [Azure ML-t](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) a feldolgozás párhuzamosítására
* Információk tárolása és lekérdezése a következővel: [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Készíts interaktív irányítópultot az adatok feltárásához és vizualizálásához a Power BI használatával

A teljes folyamat megtekintéséhez látogass el [Dmitry blogjára](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Amint láthatod, a felhőszolgáltatásokat sokféleképpen felhasználhatjuk adattudományi feladatok elvégzésére. 

## Lábjegyzet

Források:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Előadás utáni kvíz

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Feladat

[Piackutatás](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->