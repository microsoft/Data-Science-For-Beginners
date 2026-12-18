# Tvorba smysluplných vizualizací

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/cs/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Smysluplné vizualizace – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

> „Když budete data dostatečně dlouho mučit, přiznají se ke všemu“ — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Jednou ze základních dovedností datového vědce je schopnost vytvářet smysluplné vizualizace dat, které pomáhají odpovídat na otázky, jež vás mohou zajímat. Než data vizualizujete, musíte se ujistit, že jsou vyčištěná a připravená, jak jste to udělali v předchozích lekcích. Poté se můžete rozhodnout, jak data nejlépe prezentovat.

V této lekci si zopakujete:

1. Jak vybrat správný typ grafu
2. Jak se vyhnout zavádějícím grafům
3. Jak pracovat s barvami
4. Jak nastylovat grafy, aby byly čitelné
5. Kdy pomáhá animace nebo 3D a kdy zakrývají data
6. Jak vytvořit kreativní vizualizaci

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Vyberte správný typ grafu

V předchozích lekcích jste pomocí ggplot2 a základního R vytvářeli grafy. Podle této tabulky vyberte [správný typ grafu](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) pro otázku, na kterou hledáte odpověď:

| Potřebujete:               | Použijte:                 |
| -------------------------- | ------------------------------- |
| Znázornit trendy dat v čase | Čárový graf                            |
| Porovnat kategorie         | Sloupcový graf s nulovou základnou        |
| Porovnat celky a jejich části   | Sloupcový nebo skládaný sloupcový graf                |
| Znázornit vztahy         | Bodový graf; k porovnání skupin použijte facety |
| Znázornit rozložení         | Histogram, krabicový graf, houslový graf          |
| Znázornit podíly           | Sloupcový graf; pro několik částí jednoho celku koláčový, prstencový nebo mozaikový graf |

> ✅ Před vykreslením převeďte číselný text na čísla a zkontrolujte jednotky i chybějící hodnoty. Čáry používejte pouze tehdy, když má spojování pozorování smysl, například u časové řady; názvy kategorií automaticky netvoří spojitou škálu.

## Vyhněte se zavádění

I když datový vědec pečlivě vybírá správný graf pro správná data, existuje spousta způsobů, jak data zobrazit tak, aby dokazovala určité tvrzení, často na úkor samotných dat. Existuje mnoho příkladů zavádějících grafů a infografik!

