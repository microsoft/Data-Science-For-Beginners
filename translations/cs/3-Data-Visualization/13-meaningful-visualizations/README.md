# Smysluplné vizualizace

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Smysluplné vizualizace – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

> „Když budete data dostatečně dlouho mučit, přiznají se k čemukoli“ — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Jednou ze základních dovedností datového vědce je schopnost vytvořit smysluplnou vizualizaci dat, která pomůže zodpovědět otázky, jež vás mohou zajímat. Než svá data vizualizujete, musíte se ujistit, že byla vyčištěna a připravena, jak jste to udělali v předchozích lekcích. Poté se můžete rozhodnout, jak data co nejlépe prezentovat.

V této lekci si zopakujete:

1. Jak vybrat správný typ grafu
2. Jak se vyhnout zavádějícím grafům
3. Jak pracovat s barvami
4. Jak upravit grafy tak, aby byly dobře čitelné
5. Kdy animace nebo 3D pomáhají a kdy zakrývají data
6. Jak vytvořit kreativní vizualizaci

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Vyberte správný typ grafu

V předchozích lekcích jste experimentovali s tvorbou nejrůznějších zajímavých vizualizací dat pomocí knihoven Matplotlib a Seaborn. Obecně můžete pomocí této tabulky vybrat [správný typ grafu](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) pro otázku, kterou si kladete:

| Potřebujete:               | Měli byste použít:                 |
| -------------------------- | ------------------------------- |
| Zobrazit vývoj dat v čase | Čárový graf                            |
| Porovnat kategorie         | Sloupcový graf s nulovou základní linií        |
| Porovnat součty a jejich části   | Sloupcový nebo skládaný sloupcový graf                |
| Zobrazit vztahy         | Bodový graf; k porovnání skupin použijte samostatné panely |
| Zobrazit rozložení hodnot         | Histogram, krabicový nebo houslový graf          |
| Zobrazit podíly           | Sloupcový graf; pro několik částí jednoho celku koláčový, prstencový nebo dlaždicový graf |

> ✅ Před vykreslením převeďte číselný text na čísla a zkontrolujte jednotky i chybějící hodnoty. Čáry používejte pouze tehdy, když má spojování pozorování smysl, například u časové posloupnosti; názvy kategorií automaticky netvoří spojitou škálu.

## Vyhněte se klamání

I když datový vědec pečlivě vybírá správný graf pro správná data, existuje mnoho způsobů, jak data zobrazit tak, aby potvrzovala určitý názor, často na úkor samotných dat. Existuje mnoho příkladů zavádějících grafů a infografik!

