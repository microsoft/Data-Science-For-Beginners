# Definovanie údajov

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definovanie údajov - _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

Údaje pozostávajú z faktov, pozorovaní a meraní, ktoré sa používajú na skúmanie otázok a podporu informovaných rozhodnutí. Jeden **dátový bod** je jedno pozorovanie alebo hodnota v rámci **súboru údajov**, zbierka súvisiacich údajov. Súbory údajov majú rôzne formáty a štruktúry v závislosti od svojho zdroja a účelu. Napríklad mesačné zárobky môžu byť v tabuľke, zatiaľ čo inteligentné hodinky môžu zaznamenávať merania srdcovej frekvencie v jazyku JavaScript Object Notation (**JSON**), textovom formáte pre pomenované hodnoty a vnorené objekty. Jeden súbor údajov môže obsahovať viacero typov údajov.

Táto lekcia sa zameriava na identifikáciu a klasifikáciu údajov podľa ich charakteristík a zdrojov.

## Ciele učenia a predpoklady

Po úvodných lekciách budete klasifikovať reprezentácie, rozlišovať kvantitatívne údaje od kódov kategórií a vysvetľovať primárne a sekundárne údaje z pohľadu výskumníka. Programovanie nie je potrebné. Precvičujte si zdôvodňovanie klasifikácie namiesto memorovania prípon súborov.

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Ako sa údaje opisujú

### Neupravené údaje

Nespracované údaje sú údaje uchovávané v podobe, v akej boli zhromaždené, ešte pred transformáciami použitými pri analýze. Už môžu mať určitú štruktúru: pôvodný export údajov zo senzora do CSV je stále nespracovanými údajmi. Pred úpravou skontrolujte zdrojový formát, jednotky a chýbajúce hodnoty a zachovajte si pôvodnú kópiu. Pojmy štruktúrované, čiastočne štruktúrované a neštruktúrované opisujú organizáciu údajov, nie to, či už boli analyzované.

### Kvantitatívne údaje

Kvantitatívne údaje sú numerické pozorovania v rámci dátovej sady, ktoré sa typicky dajú analyzovať, merať a používať matematicky. Niektoré príklady kvantitatívnych údajov sú: populácia krajiny, výška osoby alebo štvrťročné zárobky firmy. S dodatočnou analýzou by sa kvantitatívne údaje mohli použiť na objavenie sezónnych trendov indexu kvality ovzdušia (AQI) alebo na odhad pravdepodobnosti dopravnej špičky v typický pracovný deň.

### Kvalitatívne údaje

Kvalitatívne údaje opisujú kategórie alebo vlastnosti, nie množstvá. Kategórie možno objektívne zaznamenať (model auta) alebo subjektívne (názor človeka). Telefónne číslo je identifikátor, nie množstvo: priemerovanie telefónnych čísel nemá užitočný význam. Identifikátory ukladajte ako reťazce, aby sa zachovali úvodné nuly a medzinárodné predvoľby. Časové značky sú časové údaje: rozdiely medzi časovými značkami môžu merať trvanie. Komentáre vo voľnom texte sú kvalitatívnym obsahom, ale nemusia predstavovať pevnú množinu kategórií.

### Štruktúrované údaje

Štruktúrované údaje sa riadia definovanou schémou, zvyčajne v podobe riadkov a stĺpcov. Každý stĺpec má pomenovaný význam a očakávaný typ. Validačné pravidlá pomáhajú zaistiť užitočné hodnoty: pole telefónneho čísla môže vyžadovať medzinárodnú predvoľbu a vhodný počet číslic, pričom sa hodnota ukladá ako text, aby sa zachovali `+` a úvodné nuly. Pravidlo by malo zodpovedať účelu a ľuďom, ktorých sa týka, namiesto predpokladu, že formát je rovnaký vo všetkých krajinách.

Výhodou štruktúrovaných údajov je, že môžu byť organizované tak, aby boli prepojené s inými štruktúrovanými údajmi. Avšak pretože sú navrhnuté byť organizované špecifickým spôsobom, zmeny ich celkovej štruktúry môžu byť náročné na realizáciu. Napríklad pridať stĺpec emailovú adresu do tabuľky zákazníkov, kde tento stĺpec nesmie byť prázdny, znamená, že budete musieť vymyslieť spôsob, ako tieto hodnoty pridať k existujúcim riadkom zákazníkov v dátovej sade.

Príklady štruktúrovaných údajov: tabuľkový procesor s jednotnou tabuľkovou štruktúrou, relačná tabuľka alebo exportované bankové transakcie s pevne stanovenou schémou. Telefónne číslo je hodnota poľa, nie štruktúra súboru údajov; naskenovaný bankový výpis je obrázok, nie tabuľka, kým sa z neho neextrahuje obsah.

### Neštruktúrované údaje