[![Jak grafy lžou od Alberta Caira](../../../../../translated_images/cs/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Kliknutím na obrázek výše si přehrajete konferenční přednášku o zavádějících grafech

Tento graf obrací osu X, aby podle data zobrazil opak pravdy:

![špatný graf 1](../../../../../translated_images/cs/bad-chart-1.596bc93425a8ac30.webp)

[Tento graf](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) je ještě zavádějící, protože oko táhne doprava a vybízí k závěru, že počet případů COVID-19 v jednotlivých okresech postupem času klesal. Když se ale na data podíváte pozorně, zjistíte, že byla přeuspořádána tak, aby vytvářela tento zavádějící klesající trend.

![špatný graf 2](../../../../../translated_images/cs/bad-chart-2.62edf4d2f30f4e51.webp)

Tento příklad používá barvy a obrácenou svislou osu: vyšší počty úmrtí se objevují níže na stránce. Nárůst tak může vypadat jako pokles. Samotné načasování zákona v grafu nedokazuje, že zákon změnu způsobil:

![špatný graf 3](../../../../../translated_images/cs/bad-chart-3.e201e2e915a230bc.webp)

Tento podivný graf ukazuje, jak lze manipulovat s podíly, a to s groteskním výsledkem:

![špatný graf 4](../../../../../translated_images/cs/bad-chart-4.8872b2b881ffa96c.webp)

Falešná **korelace** je zdánlivá statistická souvislost, která nedokládá smysluplný příčinný vztah. [Falešné korelace](https://tylervigen.com/spurious-correlations) to ukazují na časových řadách nesouvisejících jevů, jako jsou míra rozvodovosti a spotřeba margarínu. Jedna skupina na Redditu také shromažďuje [zavádějící nebo matoucí grafy](https://www.reddit.com/r/dataisugly/top/?t=all).

Je důležité chápat, jak snadno lze oko zavádějícími grafy oklamat. I když má datový vědec dobré úmysly, nevhodně zvolený typ grafu, například koláčový graf s příliš mnoha kategoriemi, může být zavádějící.

## Barvy

Na výše uvedeném grafu o násilí se střelnými zbraněmi na Floridě jste viděli, jak mohou barvy grafům dodat další významovou vrstvu, zejména pokud nejsou vytvořeny pomocí knihoven, jako jsou ggplot2 a RColorBrewer, které obsahují různé prověřené knihovny barev a palety. Pokud vytváříte graf ručně, trochu si prostudujte [teorii barev](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Nespoléhejte pouze na barvy. Přidejte přímé popisky, dobře rozlišitelné tvary značek nebo styly čar, dostatečný kontrast a textové shrnutí či tabulku dat. Popisky po najetí myší mají doplňovat informace dostupné i bez najetí, nikoli je nahrazovat.

Významy barev se liší podle kultury a kontextu; červená neznamená vždy nebezpečí a zelená úspěch. Vysvětlete přiřazení pomocí popisků a neočekávejte, že si ho čtenáři sami odvodí.

Vyberte paletu podle typu proměnné, kterou máte:

| Proměnná | Paleta | Příklad |
| --- | --- | --- |
| Neuspořádané kategorie | Odlišné barvy bez naznačeného pořadí | Druhy ptáků |
| Uspořádané číselné hodnoty | Sekvenční: zřetelný přechod od světlého k tmavému | Produkce od nízké po vysokou |
| Hodnoty kolem významného středu | Divergentní: dva směry od neutrálního středu | Změna pod nebo nad nulou |

## Styling grafů pro lepší čitelnost

Grafy nemají smysl, pokud nejsou čitelné. Zvolte takovou velikost, aby byly popisky dobře čitelné. Pokud má kategorická proměnná mnoho dlouhých popisků, například názvů států, použijte vodorovné sloupce nebo rozdělte graf na menší panely.

Označte osy, v případě potřeby přidejte legendu a nabídněte popisky po najetí myší, které usnadní pochopení dat.

Pokud jsou popisky dlouhé, zkuste je před otočením zalomit. Volitelný balíček [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) umí vykreslovat trojrozměrná data, ale perspektiva může skrývat body a zkreslovat srovnání. Pokud třetí rozměr neodpovídá na vaši otázku, upřednostněte dvourozměrné zobrazení nebo malé panely. Tato lekce nevyžaduje instalaci balíčku plot3D.

![3D grafy](../../../../../translated_images/cs/3d.db1734c151eee87d.webp)

## Animace a trojrozměrné grafy

Animace může čtenářům pomoci sledovat změnu, ale také může odvádět pozornost nebo ztížit zapamatování srovnání. Při navrhování animovaného grafu nabídněte ovládání pozastavení, respektujte nastavení omezení pohybu a poskytněte statické shrnutí.

Historickým příkladem je projekt deníku Guardian *Bussed Out*, který spojuje interaktivní mapy a grafy s článkem, v němž se posouvá stránka, a zkoumá programy, které přesouvají lidi bez domova po celých Spojených státech. Berte jej jako ukázku vyprávění příběhu, nikoli jako aktuální návod k nastavení knihoven.

![přesuny](../../../../../translated_images/cs/busing.8157cf1bc89a3f65.webp)

> „Bussed Out: Jak Amerika přesouvá lidi bez domova“ od [deníku Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Vizualizace vytvořily Nadieh Bremer a Shirley Wu

Tato lekce nemůže podrobně naučit používání těchto výkonných vizualizačních knihoven, ale zkuste si práci s D3 ve webové aplikaci Vue.js a pomocí knihovny zobrazte knihu „Nebezpečné známosti“ jako animovanou sociální síť.

> *Nebezpečné známosti* (1782), od Choderlose de Laclose, jsou **román v dopisech**: tedy příběh vyprávěný prostřednictvím dopisů. Mezi jeho postavy patří vikomt de Valmont a markýza de Merteuil. Zobrazení odesílatelů a příjemců vám umožní prozkoumat, kdo s kým komunikuje, aniž byste graf považovali za úplný obraz příběhu.

Dokončíte webovou aplikaci s použitím knihovny [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 a kompatibilního sestavení Vue. Uz **el** představuje postavu; **spojení**, neboli hrana představuje dopis. Silová simulace přesouvá uzly, aby vytvořila přehledné rozložení. Přetažením uzlů změníte jejich polohu, nikoli podkladová data o korespondenci. Vzdálenosti jsou dány rozvržením, nejde o měřítko přátelství ani důležitosti.

Starší komponenta grafu je v tomto cvičení zachována; není prezentována jako nativní implementace pro Vue 3. Použijte závislosti projektu uložené v repozitáři a nenahrazujte je verzemi z externího návodu. Animované zobrazení neposkytuje úplnou přístupnou alternativu: při úpravě pro ostatní přidejte tabulku odesílatelů a příjemců a textové shrnutí.

![známosti](../../../../../translated_images/cs/liaisons.90ce7360bcf84765.webp)

## Projekt: Vytvořte graf sítě pomocí D3.js

> Tato větev pro R sdílí JavaScriptový [výchozí projekt](../../13-meaningful-visualizations/starter/README.md) i [řešení](../../13-meaningful-visualizations/solution/README.md) s větví pro Python; neexistují žádné samostatné lokální webové aplikace.

1. Postupujte podle pokynů ve sdíleném souboru README výchozího projektu, na který odkazuje text výše. Před instalací závislostí projektu se ujistěte, že máte npm a podporovanou verzi Node.js.

2. Otevřete `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Jeho `assets` složka obsahuje očíslované dopisy s poznámkou „komu“ a „od koho“.

3. Dokončete `createLinks()` v `components/Nodes.vue` pomocí níže uvedeného vyhledávání. Jména se musí přesně shodovat; obě datové sady důsledně používají `Cécile Volanges` (včetně dopisu 1, jehož původní pravopis byl `Cécile de Volanges`).

Vytvořte vyhledávací tabulku, která mapuje jména postav na ID uzlů, a poté vytvořte jednu položku v poli `links` pro každý dopis. Neznámá jména odmítněte, místo abyste dopis bez upozornění přiřadili nesprávné postavě:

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

Ověřte členství pomocí `Map.has`: ID uzlu `0` je platné, ale neznámé jméno musí způsobit chybu, místo aby znovu použilo koncové body předchozího dopisu. Při opětovném sestavení se pole nahradí, nikoli doplní duplicitními hranami. Příkaz pro regresní test grafu a očekávaných 176 spojení mezi 15 uzly najdete ve [sdílené lekci](../../13-meaningful-visualizations/README.md) .

Spusťte `npm run serve` ze sdílené složky výchozího projektu a prohlédněte si graf. Než začnete síť interpretovat, porovnejte několik spojení se záznamy dopisů.

## 🚀 Výzva

Projděte internet a najděte zavádějící vizualizace. Jak autor uživatele klame a je to záměrné? Zkuste vizualizace opravit, aby ukazovaly, jak by měly vypadat.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Opakování a samostudium

Zde je několik článků o zavádějící vizualizaci dat:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Prozkoumejte tyto vizualizace historických předmětů a artefaktů:

https://handbook.pubpub.org/

Přečtěte si tento článek o tom, jak může animace vylepšit vaše vizualizace:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Zadání

[Vytvořte vlastní vizualizaci](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->