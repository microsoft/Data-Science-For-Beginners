# Vizualizace vztahů: vše o medu 🍯

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/cs/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Vizualizace vztahů – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

Pokračujte v příkladech zaměřených na přírodu a prozkoumejte vztahy mezi produkcí medu, počtem včelstev, výnosem a cenou pomocí datové sady odvozené z údajů [Ministerstva zemědělství Spojených států](https://www.nass.usda.gov/About_NASS/index.php). Řádky popisují státy a roky, nikoli odrůdy medu.

Datová sada obsahuje 626 pozorování za vykazující stát/a rok z období 1998–2012. Sloupce zaznamenávají počty včelstev, výnos na včelstvo, celkovou produkci, zásoby, cenu za libru a hodnotu produkce. Ne každý stát je zastoupen v každém roce.

Můžete zkoumat, jak se v rámci jednoho státu mění produkce a cena, nebo porovnávat výnos na včelstvo mezi státy. Toto období se překrývá se zprávami o [syndromu zhroucení včelstev](https://npic.orst.edu/envir/ccd.html), ale tato datová sada neobsahuje přímá měření tohoto syndromu, nemocí ani zdravotního stavu jednotlivých včel.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Použijte v ggplot2 `geom_point()` a `geom_line()` k prozkoumání [statistických vztahů](https://ggplot2.tidyverse.org/). Začněte jednotlivými pozorováními a pak výslovně shrňte hodnoty potřebné pro roční spojnicový graf.

## Bodové grafy

Pomocí bodového grafu znázorněte, jak se cena medu měnila v jednotlivých státech rok po roce. ggplot2 pomocí `ggplot` a `geom_point`pohodlně seskupí data podle států a zobrazí datové body pro kategorická i číselná data. 

Začněme načtením dat:

Spusťte R v adresáři této lekce, kde už je nainstalován `ggplot2` ; viz [průvodce nastavením a ověřením R](../README.md). 626 pozorování pokrývá 44 vykazujících států v letech 1998–2012, přičemž pokrytí se v jednotlivých letech liší. Produkce se měří v librách, výnos v librách na včelstvo a ceny v nominálních USD za libru (bez zohlednění inflace). Tato historická datová sada neumožňuje určit příčiny změn zdravotního stavu včel ani popsat současný stav.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Všimněte si, že data o medu obsahují několik zajímavých sloupců, například rok a cenu za libru. Prozkoumejme tato data seskupená podle států USA:

| stát | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | rok |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Vytvořte základní bodový graf znázorňující vztah mezi cenou medu za libru a státem jeho původu v USA. Nastavte `y` dostatečně vysokou, aby se v ní zobrazily všechny státy:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![bodový graf 1](../../../../../translated_images/cs/scatter1.86b8900674d88b26.webp)

Nyní přiřaďte roku spojitou barevnou škálu, která ukáže, kdy bylo zaznamenáno každé pozorování:

> ✅ Přečtěte si o perceptuálně jednotných škálách [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), které zůstávají dobře použitelné i při běžných formách poruch barvocitu.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![bodový graf 2](../../../../../translated_images/cs/scatter2.4d1cbc693bad20e2.webp)

Ověřte skutečné hodnoty pro daný stát, nespoléhejte se pouze na barvy. Nominální cena v Arizoně je na konci období vyšší než na jeho začátku, ale neroste každý rok. Tabulku ponechte vedle grafu jako přístupný způsob, jak zjistit přesné hodnoty:

| stát | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | rok |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Dalším způsobem, jak zakódovat rok, je velikost bodu. Větší body představují pozdější roky, nikoli vyšší ceny; vodorovná poloha stále znázorňuje cenu. Ponechte legendu velikosti, abyste tyto způsoby znázornění odlišili.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Je vidět, že se velikost bodů postupně zvětšuje.

![bodový graf 3](../../../../../translated_images/cs/scatter3.722d21e6f20b3ea2.webp)

Mohou změny v produkci pomoci vysvětlit cenové vzorce? Je to otázka k prozkoumání, nikoli závěr. Jen z těchto záznamů nelze oddělit vliv nabídky, poptávky, inflace, změn ve vykazování ani vliv prostředí. Začněte porovnáním ročních souhrnů.

## Spojnicové grafy

Otázka: Roste cena medu za libru zřetelně rok od roku? Nejjednodušeji to zjistíte vytvořením jediného spojnicového grafu:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` je nevážený průměr cen vykazujících států, nikoli vážená celostátní cena. `totalprod` a `numcol` jsou součty vykazujících států; `yieldpercol` je celková produkce dělená celkovým počtem včelstev. `geom_line()` spojuje tyto výslovně vypočtené roční souhrny bez vyhlazování nebo pásma spolehlivosti. Interval kolem průměrů států by nevyjadřoval nejistotu ohledně celostátního součtu.

Průměrná cena ve státech za celé období obecně roste, ale ne každý rok. Například stoupne přibližně z $1.37/za libru v roce 2002 na $1.49/za libru v roce 2003 a poté klesne na $1.28/za libru v roce 2004. V roce 2004 se také změnil počet vykazujících států ze 44 na 41.

![spojnicový graf 1](../../../../../translated_images/cs/line1.299b576fbb2a59e6.webp)

Zvýšila se, nebo snížila produkce medu ve vykazujících státech v letech 2002 až 2003? Porovnejte roční součty:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![spojnicový graf 2](../../../../../translated_images/cs/line2.3b18fcda7176ceba.webp)

Produkce vzrostla ze 171 265 000 lb v roce 2002 na 181 372 000 lb v roce 2003; v obou letech vykazovalo údaje 44 států. Během tohoto období vzrostla produkce i průměrná cena ve státech; jednoduché vysvětlení „nižší produkce znamená vyšší cenu“ toto srovnání nevystihuje.

Toto srovnání neodhaluje příčinu změny ceny. Dále si prohlédněte pozorování na úrovni jednotlivých států a zjistěte, jaké vzorce skrývají roční součty.

## Mřížky panelů

Mřížka **panelů** opakuje stejný graf v samostatných panelech pro skupiny pozorování (zde jeden rok na panel). Pro snazší porovnání použijte stejné proměnné os a stejné měřítko. ggplot2 vykreslí každé pozorování stát/–rok jako bod; nespojujte různé státy čarou, protože na této ose nemají přirozené pořadí.

Vytvořte mřížku panelů pomocí `facet_wrap` podle doporučení v [dokumentaci ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

V této vizualizaci můžete vedle sebe porovnat výnos na včelstvo a počet včelstev v jednotlivých letech; zalamování nastavte na 3 sloupce:

![mřížka panelů](../../../../../translated_images/cs/facet.491ad90d61c2a7cc.webp)

Hledejte státy s neobvykle vysokým počtem včelstev nebo výnosem a každý zajímavý bod ověřte v tabulce. Podobně vypadající panely nedokazují, že se podmínky nezměnily.

## Grafy se dvěma spojnicemi

Spojnicový graf **se dvěma osami** sdílí jednu vodorovnou osu, ale každé řadě přiřazuje vlastní svislou osu. Funkce R `par()` a `plot()` umožňují porovnat celkový počet včelstev s výnosem na včelstvo, které mají různé jednotky. Každou spojnici čtěte podle její vlastní popsané osy:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![překrývající se grafy](../../../../../translated_images/cs/dual-line.fc4665f360a54018.webp)

Osy se dvěma měřítky používají nezávisle zvolená měřítka; jejich průsečíky neznamenají stejné hodnoty ani příčinnou souvislost. Zkuste jako alternativu samostatné, svisle zarovnané grafy. Historické obrázky výše předcházejí výslovně uvedeným součtům a bodovým grafům v panelech: vycházejte ze současného kódu, období 1998–2012 a proměnlivého pokrytí vykazujícími státy, nikoli z dnešního zdravotního stavu včel.

Vpřed, včelky!!

🐝❤️

## 🚀 Výzva

V této lekci jste se dozvěděli něco dalšího o využití bodových grafů a mřížek spojnicových grafů, včetně mřížek panelů. Zkuste vytvořit mřížku panelů s jinou datovou sadou, třeba s takovou, kterou jste použili před těmito lekcemi. Všimněte si, jak dlouho její vytvoření trvá, a dobře si rozmyslete, kolik mřížek máte pomocí těchto postupů vykreslit.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Opakování a samostudium

Spojnicové grafy mohou být jednoduché i poměrně složité. Přečtěte si něco v [dokumentaci ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) o různých způsobech jejich vytváření. Zkuste spojnicové grafy vytvořené v této lekci vylepšit dalšími metodami uvedenými v dokumentaci.

## Zadání

[Ponořte se do včelího úlu](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->