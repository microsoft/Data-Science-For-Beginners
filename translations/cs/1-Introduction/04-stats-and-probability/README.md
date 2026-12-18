# Stručný úvod do statistiky a pravděpodobnosti

|![ Sketchnote vytvořil [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistika a pravděpodobnost – _Sketchnote vytvořila [@nitya](https://twitter.com/nitya)_ |

Teorie statistiky a pravděpodobnosti jsou dvě úzce související oblasti matematiky, které mají velký význam pro datovou vědu. S daty lze pracovat i bez hlubokých znalostí matematiky, přesto je dobré znát alespoň některé základní pojmy. Zde představíme krátký úvod, který vám pomůže začít.

[![Úvodní video](../../../../translated_images/cs/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Cíle lekce a předpokládané znalosti

Pomocí průměrů a grafů shrnujte data, pečlivě interpretujte intervaly spolehlivosti a p-hodnoty a rozlišujte lineární korelaci od příčinné souvislosti. K přečtení stačí znalost lekce 03 a základní aritmetiky. Při procvičování v Pythonu postupujte podle hlavního [instalačního průvodce](../../INSTALLATION.md) a spusťte hlavní notebook z tohoto adresáře (referenční zadání z `solution`).

## [Kvíz před přednáškou](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Pravděpodobnost a náhodné veličiny

**Pravděpodobnost** je číslo mezi 0 a 1, které vyjadřuje, jak pravděpodobná je nějaká **událost** je. Je definována jako počet příznivých výsledků (vedoucích k dané události), dělený celkovým počtem výsledků, za předpokladu, že jsou všechny výsledky stejně pravděpodobné. Například při hodu kostkou je pravděpodobnost, že padne sudé číslo, rovna 3/6 = 0.5.

Když mluvíme o událostech, používáme pojem **náhodné veličiny**. Například náhodná veličina představující číslo, které padne při hodu kostkou, může nabývat hodnot od 1 do 6. Množina čísel od 1 do 6 se nazývá **výběrový prostor**. Můžeme mluvit o pravděpodobnosti, že náhodná veličina nabude určité hodnoty, například P(X=3)=1/6.

Náhodná veličina z předchozího příkladu se nazývá **diskrétní**, protože má spočetný výběrový prostor, tj. obsahuje samostatné hodnoty, které lze vyjmenovat. Někdy je výběrovým prostorem interval reálných čísel nebo celá množina reálných čísel. Takové veličiny se nazývají **spojité**. Dobrým příkladem je čas příjezdu autobusu.

## Rozdělení pravděpodobnosti

U diskrétních náhodných veličin lze pravděpodobnost každé události snadno popsat funkcí P(X). Každé hodnotě *s* z výběrového prostoru *S* přiřadí číslo od 0 do 1 tak, aby součet všech hodnot P(X=s) pro všechny události byl roven 1.

Nejznámějším diskrétním rozdělením je **rovnoměrné rozdělení**, , jehož výběrový prostor obsahuje N prvků se stejnou pravděpodobností 1/N pro každý z nich. 

Rozdělení pravděpodobnosti spojité veličiny se popisuje obtížněji; její hodnoty pocházejí z určitého intervalu [a,b]nebo z celé množiny reálných čísel &Ropf;. Uvažujme čas příjezdu autobusu. Pravděpodobnost, že autobus přijede v přesně daný čas *t*, , je ve skutečnosti 0!

> Teď už víte, že události s nulovou pravděpodobností nastávají, a to velmi často! přinejmenším pokaždé, když přijede autobus!

Můžeme mluvit pouze o pravděpodobnosti, že veličina nabude hodnoty v daném intervalu, např. P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). V takovém případě se rozdělení pravděpodobnosti popisuje pomocí **funkce hustoty pravděpodobnosti** p(x), takže

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/cs/probability-density.a8aad29f17a14afb.webp)
  
Spojitým protějškem rovnoměrného rozdělení je **spojité rovnoměrné rozdělení**, , které je definováno na konečném intervalu. Pravděpodobnost, že hodnota X spadne do intervalu délky l, je úměrná délce l a s rostoucím l se zvyšuje až na 1.

Dalším důležitým rozdělením je **normální rozdělení**, , o kterém budeme podrobněji mluvit níže.

## Průměr, rozptyl a směrodatná odchylka

Předpokládejme, že pozorujeme n hodnot náhodné veličiny X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Jejich **průměr** (neboli **aritmetický průměr**) je (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Střední hodnota populace se také nazývá **očekávaná hodnota**, a značí se **E**(X). Za vhodných předpokladů o výběru se výběrový průměr s rostoucím počtem pozorování blíží této očekávané hodnotě; k těmto předpokladům se vrátíme u zákona velkých čísel.

> Lze ukázat, že u libovolného diskrétního rozdělení s hodnotami {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} a odpovídajícími pravděpodobnostmi p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>se očekávaná hodnota rovná E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Chceme-li zjistit, jak moc jsou hodnoty rozptýlené, můžeme vypočítat rozptyl &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, kde &mu; je průměr posloupnosti. Tato hodnota &sigma; se nazývá **směrodatná odchylka**, a &sigma;<sup>2</sup> se nazývá **rozptyl**.

Tento vzorec popisuje rozptyl pozorovaných hodnot (výchozí nastavení NumPy). Při odhadu rozptylu populace z výběru použijte výběrový rozptyl se jmenovatelem `n - 1`; pandas `var()` a `std()` používají tuto konvenci jako výchozí. Rozptyl má jednotky na druhou; směrodatná odchylka má původní jednotky.

## Modus, medián a kvartily

Někdy průměr nevystihuje dostatečně „typickou“ hodnotu: několik extrémních pozorování ho může výrazně posunout. Medián **medián** je prostřední hodnota po seřazení; při sudém počtu pozorování obvykle zprůměrujeme dvě prostřední hodnoty. Alespoň polovina pozorování je menší nebo rovna mediánu a alespoň polovina je větší nebo rovna mediánu, včetně shodných hodnot.

Abychom lépe porozuměli rozdělení dat, je užitečné mluvit o pojmu **kvartily**:

* První kvartil neboli Q1 je hodnota, pod kterou leží 25 % dat
* Třetí kvartil neboli Q3 je hodnota, pod kterou leží 75 % dat

Vztah mezi mediánem a kvartily lze znázornit graficky diagramem zvaným **krabicový graf**:

<img src="../../../../translated_images/cs/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Vypočítáme také **mezikvartilové rozpětí** IQR=Q3-Q1 a takzvané **odlehlé hodnoty** – tedy hodnoty, které leží mimo meze [Q1-1.5*IQR,Q3+1.5*IQR].

Nejčastěji pozorovanou hodnotou je **modus** a hodí se pro kategoriální data, například oblíbené barvy. Pokud červenou označíme číslem 1 a modrou číslem 2, průměr těchto kódů nevyjadřuje smysluplnou oblíbenou barvu; kódy jsou libovolné štítky. Modus je nejčastěji oblíbená barva. Pokud mají nejvyšší četnost dvě nebo více barev, existuje více modů.

## Data z reálného světa

Při analýze dat z reálného světa často nejde o náhodné veličiny v pravém slova smyslu, protože neprovádíme experimenty s neznámým výsledkem. Uvažujme například tým baseballových hráčů a údaje o jejich tělesných parametrech, jako jsou výška, hmotnost a věk. Tato čísla nejsou přesně náhodná, přesto na ně můžeme použít stejné matematické pojmy. Posloupnost hmotností lidí lze například považovat za posloupnost hodnot získaných z nějaké náhodné veličiny. Níže je uvedena posloupnost hmotností skutečných baseballových hráčů z [Major League Baseball](http://mlb.mlb.com/index.jsp), převzatá z [této datové sady](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (pro vaše pohodlí je uvedeno pouze prvních 20 hodnot):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Poznámka**: Příklad práce s touto datovou sadou najdete v [doprovodném notebooku](notebook.ipynb). V této lekci najdete také řadu úloh, které můžete vyřešit přidáním kódu do tohoto notebooku. Pokud si nejste jistí, jak s daty pracovat, nemusíte mít obavy – k práci s daty v Pythonu se vrátíme později. Pokud nevíte, jak spouštět kód v Jupyter Notebooku, podívejte se na [tento článek](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Zde je krabicový graf znázorňující průměr, medián a kvartily našich dat:

![Krabicový graf hmotností](../../../../translated_images/cs/weight-boxplot.1dbab1c03af26f8a.webp)

Protože naše data obsahují informace o různých hráčských **pozicích**, , můžeme vytvořit krabicový graf také pro jednotlivé pozice; pomůže nám zjistit, jak se hodnoty parametrů mezi pozicemi liší. Tentokrát se zaměříme na výšku:

![Krabicový graf podle pozice](../../../../translated_images/cs/boxplot_byrole.036b27a1c3f52d42.webp)

Tento diagram naznačuje, že první metaři jsou v tomto výběru v průměru vyšší než druzí metaři. Později tento rozdíl otestujeme formálněji a uvedeme předpoklady i omezení takového srovnání.

> Pravděpodobnostní model nám může pomoci uvažovat o pozorováních, musíme však vzít v úvahu, jak byla data shromážděna. Záznamy mohou být závislé nebo nereprezentativní. Samotné použití statistické metody nezaručuje spolehlivost předpovědi.

Chceme-li zjistit, jaké je rozdělení našich dat, můžeme vykreslit graf zvaný **histogram**. Na ose X bude několik intervalů hmotnosti (takzvaných **tříd**), zatímco svislá osa bude udávat, kolikrát se náš výběr hodnot náhodné veličiny nacházel v daném intervalu. 

![Histogram dat z reálného světa](../../../../translated_images/cs/weight-histogram.bfd00caf7fc30b14.webp)

Z tohoto histogramu je vidět, že všechny hodnoty se soustřeďují kolem určité průměrné hmotnosti a čím dále od této hmotnosti jsme, tím méně často se setkáváme s danou hodnotou. Jinými slovy, je velmi nepravděpodobné, že by se hmotnost baseballového hráče výrazně lišila od průměrné hmotnosti. Rozptyl hmotností ukazuje, nakolik se hmotnosti mohou od průměru lišit.

> Jiná populace, například vysokoškolští studenti, může mít odlišný průměr, rozptyl **i tvar rozdělení**. Model natrénovaný na baseballových hráčích není automaticky vhodný pro tuto populaci. I proto je důležité zkoumat, kdo je v datové sadě zastoupen.
>
## Normální rozdělení

Rozdělení hmotností, které jsme viděli výše, je velmi typické a mnoho měření z reálného světa má stejné rozdělení, avšak s jiným průměrem a rozptylem. Toto rozdělení se nazývá **normální rozdělení**, a ve statistice hraje velmi důležitou roli.

Normální rozdělení je užitečným přiblížením pro některé měřené veličiny, nikoli pravidlem, kterým se řídí všechna měření. Po ověření, že toto přiblížení je vhodné, můžeme simulovat hmotnosti pomocí pozorovaného průměru a směrodatné odchylky:

```python
samples = np.random.normal(mean,std,1000)
``` 

Vykreslíme-li histogram vygenerovaných výběrů, uvidíme velmi podobný obrázek jako výše. Zvýšíme-li počet výběrů a počet tříd, můžeme vytvořit obrázek normálního rozdělení, který se více blíží ideálnímu:

![Normální rozdělení se střední hodnotou=0 a směrodatnou odchylkou=1](../../../../translated_images/cs/normal-histogram.dfae0d67c202137d.webp)

*Normální rozdělení se střední hodnotou=0 a směrodatnou odchylkou=1*

## Intervaly spolehlivosti

Když mluvíme o hmotnostech baseballových hráčů, předpokládáme existenci určité **náhodné veličiny W** , která odpovídá ideálnímu rozdělení pravděpodobnosti hmotností všech baseballových hráčů (takzvané **populaci**). Naše posloupnost hmotností odpovídá podmnožině všech baseballových hráčů, které říkáme **výběr**. . Zajímavá otázka zní: můžeme znát parametry rozdělení veličiny W, tedy průměr a rozptyl populace?

Nejjednodušší odpovědí by bylo vypočítat průměr a rozptyl našeho výběru. Může se však stát, že náš náhodný výběr nereprezentuje celou populaci přesně. Proto má smysl mluvit o **intervalu spolehlivosti**.

> Interval spolehlivosti **95%** je výsledkem postupu, který za splnění svých předpokladů zahrne pevně danou střední hodnotu populace přibližně v 95 % opakovaných nezávislých výběrů. Neznamená to, že 95 % hráčů spadá do intervalu ani že vypočtený interval má 95% pravděpodobnost, že obsahuje střední hodnotu.

V opakovaných výběrech se výběrový průměr a meze intervalu mění; střední hodnota populace &mu; se nemění. Potřebujeme reprezentativní výběr a vhodné předpoklady nezávislosti. Úzký interval nedokáže napravit zkreslení při výběru.

Notebook používá **Studentův t-interval**. U nezávislých pozorování z normálního rozdělení má standardizovaný výběrový průměr vypočtený pomocí odhadnuté směrodatné odchylky Studentovo t-rozdělení. U jiných populací může jít o přiblížení; zvažte velikost výběru, šikmost a závislost pozorování.

> **Zajímavost**: Studentovo rozdělení je pojmenováno po matematikovi Williamu Sealy Gossetovi, který publikoval svou práci pod pseudonymem „Student“. Pracoval v pivovaru Guinness a podle jedné z verzí si jeho zaměstnavatel nepřál, aby se široká veřejnost dozvěděla, že k určování kvality surovin používají statistické testy.

Pro interval spolehlivosti s pravděpodobností p vezměte kladný `(1+p)/2` kvantil A Studentova t-rozdělení s `n-1` stupni volnosti. Interval je X&pm;A*D/&radic;n, kde X je výběrový průměr a D výběrová směrodatná odchylka.

> **Poznámka**: Vynecháme také výklad důležitého pojmu [stupňů volnosti](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), který je důležitý v souvislosti se Studentovým rozdělením. Podrobnější vysvětlení tohoto pojmu najdete v obsáhlejších učebnicích statistiky.

Příklad výpočtu intervalu spolehlivosti pro hmotnosti a výšky najdete v [doprovodných noteboocích](notebook.ipynb).

| p | Průměrná hmotnost |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Hmotnosti jsou uvedeny v librách a výšky v palcích. Přiložený soubor TSV obsahuje **nejprve výšku a potom hmotnost**. Jednu chybějící hmotnost vynecháme, místo abychom její hodnotu odhadovali podle předchozího hráče; do těchto intervalů přispívá 1 033 naměřených hmotností.

Všimněte si, že čím vyšší je pravděpodobnost spolehlivosti, tím širší je interval spolehlivosti. 

## Testování hypotéz 

V našem souboru dat o baseballových hráčích jsou hráči rozděleni do různých pozic, které lze shrnout takto (podívejte se do [doprovodného notebooku](notebook.ipynb) a zjistěte, jak lze tuto tabulku vypočítat):

| Pozice | Výška | Hmotnost | Počet |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Můžeme si všimnout, že průměrná výška hráčů na první metě je větší než u hráčů na druhé metě. Mohli bychom tedy dospět k závěru, že **hráči na první metě jsou vyšší než hráči na druhé metě**.

> Toto tvrzení se nazývá **hypotéza**, , protože nevíme, zda je skutečně pravdivé.

Není však vždy zřejmé, zda můžeme k tomuto závěru dojít. Z výše uvedeného víme, že každý průměr má přidružený interval spolehlivosti, a tento rozdíl tedy může být pouze statistickou chybou. K ověření hypotézy potřebujeme formálnější metodu.

Vypočítejme samostatně intervaly spolehlivosti pro výšky hráčů na první a druhé metě:

| Spolehlivost | První meta | Druhá meta |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Zobrazené intervaly se nepřekrývají, což naznačuje rozdíl. Porovnání samostatných intervalů není totéž jako testování rozdílu a ani jeden z těchto přístupů nedokazuje tvrzení o každém hráči nebo o celé populaci.

Formálněji řečeno, řešíme otázku, zda **jsou dvě pravděpodobnostní rozdělení stejná**, nebo alespoň zda mají stejné parametry. Podle typu rozdělení je třeba použít různé testy. Pokud víme, že naše rozdělení jsou normální, můžeme použít **[Studentův t-test](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Zde použijeme **Welchův dvouvýběrový t-test**, který nepředpokládá stejné rozptyly populací. Jeho nulová hypotéza říká, že průměrné výšky obou populací jsou stejné. T-statistika vyjadřuje pozorovaný rozdíl průměrů vzhledem k odhadované směrodatné chybě.

Funkce `ttest_ind(..., equal_var=False)` v knihovně SciPy vrací t-statistiku a oboustrannou p-hodnotu. P-hodnota je pravděpodobnost, **za předpokladu platnosti nulové hypotézy a předpokladů testu,**, že výsledek bude alespoň tak extrémní jako pozorovaný. Nejde o pravděpodobnost, že nulová hypotéza je pravdivá. Hladinu významnosti zvolte před testováním a uveďte také rozdíl v palcích, nejen p-hodnotu.

Například porovnání výšek hráčů na první a druhé metě nám přináší následující výsledky: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Malá p-hodnota je za předpokladů testu důkazem proti shodě průměrných výšek. Hráči na první metě jsou v tomto vzorku v průměru asi o 2,64 palce vyšší. Toto pozorovací srovnání nedokazuje, že hraní na určité pozici způsobuje rozdíl ve výšce.

Existují také různé další typy hypotéz, které bychom mohli chtít testovat, například:

* Posoudit, zda jsou pozorovaná data slučitelná s určeným rozdělením; nezamítnutí hypotézy toto rozdělení nedokazuje.
* Otestovat průměr populace vůči určené hodnotě
* Porovnat průměry několika výběrů (např. jaký je rozdíl v míře štěstí mezi různými věkovými skupinami)

## Zákon velkých čísel a centrální limitní věta

Věta **centrální limitní** vysvětluje, proč se při výpočtu průměrů objevují aproximace normálním rozdělením. Pro nezávislá, identicky rozdělená pozorování s konečným středním průměrem &mu; a konečným kladným rozptylem &sigma;<sup>2</sup>se standardizovaný výběrový průměr s rostoucím N blíží normálnímu rozdělení. Pro dostatečně velké N je výběrový průměr `(X₁ + ... + Xₙ)/N` přibližně normálně rozdělen se středním průměrem &mu; a rozptylem &sigma;<sup>2</sup>/N.

> Toto tvrzení se týká rozdělení opakovaných výběrových průměrů, nikoli rozdělení původních pozorování. Bez dalších podmínek se nevztahuje na libovolná závislá pozorování ani na rozdělení s nekonečným rozptylem.

Zákon **velkých čísel** je odlišné tvrzení: za vhodných předpokladů se výběrový průměr s rostoucím rozsahem výběru libovolně přibližuje ke &mu; skutečnému střednímu průměru. Nezaručuje přesnou shodu v konečném výběru.

## Kovariance a korelace

Jedním z úkolů datové vědy je hledání vztahů mezi daty. Říkáme, že dvě posloupnosti **korelují** když současně vykazují podobné chování, tj. buď rostou/nebo klesají současně, anebo jedna posloupnost roste, zatímco druhá klesá, a naopak. Jinými slovy, zdá se, že mezi těmito dvěma posloupnostmi existuje určitý vztah.

> Samotná korelace neprokazuje příčinnou souvislost. Asociaci mohou způsobit matoucí proměnné, výběrové zkreslení i náhoda. Než začnete korelaci interpretovat, znázorněte data a prozkoumejte, jak byla získána.

 Matematicky je hlavním pojmem, který vyjadřuje vztah mezi dvěma náhodnými proměnnými, **kovariance**, která se vypočítá takto: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Vypočítáme odchylku obou proměnných od jejich průměrných hodnot a poté tyto odchylky vynásobíme. Pokud se obě proměnné odchylují společně, bude jejich součin vždy kladný, což povede ke kladné kovarianci. Pokud se proměnné odchylují opačně, (tj. když jedna klesne pod průměr, zatímco druhá stoupne nad průměr), vždy dostaneme záporné hodnoty, jejichž součet povede k záporné kovarianci. Pokud na sobě odchylky nezávisí, jejich součet bude přibližně nulový.

Kovariance závisí na měrných jednotkách. Po vydělení oběma směrodatnými odchylkami získáme **Pearsonův korelační koeficient**, mezi -1 a 1, pokud mají obě proměnné nenulový rozptyl. Hodnoty 1 a -1 označují dokonale kladnou a zápornou lineární závislost; 0 znamená, že proměnné nemají lineární vztah, **nikoli že jsou nezávislé**. . Například X a X² mohou mít při symetrickém rozdělení X nulovou korelaci, přestože jsou závislé.

**Příklad**: Korelaci mezi hmotností a výškou hráčů baseballu můžeme vypočítat z výše zmíněného souboru dat:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Výsledkem je **korelační matice** jako tato:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> V korelační matici C označuje C<sub>ij</sub> korelaci mezi proměnnými S<sub>i</sub> a S<sub>j</sub>. Diagonální prvky mají hodnotu 1, pokud má proměnná nenulový rozptyl a dostatek platných pozorování. U konstantních sloupců nebo sloupců s nedostatečným počtem pozorování mohou být hodnoty nedefinované (`NaN`) i u dalších prvků.

V našem případě hodnota 0,53 ukazuje, že mezi hmotností a výškou člověka existuje určitá korelace. Pro vizuální znázornění vztahu můžeme také vytvořit bodový graf jedné veličiny vůči druhé:

![Vztah mezi hmotností a výškou](../../../../translated_images/cs/weight-height-relationship.3f06bde4ca2aba99.webp)

> Další příklady korelace a kovariance najdete v [doprovodném notebooku](notebook.ipynb).

## Závěr

V této části jsme se seznámili s:

* základními statistickými vlastnostmi dat, jako jsou průměr, rozptyl, modus a kvartily
* různými rozděleními náhodných proměnných, včetně normálního rozdělení
* postupem, jak zjistit korelaci mezi různými vlastnostmi
* použitím statistických testů k posouzení důkazů pro hypotézy, aniž bychom tvrdili, že jsou dokázané,
* výpočtem intervalů spolehlivosti náhodné proměnné na základě výběrových dat

Tento seznam témat z oblasti pravděpodobnosti a statistiky rozhodně není vyčerpávající, měl by vám ale poskytnout dobrý základ pro tento kurz.

## 🚀 Výzva

Pomocí ukázkového kódu v notebooku otestujte další hypotézy: 

1. Hráči na první metě jsou starší než hráči na druhé metě
2. Hráči na první metě jsou vyšší než hráči na třetí metě
3. Hráči na pozici shortstop jsou vyšší než hráči na druhé metě

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Opakování a samostudium

Pravděpodobnost a statistika jsou natolik rozsáhlé obory, že si zaslouží vlastní kurz. Pokud chcete proniknout hlouběji do teorie, můžete pokračovat četbou některé z následujících knih:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) z New York University má skvělé přednáškové materiály [Pravděpodobnost a statistika pro datovou vědu](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (dostupná online)
1. [Peter a Andrew Bruceovi. Praktická statistika pro datové vědce.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[ukázkový kód v R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistika pro datovou vědu](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[ukázkový kód v R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Zadání

[Malá studie diabetu](assignment.md)

## Poděkování

Tuto lekci vytvořil s ♥️ [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->