Neštruktúrovaný obsah sa nedá priamo zaradiť do pevnej tabuľky polí. Príkladmi sú text v komentári zákazníka, zvuková nahrávka alebo fotografia. Tieto súbory majú stále technické formáty a pravidlá kódovania; „neštruktúrovaný“ neznamená „bez akejkoľvek štruktúry.“

Ak chcete tento obsah analyzovať ako tabuľku, môžete najprv extrahovať vlastnosti, ako sú počty slov alebo rozmery obrázkov. Pôvodný obsah zachovajte a zdokumentujte, ako ste tieto vlastnosti odvodili. Záznam zo senzora s pomenovanými poľami pre teplotu a tlak má zvyčajne štruktúrovanú alebo čiastočne štruktúrovanú podobu, aj keď niektoré hodnoty chýbajú alebo sú neplatné.

Príklady neštruktúrovaných údajov: textové súbory, textové správy, video súbory

### Pološtruktúrované údaje

Pološtruktúrované údaje majú charakteristiky, ktoré ich robia kombináciou štruktúrovaných a neštruktúrovaných údajov. Zvyčajne nezodpovedajú formátu riadkov a stĺpcov, ale sú organizované spôsobom, ktorý sa považuje za štruktúrovaný a môžu nasledovať pevný formát alebo súbor pravidiel. Štruktúra sa líši medzi zdrojmi, od dobre definovanej hierarchie až po niečo flexibilnejšie, čo umožňuje ľahkú integráciu nových informácií. Metadáta sú indikátory, ktoré pomáhajú rozhodnúť, ako sú údaje organizované a uložené, a majú rôzne názvy podľa typu údajov. Niektoré bežné názvy metadát sú značky, prvky, entity a atribúty. Napríklad typická emailová správa má predmet, telo a súbor príjemcov a môže byť organizovaná podľa toho, kto ju poslal alebo kedy bola odoslaná.

Príklady polostruktúrovaných údajov: HTML a vnorený zápis JavaScript Object Notation (JSON). Súbor CSV s konzistentnými stĺpcami je zvyčajne štruktúrovanými tabuľkovými údajmi; dokument JSON môže tiež zodpovedať prísnej schéme. Klasifikujte skutočnú reprezentáciu a polia, nie iba príponu názvu súboru. Jedna množina údajov môže obsahovať kvantitatívne hodnoty, kategorické identifikátory a neštruktúrované komentáre.

## Zdroje údajov

Zdroj údajov je miesto, kde sa údaje vytvorili alebo získali. **Primárne údaje** sa zhromažďujú priamo pre aktuálnu štúdiu výskumníka; **sekundárne údaje** boli zhromaždené predtým alebo niekým iným a znova sa používajú. Rozdiel závisí od toho, kto kladie otázku a prečo boli údaje zhromaždené, nie od toho, či prišli cez API alebo v súbore. Pozorovania dažďového pralesa môžu byť primárnymi údajmi pre tím terénneho výskumu a sekundárnymi údajmi pre iný tím, ktorý ich opätovne používa.

Databázy sú bežným zdrojom a spoľahnú sa na systém správy databáz na hosťovanie a údržbu údajov, kde používatelia používajú príkazy nazývané dotazy na prieskum údajov. Súbory ako zdroje údajov môžu byť audio, obrazové a video súbory, ako aj tabuľky ako Excel. Internetové zdroje sú bežným miestom na ukladanie údajov, kde sa nachádzajú databázy aj súbory. Aplikačné programovacie rozhrania, známe ako API, umožňujú programátorom vytvárať spôsoby zdieľania údajov s externými používateľmi cez internet, zatiaľ čo proces webového škrabania získava údaje z webovej stránky. [Lekcie v sekcii Práca s údajmi](../../../../../../../../../2-Working-With-Data) sa zameriavajú na používanie rôznych zdrojov údajov.

## Záver

V tejto lekcii sme sa naučili:

- Čo sú údaje
- Ako sa údaje opisujú
- Ako sa údaje klasifikujú a kategorizujú
- Kde sa údaje dajú nájsť

## 🚀 Výzva

Použite nástroj Kaggle na vyhľadávanie [súborov údajov](https://www.kaggle.com/datasets) a nájdite 3–5 súborov údajov. Skontrolujte licenciu a požiadavky na prístup pri každom z nich a potom klasifikujte ich skutočný obsah:

- Ktoré polia sú kvantitatívne, kvalitatívne alebo časové? Súbor údajov môže obsahovať všetky tri typy.
- Sú údaje štruktúrované, neštruktúrované alebo polostruktúrované?

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Prehľad a samostatné štúdium

- Táto jednotka Microsoft Learn, s názvom [Identifikácia formátov údajov](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) má detailné rozdelenie štruktúrovaných, pološtruktúrovaných a neštruktúrovaných údajov.

## Úloha

[Klasifikácia datasetov](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->