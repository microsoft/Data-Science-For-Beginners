# Vizualizácia proporcií

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sk/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Vizualizácia proporcií – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

V tejto lekcii si vizualizujete **proporcie**: počty kategórií vydelené celkovým počtom pozorovaní. Súbor údajov o hubách Agaricus/Lepiota obsahuje 8 124 hypotetických vzoriek s 23 stĺpcami. Počet riadkov nepredstavuje počet jedinečných druhov ani odhad ich početnosti v prírode.

Tieto vzorky slúžia na učenie sa analýzy údajov, nie na rozhodovanie o tom, či je skutočná huba bezpečná na konzumáciu. Porovnáte tri spôsoby zobrazenia častí celku:

- Koláčové grafy 🥧
- Prstencové grafy 🍩
- Mriežkové grafy 🧇

> 💡 Pomocou príkladov v ggplot2 v tejto lekcii preskúmajte súbor údajov o hubách. Úložisko Microsoftu [Charticulator](https://github.com/microsoft/charticulator) je archivované; jeho historické návody nie sú povinnou ani udržiavanou súčasťou výučby.

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Spoznajte svoje huby 🍄

V tomto adresári lekcie spustite R pomocou `ggplot2` a `dplyr` už nainštalovanými; pozrite si [sprievodcu nastavením a overením R](../README.md). Tieto hypotetické vzorky húb slúžia na výučbu analýzy, nie bezpečného určovania ani posudzovania jedlosti. Importujme ich:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Vytlačí sa tabuľka s množstvom zaujímavých údajov na analýzu:


| trieda     | tvar klobúka | povrch klobúka | farba klobúka | otlačenie | zápach    | pripojenie lupeňov | rozostup lupeňov | šírka lupeňov | farba lupeňov | tvar hlúbika | koreň hlúbika | povrch hlúbika nad prstencom | povrch hlúbika pod prstencom | farba hlúbika nad prstencom | farba hlúbika pod prstencom | typ závoja | farba závoja | počet prstencov | typ prstenca | farba výtrusného prachu | populácia | biotop |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Jedovatá | Vypuklý    | Hladký      | Hnedý     | S otlačeniami | Štipľavý | Voľné            | Tesné        | Úzke    | Čierna      | Rozširujúci sa   | Rovnaký      | Hladký                   | Hladký                   | Biela                  | Biela                  | Čiastočný   | Biela      | Jeden         | Závesný   | Čierny             | Rozptýlený  | Mestský   |
| Jedlá    | Vypuklý    | Hladký      | Žltý    | S otlačeniami | Mandľový  | Voľné            | Tesné        | Široké     | Čierna      | Rozširujúci sa   | Kyjakovitý       | Hladký                   | Hladký                   | Biela                  | Biela                  | Čiastočný   | Biela      | Jeden         | Závesný   | Hnedý             | Početné   | Trávy |
| Jedlá    | Zvonovitý      | Hladký      | Biela     | S otlačeniami | Anízový   | Voľné            | Tesné        | Široké     | Hnedá      | Rozširujúci sa   | Kyjakovitý       | Hladký                   | Hladký                   | Biela                  | Biela                  | Čiastočný   | Biela      | Jeden         | Závesný   | Hnedý             | Početné   | Lúky |
| Jedovatá | Vypuklý | Šupinatý | Biela | S otlačeniami | Štipľavý | Voľné | Tesné | Úzke | Hnedé | Rozširujúci sa | Rovnaký | Hladký | Hladký | Biela | Biela | Čiastočný | Biela | Jeden | Závesný | Čierny | Rozptýlený | Mestský |
| Jedlá | Vypuklý | Hladký | Zelený | Bez otlačení | Žiadny | Voľné | Nahustené | Široké | Čierna | Zužujúci sa | Rovnaký | Hladký | Hladký | Biela | Biela | Čiastočný | Biela | Jeden | Pomíňavý | Hnedý | Hojný | Trávy |
| Jedlá | Vypuklý | Šupinatý | Žltý | S otlačeniami | Mandľový | Voľné | Tesné | Široké | Hnedý | Rozširujúci sa | Kyjakovitý | Hladký | Hladký | Biela | Biela | Čiastočný | Biela | Jeden | Závesný | Čierny | Početné | Trávy |
      
Stĺpce opisujú kategórie pomocou textu. Ak chcete vykresliť proporcie, spočítajte riadky v každej kategórii; názvom kategórií nemusíte priraďovať ľubovoľné čísla. `names()` uvádza názvy stĺpcov, nie ich dátové typy. Predvolene `read.csv()` mení spojovníky v názvoch stĺpcov na bodky, preto kód používa `cap.color` namiesto `cap-color`:

```r
names(mushrooms)
```

Výstup je:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Zoskupte riadky podľa stĺpca `class` a potom použite `n()` na spočítanie vzoriek v každej skupine:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Vytlačte nový súhrn `grouped`; pôvodné riadky v `mushrooms` zostávajú k dispozícii:

```r
print(grouped)
```


| trieda | počet |
| --------- | --------- |
| Jedlá | 4208 |
| Jedovatá| 3916 |



Ak pri vytváraní označení kategórií triedy dodržíte poradie uvedené v tejto tabuľke, môžete zostaviť koláčový graf. 

## Koláčový graf!

Koláčový graf **koláčový graf** rozdeľuje kruh na výseky úmerné počtom. Tieto dve triedy tvoria celok s 8 124 vzorkami: 51,8 % jedlých a 48,2 % jedovatých. Tabuľku ponechajte vedľa grafu, aby čitatelia nemuseli odhadovať hodnoty podľa uhlov výsekov.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

A je to — koláčový graf znázorňuje proporcie týchto údajov podľa dvoch tried húb. Je mimoriadne dôležité správne určiť poradie označení, najmä v tomto prípade, preto si overte poradie, v akom sa vytvára pole označení!

![koláčový graf](../../../../../translated_images/sk/pie1-wb.685df063673751f4.webp)

## Prstencové grafy!

O niečo vizuálne zaujímavejší koláčový graf je prstencový graf, teda koláčový graf s otvorom uprostred. Pozrime sa na naše údaje pomocou tejto metódy.

Pozrite sa na rôzne biotopy, v ktorých rastú huby:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Výstup je:

| biotop| počet |
| --------- | --------- |
| Trávy    | 2148 |
| Lístie| 832 |
| Lúky    | 292 |
| Cesty| 1144 |
| Mestské prostredie    | 368 |
| Odpad| 192 |
| Les| 3148 |


Tu zoskupujete údaje podľa biotopu. Uvádza sa ich 7, použite ich teda ako označenia prstencového grafu:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![prstencový graf](../../../../../translated_images/sk/donut-wb.34e6fb275da9d834.webp)

Tento kód používa iba ggplot2: skladpcový stĺpec sa v polárnych súradniciach zmení na prstenec. Označenia pochádzajú z toho istého stĺpca biotopu ako počty.

Pri siedmich kategóriách býva označený vodorovný stĺpcový graf často prehľadnejší na porovnávanie než výseky. Tabuľku počtov podľa biotopu ponechajte pri oboch grafoch, aby boli hodnoty dostupné aj bez spoliehania sa na farby.

Teraz, keď už viete údaje zoskupiť a zobraziť ako koláčový alebo prstencový graf, môžete preskúmať aj iné typy grafov. Vyskúšajte mriežkový graf, ktorý predstavuje iný spôsob skúmania množstva.

## Mriežkové grafy!

Mriežkový graf zobrazuje proporcie ako mriežku štvorcov. Môžeme ho vytvoriť pomocou už načítaného ggplot2 bez inštalovania ďalšieho balíka počas analýzy.

Vyberte časť údajov na zoskupenie:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Mriežkový graf vytvoríte vytvorením označení a následným zoskupením údajov:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

Metóda najväčších zvyškov najprv vytvorí celé dlaždice a zvyšné dlaždice potom pridelí najväčším zlomkovým zvyškom. Všetkých 1 000 dlaždíc spolu predstavuje 100 %; podiel každej kategórie sa od jej presného podielu líši o menej než jednu dlaždicu. Názvy farieb sú priradené ku kategóriám, nie k predpokladanému poradiu zoradenia.

![mriežkový graf](../../../../../translated_images/sk/waffle.aaa75c5337735a6e.webp)

Precvičili ste si tri spôsoby zobrazenia častí celku. Pred výberom skontrolujte, či sa kategórie neprekrývajú a či ich počty dávajú uvedený celkový počet. Presné počty ponechajte k dispozícii a použite stĺpcový graf, keď je dôležitejšie presné porovnávanie než zobrazenie častí celku.

## 🚀 Výzva

Pomocou ggplot2 porovnajte rovnaké počty kategórií v koláčovom a stĺpcovom grafe. Zachovajte rovnaké označenia kategórií a farby a vysvetlite, v ktorom grafe sa ľahšie porovnávajú malé rozdiely.

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Opakovanie a samostatné štúdium

Niekedy nie je jasné, kedy použiť koláčový, prstencový alebo mriežkový graf. Prečítajte si články na túto tému:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Preskúmajte túto zložitú voľbu a vyhľadajte ďalšie informácie.

## Zadanie

[Vyskúšajte si to v Exceli](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->