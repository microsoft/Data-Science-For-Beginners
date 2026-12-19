# Tvorba zmysluplných vizualizácií

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sk/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Zmysluplné vizualizácie – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

> „Ak budete údaje dostatočne dlho mučiť, priznajú sa k čomukoľvek“ – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Jednou zo základných zručností dátového vedca je schopnosť vytvoriť zmysluplnú vizualizáciu údajov, ktorá pomôže odpovedať na otázky, ktoré vás zaujímajú. Pred vizualizáciou údajov sa musíte uistiť, že sú vyčistené a pripravené, ako ste to urobili v predchádzajúcich lekciách. Potom môžete začať rozhodovať o tom, ako údaje čo najlepšie prezentovať.

V tejto lekcii si zopakujete:

1. Ako vybrať správny typ grafu
2. Ako sa vyhnúť zavádzajúcim grafom
3. Ako pracovať s farbami
4. Ako upraviť grafy tak, aby boli čitateľné
5. Kedy pomáha animácia alebo 3D zobrazenie a kedy zakrýva údaje
6. Ako vytvoriť kreatívnu vizualizáciu

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Vyberte správny typ grafu

V predchádzajúcich lekciách ste pomocou ggplot2 a základného R vytvárali grafy. Pomocou tejto tabuľky vyberte [správny typ grafu](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) pre otázku, na ktorú hľadáte odpoveď:

| Potrebujete:               | Použite:                 |
| -------------------------- | ------------------------------- |
| Zobraziť trendy údajov v čase | Čiarový graf                            |
| Porovnať kategórie         | Stĺpcový graf s nulovou základnou čiarou        |
| Porovnať súčty a ich časti   | Stĺpcový alebo skladaný stĺpcový graf                |
| Zobraziť vzťahy         | Bodový graf; na porovnanie skupín použite facety |
| Zobraziť rozdelenia         | Histogram, krabicový alebo husľový graf          |
| Zobraziť podiely           | Stĺpcový graf; pre niekoľko častí jedného celku koláčový, prstencový alebo vafľový graf |

> ✅ Pred vykreslením preveďte číselné hodnoty uložené ako text na čísla a skontrolujte jednotky a chýbajúce hodnoty. Čiarový graf použite len vtedy, keď má spájanie pozorovaní zmysel, napríklad pri časovom rade; názvy kategórií samy osebe netvoria spojitú škálu.

## Vyhnite sa zavádzaniu

Aj keď dátový vedec starostlivo vyberie správny graf pre správne údaje, existuje veľa spôsobov, ako údaje zobraziť tak, aby podporili určitý názor, často na úkor samotných údajov. Existuje veľa príkladov zavádzajúcich grafov a infografík!

