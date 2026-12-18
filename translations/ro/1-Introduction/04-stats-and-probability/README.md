# O scurtă introducere în statistică și probabilități

|![ Schiță realizată de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistică și probabilități - _Schiță realizată de [@nitya](https://twitter.com/nitya)_ |

Teoria statisticii și a probabilităților sunt două domenii foarte strâns legate ale matematicii, extrem de relevante pentru știința datelor. Este posibil să lucrăm cu date fără cunoștințe aprofundate de matematică, dar este totuși mai bine să cunoaștem cel puțin câteva concepte de bază. Aici vom prezenta o scurtă introducere care vă va ajuta să începeți.

[![Videoclip introductiv](../../../../translated_images/ro/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Obiective de învățare și cunoștințe preliminare

Folosiți mediile și graficele pentru a rezuma datele, interpretați cu atenție intervalele de încredere și valorile p și distingeți corelația liniară de cauzalitate. Pentru această lectură sunt suficiente cunoașterea lecției 03 și noțiunile de bază de aritmetică. Pentru exerciții practice în Python, urmați [ghidul de instalare](../../INSTALLATION.md) și rulați blocnotesul principal din acest director (tema de referință din `solution`).

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Probabilități și variabile aleatoare

**Probabilitatea** este un număr între 0 și 1 care exprimă cât de probabil este un **evenimentul** are loc. Este definită ca numărul rezultatelor favorabile (care conduc la eveniment), împărțit la numărul total de rezultate, presupunând că toate rezultatele sunt la fel de probabile. De exemplu, când aruncăm un zar, probabilitatea de a obține un număr par este 3/6 = 0.5.

Când vorbim despre evenimente, folosim **variabile aleatoare**. De exemplu, variabila aleatoare care reprezintă numărul obținut la aruncarea unui zar poate lua valori de la 1 la 6. Mulțimea numerelor de la 1 la 6 se numește **spațiu de eșantionare**. Putem vorbi despre probabilitatea ca o variabilă aleatoare să ia o anumită valoare, de exemplu P(X=3)=1/6.

Variabila aleatoare din exemplul anterior se numește **discretă**, deoarece are un spațiu de eșantionare numărabil, adică există valori distincte care pot fi enumerate. În unele cazuri, spațiul de eșantionare este un interval de numere reale sau întreaga mulțime a numerelor reale. Astfel de variabile se numesc **continue**. Un exemplu bun este ora la care sosește autobuzul.

## Distribuția probabilităților

În cazul variabilelor aleatoare discrete, este ușor să descriem probabilitatea fiecărui eveniment printr-o funcție P(X). Pentru fiecare valoare *s* din spațiul de eșantionare *S* va furniza un număr de la 0 la 1, astfel încât suma tuturor valorilor P(X=s) pentru toate evenimentele să fie 1.

Cea mai cunoscută distribuție discretă este **distribuția uniformă**, în care spațiul de eșantionare conține N elemente, fiecare cu probabilitatea egală cu 1/N. 

Este mai dificil să descriem distribuția probabilităților unei variabile continue, ale cărei valori provin dintr-un anumit interval [a,b], sau din întreaga mulțime a numerelor reale &Ropf;. Să analizăm cazul orei de sosire a autobuzului. De fapt, pentru fiecare oră exactă de sosire *t*, probabilitatea ca autobuzul să sosească exact la acea oră este 0!

> Acum știți că evenimentele cu probabilitate 0 se produc, și chiar foarte des! Cel puțin de fiecare dată când sosește autobuzul!

Putem vorbi doar despre probabilitatea ca o variabilă să se încadreze într-un anumit interval de valori, de exemplu P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). În acest caz, distribuția probabilităților este descrisă de o **funcție de densitate a probabilității** p(x), astfel încât

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/ro/probability-density.a8aad29f17a14afb.webp)
  
Un analog continuu al distribuției uniforme se numește **uniformă continuă**, și este definită pe un interval finit. Probabilitatea ca valoarea X să se încadreze într-un interval de lungime l este proporțională cu l și crește până la 1.

O altă distribuție importantă este **distribuția normală**, despre care vom discuta mai detaliat mai jos.

## Media, varianța și abaterea standard

Să presupunem că observăm n valori ale unei variabile aleatoare X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Media lor **aritmetică** (sau **media**) este (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Media populației se numește și **speranță matematică**, notată cu **E**(X). În condiții adecvate de eșantionare, media eșantionului se apropie de această speranță pe măsură ce eșantionul crește; vom reveni asupra acestor condiții în legea numerelor mari.

> Se poate demonstra că pentru orice distribuție discretă cu valori {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} și probabilități corespunzătoare p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, speranța matematică este egală cu E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Pentru a determina cât de răspândite sunt valorile, putem calcula varianța &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, unde &mu; este media șirului. Valoarea &sigma; se numește **abatere standard**, iar &sigma;<sup>2</sup> se numește **varianță**.

Această formulă descrie varianța valorilor observate (valoarea implicită din NumPy). Când estimați varianța populației pe baza unui eșantion, folosiți varianța eșantionului, cu numitorul `n - 1`; pandas `var()` și `std()` folosesc această convenție în mod implicit. Varianța are unități pătrate; abaterea standard are unitățile inițiale.

## Modul, mediana și quartilele

Uneori, media nu reprezintă în mod adecvat o valoare „tipică”: câteva observații extreme o pot deplasa semnificativ. Valoarea **mediană** este valoarea din mijloc după sortare; dacă numărul observațiilor este par, de obicei facem media celor două valori din mijloc. Cel puțin jumătate dintre observații sunt egale cu aceasta sau mai mici decât ea și cel puțin jumătate sunt egale cu aceasta sau mai mari decât ea, inclusiv în cazul valorilor egale.

Pentru a înțelege distribuția datelor, este util să discutăm despre **quartile**:

* Prima quartilă, sau Q1, este o valoare sub care se află 25% dintre date
* A treia quartilă, sau Q3, este o valoare sub care se află 75% dintre date

Putem reprezenta grafic relația dintre mediană și quartile într-o diagramă numită **diagramă cu cutie și mustăți**:

<img src="../../../../translated_images/ro/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Aici calculăm și **intervalul interquartil** IQR=Q3-Q1, precum și așa-numitele **valori aberante** — valori care se află în afara limitelor [Q1-1.5*IQR,Q3+1.5*IQR].

Moda **este valoarea observată cel mai frecvent și este utilă pentru date categoriale, cum ar fi culorile preferate. Dacă roșului i se atribuie codul 1, iar albastrului codul 2, media acestor coduri nu descrie o culoare preferată cu sens; codurile sunt etichete arbitrare. Moda este culoarea cea mai populară. Dacă două sau mai multe culori au același număr maxim de apariții, există mai multe mode.** este valoarea observată cel mai frecvent și este utilă pentru date categoriale, cum ar fi culorile preferate. Dacă roșului i se atribuie codul 1, iar albastrului codul 2, media acestor coduri nu descrie o culoare preferată cu sens; codurile sunt etichete arbitrare. Moda este culoarea cea mai populară. Dacă două sau mai multe culori au același număr maxim de apariții, există mai multe mode.

## Date din lumea reală

Când analizăm date din viața reală, acestea nu sunt adesea variabile aleatoare propriu-zise, în sensul că nu efectuăm experimente cu rezultate necunoscute. De exemplu, să luăm o echipă de jucători de baseball și datele lor corporale, precum înălțimea, greutatea și vârsta. Aceste numere nu sunt exact aleatoare, dar putem aplica totuși aceleași concepte matematice. De exemplu, șirul greutăților unor persoane poate fi considerat un șir de valori provenite dintr-o variabilă aleatoare. Mai jos este prezentat șirul greutăților unor jucători de baseball reali din [Liga Majoră de Baseball](http://mlb.mlb.com/index.jsp), preluat din [acest set de date](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (pentru comoditate, sunt afișate doar primele 20 de valori):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Notă**: Pentru a vedea un exemplu de lucru cu acest set de date, consultați [blocnotesul însoțitor](notebook.ipynb). Există și o serie de exerciții pe parcursul acestei lecții, pe care le puteți rezolva adăugând cod în acel blocnotes. Dacă nu sunteți sigur cum să lucrați cu datele, nu vă faceți griji — vom reveni mai târziu la lucrul cu date în Python. Dacă nu știți cum să rulați cod în Jupyter Notebook, consultați [acest articol](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Iată diagrama cu cutie și mustăți care prezintă media, mediana și quartilele datelor noastre:

![Diagrama cu cutie și mustăți pentru greutate](../../../../translated_images/ro/weight-boxplot.1dbab1c03af26f8a.webp)

Deoarece datele noastre conțin informații despre diferitele **poziții ale jucătorilor**, putem realiza diagrama cu cutie și mustăți și pentru fiecare poziție — astfel ne putem face o idee despre cum diferă valorile parametrilor între poziții. De această dată vom analiza înălțimea:

![Diagrama cu cutie și mustăți pe poziții](../../../../translated_images/ro/boxplot_byrole.036b27a1c3f52d42.webp)

Această diagramă sugerează că, în acest eșantion, jucătorii de la prima bază sunt în medie mai înalți decât cei de la a doua bază. Mai târziu vom testa diferența mai riguros, precizând ipotezele și limitele acestei comparații.

> Un model probabilistic ne poate ajuta să raționăm despre observații, dar trebuie să ținem cont de modul în care au fost colectate datele. Înregistrările pot fi dependente sau nereprezentative. Aplicarea unei metode statistice nu face, prin ea însăși, ca o predicție să fie fiabilă.

Pentru a vedea cum este distribuită seria noastră de date, putem trasa un grafic numit **histogramă**. Axa X ar conține mai multe intervale de greutate diferite (așa-numite **clase**), iar axa verticală ar indica de câte ori eșantionul variabilei aleatoare s-a încadrat într-un anumit interval. 

![Histogramă a datelor din lumea reală](../../../../translated_images/ro/weight-histogram.bfd00caf7fc30b14.webp)

Din această histogramă puteți vedea că toate valorile sunt grupate în jurul unei anumite greutăți medii, iar cu cât ne îndepărtăm mai mult de acea greutate, cu atât întâlnim mai rar valori de acest fel. Cu alte cuvinte, este foarte improbabil ca greutatea unui jucător de baseball să fie foarte diferită de greutatea medie. Varianța greutăților arată în ce măsură este probabil ca acestea să difere de medie.

> O altă populație, precum cea a studenților, poate avea o medie, o varianță **și o formă diferite**. Un model antrenat pe jucători de baseball nu este automat potrivit pentru acea populație. Acesta este unul dintre motivele pentru care trebuie să analizăm cine este reprezentat într-un set de date.
>
## Distribuția normală

Distribuția greutăților observată mai sus este foarte tipică, iar multe măsurători din lumea reală urmează același tip de distribuție, dar cu medii și varianțe diferite. Această distribuție se numește **distribuție normală**, și joacă un rol foarte important în statistică.

Distribuția normală este o aproximare utilă pentru unele măsurători, nu o regulă pe care o urmează toate măsurătorile. După ce verificăm această aproximare, putem simula greutăți folosind media și abaterea standard observate:

```python
samples = np.random.normal(mean,std,1000)
``` 

Dacă trasăm histograma eșantioanelor generate, vom obține o imagine foarte asemănătoare cu cea prezentată mai sus. Iar dacă mărim numărul de eșantioane și numărul de clase, putem genera o imagine a unei distribuții normale care se apropie mai mult de cea ideală:

![Distribuție normală cu media=0 și abaterea standard=1](../../../../translated_images/ro/normal-histogram.dfae0d67c202137d.webp)

*Distribuție normală cu media=0 și abaterea standard=1*

## Intervale de încredere

Când discutăm despre greutățile jucătorilor de baseball, presupunem că există o anumită **variabilă aleatoare W** care corespunde distribuției ideale a probabilităților greutăților tuturor jucătorilor de baseball (așa-numitei **populații**). Șirul nostru de greutăți corespunde unui subset al tuturor jucătorilor de baseball, pe care îl numim **eșantion**. O întrebare interesantă este dacă putem cunoaște parametrii distribuției lui W, adică media și varianța populației.

Cel mai simplu răspuns ar fi să calculăm media și varianța eșantionului nostru. Totuși, este posibil ca eșantionul aleatoriu să nu reprezinte cu exactitate întreaga populație. De aceea, este util să discutăm despre **intervalul de încredere**.

> Un **interval de încredere de 95%** este obținut printr-o procedură care, în aproximativ 95% dintre eșantioanele independente repetate, ar include media fixă a populației, dacă ipotezele procedurii sunt îndeplinite. Nu înseamnă că 95% dintre jucători se încadrează în interval și nici că un interval deja calculat are o probabilitate de 95% să conțină media.

În eșantioane repetate, media eșantionului și limitele intervalului variază; media populației &mu; nu variază. Avem nevoie de un proces de eșantionare reprezentativ și de ipoteze adecvate privind independența. Un interval îngust nu poate corecta o eșantionare părtinitoare.

Blocnotesul folosește un **interval t al lui Student**. Pentru observații independente cu distribuție normală, media eșantionului standardizată folosind abaterea standard estimată urmează distribuția t a lui Student. Pentru alte populații, aceasta poate fi doar o aproximare; analizați dimensiunea eșantionului, asimetria și dependența.

> **Un fapt interesant**: Distribuția Student poartă numele matematicianului William Sealy Gosset, care și-a publicat lucrarea sub pseudonimul „Student”. A lucrat la fabrica de bere Guinness și, potrivit uneia dintre versiuni, angajatorul său nu dorea ca publicul larg să știe că foloseau teste statistice pentru a determina calitatea materiilor prime.

Pentru nivelul de încredere p, luăm cuantila pozitivă `(1+p)/2` A a distribuției t a lui Student cu `n-1` grade de libertate. Intervalul este X&pm;A*D/&radic;n, unde X este media eșantionului, iar D este abaterea standard a eșantionului.

> **Notă**: De asemenea, omitem discuția despre un concept important, cel al [gradelor de libertate](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), important în legătură cu distribuția Student. Pentru a înțelege mai bine acest concept, puteți consulta cărți de statistică mai cuprinzătoare.

Un exemplu de calculare a intervalului de încredere pentru greutăți și înălțimi este prezentat în [notebookurile însoțitoare](notebook.ipynb).

| p | Media greutății |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Greutățile sunt exprimate în livre, iar înălțimile în inci. Fișierul TSV inclus conține **înălțimea înaintea greutății**. Omitem singura greutate lipsă, în loc să inventăm o valoare pe baza jucătorului precedent; 1.033 de greutăți observate contribuie la aceste intervale.

Observați că, cu cât probabilitatea de încredere este mai mare, cu atât intervalul de încredere este mai larg. 

## Testarea ipotezelor 

În setul nostru de date despre jucătorii de baseball există roluri diferite, care pot fi rezumate mai jos (consultați [notebookul însoțitor](notebook.ipynb) pentru a vedea cum poate fi calculat acest tabel):

| Rol | Înălțime | Greutate | Număr |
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

Putem observa că înălțimea medie a jucătorilor de la prima bază este mai mare decât cea a jucătorilor de la baza a doua. Astfel, am putea fi tentați să concluzionăm că **jucătorii de la prima bază sunt mai înalți decât cei de la baza a doua**.

> Această afirmație se numește **o ipoteză**, deoarece nu știm dacă este sau nu adevărată.

Totuși, nu este întotdeauna evident dacă putem trage această concluzie. Din discuția de mai sus știm că fiecare medie are un interval de încredere asociat, astfel că această diferență ar putea fi doar o eroare statistică. Avem nevoie de o metodă mai formală pentru a ne testa ipoteza.

Să calculăm separat intervalele de încredere pentru înălțimile jucătorilor de la prima și a doua bază:

| Nivel de încredere | Jucători de la prima bază | Jucători de la baza a doua |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Intervalele afișate nu se suprapun, ceea ce sugerează o diferență. Compararea intervalelor separate nu echivalează cu testarea unei diferențe și niciuna dintre abordări nu dovedește o afirmație despre fiecare jucător sau despre întreaga populație.

Mai formal, problema pe care o rezolvăm este să vedem dacă **două distribuții de probabilitate sunt identice**, sau cel puțin au aceiași parametri. În funcție de distribuție, trebuie să folosim teste diferite. Dacă știm că distribuțiile noastre sunt normale, putem aplica **[testul t al lui Student](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Aici folosim **testul t Welch pentru două eșantioane**, care nu presupune că varianțele populațiilor sunt egale. Ipoteza nulă afirmă că înălțimile medii ale celor două populații sunt egale. Statistica t exprimă diferența observată dintre medii în raport cu eroarea standard estimată.

Funcția SciPy `ttest_ind(..., equal_var=False)` returnează o statistică t și o valoare p bilaterală. Valoarea p reprezintă probabilitatea, **presupunând că ipoteza nulă și condițiile testului sunt valabile,**, de a obține un rezultat cel puțin la fel de extrem ca cel observat. Nu reprezintă probabilitatea ca ipoteza nulă să fie adevărată. Alegeți un nivel de semnificație înainte de testare și raportați atât diferența în inci, cât și valoarea p.

De exemplu, comparația dintre înălțimile jucătorilor de la prima și a doua bază ne oferă următoarele rezultate: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Valoarea p mică reprezintă o dovadă împotriva egalității înălțimilor medii, în condițiile presupuse de test. În acest eșantion, jucătorii de la prima bază sunt în medie cu aproximativ 2,64 inci mai înalți. Această comparație observațională nu demonstrează că ocuparea unui anumit post cauzează o diferență de înălțime.

Există și alte tipuri de ipoteze pe care am putea dori să le testăm, de exemplu:

* Să evaluăm dacă datele observate sunt compatibile cu o distribuție specificată; faptul că nu respingem ipoteza nu dovedește că distribuția respectivă este cea corectă.
* Să testăm media unei populații în raport cu o valoare specificată
* Să comparăm mediile mai multor eșantioane (de exemplu, care este diferența dintre nivelurile de fericire ale diferitelor grupe de vârstă)

## Legea numerelor mari și teorema limitei centrale

Teorema **limitei centrale** explică de ce apar aproximațiile normale pentru medii. Pentru observații independente și distribuite identic, cu medie finită &mu; și varianță pozitivă finită &sigma;<sup>2</sup>, media standardizată a eșantionului se apropie de o distribuție normală pe măsură ce N crește. Pentru valori suficient de mari ale lui N, media eșantionului `(X₁ + ... + Xₙ)/N` are aproximativ o distribuție normală cu media &mu; și varianța &sigma;<sup>2</sup>/N.

> Aceasta privește distribuția mediilor obținute din eșantioane repetate, nu distribuția observațiilor inițiale. Nu se aplică observațiilor dependente arbitrare sau distribuțiilor cu varianță infinită fără condiții suplimentare.

Legea **numerelor mari** este un rezultat distinct: în condiții adecvate, media eșantionului se apropie oricât de mult de &mu; pe măsură ce dimensiunea eșantionului crește. Nu garantează egalitatea exactă într-un eșantion finit.

## Covarianță și corelație

Una dintre activitățile din știința datelor este identificarea relațiilor dintre date. Spunem că două serii **sunt corelate** când au un comportament similar în același timp, adică fie cresc/și scad simultan, fie una crește când cealaltă scade și invers. Cu alte cuvinte, pare să existe o relație între cele două serii.

> Corelația singură nu demonstrează existența unei relații cauzale. Variabilele confundente, efectele de selecție și hazardul pot produce o asociere. Înainte de a interpreta o corelație, reprezentați grafic datele și analizați modul în care au fost colectate.

 Din punct de vedere matematic, conceptul principal care exprimă relația dintre două variabile aleatoare este **covarianța**, care se calculează astfel: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Calculăm abaterea fiecărei variabile față de media sa, apoi produsul acestor abateri. Dacă ambele variabile se abat în același sens, produsul va fi întotdeauna pozitiv, contribuind astfel la o covarianță pozitivă. Dacă abaterile celor două variabile sunt în sensuri opuse (adică una scade sub medie, în timp ce cealaltă crește peste medie), vom obține întotdeauna numere negative, care vor contribui la o covarianță negativă. Dacă abaterile nu depind una de alta, suma lor va fi aproximativ zero.

Covarianța depinde de unitățile de măsură. Împărțind la abaterile standard ale ambelor variabile, obținem **corelația Pearson**, cu valori între -1 și 1, atunci când ambele variabile au varianță nenulă. Valorile 1 și -1 indică relații liniare pozitive, respectiv negative, perfecte; 0 înseamnă că nu există o relație liniară, **nu independență**. De exemplu, X și X² pot avea o corelație nulă pentru o distribuție simetrică a lui X, deși sunt dependente.

**Exemplu**: Putem calcula corelația dintre greutățile și înălțimile jucătorilor de baseball din setul de date menționat mai sus:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Ca rezultat, obținem o **matrice de corelație** precum aceasta:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Într-o matrice de corelație C, C<sub>ij</sub> este corelația dintre variabilele S<sub>i</sub> și S<sub>j</sub>. Elementele de pe diagonală sunt 1 atunci când variabila are varianță nenulă și există suficiente observații valide. Coloanele constante sau cu prea puține observații pot avea valori nedefinite (`NaN`) în schimb.

În cazul nostru, valoarea 0,53 indică o anumită corelație între greutatea și înălțimea unei persoane. Putem, de asemenea, să reprezentăm grafic o valoare în funcție de cealaltă, pentru a observa vizual relația:

![Relația dintre greutate și înălțime](../../../../translated_images/ro/weight-height-relationship.3f06bde4ca2aba99.webp)

> Mai multe exemple de corelație și covarianță pot fi găsite în [notebookul însoțitor](notebook.ipynb).

## Concluzie

În această secțiune, am învățat:

* proprietăți statistice de bază ale datelor, precum media, varianța, modulul și cuartilele
* diferite distribuții ale variabilelor aleatoare, inclusiv distribuția normală
* cum să găsim corelația dintre diferite caracteristici
* cum să folosim teste statistice pentru a evalua dovezile în favoarea ipotezelor, fără a pretinde că le demonstrăm,
* cum să calculăm intervale de încredere pentru o variabilă aleatoare pe baza unui eșantion de date

Deși aceasta nu este nicidecum o listă exhaustivă a subiectelor din domeniul probabilităților și statisticii, ar trebui să fie suficientă pentru a vă oferi un început bun în acest curs.

## 🚀 Provocare

Folosiți codul exemplu din notebook pentru a testa și alte ipoteze: 

1. Jucătorii de la prima bază sunt mai în vârstă decât cei de la baza a doua
2. Jucătorii de la prima bază sunt mai înalți decât cei de la baza a treia
3. Jucătorii de pe postul shortstop sunt mai înalți decât cei de la baza a doua

## [Chestionar de după curs](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Recapitulare și studiu individual

Probabilitățile și statistica sunt un domeniu atât de vast, încât merită un curs separat. Dacă doriți să aprofundați teoria, puteți continua lectura unora dintre următoarele cărți:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) de la Universitatea din New York are cursuri scrise foarte bune [Probabilități și statistică pentru știința datelor](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (disponibilă online)
1. [Peter și Andrew Bruce. Statistică practică pentru specialiștii în știința datelor.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[cod exemplu în R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistică pentru știința datelor](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[cod exemplu în R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Temă

[Studiu restrâns despre diabet](assignment.md)

## Credite

Această lecție a fost scrisă cu ♥️ de [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->