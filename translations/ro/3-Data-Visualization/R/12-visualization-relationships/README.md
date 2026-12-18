# Vizualizarea relațiilor: totul despre miere 🍯

|![ Schiță realizată de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/ro/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Vizualizarea relațiilor - _Schiță realizată de [@nitya](https://twitter.com/nitya)_ |

Continuând exemplele noastre axate pe natură, explorați relațiile dintre producția de miere, numărul de colonii, randament și preț folosind un set de date derivat din [Departamentul Agriculturii al Statelor Unite](https://www.nass.usda.gov/About_NASS/index.php). Rândurile descriu state și ani, nu soiuri de miere.

Setul de date conține 626 de observații pentru statul raportor/și an, din 1998–2012. Coloanele înregistrează numărul de colonii, randamentul per colonie, producția totală, stocurile, prețul per livră și valoarea producției. Nu toate statele apar în fiecare an.

Puteți analiza cum variază producția și prețul în cadrul unui stat sau puteți compara randamentul per colonie între state. Perioada se suprapune peste rapoartele privind [tulburarea colapsului coloniilor](https://npic.orst.edu/envir/ccd.html), dar acest set de date nu conține măsurători directe ale acestei tulburări, ale bolilor sau ale sănătății individuale a albinelor.

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Folosiți `geom_point()` și `geom_line()` din ggplot2 pentru a explora [relațiile statistice](https://ggplot2.tidyverse.org/). Începeți cu observații individuale, apoi rezumați explicit valorile necesare pentru o linie anuală.

## Diagrame de dispersie

Folosiți o diagramă de dispersie pentru a arăta cum a evoluat prețul mierii de la un an la altul, pentru fiecare stat. ggplot2, folosind `ggplot` și `geom_point`, grupează convenabil datele statelor și afișează puncte de date atât pentru datele categorice, cât și pentru cele numerice. 

Să începem prin importarea datelor:

Porniți R în directorul acestei lecții, cu `ggplot2` deja instalat; consultați [ghidul de configurare și validare R](../README.md). Cele 626 de observații acoperă 44 de state raportoare în perioada 1998–2012, iar acoperirea variază de la un an la altul. Producția este măsurată în livre, randamentul în livre per colonie, iar prețurile în USD nominali per livră (neajustați la inflație). Acest set de date istoric nu poate stabili cauzele schimbărilor în sănătatea albinelor și nici descrie situația actuală.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Observați că datele despre miere au mai multe coloane interesante, inclusiv anul și prețul per livră. Să explorăm aceste date grupate după statul din SUA:

| stat | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Creați o diagramă de dispersie de bază pentru a arăta relația dintre prețul mierii per livră și statul din SUA în care a fost produsă. Faceți `y` axa suficient de înaltă pentru a afișa toate statele:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![diagramă de dispersie 1](../../../../../translated_images/ro/scatter1.86b8900674d88b26.webp)

Acum asociați anul cu o scară de culori continuă pentru a arăta când a fost înregistrată fiecare observație:

> ✅ Aflați despre scalele [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), concepute să rămână utile în formele comune de deficiență a vederii cromatice.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![diagramă de dispersie 2](../../../../../translated_images/ro/scatter2.4d1cbc693bad20e2.webp)

Verificați valorile reale ale unui stat, nu vă bazați doar pe culori. Prețul nominal din Arizona este mai mare la sfârșitul perioadei decât la început, dar nu crește în fiecare an. Păstrați tabelul alături de grafic, ca modalitate accesibilă de a regăsi valorile exacte:

| stat | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


O altă modalitate de a codifica anul este dimensiunea punctelor. Punctele mai mari reprezintă ani mai recenți, nu prețuri mai mari; poziția orizontală indică în continuare prețul. Păstrați legenda dimensiunilor pentru a distinge aceste codificări.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Puteți vedea cum dimensiunea punctelor crește treptat.

![diagramă de dispersie 3](../../../../../translated_images/ro/scatter3.722d21e6f20b3ea2.webp)

Ar putea schimbările în producție să contribuie la explicarea tiparelor prețurilor? Aceasta este o întrebare de investigat, nu o concluzie. Aceste înregistrări nu permit, de unele singure, separarea efectelor ofertei, cererii, inflației, schimbărilor în raportare sau mediului. Începeți prin a compara rezumatele anuale.

## Grafice liniare

Întrebare: Există o creștere clară a prețului mierii per livră de la un an la altul? Cel mai simplu mod de a afla este să creați un singur grafic liniar:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` este media neponderată a prețurilor raportate de state, nu un preț național ponderat. `totalprod` iar `numcol` sunt totalurile raportate de state; `yieldpercol` este producția totală împărțită la numărul total de colonii. `geom_line()` conectează aceste rezumate anuale explicite, fără netezire sau bandă de încredere. Un interval în jurul mediilor statelor nu ar măsura incertitudinea unui total național.

Prețul mediu pe stat crește, în general, pe întreaga perioadă, dar nu în fiecare an. De exemplu, crește de la aproximativ $1.37/lb în 2002 la $1.49/lb în 2003, apoi scade la $1.28/lb în 2004. Numărul statelor raportoare se schimbă, de asemenea, de la 44 la 41 în 2004.

![grafic liniar 1](../../../../../translated_images/ro/line1.299b576fbb2a59e6.webp)

A crescut sau a scăzut producția de miere raportată de state din 2002 până în 2003? Comparați totalurile anuale:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![grafic liniar 2](../../../../../translated_images/ro/line2.3b18fcda7176ceba.webp)

Producția crește de la 171.265.000 lb în 2002 la 181.372.000 lb în 2003, cu 44 de state raportoare în ambii ani. Atât producția, cât și prețul mediu pe stat au crescut în acest interval; o explicație simplă de tipul „mai puțină producție înseamnă un preț mai mare” nu descrie această comparație.

Această comparație nu identifică motivul schimbării prețului. Apoi, examinați observațiile la nivel de stat pentru a vedea ce tipare sunt ascunse de totalurile anuale.

## Grile de fațete

O **grilă de fațete** repetă aceeași diagramă în panouri separate pentru grupuri de observații (aici, câte un an în fiecare panou). Folosiți aceleași variabile și scale pe axe pentru a facilita comparațiile. ggplot2 trasează fiecare observație stat/an ca punct; nu uniți state diferite cu o linie, deoarece ele nu au o ordine firească pe această axă.

Creați o grilă de fațete folosind `facet_wrap` așa cum recomandă [documentația ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

În această vizualizare, puteți compara randamentul per colonie și numărul de colonii de la un an la altul, unul lângă altul, cu opțiunea wrap setată la 3 pentru coloane:

![grilă de fațete](../../../../../translated_images/ro/facet.491ad90d61c2a7cc.webp)

Căutați state cu un număr neobișnuit de mare de colonii sau cu randamente neobișnuite și verificați în tabel orice punct care vă atrage atenția. Panourile asemănătoare nu dovedesc că situația a rămas neschimbată.

## Grafice cu două linii

Un **grafic liniar cu două axe** folosește o singură axă orizontală, dar atribuie fiecărei serii o scară verticală separată. Funcțiile din R `par()` și `plot()` vă permit să comparați numărul total de colonii cu randamentul per colonie, care au unități diferite. Citiți fiecare linie folosind propria axă etichetată:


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

![grafice suprapuse](../../../../../translated_images/ro/dual-line.fc4665f360a54018.webp)

Axele duble folosesc scale alese independent; intersecțiile lor nu indică valori egale și nici cauzalitate. Încercați, ca alternativă, grafice separate aliniate vertical. Imaginile istorice de mai sus sunt anterioare totalurilor explicite și diagramelor de dispersie cu fațete: interpretați codul actual, perioada 1998–2012 și acoperirea variabilă a statelor raportoare, nu sănătatea actuală a albinelor.

Hai, albinelor, hai!

🐝❤️

## 🚀 Provocare

În această lecție, ați aflat mai multe despre alte utilizări ale diagramelor de dispersie și ale grilelor liniare, inclusiv ale grilelor de fațete. Încercați să creați o grilă de fațete folosind un alt set de date, poate unul pe care l-ați folosit înainte de aceste lecții. Observați cât timp vă ia să o creați și rețineți că trebuie să vă gândiți cu atenție la numărul de grile pe care trebuie să le desenați folosind aceste tehnici.

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Recapitulare și studiu individual

Graficele liniare pot fi simple sau destul de complexe. Citiți puțin în [documentația ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) despre diversele modalități de a le construi. Încercați să îmbunătățiți graficele liniare create în această lecție folosind și alte metode prezentate în documentație.

## Temă

[Pătrundeți în stup](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->