[![Ako grafy klamú, Alberto Cairo](../../../../../translated_images/sk/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Kliknutím na obrázok vyššie si pozriete prednášku o zavádzajúcich grafoch

Tento graf obracia os X, aby podľa dátumov zobrazil opak skutočnosti:

![zlý graf 1](../../../../../translated_images/sk/bad-chart-1.596bc93425a8ac30.webp)

[Tento graf](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) je ešte zavádzajúcejší, pretože oko sa prirodzene posúva doprava a vedie k záveru, že počet prípadov COVID-19 v jednotlivých okresoch časom klesol. Ak sa však pozorne pozriete na dátumy, zistíte, že boli poprehadzované, aby vytvorili tento zavádzajúci klesajúci trend.

![zlý graf 2](../../../../../translated_images/sk/bad-chart-2.62edf4d2f30f4e51.webp)

Tento príklad používa farbu a obrátenú zvislú os: vyššie počty úmrtí sa zobrazujú nižšie na stránke. Nárast tak môže vyzerať ako pokles. Samotné uvedenie času prijatia zákona v grafe nedokazuje, že zákon zmenu spôsobil:

![zlý graf 3](../../../../../translated_images/sk/bad-chart-3.e201e2e915a230bc.webp)

Tento nezvyčajný graf ukazuje, ako možno manipulovať s pomermi, až doslova na smiech:

![zlý graf 4](../../../../../translated_images/sk/bad-chart-4.8872b2b881ffa96c.webp)

Falošná **korelácia** je zdanlivá štatistická súvislosť, ktorá nedokazuje zmysluplný príčinný vzťah. [Falošné korelácie](https://tylervigen.com/spurious-correlations) to ilustrujú nesúvisiacimi časovými radmi, napríklad mierou rozvodovosti a spotrebou margarínu. Skupina na Reddite zhromažďuje aj [zavádzajúce alebo mätúce grafy](https://www.reddit.com/r/dataisugly/top/?t=all).

Je dôležité uvedomiť si, ako ľahko možno oko zavádzať klamlivými grafmi. Aj keď má dátový vedec dobrý úmysel, nesprávny typ grafu, napríklad koláčový graf s priveľa kategóriami, môže zavádzať.

## Farby

Na grafe „Násilie so strelnými zbraňami na Floride“ vyššie ste videli, ako môžu farby dodať grafom ďalšiu vrstvu významu, najmä ak nie sú vytvorené pomocou knižníc, ako sú ggplot2 a RColorBrewer, ktoré obsahujú rôzne overené knižnice farieb a palety. Ak vytvárate graf ručne, venujte chvíľu štúdiu [teórie farieb](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Nespoliehajte sa iba na farby. Používajte priame popisy, rozlíšiteľné tvary značiek alebo štýly čiar, dostatočný kontrast a textové zhrnutie alebo tabuľku údajov. Tipy po umiestnení kurzora majú dopĺňať informácie, nie nahrádzať tie, ktoré sú dostupné bez neho.

Význam farieb sa líši podľa kultúry a kontextu; červená neznamená vždy nebezpečenstvo a zelená úspech. Súvislosť vysvetlite pomocou popisov namiesto toho, aby ste očakávali, že si ju čitatelia domyslia.

Vyberte paletu podľa typu premennej, ktorú máte:

| Premenná | Paleta | Príklad |
| --- | --- | --- |
| Neusporiadané kategórie | Odlišné farby bez naznačeného poradia | Druhy vtákov |
| Usporiadané číselné hodnoty | Sekvenčná: zreteľný prechod od svetlej po tmavú | Produkcia od nízkej po vysokú |
| Hodnoty okolo významného stredového bodu | Divergentná: dva smery od neutrálneho stredu | Zmena pod nulou alebo nad ňou |

## Úprava grafov pre lepšiu čitateľnosť

Grafy nemajú zmysel, ak sa nedajú čítať. Zvoľte veľkosť, pri ktorej zostanú popisy dobre čitateľné. Ak má kategorická premenná veľa dlhých popisov, napríklad názvov štátov, použite vodorovné stĺpce alebo rozdeľte graf na menšie panely.

Označte osi, v prípade potreby pridajte legendu a ponúknite tipy po umiestnení kurzora, ktoré uľahčia pochopenie údajov.

Ak sú popisy dlhé, skúste ich zalomiť ešte pred otočením. Voliteľný balík [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) dokáže vykresliť trojrozmerné údaje, perspektíva však môže zakryť body a skresliť porovnania. Pokiaľ tretí rozmer neodpovedá na vašu otázku, uprednostnite dvojrozmerné zobrazenie alebo menšie panely. V tejto lekcii nie je potrebné inštalovať plot3D.

![3D grafy](../../../../../translated_images/sk/3d.db1734c151eee87d.webp)

## Animácia a 3D grafy

Animácia môže čitateľom pomôcť sledovať zmenu, ale môže tiež odpútavať pozornosť alebo sťažovať zapamätanie porovnaní. Pri návrhu animovaného grafu ponúknite ovládanie pozastavenia, rešpektujte nastavenie obmedzenia pohybu a poskytnite statické zhrnutie.

Historickým príkladom je projekt denníka The Guardian s názvom *Bussed Out*, ktorý spája interaktívne mapy a grafy s článkom, po ktorom sa posúvate, a skúma programy presídľovania ľudí bez domova po celých Spojených štátoch. Berte ho ako príklad rozprávania príbehu, nie ako aktuálny návod na nastavenie knižnice.

![preprava autobusmi](../../../../../translated_images/sk/busing.8157cf1bc89a3f65.webp)

> „Bussed Out: How America Moves its Homeless“ z denníka [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Vizualizácie vytvorili Nadieh Bremer a Shirley Wu

Táto lekcia neumožňuje podrobne predstaviť tieto výkonné knižnice na vizualizáciu, no môžete si vyskúšať D3 vo Vue.js aplikácii a pomocou knižnice zobraziť knihu „Nebezpečné známosti“ ako animovanú sociálnu sieť.

> *Nebezpečné známosti* (1782), ktorých autorom je Choderlos de Laclos, sú **román v listoch**: príbeh rozprávaný prostredníctvom listov. Medzi postavy patria vikomt de Valmont a markíza de Merteuil. Zobrazením odosielateľov a príjemcov môžete skúmať, kto s kým komunikuje, bez toho, aby ste graf považovali za úplný obraz príbehu.

Dokončíte webovú aplikáciu s použitím [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 a kompatibilnej zostavy Vue. Uzol **node** predstavuje postavu; **spojenie**, alebo hrana predstavuje list. Simulácia síl premiestňuje uzly tak, aby vzniklo čitateľné rozloženie. Potiahnutím uzlov zmeníte ich polohu, nie podkladové údaje o korešpondencii. Vzdialenosti sú voľbou rozloženia, nie mierou priateľstva alebo dôležitosti.

Starší grafový komponent je v tomto cvičení ponechaný, nejde však o natívnu implementáciu pre Vue 3. Použite závislosti projektu, ktoré sú súčasťou repozitára, namiesto toho, aby ste ich nahradili verziami z externého návodu. Animované zobrazenie neposkytuje úplnú prístupnú alternatívu: pri úprave pre iných používateľov pridajte tabuľku odosielateľov a príjemcov aj textové zhrnutie.

![vzťahy](../../../../../translated_images/sk/liaisons.90ce7360bcf84765.webp)

## Projekt: Vytvorte graf znázorňujúci sieť pomocou D3.js

> Táto vetva s R využíva rovnaký JavaScriptový [štartovací projekt](../../13-meaningful-visualizations/starter/README.md) aj [riešenie](../../13-meaningful-visualizations/solution/README.md) ako vetva s Pythonom; nejde o samostatné lokálne webové aplikácie.

1. Postupujte podľa pokynov v súbore README spoločného štartovacieho projektu, na ktorý odkazuje text vyššie. Pred inštaláciou závislostí projektu sa uistite, že máte npm a podporovanú verziu Node.js.

2. Otvorte `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Jeho `assets` priečinok obsahuje očíslované listy s anotáciami „komu“ a „od koho“.

3. Doplňte `createLinks()` v `components/Nodes.vue` pomocou nasledujúcej vyhľadávacej tabuľky. Mená sa musia presne zhodovať; obe množiny údajov dôsledne používajú `Cécile Volanges` (vrátane listu 1, ktorého meno bolo pôvodne napísané `Cécile de Volanges`).

Vytvorte vyhľadávaciu tabuľku mien postáv a ID uzlov a potom pridajte do poľa `links` jeden záznam pre každý list. Neznáme mená odmietnite, namiesto toho, aby ste list potichu priradili nesprávnej postave:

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

Členstvo overte pomocou `Map.has`: ID uzla `0` je platné, no neznáme meno musí vyvolať chybu namiesto opätovného použitia koncových bodov predchádzajúceho listu. Pri opätovnom zostavení pole nahraďte namiesto duplikovania hrán. Pozrite si [spoločnú lekciu](../../13-meaningful-visualizations/README.md) s príkazom na regresné testovanie grafu a očakávanými 176 spojeniami medzi 15 uzlami.

Spustite `npm run serve` zo spoločného priečinka štartovacieho projektu a prezrite si graf. Pred interpretáciou siete porovnajte niekoľko spojení so záznamami listov.

## 🚀 Výzva

Preskúmajte internet a nájdite zavádzajúce vizualizácie. Ako autor oklame používateľa a je to zámerné? Skúste vizualizácie opraviť tak, aby ukazovali správny obraz.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Zopakovanie a samoštúdium

Tu je niekoľko článkov o zavádzajúcich vizualizáciách údajov:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Preskúmajte tieto vizualizácie historických majetkov a artefaktov:

https://handbook.pubpub.org/

Prečítajte si tento článok o tom, ako môže animácia vylepšiť vaše vizualizácie:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Zadanie

[Vytvorte si vlastnú vizualizáciu](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->