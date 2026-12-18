# Zmysluplné vizualizácie

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Zmysluplné vizualizácie – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

> „Ak budete údaje dostatočne dlho mučiť, priznajú sa k čomukoľvek“ — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Jednou zo základných zručností dátového vedca je schopnosť vytvoriť zmysluplnú vizualizáciu údajov, ktorá pomôže zodpovedať otázky, ktoré vás zaujímajú. Pred vizualizáciou údajov sa musíte uistiť, že sú vyčistené a pripravené, tak ako ste to urobili v predchádzajúcich lekciách. Potom sa môžete rozhodnúť, ako údaje čo najlepšie prezentovať.

V tejto lekcii si zopakujete:

1. Ako vybrať správny typ grafu
2. Ako sa vyhnúť zavádzajúcim grafom
3. Ako pracovať s farbami
4. Ako upraviť grafy, aby sa dali ľahko čítať
5. Kedy pomáha animácia alebo 3D a kedy zakrývajú údaje
6. Ako vytvoriť kreatívnu vizualizáciu

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Vyberte správny typ grafu

V predchádzajúcich lekciách ste skúšali vytvárať rôzne zaujímavé vizualizácie údajov pomocou knižníc Matplotlib a Seaborn na tvorbu grafov. Vo všeobecnosti môžete podľa tejto tabuľky vybrať [správny typ grafu](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) pre otázku, na ktorú hľadáte odpoveď:

| Potrebujete:               | Mali by ste použiť:                 |
| -------------------------- | ------------------------------- |
| Zobraziť trendy údajov v čase | Čiarový graf                            |
| Porovnať kategórie         | Stĺpcový graf s nulovou základňou        |
| Porovnať súčty a ich časti   | Stĺpcový alebo skladaný stĺpcový graf                |
| Zobraziť vzťahy         | Bodový graf; na porovnanie skupín použite samostatné panely |
| Zobraziť rozdelenia         | Histogram, krabicový graf alebo husľový graf          |
| Zobraziť podiely           | Stĺpcový graf; pri niekoľkých častiach jedného celku koláčový, prstencový alebo vafľový graf |

> ✅ Pred vykreslením preveďte číselné texty na čísla a skontrolujte jednotky a chýbajúce hodnoty. Čiary používajte iba vtedy, keď má spájanie pozorovaní zmysel, napríklad pri časovom rade; názvy kategórií automaticky netvoria spojitú škálu.

## Vyhnite sa zavádzaniu

Aj keď dátový vedec dôsledne vyberie správny graf pre správne údaje, existuje množstvo spôsobov, ako zobraziť údaje tak, aby dokazovali určitý názor, často na úkor samotných údajov. Existuje veľa príkladov zavádzajúcich grafov a infografík!

