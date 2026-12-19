# Prikaz odnosov: vse o medu 🍯

|![ Sketchnote: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sl/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Prikaz odnosov – _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

Nadaljujmo primere, osredotočene na naravo, in raziščimo odnose med pridelavo medu, številom čebeljih družin, donosom in ceno z uporabo nabora podatkov, pridobljenega od [Ministrstva za kmetijstvo Združenih držav Amerike](https://www.nass.usda.gov/About_NASS/index.php). Vrstice opisujejo zvezne države in leta, ne pa vrst medu.

Nabor podatkov vsebuje 626 opazovanj za državo poročevalko/in leto iz obdobja 1998–2012. Stolpci beležijo število čebeljih družin, donos na družino, skupno proizvodnjo, zaloge, ceno na funt in vrednost proizvodnje. V vsakem letu niso zastopane vse države.

Lahko preverite, kako se proizvodnja in cena spreminjata znotraj posamezne države, ali pa primerjate donos na čebeljo družino med državami. Obdobje se prekriva s poročili o pojavu [motnje propadanja čebeljih družin](https://npic.orst.edu/envir/ccd.html), vendar ta nabor podatkov ne vsebuje neposrednih meritev te motnje, bolezni ali zdravja posameznih čebel.

## [Preverjanje znanja pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/22)

S paketom ggplot2 uporabite `geom_point()` in `geom_line()` za raziskovanje [statističnih odnosov](https://ggplot2.tidyverse.org/). Začnite s posameznimi opazovanji, nato pa izrecno povzemite vrednosti, potrebne za črto po letih.

## Razsevni diagrami

Z razsevnim diagramom prikažite, kako se je cena medu spreminjala iz leta v leto po posameznih državah. ggplot2 z uporabo `ggplot` in `geom_point`priročno združi podatke po državah ter prikaže podatkovne točke za kategorične in številske podatke. 

Najprej uvozimo podatke:

R zaženite v mapi te lekcije, kjer je `ggplot2` že nameščen; glejte [navodila za namestitev in preverjanje R](../README.md). 626 opazovanj zajema 44 držav poročevalk v letih 1998–2012, pri čemer se pokritost po letih razlikuje. Proizvodnja je izražena v funtih, donos v funtih na čebeljo družino, cene pa v nominalnih USD na funt (in niso prilagojene inflaciji). Iz teh zgodovinskih podatkov ni mogoče ugotoviti vzrokov za spremembe zdravja čebel ali opisati trenutnih razmer.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Opazite, da podatki o medu vsebujejo več zanimivih stolpcev, med drugim leto in ceno na funt. Raziščimo te podatke, razvrščene po zveznih državah ZDA:

| država | število čebeljih družin | donos na družino | skupna proizvodnja | zaloge   | cena na funt | vrednost proizvodnje | leto |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Ustvarite osnovni razsevni diagram, ki prikazuje odnos med ceno medu na funt in zvezno državo izvora v ZDA. Os `y` naj bo dovolj visok, da bodo prikazane vse države:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![razsevni diagram 1](../../../../../translated_images/sl/scatter1.86b8900674d88b26.webp)

Zdaj leto preslikajte v zvezno barvno lestvico, da prikažete, kdaj je bilo zabeleženo posamezno opazovanje:

> ✅ Spoznajte zaznavno enakomerne barvne lestvice [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), zasnovane tako, da ostanejo uporabne tudi pri pogostih oblikah pomanjkanja barvnega vida.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![razsevni diagram 2](../../../../../translated_images/sl/scatter2.4d1cbc693bad20e2.webp)

Preverite dejanske vrednosti za posamezno državo, namesto da se zanašate samo na barve. Nominalna cena v Arizoni je ob koncu obdobja višja kot na začetku, vendar se ne zvišuje vsako leto. Tabelo obdržite poleg grafikona, da boste lahko dostopali do točnih vrednosti:

| država | število čebeljih družin | donos na družino | skupna proizvodnja | zaloge  | cena na funt | vrednost proizvodnje | leto |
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


Leto lahko prikažete tudi z velikostjo pik. Večje pike predstavljajo poznejša leta, ne višjih cen; vodoravni položaj še vedno prikazuje ceno. Ohranite legendo velikosti, da boste lahko razlikovali med temi prikazi.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Vidite lahko, da se pike postopoma povečujejo.

![razsevni diagram 3](../../../../../translated_images/sl/scatter3.722d21e6f20b3ea2.webp)

Bi spremembe v proizvodnji lahko pomagale pojasniti cenovne vzorce? To je vprašanje za raziskovanje, ne pa sklep. Samo na podlagi teh zapisov ni mogoče ločiti vplivov ponudbe, povpraševanja, inflacije, sprememb v poročanju ali okoljskih dejavnikov. Začnite s primerjavo letnih povzetkov.

## Črtni grafikoni

Vprašanje: Ali se cena medu na funt iz leta v leto očitno zvišuje? To najlažje ugotovite z izdelavo enega samega črtnega grafikona:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` je neuteženo povprečje cen držav poročevalk in ne nacionalna cena, utežena glede na količino. `totalprod` in `numcol` sta skupni vrednosti za države poročevalke; `yieldpercol` je skupna proizvodnja, deljena s skupnim številom čebeljih družin. `geom_line()` poveže te izrecne letne povzetke brez glajenja ali intervala zaupanja. Interval okoli povprečij držav ne bi meril negotovosti glede nacionalne vsote.

Povprečna cena po državah se v celotnem obdobju na splošno zvišuje, vendar ne vsako leto. Na primer, zraste s približno $1.37/USD na funt leta 2002 na $1.49/USD na funt leta 2003, nato pa leta 2004 pade na $1.28/USD na funt. Število držav poročevalk se leta 2004 spremeni tudi s 44 na 41.

![črtni grafikon 1](../../../../../translated_images/sl/line1.299b576fbb2a59e6.webp)

Ali se je proizvodnja medu v državah poročevalkah od leta 2002 do 2003 povečala ali zmanjšala? Primerjajte letne vsote:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![črtni grafikon 2](../../../../../translated_images/sl/line2.3b18fcda7176ceba.webp)

Proizvodnja se poveča s 171.265.000 lb leta 2002 na 181.372.000 lb leta 2003, v obeh letih pa je poročalo 44 držav. V tem obdobju sta se povečali tako proizvodnja kot povprečna cena po državah; preprosta razlaga, da »manjša proizvodnja pomeni višjo ceno«, ne opiše te primerjave.

Ta primerjava ne razkriva vzroka spremembe cene. Nato preglejte opazovanja na ravni držav in preverite, kateri vzorci se skrivajo za letnimi vsotami.

## Mreže faset

Mreža **faset** ponovi isti grafikon v ločenih podoknih za skupine opazovanj (v tem primeru po eno leto v vsakem podoknu). Za lažjo primerjavo uporabite iste spremenljivke in merila na oseh. ggplot2 izriše vsako/opazovanje za posamezno državo in leto kot točko; različnih držav ne povezujte s črto, saj vzdolž te osi nimajo naravnega vrstnega reda.

Mrežo faset ustvarite z uporabo `facet_wrap` kot priporoča [dokumentacija ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

V tej vizualizaciji lahko primerjate donos na čebeljo družino in število čebeljih družin iz leta v leto, drug ob drugem, z nastavitvijo preloma pri 3 stolpcih:

![mreža faset](../../../../../translated_images/sl/facet.491ad90d61c2a7cc.webp)

Poiščite države z nenavadno velikim številom čebeljih družin ali visokim donosom ter vsako zanimivo točko preverite v tabeli. Podobnost podoken ne dokazuje, da so razmere ostale nespremenjene.

## Grafikoni z dvema črtama

Grafikon **z dvema osma** uporablja skupno vodoravno os, vsaka serija pa ima svojo navpično os. Funkciji R `par()` in `plot()` omogočata primerjavo skupnega števila čebeljih družin z donosom na čebeljo družino, ki sta izražena v različnih enotah. Vsako črto odčitajte glede na njeno označeno os:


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

![prekrivajoča se grafa](../../../../../translated_images/sl/dual-line.fc4665f360a54018.webp)

Lestvici na dvojnih oseh sta izbrani neodvisno; njuno križanje ne pomeni enakih vrednosti ali vzročne povezave. Poskusite tudi ločena, navpično poravnana grafikona. Zgodovinske slike zgoraj so nastale pred izrecno določenimi vsotami in razsevnim prikazom s fasetami: razlagajte trenutno kodo, obdobje 1998–2012 in spreminjajočo se pokritost držav poročevalk, ne pa današnjega zdravja čebel.

Naprej, čebele!!

🐝❤️

## 🚀 Izziv

V tej lekciji ste izvedeli nekaj več o drugih načinih uporabe razsevnih diagramov in črtnih grafov, vključno z mrežami faset. Izzovite se in ustvarite mrežo faset z drugim naborom podatkov, morda s katerim od tistih, ki ste jih uporabili pred temi lekcijami. Bodite pozorni, koliko časa potrebujete za izdelavo in kako previdni morate biti pri določanju števila mrež, ki jih želite narisati s temi tehnikami.

## [Preverjanje znanja po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Ponovitev in samostojno učenje

Črtni grafikoni so lahko preprosti ali precej zapleteni. Nekaj več preberite v [dokumentaciji ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) o različnih načinih njihove izdelave. Poskusite črtne grafikone iz te lekcije izboljšati z drugimi metodami, navedenimi v dokumentaciji.

## Naloga

[Poglobite se v čebelji panj](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->