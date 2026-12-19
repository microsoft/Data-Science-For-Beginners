# Stručný úvod do štatistiky a pravdepodobnosti

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Štatistika a pravdepodobnosť – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

Teória štatistiky a pravdepodobnosti sú dve úzko súvisiace oblasti matematiky, ktoré sú veľmi dôležité pre dátovú vedu. S údajmi možno pracovať aj bez hlbokých znalostí matematiky, no napriek tomu je dobré poznať aspoň niektoré základné pojmy. Tu uvádzame stručný úvod, ktorý vám pomôže začať.

[![Úvodné video](../../../../translated_images/sk/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Ciele učenia a predpoklady

Pomocou priemerov a grafov zhrňte údaje, opatrne interpretujte intervaly spoľahlivosti a hodnoty p a rozlišujte medzi lineárnou koreláciou a príčinnou súvislosťou. Na čítanie vám stačí znalosť lekcie 03 a základnej aritmetiky. Pri precvičovaní Pythonu postupujte podľa hlavného [inštalačného návodu](../../INSTALLATION.md) a spustite hlavný notebook z tohto adresára (referenčné zadanie z `solution`).

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Pravdepodobnosť a náhodné premenné

**Pravdepodobnosť** je číslo od 0 do 1, ktoré vyjadruje, aká pravdepodobná je **udalosť** . Definuje sa ako počet priaznivých výsledkov (vedúcich k danej udalosti), vydelený celkovým počtom výsledkov, ak sú všetky výsledky rovnako pravdepodobné. Napríklad pri hode kockou je pravdepodobnosť, že padne párne číslo, 3/6 = 0.5.

Keď hovoríme o udalostiach, používame pojem **náhodné premenné**. Napríklad náhodná premenná predstavujúca číslo, ktoré padne pri hode kockou, nadobúda hodnoty od 1 do 6. Množina čísel od 1 do 6 sa nazýva **výberový priestor**. Môžeme hovoriť o pravdepodobnosti, že náhodná premenná nadobudne určitú hodnotu, napríklad P(X=3)=1/6.

Náhodná premenná z predchádzajúceho príkladu sa nazýva **diskrétna**, pretože má spočítateľný výberový priestor, t. j. jednotlivé hodnoty možno vymenovať. Niekedy je výberovým priestorom interval reálnych čísel alebo celá množina reálnych čísel. Takéto premenné sa nazývajú **spojité**. Dobrým príkladom je čas príchodu autobusu.

## Rozdelenie pravdepodobnosti

V prípade diskrétnych náhodných premenných možno pravdepodobnosť každej udalosti jednoducho opísať funkciou P(X). Pre každú hodnotu *s* z výberového priestoru *S* priradí číslo od 0 do 1 tak, aby súčet všetkých hodnôt P(X=s) pre všetky udalosti bol 1.

Najznámejším diskrétnym rozdelením je **rovnomerné rozdelenie**, , pri ktorom má výberový priestor N prvkov a každý z nich má rovnakú pravdepodobnosť 1/N. 

Rozdelenie pravdepodobnosti spojitej premennej, ktorej hodnoty pochádzajú z nejakého intervalu [a,b]alebo z celej množiny reálnych čísel &Ropf;. Uvažujme čas príchodu autobusu. V skutočnosti je pravdepodobnosť, že autobus príde presne v určitom čase *t*, 0!

> Teraz už viete, že udalosti s nulovou pravdepodobnosťou nastávajú, a to pomerne často! Prinajmenšom vždy, keď príde autobus!

Môžeme hovoriť iba o pravdepodobnosti, že premenná nadobudne hodnotu v danom intervale, napr. P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). V tomto prípade sa rozdelenie pravdepodobnosti opisuje pomocou **funkcie hustoty pravdepodobnosti** p(x), pričom

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/sk/probability-density.a8aad29f17a14afb.webp)
  
Spojitý analóg rovnomerného rozdelenia sa nazýva **spojité rovnomerné rozdelenie**, a je definované na konečnom intervale. Pravdepodobnosť, že hodnota X spadne do intervalu dĺžky l, je úmerná hodnote l a rastie až po 1.

Ďalším dôležitým rozdelením je **normálne rozdelenie**, o ktorom budeme podrobnejšie hovoriť nižšie.

## Priemer, rozptyl a smerodajná odchýlka

