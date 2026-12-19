# Kratak uvod u statistiku i vjerojatnost

|![ Sketchnote autora [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistika i vjerojatnost – _Sketchnote autorice [@nitya](https://twitter.com/nitya)_ |

Teorija statistike i vjerojatnosti dva su vrlo povezana područja matematike koja su vrlo važna za znanost o podacima. Podacima je moguće rukovati bez dubokog poznavanja matematike, ali ipak je bolje poznavati barem neke osnovne pojmove. Ovdje ćemo dati kratak uvod koji će vam pomoći da započnete.

[![Uvodni videozapis](../../../../translated_images/hr/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Ciljevi učenja i preduvjeti

Koristite prosjeke i grafikone za sažimanje podataka, pažljivo tumačite intervale pouzdanosti i p-vrijednosti te razlikujte linearnu korelaciju od uzročnosti. Za čitanje je dovoljno poznavanje lekcije 03 i osnovnih aritmetičkih operacija. Za vježbanje Pythona slijedite korijenski [vodič za instalaciju](../../INSTALLATION.md) i pokrenite glavnu bilježnicu iz ovog direktorija (referentni zadatak iz `solution`).

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Vjerojatnost i slučajne varijable

**Vjerojatnost** je broj između 0 i 1 koji izražava koliko je vjerojatan neki **događaj** . Definira se kao broj povoljnih ishoda (koji dovode do događaja), podijeljen s ukupnim brojem ishoda, uz pretpostavku da su svi ishodi jednako vjerojatni. Primjerice, kada bacimo kocku, vjerojatnost da dobijemo paran broj iznosi 3/6 = 0.5.

Kad govorimo o događajima, koristimo se pojmom **slučajne varijable**. Primjerice, slučajna varijabla koja predstavlja broj dobiven bacanjem kocke može poprimiti vrijednosti od 1 do 6. Skup brojeva od 1 do 6 naziva se **prostorom uzorka**. Možemo govoriti o vjerojatnosti da slučajna varijabla poprimi određenu vrijednost, na primjer P(X=3)=1/6.

Slučajna varijabla iz prethodnog primjera naziva se **diskretnom**, jer ima prebrojiv prostor uzorka, odnosno postoje zasebne vrijednosti koje se mogu nabrojiti. U nekim slučajevima prostor uzorka obuhvaća raspon realnih brojeva ili cijeli skup realnih brojeva. Takve se varijable nazivaju **neprekidnima**. Dobar je primjer vrijeme dolaska autobusa.

## Razdioba vjerojatnosti

U slučaju diskretnih slučajnih varijabli lako je opisati vjerojatnost svakog događaja funkcijom P(X). Za svaku vrijednost *s* iz prostora uzorka *S* ona će dati broj od 0 do 1, tako da zbroj svih vrijednosti P(X=s) za sve događaje bude 1.

Najpoznatija diskretna razdioba jest **jednolika razdioba**, u kojoj prostor uzorka ima N elemenata, a vjerojatnost svakog od njih jednaka je 1/N. 

Teže je opisati razdiobu vjerojatnosti neprekidne varijable čije vrijednosti dolaze iz nekog intervala [a,b], ili cijelog skupa realnih brojeva &Ropf;. Razmotrimo vrijeme dolaska autobusa. Zapravo, za svako točno vrijeme dolaska *t*, vjerojatnost da autobus stigne upravo u to vrijeme iznosi 0!

> Sada znate da se događaji s vjerojatnošću 0 ipak događaju, i to vrlo često! barem svaki put kada autobus stigne!

Možemo govoriti samo o vjerojatnosti da varijabla poprimi vrijednost unutar zadanog intervala, npr. P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). U tom se slučaju razdioba vjerojatnosti opisuje funkcijom gustoće vjerojatnosti **funkcijom gustoće vjerojatnosti** p(x), takvom da vrijedi

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/hr/probability-density.a8aad29f17a14afb.webp)
  
Neprekidni analog jednolike razdiobe naziva se **neprekidna jednolika razdioba**, i definiran je na konačnom intervalu. Vjerojatnost da vrijednost X pripada intervalu duljine l proporcionalna je duljini l i raste do 1.

Još jedna važna razdioba jest **normalna razdioba**, o kojoj ćemo detaljnije govoriti u nastavku.

## Aritmetička sredina, varijanca i standardna devijacija

Pretpostavimo da opažamo n vrijednosti slučajne varijable X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Njihova je **aritmetička sredina** (ili **prosjek**) jednak (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Sredina populacije naziva se i **očekivanjem**, i označava se s **E**(X). Uz odgovarajuće pretpostavke o uzorkovanju, aritmetička sredina uzorka približava se tom očekivanju kako se uzorak povećava; tim ćemo se pretpostavkama vratiti u zakonu velikih brojeva.

> Može se pokazati da za svaku diskretnu razdiobu s vrijednostima {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} i odgovarajućim vjerojatnostima p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, očekivanje iznosi E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Kako bismo utvrdili koliko su vrijednosti raspršene, možemo izračunati varijancu &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, pri čemu je &mu; aritmetička sredina niza. Vrijednost &sigma; naziva se **standardnom devijacijom**, , a &sigma;<sup>2</sup> naziva se **varijancom**.

Ta formula opisuje varijancu opaženih vrijednosti (zadana vrijednost biblioteke NumPy). Pri procjeni varijance populacije na temelju uzorka koristite varijancu uzorka, čiji je nazivnik `n - 1`; pandas `var()` i `std()` zadano koriste ovu konvenciju. Varijanca ima jedinice na kvadrat, a standardna devijacija ima izvorne jedinice.

## Mod, medijan i kvartili

Ponekad aritmetička sredina ne predstavlja dovoljno dobro „tipičnu” vrijednost: nekoliko ekstremnih opažanja može je znatno pomaknuti. Taj je pokazatelj **medijan** srednja vrijednost nakon sortiranja; ako je broj opažanja paran, obično izračunamo prosjek dviju srednjih vrijednosti. Najmanje polovica opažanja nalazi se na toj vrijednosti ili ispod nje, a najmanje polovica na toj vrijednosti ili iznad nje, uključujući jednake vrijednosti.

Kako bismo bolje razumjeli razdiobu podataka, korisno je govoriti o **kvartilima**:

* Prvi kvartil, odnosno Q1, vrijednost je ispod koje se nalazi 25 % podataka
* Treći kvartil, odnosno Q3, vrijednost je ispod koje se nalazi 75 % podataka

Odnos medijana i kvartila možemo grafički prikazati dijagramom koji se naziva **kutijasti dijagram**:

<img src="../../../../translated_images/hr/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Ovdje izračunavamo i **interkvartilni raspon** IQR=Q3-Q1 te takozvane **iznimne vrijednosti** – vrijednosti koje se nalaze izvan granica [Q1-1.5*IQR,Q3+1.5*IQR].

Mod **je** najčešće opažena vrijednost i koristan je za kategorijske podatke, kao što su omiljene boje. Ako crvenu označimo s 1, a plavu s 2, aritmetička sredina tih kodova ne predstavlja smislenu omiljenu boju; kodovi su proizvoljne oznake. Mod je najpopularnija boja. Ako dvije ili više boja imaju jednak najveći broj pojavljivanja, postoji više modova.

## Podaci iz stvarnog svijeta

Kada analiziramo podatke iz stvarnog života, oni često nisu slučajne varijable u strogom smislu, jer ne provodimo pokuse s nepoznatim ishodom. Razmotrimo, primjerice, skupinu bejzbolskih igrača i njihove tjelesne podatke, kao što su visina, težina i dob. Ti brojevi nisu baš slučajni, ali i dalje možemo primijeniti iste matematičke pojmove. Primjerice, niz težina ljudi možemo smatrati nizom vrijednosti dobivenih iz neke slučajne varijable. U nastavku je niz težina stvarnih bejzbolskih igrača iz [Major League Baseballa](http://mlb.mlb.com/index.jsp), preuzetih iz [ovog skupa podataka](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (radi praktičnosti prikazano je samo prvih 20 vrijednosti):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Napomena**: Primjer rada s ovim skupom podataka možete pogledati u [pratećoj bilježnici](notebook.ipynb). U ovoj lekciji nalazi se i niz zadataka koje možete riješiti dodavanjem koda u tu bilježnicu. Ako niste sigurni kako rukovati podacima, ne brinite – kasnije ćemo se vratiti radu s podacima u Pythonu. Ako ne znate kako pokrenuti kod u Jupyter Notebooku, pogledajte [ovaj članak](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Evo kutijastog dijagrama koji prikazuje aritmetičku sredinu, medijan i kvartile naših podataka:

![Kutijasti dijagram težina](../../../../translated_images/hr/weight-boxplot.1dbab1c03af26f8a.webp)

Budući da naši podaci sadrže informacije o različitim igračkim **pozicijama**, možemo izraditi i kutijasti dijagram prema poziciji – tako ćemo steći predodžbu o tome kako se vrijednosti parametara razlikuju među pozicijama. Ovaj ćemo put razmotriti visinu:

![Kutijasti dijagram prema poziciji](../../../../translated_images/hr/boxplot_byrole.036b27a1c3f52d42.webp)

Ovaj dijagram upućuje na to da su prva bazaši u ovom uzorku u prosjeku viši od druga bazaša. Kasnije ćemo formalnije ispitati tu razliku, uz navođenje pretpostavki i ograničenja te usporedbe.

> Model vjerojatnosti može nam pomoći pri razmatranju opažanja, ali moramo uzeti u obzir kako su podaci prikupljeni. Zapisi mogu biti zavisni ili nereprezentativni. Sama primjena statističke metode ne čini predviđanje pouzdanim.

Kako bismo vidjeli kakva je razdioba naših podataka, možemo nacrtati graf koji se naziva **histogram**. Na osi X nalazit će se različiti intervali težine (takozvani **razredi**), a okomita os prikazivat će koliko se puta uzorak naše slučajne varijable našao unutar određenog intervala. 

![Histogram podataka iz stvarnog svijeta](../../../../translated_images/hr/weight-histogram.bfd00caf7fc30b14.webp)

Iz ovog histograma možete vidjeti da su sve vrijednosti grupirane oko određene srednje težine, a što se više udaljavamo od te težine, to se rjeđe susreću težine tih vrijednosti. Drugim riječima, vrlo je malo vjerojatno da će se težina bejzbolskog igrača znatno razlikovati od srednje težine. Varijanca težina pokazuje koliko će se težine vjerojatno razlikovati od srednje vrijednosti.

> Druga populacija, primjerice studenti sveučilišta, može imati drukčiju aritmetičku sredinu, varijancu **i oblik**. Model uvježban na bejzbolskim igračima nije automatski prikladan za tu populaciju. To je jedan od razloga zašto treba provjeriti tko je zastupljen u skupu podataka.
>
## Normalna razdioba

Razdioba težina koju smo vidjeli iznad vrlo je tipična, a mnoga mjerenja iz stvarnog svijeta slijede isti tip razdiobe, ali s drukčijom aritmetičkom sredinom i varijancom. Ta se razdioba naziva **normalnom razdiobom**, i ima vrlo važnu ulogu u statistici.

Normalna razdioba korisna je aproksimacija za neka mjerenja, ali ne slijede sva mjerenja to pravilo. Nakon što provjerimo je li ta aproksimacija primjerena, možemo simulirati težine koristeći opaženu aritmetičku sredinu i standardnu devijaciju:

```python
samples = np.random.normal(mean,std,1000)
``` 

Ako prikažemo histogram generiranih uzoraka, vidjet ćemo sliku vrlo sličnu onoj prikazanoj iznad. Povećamo li broj uzoraka i broj razreda, možemo dobiti prikaz normalne razdiobe koji je bliži idealnom:

![Normalna razdioba sa sredinom=0 i std.dev=1](../../../../translated_images/hr/normal-histogram.dfae0d67c202137d.webp)

*Normalna razdioba sa sredinom=0 i std.dev=1*

## Intervali pouzdanosti

Kada govorimo o težinama bejzbolskih igrača, pretpostavljamo da postoji određena **slučajna varijabla W** koja odgovara idealnoj razdiobi vjerojatnosti težina svih bejzbolskih igrača (takozvana **populacija**). Naš niz težina odgovara podskupu svih bejzbolskih igrača koji nazivamo **uzorkom**. Zanimljivo je pitanje možemo li znati parametre razdiobe varijable W, odnosno aritmetičku sredinu i varijancu populacije.

Najjednostavniji bi odgovor bio izračunati aritmetičku sredinu i varijancu našeg uzorka. Međutim, može se dogoditi da naš slučajni uzorak ne predstavlja točno cijelu populaciju. Stoga ima smisla govoriti o **intervalu pouzdanosti**.

> Interval pouzdanosti od **95 %** dobiva se postupkom koji bi, uz svoje pretpostavke, u oko 95 % ponovljenih neovisnih uzoraka obuhvatio fiksnu aritmetičku sredinu populacije. To ne znači da se 95 % igrača nalazi unutar intervala niti da već izračunati interval ima 95 % vjerojatnosti sadržavati sredinu.

U ponovljenim uzorcima aritmetička sredina uzorka i krajnje vrijednosti intervala variraju; aritmetička sredina populacije &mu; ne varira. Potrebni su nam reprezentativan postupak uzorkovanja i odgovarajuće pretpostavke o neovisnosti. Uzak interval ne može ispraviti pristrano uzorkovanje.

Bilježnica koristi **Studentov t-interval**. Za neovisna opažanja s normalnom razdiobom, standardizirana aritmetička sredina uzorka izračunata pomoću procijenjene standardne devijacije slijedi Studentovu t-razdiobu. Za druge populacije to može biti samo aproksimacija; provjerite veličinu uzorka, asimetriju i zavisnost.

> **Zanimljivost**: Studentova razdioba nazvana je po matematičaru Williamu Sealyju Gossetu, koji je svoj rad objavio pod pseudonimom „Student”. Radio je u pivovari Guinness, a prema jednoj verziji njegov poslodavac nije želio da šira javnost zna kako se statističkim testovima određuje kvaliteta sirovina.

Za razinu pouzdanosti p uzmite pozitivni `(1+p)/2` kvantil A Studentove t-razdiobe sa `n-1` stupnjeva slobode. Interval je X&pm;A*D/&radic;n, gdje je X uzoračka sredina, a D standardna devijacija uzorka.

> **Napomena**: Izostavljamo i raspravu o važnom pojmu [stupnjeva slobode](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), koji je važan u vezi sa Studentovom razdiobom. Za bolje razumijevanje ovog pojma možete pogledati opširnije knjige o statistici.

Primjer izračuna intervala pouzdanosti za težinu i visinu dan je u [pratećim bilježnicama](notebook.ipynb).

| p | Srednja vrijednost težine |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Težine su izražene u funtama, a visine u inčima. Priložena TSV datoteka pohranjuje **najprije visinu, a zatim težinu**. Nedostajuću težinu izostavljamo umjesto da izmišljamo vrijednost na temelju prethodnog igrača; u te intervale uključene su 1 033 zabilježene težine.

Primijetite da je interval pouzdanosti širi što je vjerojatnost pouzdanosti veća. 

## Testiranje hipoteza 

U našem skupu podataka o bejzbolašima postoje različite pozicije igrača, koje su sažete u nastavku (pogledajte [prateću bilježnicu](notebook.ipynb) da biste vidjeli kako se izračunava ova tablica):

| Pozicija | Visina | Težina | Broj |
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

Možemo primijetiti da je prosječna visina igrača na prvoj bazi veća od prosječne visine igrača na drugoj bazi. Stoga bismo mogli doći u napast zaključiti da su **igrači na prvoj bazi viši od igrača na drugoj bazi**.

> Ova se tvrdnja naziva **hipotezom**, jer ne znamo je li to doista točno.

Međutim, nije uvijek očito možemo li donijeti takav zaključak. Iz prethodne rasprave znamo da svaka srednja vrijednost ima pridruženi interval pouzdanosti pa ta razlika može biti tek statistička pogreška. Potreban nam je formalniji način testiranja hipoteze.

Izračunajmo zasebne intervale pouzdanosti za visine igrača na prvoj i drugoj bazi:

| Pouzdanost | Igrači na prvoj bazi | Igrači na drugoj bazi |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Prikazani intervali se ne preklapaju, što upućuje na razliku. Usporedba zasebnih intervala nije isto što i testiranje razlike, a nijedan od ta dva pristupa ne dokazuje tvrdnju o svakom igraču ili cijeloj populaciji.

Formalnije, problem koji rješavamo jest utvrditi jesu li **dvije distribucije vjerojatnosti jednake**, ili barem imaju iste parametre. Ovisno o distribuciji, za to trebamo upotrijebiti različite testove. Ako znamo da su naše distribucije normalne, možemo primijeniti **[Studentov t-test](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Ovdje koristimo **Welchov t-test za dva uzorka**, koji ne pretpostavlja jednake varijance populacija. Nulta hipoteza glasi da su srednje visine dviju populacija jednake. t-statistika izražava opaženu razliku srednjih vrijednosti u odnosu na procijenjenu standardnu pogrešku.

Funkcija biblioteke SciPy `ttest_ind(..., equal_var=False)` vraća t-statistiku i dvostranu p-vrijednost. p-vrijednost je vjerojatnost **uz pretpostavku da vrijedi nulta hipoteza i da vrijede pretpostavke testa**, da će rezultat biti barem jednako ekstreman kao opaženi. To nije vjerojatnost da je nulta hipoteza istinita. Prije testiranja odaberite razinu značajnosti te navedite razliku u inčima, kao i p-vrijednost.

Primjerice, usporedba visina igrača na prvoj i drugoj bazi daje sljedeće rezultate: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Mala p-vrijednost dokaz je protiv jednakosti srednjih visina, uz pretpostavke testa. U ovom uzorku igrači na prvoj bazi u prosjeku su viši za oko 2,64 inča. Ova usporedba na temelju opažanja ne dokazuje da igranje na određenoj poziciji uzrokuje razliku u visini.

Postoje i druge vrste hipoteza koje bismo mogli testirati, na primjer:

* Procijeniti jesu li opaženi podaci u skladu sa zadanom distribucijom; neprihvaćanje nulte hipoteze ne dokazuje da podaci slijede tu distribuciju.
* Testirati srednju vrijednost populacije u odnosu na zadanu vrijednost
* Usporediti srednje vrijednosti više uzoraka (npr. kolika je razlika u razinama sreće među različitim dobnim skupinama)

## Zakon velikih brojeva i središnji granični teorem

Teorem **središnjeg graničnog** objašnjava zašto se za srednje vrijednosti koriste aproksimacije normalnom distribucijom. Za nezavisna, jednako distribuirana opažanja s konačnom srednjom vrijednošću &mu; i konačnom pozitivnom varijancom &sigma;<sup>2</sup>, standardizirana srednja vrijednost uzorka približava se normalnoj distribuciji kako N raste. Za dovoljno velik N, srednja vrijednost uzorka `(X₁ + ... + Xₙ)/N` približno je normalno distribuirana, sa srednjom vrijednošću &mu; i varijancom &sigma;<sup>2</sup>/N.

> Ovo se odnosi na distribuciju ponavljanih srednjih vrijednosti uzoraka, a ne na distribuciju izvornih opažanja. Bez dodatnih uvjeta ne vrijedi za proizvoljna zavisna opažanja ni za distribucije s beskonačnom varijancom.

Zakon **velikih brojeva** zaseban je rezultat: uz odgovarajuće pretpostavke, srednja vrijednost uzorka sve se više približava vrijednosti &mu; kako se veličina uzorka povećava. Ne jamči da će u konačnom uzorku biti točno jednaka toj vrijednosti.

## Kovarijanca i korelacija

Jedna je od zadaća znanosti o podacima pronalaženje odnosa među podacima. Kažemo da su dva niza **u korelaciji** kada se istodobno ponašaju slično, tj. kada istodobno rastu/i padaju ili kada jedan niz raste, a drugi pada, i obrnuto. Drugim riječima, čini se da postoji određena veza između dvaju nizova.

> Sama korelacija ne dokazuje uzročno-posljedičnu vezu. Zbunjujuće varijable, učinci odabira i slučajnost mogu stvoriti povezanost. Prije tumačenja korelacije prikažite podatke i razmotrite kako su prikupljeni.

 Matematički, glavni pojam kojim se prikazuje odnos između dviju slučajnih varijabli jest **kovarijanca**, koja se izračunava ovako: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Izračunamo odstupanje obiju varijabli od njihovih srednjih vrijednosti, a zatim umnožak tih odstupanja. Ako obje varijable odstupaju u istom smjeru, umnožak će uvijek biti pozitivan, što će zbrojem dati pozitivnu kovarijancu. Ako odstupanja varijabli nisu usklađena (tj. ako jedna varijabla padne ispod prosjeka dok druga poraste iznad prosjeka), uvijek ćemo dobiti negativne brojeve, čiji će zbroj dati negativnu kovarijancu. Ako odstupanja nisu zavisna, njihov će zbroj biti približno nula.

Kovarijanca ovisi o mjernim jedinicama. Dijeljenjem standardnim devijacijama obiju varijabli dobivamo **Pearsonov koeficijent korelacije**, između -1 i 1, ako obje varijable imaju varijancu različitu od nule. Vrijednosti 1 i -1 označavaju savršenu pozitivnu, odnosno negativnu linearnu vezu; 0 znači da nema linearne veze, **a ne da varijable nisu nezavisne**. Primjerice, X i X² mogu imati korelaciju nula za simetričnu distribuciju varijable X, a ipak biti zavisne.

**Primjer**: Možemo izračunati korelaciju između težine i visine bejzbolaša iz prethodno spomenutog skupa podataka:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Dobivamo **matricu korelacije** poput ove:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> U matrici korelacije C, vrijednost C<sub>ij</sub> označava korelaciju između varijabli S<sub>i</sub> i S<sub>j</sub>. Dijagonalni elementi iznose 1 ako varijabla ima varijancu različitu od nule i dovoljno valjanih opažanja. Za stupce s konstantnim vrijednostima ili nedovoljnim brojem opažanja rezultat može biti nedefiniran (`NaN`) umjesto toga.

U našem slučaju vrijednost 0,53 pokazuje da postoji određena korelacija između težine i visine osobe. Možemo izraditi i dijagram raspršenja jedne vrijednosti u odnosu na drugu kako bismo vizualno prikazali taj odnos:

![Odnos između težine i visine](../../../../translated_images/hr/weight-height-relationship.3f06bde4ca2aba99.webp)

> Više primjera korelacije i kovarijance možete pronaći u [pratećoj bilježnici](notebook.ipynb).

## Zaključak

U ovom smo odjeljku naučili:

* osnovna statistička svojstva podataka, kao što su srednja vrijednost, varijanca, mod i kvartili
* različite distribucije slučajnih varijabli, uključujući normalnu distribuciju
* kako pronaći korelaciju između različitih svojstava
* kako upotrijebiti statističke testove za procjenu dokaza u prilog hipotezama, bez tvrdnje da su one dokazane
* kako iz uzorka podataka izračunati intervale pouzdanosti za slučajnu varijablu

Ovo zasigurno nije iscrpan popis tema iz područja vjerojatnosti i statistike, ali trebalo bi vam pružiti dobar uvod u ovaj kolegij.

## 🚀 Izazov

Upotrijebite primjer koda u bilježnici za testiranje sljedećih hipoteza: 

1. Igrači na prvoj bazi stariji su od igrača na drugoj bazi
2. Igrači na prvoj bazi viši su od igrača na trećoj bazi
3. Igrači na poziciji shortstopa viši su od igrača na drugoj bazi

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Ponavljanje i samostalno učenje

Vjerojatnost i statistika toliko su široko područje da zaslužuju zaseban kolegij. Ako želite dublje proučiti teoriju, možete nastaviti čitati neke od sljedećih knjiga:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) sa Sveučilišta New York ima izvrsne bilješke s predavanja [Vjerojatnost i statistika za znanost o podacima](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (dostupna na internetu)
1. [Peter i Andrew Bruce. Praktična statistika za znanstvenike koji se bave podacima.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[primjer koda u jeziku R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistika za znanost o podacima](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[primjer koda u jeziku R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Zadatak

[Mala studija o dijabetesu](assignment.md)

## Zahvale

Ovu je lekciju uz ♥️ izradio [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->