[![Jak grafy lžou, Alberto Cairo](../../../../translated_images/cs/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Kliknutím na obrázek výše si pustíte konferenční přednášku o zavádějících grafech

Tento graf obrací osu X, aby podle data zobrazil opak skutečnosti:

![špatný graf 1](../../../../translated_images/cs/bad-chart-1.93130f495b748bed.webp)

[Tento graf](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) je ještě zavádějící, protože pohled směřuje doprava a vede k závěru, že počet případů COVID-19 v jednotlivých okresech v průběhu času klesal. Když se však pozorně podíváte na data, zjistíte, že byla přeuspořádána tak, aby vytvořila tento klamavý klesající trend.

![špatný graf 2](../../../../translated_images/cs/bad-chart-2.c20e36dd4e6f617c.webp)

Tento příklad používá barvy a obrácenou svislou osu: vyšší počty úmrtí se zobrazují níže na stránce. Nárůst tak může vypadat jako pokles. Samotné uvedení data přijetí zákona v grafu nedokazuje, že zákon změnu způsobil:

![špatný graf 3](../../../../translated_images/cs/bad-chart-3.6865d0afac4108d7.webp)

Tento podivný graf ukazuje, jak lze manipulovat s podíly, a to až k hilarantnímu výsledku:

![špatný graf 4](../../../../translated_images/cs/bad-chart-4.68cfdf4011b45447.webp)

Falešná **korelace** je zdánlivá statistická souvislost, která nedokazuje smysluplný příčinný vztah. [Falešné korelace](https://tylervigen.com/spurious-correlations) to ilustrují pomocí nesouvisejících časových řad, například míry rozvodovosti a spotřeby margarínu. Skupina na Redditu také shromažďuje [zavádějící nebo matoucí grafy](https://www.reddit.com/r/dataisugly/top/?t=all).

Je důležité vědět, jak snadno mohou zavádějící grafy oklamat naše oči. I když má datový vědec dobré úmysly, nevhodný typ grafu, například koláčový graf s příliš mnoha kategoriemi, může být zavádějící.

## Barvy

Na výše uvedeném grafu o násilí se střelnými zbraněmi na Floridě jste viděli, jak mohou barvy přidat grafům další významovou vrstvu, zejména pokud nejsou vytvořeny pomocí knihoven, jako jsou Matplotlib a Seaborn, které nabízejí různé ověřené barevné knihovny a palety. Pokud graf vytváříte ručně, prostudujte si trochu [teorii barev](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Nespoléhejte se pouze na barvy. Přidejte přímé popisky, dobře rozlišitelné tvary značek nebo styly čar, dostatečný kontrast a textové shrnutí nebo tabulku s daty. Popisky po najetí myší mají informace doplňovat, nikoli nahrazovat ty, které jsou dostupné i bez najetí.

Význam barev se liší podle kultury a kontextu; červená neznamená vždy nebezpečí a zelená úspěch. Vysvětlete význam barev popisky, místo abyste očekávali, že si ho čtenáři domyslí.

Zvolte paletu podle typu proměnné:

| Proměnná | Paleta | Příklad |
| --- | --- | --- |
| Neuspořádané kategorie | Odlišné barvy bez naznačeného pořadí | Druhy ptáků |
| Uspořádané číselné hodnoty | Sekvenční: zřetelný přechod od světlých k tmavým odstínům | Produkce od nízké po vysokou |
| Hodnoty kolem smysluplného středu | Divergentní: dva směry od neutrálního středu | Změna pod nebo nad nulou |

## Úprava grafů pro lepší čitelnost

Grafy nemají smysl, pokud nejsou čitelné. Zvolte velikost, při níž zůstanou popisky dobře čitelné. Pokud má kategoriální proměnná mnoho dlouhých popisků, například názvů států, použijte vodorovné sloupce nebo rozdělte graf do menších panelů.

Označte osy, v případě potřeby přidejte legendu a pro lepší porozumění datům nabídněte popisky po najetí myší.

Jsou-li popisky dlouhé, zkuste je před otočením zalomit na více řádků. [Nástrojová sada Matplotlibu pro 3D grafy](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) dokáže vykreslit trojrozměrná data, ale perspektiva může zakrývat body a zkreslovat srovnání. Pokud třetí rozměr neodpovídá na vaši otázku, upřednostněte dvourozměrné zobrazení nebo malé panely.

![3D grafy](../../../../translated_images/cs/3d.0cec12bcc60f0ce7.webp)

## Animace a 3D zobrazení grafů

Animace může čtenářům pomoci sledovat změnu, ale může také odvádět pozornost nebo ztěžovat zapamatování srovnání. Při návrhu animovaného grafu nabídněte ovládání pozastavení, respektujte nastavení omezení pohybu a poskytněte statické shrnutí.

Historickým příkladem je projekt deníku Guardian *Bussed Out*, který propojuje interaktivní mapy a grafy s článkem, v němž se při posouvání stránky zkoumají programy přesouvající lidi bez domova napříč Spojenými státy. Berte ho jako příklad vyprávění příběhu, nikoli jako aktuální návod k nastavení knihovny.

![převoz](../../../../translated_images/cs/busing.7b9e3b41cd4b981c.webp)

> „Bussed Out: How America Moves its Homeless“ od deníku [Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Vizualizace: Nadieh Bremer a Shirley Wu

Tato lekce neposkytuje dostatek prostoru pro podrobnou výuku těchto výkonných knihoven pro vizualizaci, ale můžete si vyzkoušet D3 v aplikaci Vue.js a pomocí knihovny zobrazit knihu „Nebezpečné známosti“ jako animovanou sociální síť.

> *Nebezpečné známosti* (1782), od Choderlose de Laclose, jsou **román v dopisech**: tedy příběh vyprávěný prostřednictvím dopisů. Mezi jeho postavy patří vikomt de Valmont a markýza de Merteuil. Zobrazení odesílatelů a příjemců vám umožní prozkoumat, kdo s kým komunikuje, aniž byste graf považovali za úplné zachycení příběhu.

Dokončíte webovou aplikaci pomocí knihovny [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 a kompatibilní sestavy Vue. Uzel **node** představuje postavu; spojení **link**, neboli hrana, představuje dopis. Silová simulace rozmístí uzly tak, aby vzniklo přehledné rozložení. Přetažením uzlů změníte jejich polohu, nikoli data o korespondenci. Vzdálenosti jsou dány rozložením, nejde o měřítko přátelství ani důležitosti.

Starší komponenta grafu je v tomto cvičení zachována, ale není prezentována jako nativní implementace pro Vue 3. Použijte závislosti obsažené v projektu, místo abyste je nahrazovali verzemi z externího návodu. Animované zobrazení neposkytuje úplnou přístupnou alternativu: při úpravě pro ostatní přidejte tabulku odesílatelů a příjemců a textové shrnutí.

![liaisons](../../../../translated_images/cs/liaisons.7b440b28f6d07ea4.webp)

## Projekt: Vytvořte graf sítě pomocí D3.js

> Složka této lekce obsahuje `solution` složku s hotovým projektem, kterou můžete použít jako referenci.

1. Postupujte podle pokynů v souboru README.md v kořenové složce startovacího projektu. Před instalací závislostí projektu se ujistěte, že máte na počítači nainstalované NPM a Node.js.

2. Otevřete `starter/src` složku. Najdete v ní `assets` složku obsahující soubor .json se všemi očíslovanými dopisy z románu a označením „to“ a „from“.

3. Doplňte kód v `components/Nodes.vue` a zprovozněte tak vizualizaci. Najděte metodu s názvem `createLinks()` a přidejte následující kód.

Vytvořte mapu, která každé jméno postavy přiřadí ID jejího uzlu, a poté vytvořte jedno spojení pro každý dopis. Jména se musí přesně shodovat: datová sada důsledně používá `Cécile Volanges`, včetně dopisu č. 1 (jehož původní zápis zdroje byl `Cécile de Volanges`). Před vytvořením hrany ověřte oba koncové uzly; pokud jméno není známé, nikdy nepoužívejte uzel nula ani koncové uzly z předchozího dopisu.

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

`Map.has` rozlišuje neznámé jméno od platného ID `0`. Nahrazení `this.links` také zabrání duplicitním hranám při opětovném sestavení grafu. Referenční řešení přesouvá tento algoritmus do `src/graph.mjs` aby jej bylo možné testovat bez prohlížeče. Spusťte tento příkaz z adresáře lekce: `node --test tests/graph.test.mjs`: obě datové sady musí vytvořit 176 správně určených spojení mezi 15 postavami. Opakované dopisy mezi stejnými postavami zůstávají samostatnými hranami.

Volitelné informace o polích JavaScriptu a událostech prohlížeče najdete v materiálu společnosti Microsoft [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). Tento materiál doplňuje vizualizační cvičení, ale nenahrazuje je.

Spusťte `npm run serve` ze startovacího adresáře a prohlédněte si graf. Než začnete síť interpretovat, porovnejte několik spojení se záznamy dopisů.

## 🚀 Výzva

Vydejte se na průzkum internetu a najděte zavádějící vizualizace. Jak autor čtenáře klame a je to záměrné? Zkuste vizualizace opravit, aby vypadaly tak, jak mají.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Opakování a samostudium

Zde je několik článků o zavádějících vizualizacích dat:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Prozkoumejte tyto vizualizace historických památek a artefaktů:

https://handbook.pubpub.org/

Přečtěte si tento článek o tom, jak mohou animace obohatit vaše vizualizace:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Zadání

[Vytvořte vlastní vizualizaci na míru](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->