Predpokladajme, že pozorujeme n hodnôt náhodnej premennej X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Ich **priemer** (alebo **aritmetický priemer**) je (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Priemer celej populácie sa nazýva aj **stredná hodnota**, a označuje sa **E**(X). Pri vhodných predpokladoch o výbere sa výberový priemer s rastúcou veľkosťou vzorky približuje k tejto strednej hodnote; k týmto predpokladom sa vrátime pri zákone veľkých čísel.

> Možno ukázať, že pre ľubovoľné diskrétne rozdelenie s hodnotami {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} a príslušnými pravdepodobnosťami p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>sa stredná hodnota rovná E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Na určenie miery rozptýlenia hodnôt môžeme vypočítať rozptyl &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, kde &mu; je priemer postupnosti. Táto hodnota &sigma; sa nazýva **smerodajná odchýlka**, a &sigma;<sup>2</sup> sa nazýva **rozptyl**.

Tento vzorec opisuje rozptyl pozorovaných hodnôt (predvolené nastavenie NumPy). Pri odhade rozptylu populácie na základe vzorky použite výberový rozptyl s menovateľom `n - 1`; pandas `var()` aj `std()` používajú túto konvenciu ako predvolenú. Rozptyl má jednotky umocnené na druhú; smerodajná odchýlka má pôvodné jednotky.

## Modus, medián a kvartily

Niekedy priemer dostatočne nevystihuje „typickú“ hodnotu: niekoľko extrémnych pozorovaní ho môže výrazne posunúť. Hodnota **medián** je prostredná hodnota po zoradení; pri párnom počte pozorovaní zvyčajne spriemerujeme dve prostredné hodnoty. Aspoň polovica pozorovaní je menšia alebo rovná mediánu a aspoň polovica je väčšia alebo rovná mediánu, pričom sa započítavajú aj rovnaké hodnoty.

Na lepšie pochopenie rozdelenia údajov je užitočné hovoriť o **kvartiloch**:

* Prvý kvartil alebo Q1 je hodnota, pod ktorou sa nachádza 25 % údajov
* Tretí kvartil alebo Q3 je hodnota, pod ktorou sa nachádza 75 % údajov

Vzťah medzi mediánom a kvartilmi môžeme graficky znázorniť diagramom, ktorý sa nazýva **krabicový graf**:

<img src="../../../../translated_images/sk/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Vypočítame aj **medzikvartilové rozpätie** IQR=Q3-Q1 a takzvané **odlehlé hodnoty** – teda hodnoty, ktoré ležia mimo hraníc [Q1-1.5*IQR,Q3+1.5*IQR].

Modus **je najčastejšie pozorovaná hodnota a hodí sa pri kategorických údajoch, napríklad pri obľúbených farbách. Ak červenú označíme číslom 1 a modrú číslom 2, priemer týchto kódov nevyjadruje zmysluplnú obľúbenú farbu; kódy sú ľubovoľné označenia. Modus je najobľúbenejšia farba. Ak majú dve alebo viac farieb najvyšší počet výskytov, existuje viacero modusov.** je najčastejšie pozorovaná hodnota a hodí sa pri kategorických údajoch, napríklad pri obľúbených farbách. Ak červenú označíme číslom 1 a modrú číslom 2, priemer týchto kódov nevyjadruje zmysluplnú obľúbenú farbu; kódy sú ľubovoľné označenia. Modus je najobľúbenejšia farba. Ak majú dve alebo viac farieb najvyšší počet výskytov, existuje viacero modusov.

## Údaje z reálneho sveta

Pri analýze údajov z reálneho sveta často nejde o náhodné premenné v pravom zmysle slova, pretože nevykonávame experimenty s neznámym výsledkom. Uvažujme napríklad tím bejzbalových hráčov a ich telesné údaje, ako sú výška, hmotnosť a vek. Tieto čísla nie sú presne náhodné, no stále môžeme použiť rovnaké matematické pojmy. Napríklad postupnosť hmotností ľudí možno považovať za postupnosť hodnôt pochádzajúcich z nejakej náhodnej premennej. Nižšie je uvedená postupnosť hmotností skutočných bejzbalových hráčov z [Major League Baseball](http://mlb.mlb.com/index.jsp), prevzatá z [tohto súboru údajov](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (pre vaše pohodlie uvádzame iba prvých 20 hodnôt):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Poznámka**: Príklad práce s týmto súborom údajov nájdete v [sprievodnom notebooku](notebook.ipynb). V tejto lekcii sú aj viaceré úlohy, ktoré môžete vyriešiť doplnením kódu do tohto notebooku. Ak si nie ste istí, ako pracovať s údajmi, nemusíte sa obávať – k práci s údajmi v Pythone sa vrátime neskôr. Ak neviete, ako spúšťať kód v Jupyter Notebooku, pozrite si [tento článok](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Tu je krabicový graf znázorňujúci priemer, medián a kvartily našich údajov:

![Krabicový graf hmotnosti](../../../../translated_images/sk/weight-boxplot.1dbab1c03af26f8a.webp)

Keďže naše údaje obsahujú informácie o rôznych hráčskych **pozíciách**, môžeme vytvoriť krabicový graf aj podľa pozície – pomôže nám zistiť, ako sa hodnoty parametrov líšia medzi jednotlivými pozíciami. Tentoraz sa pozrieme na výšku:

![Krabicový graf podľa pozície](../../../../translated_images/sk/boxplot_byrole.036b27a1c3f52d42.webp)

Tento diagram naznačuje, že prví basemani sú v tejto vzorke v priemere vyšší ako druhí basemani. Neskôr tento rozdiel otestujeme formálnejšie a uvedieme predpoklady aj obmedzenia takéhoto porovnania.

> Model pravdepodobnosti nám môže pomôcť uvažovať o pozorovaniach, musíme však brať do úvahy, ako boli údaje získané. Záznamy môžu byť závislé alebo nereprezentatívne. Samotné použitie štatistickej metódy nezaručuje spoľahlivosť predikcie.

Rozdelenie našich údajov môžeme znázorniť grafom, ktorý sa nazýva **histogram**. Na osi X budú jednotlivé intervaly hmotnosti (takzvané **triedy**), a na zvislej osi bude počet výskytov našej náhodnej premennej v danom intervale. 

![Histogram údajov z reálneho sveta](../../../../translated_images/sk/weight-histogram.bfd00caf7fc30b14.webp)

Z tohto histogramu vidno, že všetky hodnoty sa sústreďujú okolo určitej priemernej hmotnosti a čím viac sa od tejto hmotnosti vzďaľujeme, tým menej hodnôt sa vyskytuje. Inými slovami, je veľmi nepravdepodobné, že by sa hmotnosť bejzbalového hráča výrazne líšila od priemernej hmotnosti. Rozptyl hmotností vyjadruje, do akej miery sa hmotnosti pravdepodobne líšia od priemeru.

> Iná populácia, napríklad vysokoškolskí študenti, môže mať iný priemer, rozptyl **aj tvar rozdelenia**. Model natrénovaný na bejzbalových hráčoch nie je automaticky vhodný pre túto populáciu. Aj preto treba skúmať, kto je v súbore údajov zastúpený.
>
## Normálne rozdelenie

Rozdelenie hmotností, ktoré sme videli vyššie, je veľmi typické a mnohé merania z reálneho sveta sa riadia rovnakým typom rozdelenia, ale s iným priemerom a rozptylom. Toto rozdelenie sa nazýva **normálne rozdelenie**, a v štatistike zohráva veľmi dôležitú úlohu.

Normálne rozdelenie je užitočným priblížením pre niektoré merania, nie pravidlom, ktorým sa riadia všetky merania. Po overení, či je toto priblíženie primerané, môžeme simulovať hmotnosti pomocou pozorovaného priemeru a smerodajnej odchýlky:

```python
samples = np.random.normal(mean,std,1000)
``` 

Ak vykreslíme histogram vygenerovaných vzoriek, uvidíme obraz veľmi podobný tomu vyššie. Ak zvýšime počet vzoriek a počet tried, môžeme vytvoriť graf normálneho rozdelenia, ktorý sa viac približuje ideálnemu tvaru:

![Normálne rozdelenie s priemerom=0 a smerodajnou odchýlkou=1](../../../../translated_images/sk/normal-histogram.dfae0d67c202137d.webp)

*Normálne rozdelenie s priemerom=0 a smerodajnou odchýlkou=1*

## Intervaly spoľahlivosti

Keď hovoríme o hmotnosti bejzbalových hráčov, predpokladáme, že existuje určitá **náhodná premenná W** zodpovedajúca ideálnemu rozdeleniu pravdepodobnosti hmotností všetkých bejzbalových hráčov (takzvanej **populácie**). Naša postupnosť hmotností zodpovedá podmnožine všetkých bejzbalových hráčov, ktorú nazývame **vzorka**. Zaujímavou otázkou je, či môžeme poznať parametre rozdelenia W, teda priemer a rozptyl populácie.

Najjednoduchšou odpoveďou by bolo vypočítať priemer a rozptyl našej vzorky. Môže sa však stať, že naša náhodná vzorka presne nereprezentuje celú populáciu. Preto má zmysel hovoriť o **intervale spoľahlivosti**.

> Interval **spoľahlivosti 95 %** sa vytvorí postupom, ktorý by za splnenia svojich predpokladov v približne 95 % opakovaných nezávislých výberov obsahoval pevnú strednú hodnotu populácie. Neznamená to, že 95 % hráčov spadá do intervalu ani že už vypočítaný interval má 95 % pravdepodobnosť, že obsahuje strednú hodnotu.

Pri opakovaných výberoch sa výberový priemer aj hranice intervalu menia; stredná hodnota populácie &mu; sa nemení. Potrebujeme reprezentatívny postup výberu a vhodné predpoklady nezávislosti. Úzky interval nedokáže napraviť skreslený výber.

Notebook používa **Studentov t-interval**. Pri nezávislých pozorovaniach s normálnym rozdelením má štandardizovaný výberový priemer vypočítaný pomocou odhadnutej smerodajnej odchýlky Studentovo t-rozdelenie. Pri iných populáciách môže ísť len o aproximáciu; zohľadnite veľkosť vzorky, šikmosť a závislosť.

> **Zaujímavosť**: Studentovo rozdelenie je pomenované po matematikovi Williamovi Sealy Gossetovi, ktorý publikoval svoju prácu pod pseudonymom „Student“. Pracoval v pivovare Guinness a podľa jednej z verzií jeho zamestnávateľ nechcel, aby sa široká verejnosť dozvedela, že na určovanie kvality surovín používajú štatistické testy.

Pre interval spoľahlivosti p vezmite kladný `(1+p)/2` kvantil A Studentovho t-rozdelenia s `n-1` stupňami voľnosti. Interval je X&pm;A*D/&radic;n, kde X je výberový priemer a D výberová štandardná odchýlka.

> **Poznámka**: Vynechávame aj diskusiu o dôležitom pojme [stupne voľnosti](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), ktorý je dôležitý v súvislosti so Studentovým rozdelením. Ak chcete tomuto pojmu lepšie porozumieť, pozrite si podrobnejšie učebnice štatistiky.

Príklad výpočtu intervalu spoľahlivosti pre hmotnosti a výšky je uvedený v [sprievodných notebookoch](notebook.ipynb).

| p | Priemerná hmotnosť |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Hmotnosti sú uvedené v librách a výšky v palcoch. Súbor TSV v balíku obsahuje **najprv výšku a potom hmotnosť**. Jednu chýbajúcu hmotnosť vynechávame, namiesto toho, aby sme ju odhadovali podľa predchádzajúceho hráča; do týchto intervalov prispieva 1 033 zaznamenaných hmotností.

Všimnite si, že čím vyššia je pravdepodobnosť spoľahlivosti, tým širší je interval spoľahlivosti. 

## Testovanie hypotéz 

V našom súbore údajov o bejzbalových hráčoch sú rôzne hráčske pozície, ktoré možno zhrnúť takto (pozrite si [sprievodný notebook](notebook.ipynb) a zistite, ako možno vypočítať túto tabuľku):

| Pozícia | Výška | Hmotnosť | Počet |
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

Môžeme si všimnúť, že priemerná výška hráčov na pozícii prvého basemana je väčšia než priemerná výška hráčov na pozícii druhého basemana. Preto by sme mohli dospieť k záveru, že **prví basemani sú vyšší než druhí basemani**.

> Toto tvrdenie sa nazýva **hypotéza**, pretože nevieme, či je táto skutočnosť naozaj pravdivá.

Nie vždy je však zrejmé, či môžeme dospieť k takémuto záveru. Z predchádzajúcej diskusie vieme, že každý priemer má priradený interval spoľahlivosti, a tento rozdiel teda môže byť iba štatistickou chybou. Na otestovanie hypotézy potrebujeme formálnejší postup.

Vypočítajme samostatné intervaly spoľahlivosti pre výšku hráčov na pozícii prvého a druhého basemana:

| Spoľahlivosť | Prví basemani | Druhí basemani |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Uvedené intervaly sa neprekrývajú, čo naznačuje rozdiel. Porovnávanie samostatných intervalov nie je to isté ako testovanie rozdielu a ani jeden z týchto postupov nedokazuje tvrdenie o každom hráčovi ani o celej populácii.

Formálnejšie povedané, riešime problém, ktorým je zistiť, či **sú dve pravdepodobnostné rozdelenia rovnaké**, alebo majú aspoň rovnaké parametre. V závislosti od rozdelenia na to musíme použiť rôzne testy. Ak vieme, že naše rozdelenia sú normálne, môžeme použiť **[Studentov t-test](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Tu používame **Welchov dvojvýberový t-test**, ktorý nepredpokladá rovnaké rozptyly populácií. Jeho nulová hypotéza hovorí, že priemerné výšky oboch populácií sú rovnaké. Štatistika t vyjadruje pozorovaný rozdiel priemerov vzhľadom na odhad jeho štandardnej chyby.

Funkcia SciPy `ttest_ind(..., equal_var=False)` vracia štatistiku t a obojstrannú hodnotu p. Hodnota p je pravdepodobnosť **za predpokladu platnosti nulovej hypotézy a predpokladov testu**, že výsledok bude aspoň taký extrémny ako pozorovaný. Nevyjadruje pravdepodobnosť, že nulová hypotéza je pravdivá. Pred testovaním si zvoľte hladinu významnosti a uveďte aj rozdiel v palcoch, nielen hodnotu p.

Napríklad pri porovnaní výšok hráčov na pozícii prvého a druhého basemana dostaneme tieto výsledky: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Nízka hodnota p je za predpokladov testu dôkazom proti rovnakým priemerným výškam. Prví basemani v tejto vzorke sú v priemere približne o 2,64 palca vyšší. Toto pozorovacie porovnanie nedokazuje, že hranie na určitej pozícii spôsobuje rozdiel vo výške.

Môžeme chcieť testovať aj rôzne iné hypotézy, napríklad:

* Posúdiť, či sú pozorované údaje zlučiteľné s určeným rozdelením; ak hypotézu nezamietneme, nedokazuje to, že dané rozdelenie platí.
* Testovať priemer populácie voči určitej hodnote
* Porovnávať priemery viacerých vzoriek (napr. aký je rozdiel v úrovni šťastia medzi rôznymi vekovými skupinami)

## Zákon veľkých čísel a centrálna limitná veta

Veta **centrálnej limitnej vety** vysvetľuje, prečo sa pri priemeroch používajú normálne aproximácie. Pre nezávislé, rovnako rozdelené pozorovania s konečným priemerom &mu; a konečným kladným rozptylom &sigma;<sup>2</sup>, štandardizovaný výberový priemer sa s rastúcim N približuje normálnemu rozdeleniu. Pri dostatočne veľkom N je výberový priemer `(X₁ + ... + Xₙ)/N` približne normálne rozdelený s priemerom &mu; a rozptylom &sigma;<sup>2</sup>/N.

> Týka sa to rozdelenia opakovaných výberových priemerov, nie rozdelenia pôvodných pozorovaní. Bez dodatočných podmienok sa veta nevzťahuje na ľubovoľné závislé pozorovania ani na rozdelenia s nekonečným rozptylom.

Zákon **veľkých čísel** je odlišný výsledok: za vhodných predpokladov sa výberový priemer s rastúcou veľkosťou vzorky ľubovoľne približuje k &mu; skutočnému priemeru populácie. Nezaručuje presnú rovnosť pri konečnej vzorke.

## Kovariancia a korelácia

Jednou z úloh dátovej vedy je hľadať vzťahy medzi údajmi. Hovoríme, že dve postupnosti **korelujú** keď vykazujú podobné správanie v rovnakom čase, t. j. buď stúpajú/alebo súčasne klesajú, prípadne jedna postupnosť stúpa, keď druhá klesá, a naopak. Inými slovami, medzi týmito dvoma postupnosťami zrejme existuje určitý vzťah.

> Samotná korelácia nedokazuje príčinnú súvislosť. Súvislosť môžu vytvoriť mätúce premenné, skreslenie výberom aj náhoda. Skôr než začnete koreláciu interpretovať, vykreslite údaje a preskúmajte, ako boli získané.

 Matematicky je hlavným pojmom vyjadrujúcim vzťah medzi dvoma náhodnými premennými **kovariancia**, ktorá sa vypočíta takto: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Vypočítame odchýlku oboch premenných od ich priemerných hodnôt a potom tieto odchýlky vynásobíme. Ak sa obe premenné odchyľujú rovnakým smerom, súčin bude vždy kladný a prispeje ku kladnej kovariancii. Ak sa obe premenné odchyľujú nesúladne (t. j. jedna klesne pod priemer, keď druhá stúpne nad priemer), vždy dostaneme záporné hodnoty, ktoré prispejú k zápornej kovariancii. Ak odchýlky nie sú závislé, ich súčet bude približne nula.

Kovariancia závisí od jednotiek merania. Vydelením oboma štandardnými odchýlkami získame **Pearsonovu koreláciu**, s hodnotou od -1 do 1, keď majú obe premenné nenulový rozptyl. Hodnoty 1 a -1 označujú dokonalý kladný a záporný lineárny vzťah; hodnota 0 znamená, že neexistuje lineárny vzťah, **nie však nezávislosť**. Napríklad X a X² môžu mať pri symetrickom rozdelení X nulovú koreláciu, hoci sú závislé.

**Príklad**: Koreláciu medzi hmotnosťou a výškou bejzbalových hráčov môžeme vypočítať z vyššie uvedeného súboru údajov:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Dostaneme **korelačnú maticu** ako je táto:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> V korelačnej matici C je C<sub>ij</sub> korelácia medzi premennými S<sub>i</sub> a S<sub>j</sub>. Hodnoty na diagonále sú 1, ak má premenná nenulový rozptyl a dostatok platných pozorovaní. Pri konštantných stĺpcoch alebo nedostatočnom počte pozorovaní môžu byť hodnoty (`NaN`) nedefinované.

V našom prípade hodnota 0,53 naznačuje určitú koreláciu medzi hmotnosťou a výškou človeka. Na vizuálne znázornenie vzťahu môžeme vykresliť aj jednu hodnotu v závislosti od druhej:

![Vzťah medzi hmotnosťou a výškou](../../../../translated_images/sk/weight-height-relationship.3f06bde4ca2aba99.webp)

> Ďalšie príklady korelácie a kovariancie nájdete v [sprievodnom notebooku](notebook.ipynb).

## Záver

V tejto časti sme sa naučili:

* základné štatistické vlastnosti údajov, napríklad priemer, rozptyl, modus a kvartily
* rôzne rozdelenia náhodných premenných vrátane normálneho rozdelenia
* ako zisťovať koreláciu medzi rôznymi vlastnosťami
* ako pomocou štatistických testov posúdiť dôkazy v prospech hypotéz bez toho, aby sme ich vydávali za dôkaz,
* ako vypočítať intervaly spoľahlivosti náhodnej premennej na základe výberovej vzorky

Toto určite nie je úplný zoznam tém z oblasti pravdepodobnosti a štatistiky, ale malo by vám to poskytnúť dobrý základ pre tento kurz.

## 🚀 Výzva

Pomocou ukážkového kódu v notebooku otestujte aj ďalšie hypotézy, že: 

1. Prví basemani sú starší než druhí basemani
2. Prví basemani sú vyšší než hráči na pozícii tretieho basemana
3. Hráči na pozícii shortstop sú vyšší než druhí basemani

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Opakovanie a samoštúdium

Pravdepodobnosť a štatistika sú natoľko rozsiahle témy, že si zaslúžia vlastný kurz. Ak chcete preniknúť hlbšie do teórie, môžete pokračovať čítaním niektorej z nasledujúcich kníh:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) z New York University má skvelé poznámky z prednášok [Pravdepodobnosť a štatistika pre dátovú vedu](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (dostupné online)
1. [Peter a Andrew Bruceovci. Praktická štatistika pre dátových vedcov.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[ukážkový kód v R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Štatistika pre dátovú vedu](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[ukážkový kód v R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Zadanie

[Malá štúdia diabetu](assignment.md)

## Poďakovanie

Túto lekciu vytvoril s ♥️ [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->