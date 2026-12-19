# Vizualizácia vzťahov: všetko o mede 🍯

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sk/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Vizualizácia vzťahov – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

Pokračujme v príkladoch zameraných na prírodu a preskúmajme vzťahy medzi produkciou medu, počtom včelstiev, výnosom a cenou pomocou súboru údajov odvodeného od [Ministerstva poľnohospodárstva Spojených štátov](https://www.nass.usda.gov/About_NASS/index.php). Riadky opisujú štáty a roky, nie druhy medu.

Súbor údajov obsahuje 626 pozorovaní typu štát–rok/z rokov 1998–2012. Jeho stĺpce zaznamenávajú počet včelstiev, výnos na včelstvo, celkovú produkciu, zásoby, cenu za libru a hodnotu produkcie. Nie každý štát je zastúpený v každom roku.

Môžete sa pýtať, ako sa produkcia a cena menia v rámci jedného štátu, alebo porovnať výnos na včelstvo medzi štátmi. Toto obdobie sa prekrýva so správami o [syndróme kolapsu včelstiev](https://npic.orst.edu/envir/ccd.html), no tento súbor údajov neobsahuje priame merania tohto syndrómu, chorôb ani zdravia jednotlivých včiel.

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Použite funkcie ggplot2 `geom_point()` a `geom_line()` na preskúmanie [štatistických vzťahov](https://ggplot2.tidyverse.org/). Začnite jednotlivými pozorovaniami a potom výslovne zhrňte hodnoty potrebné pre ročnú čiaru.

## Bodové grafy

Pomocou bodového grafu znázornite, ako sa cena medu menila z roka na rok v jednotlivých štátoch. ggplot2 pomocou funkcií `ggplot` a `geom_point`pohodlne zoskupí údaje podľa štátu a zobrazí body pre kategorizované aj číselné údaje. 

Začnime importom údajov:

Spustite R v adresári tejto lekcie s `ggplot2` už nainštalovaným; pozrite si [príručku na nastavenie a overenie R](../README.md). Týchto 626 pozorovaní pokrýva 44 vykazujúcich štátov v rokoch 1998–2012, pričom pokrytie sa v jednotlivých rokoch líši. Produkcia sa meria v librách, výnos v librách na včelstvo a ceny v nominálnych USD za libru (bez úpravy o infláciu). Tento historický súbor údajov nedokáže určiť príčiny zmien zdravia včiel ani opísať ich súčasný stav.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Všimnite si, že údaje o mede obsahujú niekoľko zaujímavých stĺpcov vrátane roku a ceny za libru. Preskúmajme tieto údaje rozdelené podľa štátov USA:

| štát | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Vytvorte základný bodový graf znázorňujúci vzťah medzi cenou medu za libru a štátom jeho pôvodu v USA. Nastavte `y` os tak, aby bola dostatočne vysoká na zobrazenie všetkých štátov:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![bodový graf 1](../../../../../translated_images/sk/scatter1.86b8900674d88b26.webp)

Teraz namapujte rok na spojitú farebnú škálu, aby ste znázornili, kedy bolo zaznamenané jednotlivé pozorovanie:

> ✅ Zistite viac o percepčne rovnomerných škálach [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), ktoré zostávajú užitočné pri bežných formách poruchy farebného videnia.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![bodový graf 2](../../../../../translated_images/sk/scatter2.4d1cbc693bad20e2.webp)

Nespoliehajte sa iba na farby, ale overte si skutočné hodnoty pre konkrétny štát. Nominálna cena v Arizone je na konci obdobia vyššia než na jeho začiatku, no nerastie každý rok. Tabuľku ponechajte vedľa grafu, aby ste si mohli jednoducho overiť presné hodnoty:

| štát | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


Ďalším spôsobom, ako zakódovať rok, je veľkosť bodu. Väčšie body označujú neskoršie roky, nie vyššie ceny; vodorovná poloha stále znázorňuje cenu. Ponechajte legendu veľkostí, aby bolo možné tieto zakódovania rozlíšiť.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Vidíte, že veľkosť bodov sa postupne zväčšuje.

![bodový graf 3](../../../../../translated_images/sk/scatter3.722d21e6f20b3ea2.webp)

Mohli by zmeny produkcie pomôcť vysvetliť cenové vzorce? Je to otázka na preskúmanie, nie záver. Len z týchto záznamov nemožno oddeliť vplyv ponuky, dopytu, inflácie, zmien vo vykazovaní ani environmentálnych faktorov. Začnite porovnaním ročných súhrnov.

## Čiarové grafy

Otázka: Dochádza k zreteľnému medziročnému rastu ceny medu za libru? Najjednoduchšie to zistíte vytvorením jedného čiarového grafu:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` je neváženým priemerom cien vykazujúcich štátov, nie váženou celoštátnou cenou. `totalprod` a `numcol` sú súčty za vykazujúce štáty; `yieldpercol` je celková produkcia vydelená celkovým počtom včelstiev. `geom_line()` spája tieto výslovne vypočítané ročné súhrny bez vyhladzovania alebo pásma spoľahlivosti. Interval okolo priemerov štátov by nevyjadroval neistotu celoštátneho súčtu.

Priemerná cena v štátoch vo všeobecnosti počas celého obdobia rastie, ale nie každý rok. Napríklad sa zvýši z približne $1.37/za libru v roku 2002 na $1.49/za libru v roku 2003 a potom klesne na $1.28/za libru v roku 2004. V roku 2004 sa zmenil aj počet vykazujúcich štátov: zo 44 na 41.

![čiarový graf 1](../../../../../translated_images/sk/line1.299b576fbb2a59e6.webp)

Zvýšila sa alebo znížila produkcia medu vo vykazujúcich štátoch v rokoch 2002 až 2003? Porovnajte ročné súčty:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![čiarový graf 2](../../../../../translated_images/sk/line2.3b18fcda7176ceba.webp)

Produkcia sa zvýšila zo 171 265 000 lb v roku 2002 na 181 372 000 lb v roku 2003; v oboch rokoch vykazovalo údaje 44 štátov. Počas tohto obdobia vzrástla produkcia aj priemerná cena v štátoch, takže jednoduché vysvetlenie „nižšia produkcia znamená vyššiu cenu“ tento prípad nevystihuje.

Toto porovnanie neurčuje príčinu zmeny ceny. Ďalej preskúmajme pozorovania na úrovni jednotlivých štátov a zistime, ktoré vzorce ročné súčty skrývajú.

## Mriežky panelov

Mriežka **facetov** opakuje ten istý graf v samostatných paneloch pre skupiny pozorovaní (tu jeden rok na panel). Na uľahčenie porovnávania použite rovnaké premenné osí a rovnaké mierky. ggplot2 vykreslí každé pozorovanie za štát/a rok ako bod; nespájajte rôzne štáty čiarou, pretože na tejto osi nemajú prirodzené poradie.

Vytvorte mriežku panelov pomocou `facet_wrap` podľa odporúčania v [dokumentácii ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

V tejto vizualizácii môžete porovnávať výnos na včelstvo a počet včelstiev v jednotlivých rokoch vedľa seba; zalamovanie je nastavené na 3 stĺpce:

![mriežka panelov](../../../../../translated_images/sk/facet.491ad90d61c2a7cc.webp)

Vyhľadajte štáty s nezvyčajne vysokým počtom včelstiev alebo výnosom a zaujímavé body overte v tabuľke. Podobnosť panelov nedokazuje, že sa podmienky nezmenili.

## Grafy s dvoma čiarami

Graf **s čiarami na dvoch osiach** má spoločnú vodorovnú os, ale každej sérii priraďuje samostatnú zvislú mierku. Funkcie R `par()` a `plot()` umožňujú porovnať celkový počet včelstiev s výnosom na včelstvo, ktoré majú rôzne jednotky. Každú čiaru čítajte podľa jej vlastnej označenej osi:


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

![prekryté grafy](../../../../../translated_images/sk/dual-line.fc4665f360a54018.webp)

Dve osi používajú nezávisle zvolené mierky; ich priesečníky neznamenajú rovnaké hodnoty ani príčinnú súvislosť. Skúste namiesto toho použiť samostatné, zvislo zarovnané grafy. Historické obrázky vyššie vznikli ešte pred vytvorením výslovných súčtov a bodových mriežok: vychádzajte z aktuálneho kódu, obdobia 1998–2012 a meniaceho sa pokrytia vykazujúcich štátov, nie zo súčasného zdravotného stavu včiel.

Vpred, včielky!!

🐝❤️

## 🚀 Výzva

V tejto lekcii ste sa dozvedeli viac o ďalších spôsoboch využitia bodových a čiarových grafov vrátane mriežok panelov. Skúste vytvoriť mriežku panelov pomocou iného súboru údajov, možno takého, ktorý ste použili pred týmito lekciami. Všimnite si, ako dlho jej vytvorenie trvá a na čo si treba dať pozor pri rozhodovaní o počte panelov.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Opakovanie a samostatné štúdium

Čiarové grafy môžu byť jednoduché aj pomerne zložité. Prečítajte si niečo v [dokumentácii ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) o rôznych spôsoboch ich vytvárania. Skúste čiarové grafy z tejto lekcie vylepšiť pomocou ďalších postupov uvedených v dokumentácii.

## Zadanie

[Ponorte sa do úľa](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->