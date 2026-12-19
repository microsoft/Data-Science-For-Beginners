# Kratek uvod v statistiko in verjetnost

|![ Sketchnote avtorja [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistika in verjetnost - _Sketchnote avtorja [@nitya](https://twitter.com/nitya)_ |

Statistika in teorija verjetnosti sta tesno povezani področji matematike, ki sta zelo pomembni za podatkovno znanost. S podatki je mogoče delati tudi brez poglobljenega znanja matematike, vendar je vseeno dobro poznati vsaj nekaj osnovnih pojmov. Tukaj bomo predstavili kratek uvod, ki vam bo pomagal začeti.

[![Uvodni videoposnetek](../../../../translated_images/sl/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Učni cilji in predznanje

Uporabite povprečja in grafe za povzemanje podatkov, previdno interpretirajte intervale zaupanja in vrednosti p ter razlikujte med linearno korelacijo in vzročnostjo. Za branje zadostujeta poznavanje lekcije 03 in osnovnega računanja. Za vajo v Pythonu upoštevajte osrednji [vodnik za namestitev](../../INSTALLATION.md) in zaženite glavni zvezek iz tega imenika (referenčna naloga iz `solution`).

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Verjetnost in slučajne spremenljivke

**Verjetnost** je število med 0 in 1, ki izraža, kako verjeten je **dogodek** . Določimo jo kot število ugodnih izidov (ki vodijo do dogodka), deljeno s skupnim številom izidov, če so vsi izidi enako verjetni. Če na primer vržemo kocko, je verjetnost, da dobimo sodo število, 3/6 = 0.5.

Ko govorimo o dogodkih, uporabljamo **slučajne spremenljivke**. Slučajna spremenljivka, ki predstavlja število, dobljeno pri metu kocke, bi na primer zavzela vrednosti od 1 do 6. Množico števil od 1 do 6 imenujemo **vzorčni prostor**. Govorimo lahko o verjetnosti, da slučajna spremenljivka zavzame določeno vrednost, na primer P(X=3)=1/6.

Slučajna spremenljivka v prejšnjem primeru je **diskretna**, ker ima števni vzorčni prostor, tj. obstajajo posamezne vrednosti, ki jih lahko naštejemo. Včasih je vzorčni prostor interval realnih števil ali celotna množica realnih števil. Takšne spremenljivke imenujemo **zvezne**. Dober primer je čas prihoda avtobusa.

## Verjetnostna porazdelitev

Pri diskretnih slučajnih spremenljivkah lahko verjetnost vsakega dogodka preprosto opišemo s funkcijo P(X). Za vsako vrednost *s* iz vzorčnega prostora *S* vrne število od 0 do 1, tako da je vsota vseh vrednosti P(X=s) za vse dogodke enaka 1.

Najbolj znana diskretna porazdelitev je **enakomerna porazdelitev**, pri kateri ima vzorčni prostor N elementov, verjetnost vsakega od njih pa je enaka 1/N. 

Težje je opisati verjetnostno porazdelitev zvezne spremenljivke, katere vrednosti prihajajo iz nekega intervala [a,b]ali celotne množice realnih števil &Ropf;. Oglejmo si čas prihoda avtobusa. Za vsak natančno določen čas prihoda *t*, je verjetnost, da avtobus prispe natanko takrat, dejansko enaka 0!

> Zdaj veste, da se dogodki z verjetnostjo 0 zgodijo, in to zelo pogosto! Vsaj ob vsakem prihodu avtobusa!

Govorimo lahko le o verjetnosti, da vrednost spremenljivke pade v dani interval, npr. P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). V tem primeru je verjetnostna porazdelitev opisana s **funkcijo gostote verjetnosti** p(x), tako da velja

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/sl/probability-density.a8aad29f17a14afb.webp)
  
Zvezni ustreznici enakomerne porazdelitve pravimo **zvezna enakomerna porazdelitev**, ki je definirana na končnem intervalu. Verjetnost, da vrednost X pade v interval dolžine l, je sorazmerna z l in narašča do 1.

Druga pomembna porazdelitev je **normalna porazdelitev**, o kateri bomo podrobneje govorili spodaj.

## Povprečje, varianca in standardni odklon

Recimo, da opazujemo n vrednosti slučajne spremenljivke X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Njihovo **povprečje** (ali **aritmetična sredina**) je (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Povprečju populacije pravimo tudi **pričakovana vrednost**, označena z **E**(X). Ob ustreznih predpostavkah o vzorčenju se vzorčno povprečje z večanjem vzorca približuje tej pričakovani vrednosti; k tem predpostavkam se bomo vrnili pri zakonu velikih števil.

> Pokazati je mogoče, da je za katero koli diskretno porazdelitev z vrednostmi {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} in pripadajočimi verjetnostmi p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>pričakovana vrednost enaka E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Da ugotovimo, kako razpršene so vrednosti, lahko izračunamo varianco &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, kjer je &mu; povprečje zaporedja. Vrednost &sigma; imenujemo **standardni odklon**, vrednost &sigma;<sup>2</sup> pa imenujemo **varianca**.

Ta formula opisuje varianco opazovanih vrednosti (privzeta možnost v NumPy). Ko iz vzorca ocenjujemo varianco populacije, uporabimo vzorčno varianco z imenovalcem `n - 1`; pandas `var()` in `std()` privzeto uporabljata ta dogovor. Varianca ima kvadratne enote, standardni odklon pa prvotne enote.

## Modus, mediana in kvartili

Povprečje včasih ne predstavlja ustrezno »tipične« vrednosti: nekaj skrajnih opazovanj ga lahko precej spremeni. **Mediana** je srednja vrednost po razvrščanju; pri sodem številu opazovanj običajno izračunamo povprečje obeh srednjih vrednosti. Vsaj polovica opazovanj je manjših od mediane ali enakih njej in vsaj polovica je večjih od nje ali enakih njej.

Za razumevanje porazdelitve podatkov je koristno govoriti o **kvartilih**:

* Prvi kvartil oziroma Q1 je vrednost, pod katero leži 25 % podatkov
* Tretji kvartil oziroma Q3 je vrednost, pod katero leži 75 % podatkov

Razmerje med mediano in kvartili lahko grafično prikažemo z diagramom, imenovanim **škatlasti diagram**:

<img src="../../../../translated_images/sl/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Tukaj izračunamo tudi **interkvartilni razmik** IQR=Q3-Q1 in tako imenovane **osamelce** – vrednosti, ki ležijo zunaj meja [Q1-1.5*IQR,Q3+1.5*IQR].

Najpogosteje opažena vrednost je **modus** ki je uporaben za kategorične podatke, kot so najljubše barve. Če je rdeča kodirana z 1, modra pa z 2, povprečje teh kod ne opisuje smiselne najljubše barve, saj so kode poljubne oznake. Modus je najbolj priljubljena barva. Če si največjo pogostost delita dve ali več barv, obstaja več modusov.

## Podatki iz resničnega sveta

Ko analiziramo podatke iz resničnega življenja, ti pogosto niso slučajne spremenljivke v pravem pomenu besede, saj ne izvajamo poskusov z neznanim rezultatom. Oglejmo si na primer ekipo igralcev bejzbola in njihove telesne podatke, kot so višina, teža in starost. Ta števila niso povsem naključna, vendar lahko še vedno uporabimo iste matematične pojme. Zaporedje telesnih tež ljudi lahko na primer obravnavamo kot zaporedje vrednosti neke slučajne spremenljivke. Spodaj je zaporedje tež dejanskih igralcev bejzbola iz lige [Major League Baseball](http://mlb.mlb.com/index.jsp), povzeto iz [te podatkovne zbirke](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (zaradi preglednosti je prikazanih le prvih 20 vrednosti):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Opomba**: Primer dela s to podatkovno zbirko si oglejte v [priloženem zvezku](notebook.ipynb). V tej lekciji je tudi več izzivov, ki jih lahko rešite tako, da v zvezek dodate kodo. Če niste prepričani, kako delati s podatki, ne skrbite – k delu s podatki v Pythonu se bomo vrnili pozneje. Če ne veste, kako zagnati kodo v Jupyter Notebooku, si oglejte [ta članek](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Tukaj je škatlasti diagram, ki prikazuje povprečje, mediano in kvartile naših podatkov:

![Škatlasti diagram telesnih tež](../../../../translated_images/sl/weight-boxplot.1dbab1c03af26f8a.webp)

Ker naši podatki vsebujejo informacije o različnih **vlogah**, igralcev, lahko izdelamo tudi škatlasti diagram po vlogah – tako dobimo predstavo o tem, kako se vrednosti parametrov razlikujejo med vlogami. Tokrat bomo obravnavali višino:

![Škatlasti diagram po vlogah](../../../../translated_images/sl/boxplot_byrole.036b27a1c3f52d42.webp)

Ta diagram kaže, da so igralci na prvi bazi v tem vzorcu v povprečju višji od igralcev na drugi bazi. Pozneje bomo razliko preverili bolj formalno ter navedli predpostavke in omejitve te primerjave.

> Verjetnostni model nam lahko pomaga razmišljati o opazovanjih, vendar moramo upoštevati, kako so bili podatki zbrani. Zapisi so lahko odvisni ali nereprezentativni. Uporaba statistične metode sama po sebi še ne zagotavlja zanesljivosti napovedi.

Porazdelitev naših podatkov lahko prikažemo z grafom, imenovanim **histogram**. Vodoravna os prikazuje več različnih intervalov telesne teže (tako imenovanih **razredov**), navpična os pa kaže, kolikokrat je vrednost vzorca naše slučajne spremenljivke padla v posamezni interval. 

![Histogram podatkov iz resničnega sveta](../../../../translated_images/sl/weight-histogram.bfd00caf7fc30b14.webp)

Iz tega histograma je razvidno, da so vse vrednosti zgoščene okoli določene povprečne teže in da se z oddaljevanjem od nje takšne vrednosti pojavljajo vse redkeje. Zelo malo verjetno je torej, da bi se teža igralca bejzbola močno razlikovala od povprečne teže. Varianca tež kaže, v kolikšni meri se teže verjetno razlikujejo od povprečja.

> Druga populacija, na primer univerzitetni študenti, ima lahko drugačno povprečje, varianco **in obliko porazdelitve**. Model, naučen na igralcih bejzbola, ni samodejno primeren za to populacijo. To je eden od razlogov, zakaj moramo preveriti, kdo je zastopan v podatkovni zbirki.
>
## Normalna porazdelitev

Zgoraj prikazana porazdelitev tež je zelo značilna in številne meritve iz resničnega sveta sledijo enaki vrsti porazdelitve, vendar z drugačnim povprečjem in varianco. Ta porazdelitev se imenuje **normalna porazdelitev**, in ima zelo pomembno vlogo v statistiki.

Normalna porazdelitev je uporaben približek za nekatere meritve, ne pa pravilo, ki mu sledijo vse meritve. Ko preverimo ustreznost tega približka, lahko simuliramo teže z uporabo opazovanega povprečja in standardnega odklona:

```python
samples = np.random.normal(mean,std,1000)
``` 

Če narišemo histogram ustvarjenih vzorcev, dobimo sliko, zelo podobno zgornji. Če povečamo število vzorcev in razredov, lahko dobimo sliko normalne porazdelitve, ki je še bližje idealni:

![Normalna porazdelitev s povprečjem 0 in standardnim odklonom 1](../../../../translated_images/sl/normal-histogram.dfae0d67c202137d.webp)

*Normalna porazdelitev s povprečjem 0 in standardnim odklonom 1*

## Intervali zaupanja

Ko govorimo o težah igralcev bejzbola, predpostavljamo, da obstaja neka **slučajna spremenljivka W** ki ustreza idealni verjetnostni porazdelitvi tež vseh igralcev bejzbola (tako imenovane **populacije**). Naše zaporedje tež ustreza podmnožici vseh igralcev bejzbola, ki jo imenujemo **vzorec**. Zanimivo vprašanje je, ali lahko poznamo parametre porazdelitve W, tj. povprečje in varianco populacije.

Najpreprostejši odgovor bi bil, da izračunamo povprečje in varianco našega vzorca. Vendar se lahko zgodi, da naš naključni vzorec ne predstavlja natančno celotne populacije. Zato je smiselno govoriti o **intervalu zaupanja**.

> Postopek za **95-odstotni interval zaupanja** bi ob izpolnjenih predpostavkah pri približno 95 % ponovljenih neodvisnih vzorcev ustvaril interval, ki vsebuje nespremenljivo povprečje populacije. To ne pomeni, da je 95 % igralcev znotraj intervala ali da že izračunani interval z 95-odstotno verjetnostjo vsebuje povprečje.

Pri ponovljenih vzorcih se vzorčno povprečje in krajišči intervala spreminjajo; povprečje populacije &mu; pa ne. Potrebujemo reprezentativen postopek vzorčenja in ustrezne predpostavke o neodvisnosti. Ozek interval ne more odpraviti pristranskosti pri vzorčenju.

Zvezek uporablja **Studentov interval t**. Pri neodvisnih normalno porazdeljenih opazovanjih standardizirano vzorčno povprečje, izračunano z ocenjenim standardnim odklonom, sledi Studentovi porazdelitvi t. Pri drugih populacijah je to lahko približek; preverite velikost vzorca, asimetrijo in odvisnost.

> **Zanimivost**: Studentova porazdelitev je poimenovana po matematiku Williamu Sealyju Gossetu, ki je svoj članek objavil pod psevdonimom »Student«. Delal je v pivovarni Guinness in po eni od razlag njegov delodajalec ni želel, da bi širša javnost izvedela, da za ugotavljanje kakovosti surovin uporabljajo statistične teste.

Za stopnjo zaupanja p vzamemo pozitivni `(1+p)/2` kvantil Studentove t-porazdelitve z `n-1` stopnjami prostosti. Interval je X&pm;A*D/&radic;n, kjer je X vzorčno povprečje, D pa vzorčni standardni odklon.

> **Opomba**: Izpuščamo tudi razpravo o pomembnem pojmu [stopnje prostosti](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), ki je pomemben v povezavi s Studentovo porazdelitvijo. Za poglobljeno razumevanje tega pojma si lahko ogledate obširnejše učbenike statistike.

Primer izračuna intervala zaupanja za uteži in višine je podan v [priloženih zvezkih](notebook.ipynb).

| p | Povprečna teža |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Uteži so podane v funtih, višine pa v palcih. Priložena datoteka TSV vsebuje **višino pred težo**. Manjkajočo utež izpustimo, namesto da bi si izmislili vrednost na podlagi predhodnega igralca; v te intervale je vključenih 1.033 izmerjenih uteži.

Opazimo, da je interval zaupanja širši, čim višja je stopnja zaupanja. 

## Preizkušanje hipotez 

V našem naboru podatkov o igralcih bejzbola so igralci razdeljeni v različne vloge, ki so povzete spodaj (oglejte si [priloženi zvezek](notebook.ipynb) in si oglejte, kako je mogoče izračunati to tabelo):

| Vloga | Višina | Teža | Število |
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

Opazimo lahko, da je povprečna višina igralcev na prvi bazi večja kot pri igralcih na drugi bazi. Zato bi nas lahko zamikalo skleniti, da so **igralci na prvi bazi višji od igralcev na drugi bazi**.

> Ta trditev se imenuje **hipoteza**, ker ne vemo, ali je dejansko resnična.

Vendar ni vedno očitno, ali lahko pridemo do takega sklepa. Iz zgornje razprave vemo, da je z vsakim povprečjem povezan interval zaupanja, zato je ta razlika lahko zgolj statistična napaka. Za preizkušanje hipoteze potrebujemo bolj formalno metodo.

Ločeno izračunajmo intervala zaupanja za višine igralcev na prvi in drugi bazi:

| Stopnja zaupanja | Igralci na prvi bazi | Igralci na drugi bazi |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Prikazana intervala se ne prekrivata, kar nakazuje razliko. Primerjava ločenih intervalov ni enaka preizkušanju razlike in nobeden od teh pristopov ne dokazuje trditve o vseh igralcih ali celotni populaciji.

Natančneje, preveriti želimo, ali sta **dve verjetnostni porazdelitvi enaki**, ali pa imata vsaj enake parametre. Glede na porazdelitev moramo za to uporabiti različne preizkuse. Če vemo, da sta naši porazdelitvi normalni, lahko uporabimo **[Studentov t-preizkus](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Tukaj uporabimo **Welchov t-preizkus za dva vzorca**, ki ne predpostavlja enakih varianc populacij. Njegova ničelna hipoteza pravi, da sta povprečni višini obeh populacij enaki. Vrednost t-statistike izraža opaženo razliko povprečij glede na ocenjeno standardno napako.

Funkcija `ttest_ind(..., equal_var=False)` iz knjižnice SciPy vrne t-statistiko in dvostransko vrednost p. Vrednost p je verjetnost, **ob predpostavki, da velja ničelna hipoteza in da so izpolnjene predpostavke preizkusa,**, da dobimo rezultat, ki je vsaj tako skrajen kot opaženi. To ni verjetnost, da je ničelna hipoteza resnična. Stopnjo značilnosti izberite pred preizkusom ter poleg vrednosti p navedite tudi razliko v palcih.

Primerjava višin igralcev na prvi in drugi bazi nam na primer da naslednje rezultate: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Majhna vrednost p je ob upoštevanju predpostavk preizkusa dokaz proti enakosti povprečnih višin. Igralci na prvi bazi so v tem vzorcu v povprečju približno 2,64 palca višji. Ta opazovalna primerjava ne dokazuje, da igranje na določenem položaju povzroča razliko v višini.

Preizkusiti bi morda želeli tudi različne druge hipoteze, na primer:

* Preveriti, ali so opaženi podatki skladni z določeno porazdelitvijo; če ničelne hipoteze ne zavrnemo, to še ne dokazuje, da je porazdelitev ustrezna.
* Preizkusiti populacijsko povprečje glede na določeno vrednost
* Primerjati povprečja več vzorcev (npr. kakšna je razlika v ravni sreče med različnimi starostnimi skupinami)

## Zakon velikih števil in centralni limitni izrek

Izrek **centralne limite** pojasnjuje, zakaj se pri povprečjih pojavijo normalni približki. Za neodvisna, enako porazdeljena opazovanja s končnim povprečjem &mu; in končno pozitivno varianco &sigma;<sup>2</sup>, standardizirano vzorčno povprečje z naraščanjem N konvergira k normalni porazdelitvi. Pri dovolj velikem N je vzorčno povprečje `(X₁ + ... + Xₙ)/N` približno normalno porazdeljeno s povprečjem &mu; in varianco &sigma;<sup>2</sup>/N.

> To se nanaša na porazdelitev ponavljajočih se vzorčnih povprečij, ne pa na porazdelitev izvornih opazovanj. Brez dodatnih pogojev ne velja za poljubna odvisna opazovanja ali porazdelitve z neskončno varianco.

Zakon **velikih števil** je drugačen rezultat: ob ustreznih predpostavkah se vzorčno povprečje poljubno približa vrednosti &mu; z naraščanjem velikosti vzorca. Ne zagotavlja natančne enakosti pri končnem vzorcu.

## Kovarianca in korelacija

Ena od nalog podatkovne znanosti je iskanje povezav med podatki. Rečemo, da dve zaporedji **korelirata,** kadar se obnašata podobno, tj. se njune vrednosti bodisi hkrati povečujejo/zmanjšujejo ali pa se vrednost enega zaporedja povečuje, ko se vrednost drugega zmanjšuje, in obratno. Z drugimi besedami, zdi se, da obstaja neka povezava med zaporedjema.

> Korelacija sama po sebi ne dokazuje vzročne povezave. Povezavo lahko povzročijo moteče spremenljivke, pristranskost pri izbiri ali naključje. Pred razlago korelacije prikažite podatke in preverite, kako so bili zbrani.

 V matematiki je glavni pojem, ki izraža povezavo med dvema slučajnima spremenljivkama, **kovarianca**, ki se izračuna takole: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Izračunamo odmik obeh spremenljivk od njunih povprečnih vrednosti in nato zmnožek teh odklonov. Če obe spremenljivki odstopata v isto smer, je zmnožek vedno pozitiven, kar sešteje v pozitivno kovarianco. Če spremenljivki odstopata neusklajeno, (tj. ena pade pod povprečje, ko se druga dvigne nad povprečje,)dobimo vedno negativne vrednosti, ki se seštejejo v negativno kovarianco. Če odmika nista odvisna, se njuna zmnožka seštejejo v vrednost približno nič.

Kovarianca je odvisna od merskih enot. Če jo delimo z obema standardnima odklonoma, dobimo **Pearsonov korelacijski koeficient**, med -1 in 1, kadar imata obe spremenljivki neničelno varianco. Vrednosti 1 in -1 pomenita popolno pozitivno oziroma negativno linearno povezavo; 0 pomeni, da linearne povezave ni, **ne pa neodvisnosti**. Na primer, spremenljivki X in X² sta lahko pri simetrični porazdelitvi spremenljivke X nekorelirani, vendar odvisni.

**Primer**: Izračunamo lahko korelacijo med težo in višino igralcev bejzbola iz zgoraj omenjenega nabora podatkov:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Dobimo **korelacijsko matriko,** kot je ta:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> V korelacijski matriki C je C<sub>ij</sub> korelacija med spremenljivkama S<sub>i</sub> in S<sub>j</sub>. Diagonalni elementi so enaki 1, kadar ima spremenljivka neničelno varianco in dovolj veljavnih opazovanj. Pri konstantnih stolpcih ali stolpcih z nezadostnim številom opazovanj so lahko vrednosti (`NaN`) nedoločene.

V našem primeru vrednost 0,53 kaže, da sta teža in višina osebe nekoliko korelirani. Povezavo lahko tudi ponazorimo z razsevnim diagramom ene vrednosti glede na drugo:

![Povezava med težo in višino](../../../../translated_images/sl/weight-height-relationship.3f06bde4ca2aba99.webp)

> Več primerov korelacije in kovariance najdete v [priloženem zvezku](notebook.ipynb).

## Zaključek

V tem razdelku smo spoznali:

* osnovne statistične lastnosti podatkov, kot so povprečje, varianca, modus in kvartili
* različne porazdelitve slučajnih spremenljivk, vključno z normalno porazdelitvijo
* kako ugotoviti korelacijo med različnimi lastnostmi
* kako s statističnimi preizkusi oceniti dokaze za hipoteze, ne da bi jih razglasili za dokazane,
* kako iz vzorčnih podatkov izračunati intervale zaupanja za slučajno spremenljivko

Čeprav to nikakor ni izčrpen seznam tem s področja verjetnosti in statistike, bi moralo zadostovati za dober začetek tega predmeta.

## 🚀 Izziv

Uporabite vzorčno kodo v zvezku za preizkus drugih hipotez: 

1. Igralci na prvi bazi so starejši od igralcev na drugi bazi
2. Igralci na prvi bazi so višji od igralcev na tretji bazi
3. Igralci na kratkem polju so višji od igralcev na drugi bazi

## [Preverjanje znanja po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Ponovitev in samostojno učenje

Verjetnost in statistika sta tako obsežni področji, da si zaslužita lasten predmet. Če želite poglobiti teoretično znanje, lahko nadaljujete z branjem nekaterih naslednjih knjig:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) z Univerze v New Yorku ima odlične zapiske s predavanj [Verjetnost in statistika za podatkovno znanost](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (na voljo na spletu)
1. [Peter in Andrew Bruce. Praktična statistika za podatkovne znanstvenike.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[vzorčna koda v R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistika za podatkovno znanost](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[vzorčna koda v R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Naloga

[Majhna študija o sladkorni bolezni](assignment.md)

## Zasluge

To učno lekcijo je z ljubeznijo pripravil [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->