[![Ako grafy klamú, autor Alberto Cairo](../../../../translated_images/sk/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Kliknutím na obrázok vyššie si pozriete prednášku o zavádzajúcich grafoch

Tento graf obracia os X, aby podľa dátumov zobrazil opak skutočnosti:

![zlý graf 1](../../../../translated_images/sk/bad-chart-1.93130f495b748bed.webp)

[Tento graf](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) je ešte zavádzajúcejší, pretože pohľad smeruje doprava a vedie k záveru, že počet prípadov COVID-19 v jednotlivých okresoch časom klesal. Ak sa však pozriete pozorne na dátumy, zistíte, že boli zoradené tak, aby vytvorili tento zavádzajúci klesajúci trend.

![zlý graf 2](../../../../translated_images/sk/bad-chart-2.c20e36dd4e6f617c.webp)

Tento príklad používa farby a obrátenú zvislú os: vyššie počty úmrtí sa zobrazujú nižšie na stránke. Nárast tak môže vyzerať ako pokles. Samotné uvedenie dátumu prijatia zákona v grafe nedokazuje, že zákon zmenu spôsobil:

![zlý graf 3](../../../../translated_images/sk/bad-chart-3.6865d0afac4108d7.webp)

Tento nezvyčajný graf ukazuje, ako sa dá manipulovať s podielmi, a to až na smiešny výsledok:

![zlý graf 4](../../../../translated_images/sk/bad-chart-4.68cfdf4011b45447.webp)

Falošná **korelácia** je zdanlivá štatistická súvislosť, ktorá nedokazuje zmysluplný príčinný vzťah. [Falošné korelácie](https://tylervigen.com/spurious-correlations) to znázorňujú pomocou nesúvisiacich časových radov, napríklad miery rozvodovosti a spotreby margarínu. Jedna skupina na Reddite zbiera aj [zavádzajúce alebo neprehľadné grafy](https://www.reddit.com/r/dataisugly/top/?t=all).

Je dôležité uvedomiť si, ako ľahko môžu zavádzajúce grafy oklamať zrak. Aj keď má dátový vedec dobré úmysly, nesprávne zvolený typ grafu, napríklad koláčový graf s priveľa kategóriami, môže zavádzať.

## Farby

V grafe „Florida gun violence“ vyššie ste videli, ako môžu farby dodať grafom ďalšiu vrstvu významu, najmä ak neboli vytvorené pomocou knižníc, ako sú Matplotlib a Seaborn, ktoré obsahujú rôzne overené farebné knižnice a palety. Ak vytvárate graf ručne, trochu si naštudujte [teóriu farieb](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Nespoliehajte sa iba na farby. Používajte priame popisky, rozlíšiteľné tvary značiek alebo štýly čiar, dostatočný kontrast a textové zhrnutie alebo tabuľku údajov. Popisy po nabehnutí kurzorom majú informácie dopĺňať, nie nahrádzať tie, ktoré sú dostupné bez nabehnutia kurzorom.

Význam farieb sa líši podľa kultúry a kontextu; červená nemusí vždy znamenať nebezpečenstvo a zelená úspech. Vysvetlite priradenie farieb pomocou popisov a nečakajte, že si ho čitatelia domyslia.

Vyberte paletu podľa typu premennej:

| Premenná | Paleta | Príklad |
| --- | --- | --- |
| Neusporiadané kategórie | Odlišné farby bez naznačeného poradia | Druhy vtákov |
| Usporiadané číselné hodnoty | Postupná: zreteľný prechod od svetlých po tmavé odtiene | Produkcia od nízkej po vysokú |
| Hodnoty okolo významného stredového bodu | Rozbiehavá: dva smery od neutrálneho stredu | Zmena pod nulou alebo nad ňou |

## Úprava grafov pre lepšiu čitateľnosť

Grafy nemajú zmysel, ak sa nedajú čítať. Zvoľte veľkosť, pri ktorej sú popisky dobre čitateľné. Ak má kategoriálna premenná veľa dlhých popiskov, napríklad názvov štátov, použite vodorovné stĺpce alebo rozdeľte graf na menšie panely.

Označte osi, v prípade potreby pridajte legendu a ponúknite popisy po nabehnutí kurzorom, ktoré uľahčia pochopenie údajov.

Ak sú popisky dlhé, skúste ich zalomiť predtým, ako ich otočíte. [3D nástroje knižnice Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) dokážu vykresliť trojrozmerné údaje, no perspektíva môže zakrývať body a skresľovať porovnania. Uprednostnite dvojrozmerné zobrazenie alebo malé panely, pokiaľ tretí rozmer nie je potrebný na zodpovedanie vašej otázky.

![3D grafy](../../../../translated_images/sk/3d.0cec12bcc60f0ce7.webp)

## Zobrazovanie animácií a 3D grafov

Animácia môže čitateľom pomôcť sledovať zmenu, ale môže tiež odvádzať pozornosť alebo sťažovať zapamätanie porovnaní. Pri návrhu animovaného grafu pridajte ovládanie pozastavenia, rešpektujte preferencie obmedzeného pohybu a poskytnite statické zhrnutie.

Historickým príkladom je projekt denníka Guardian s názvom *Bussed Out*, ktorý spája interaktívne mapy a grafy s článkom, po ktorom sa roluje, aby preskúmal programy presídľujúce ľudí bez domova naprieč Spojenými štátmi. Berte ho ako príklad rozprávania príbehu, nie ako aktuálny návod na nastavenie knižnice.

![preprava autobusmi](../../../../translated_images/sk/busing.7b9e3b41cd4b981c.webp)

> „Bussed Out: Ako Amerika presúva ľudí bez domova“ od [denníka Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Vizualizácie vytvorili Nadieh Bremer a Shirley Wu

Táto lekcia neposkytuje dostatok priestoru na podrobnú výučbu týchto výkonných vizualizačných knižníc, no skúste si vyskúšať D3 v aplikácii Vue.js pomocou knižnice, ktorá zobrazí knihu „Dangerous Liaisons“ ako animovanú sociálnu sieť.

> *Les Liaisons Dangereuses* (1782), ktorú napísal Choderlos de Laclos, je **epistolárny román**: — príbeh rozprávaný prostredníctvom listov. Medzi jeho postavy patria vikomt de Valmont a markíza de Merteuil. Zobrazenie odosielateľov a príjemcov vám umožní preskúmať, kto s kým komunikuje, bez toho, aby ste graf považovali za úplný obraz príbehu.

Dokončíte webovú aplikáciu pomocou [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 a kompatibilnej zostavy Vue. Jeden **uzol** predstavuje postavu; **hrana**, alebo spojenie predstavuje list. Silová simulácia presúva uzly tak, aby vytvorila čitateľné rozloženie. Presúvaním uzlov meníte ich polohu, nie základné údaje o korešpondencii. Vzdialenosti sú dané rozložením, nie sú meradlom priateľstva ani dôležitosti.

Starší komponent grafu je v cvičení ponechaný, nepredstavuje však natívnu implementáciu pre Vue 3. Namiesto verzií z externého návodu použite závislosti zahrnuté v projekte. Animované zobrazenie neposkytuje úplnú prístupnú alternatívu: pri úprave pre iných používateľov pridajte tabuľku odosielateľov a príjemcov a textové zhrnutie.

![liaisons](../../../../translated_images/sk/liaisons.7b440b28f6d07ea4.webp)

## Projekt: Vytvorte graf siete pomocou D3.js

> Priečinok tejto lekcie obsahuje `solution` priečinok, v ktorom nájdete hotový projekt ako referenciu.

1. Postupujte podľa pokynov v súbore README.md v koreňovom priečinku štartovacieho projektu. Pred inštaláciou závislostí projektu sa uistite, že máte v počítači spustené NPM a Node.js.

2. Otvorte `starter/src` priečinok. Nájdete v ňom `assets` priečinok so súborom .json, ktorý obsahuje všetky očíslované listy z románu s označením „to“ a „from“.

3. Doplňte kód v `components/Nodes.vue` a povoľte tak vizualizáciu. Nájdite metódu s názvom `createLinks()` a pridajte nasledujúci kód.

Vytvorte mapu mien postáv na ID ich uzlov a potom jeden odkaz pre každý list. Mená sa musia presne zhodovať: súbor údajov dôsledne používa `Cécile Volanges`, a to aj v liste 1 (ktorého zdrojový zápis bol `Cécile de Volanges`). Pred vytvorením hrany skontrolujte oba koncové body; ak meno nie je známe, nikdy nepoužívajte uzol nula ani koncové body predchádzajúceho listu.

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

`Map.has` odlišuje neznáme meno od platného ID `0`. Nahradením `this.links` zároveň predídete duplicitným hranám pri opätovnom vytváraní grafu. Referenčné riešenie vyčleňuje tento algoritmus do `src/graph.mjs` aby sa dal otestovať bez prehliadača. V adresári tejto lekcie spustite `node --test tests/graph.test.mjs`: oba súbory údajov musia vytvoriť 176 správne určených spojení medzi 15 postavami. Opakované listy medzi tými istými postavami zostávajú samostatnými hranami.

Ak si chcete doplniť základy práce s poľami JavaScriptu a udalosťami prehliadača, pozrite si materiál od Microsoftu [Webový vývoj pre začiatočníkov](https://github.com/microsoft/Web-Dev-For-Beginners). Dopĺňa toto cvičenie s vizualizáciou, nenahrádza ho.

Spustite `npm run serve` v štartovacom adresári a prezrite si graf. Pred interpretáciou siete porovnajte niekoľko spojení so záznamami listov.

## 🚀 Výzva

Preskúmajte internet a nájdite zavádzajúce vizualizácie. Ako autor oklame používateľa a je to zámerné? Skúste vizualizácie opraviť tak, aby zobrazovali údaje správne.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Opakovanie a samoštúdium

Tu je niekoľko článkov o zavádzajúcej vizualizácii údajov:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Preskúmajte tieto vizualizácie historických predmetov a artefaktov:

https://handbook.pubpub.org/

Prečítajte si tento článok o tom, ako môže animácia obohatiť vaše vizualizácie:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Zadanie

[Vytvorte si vlastnú vizualizáciu na mieru](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->