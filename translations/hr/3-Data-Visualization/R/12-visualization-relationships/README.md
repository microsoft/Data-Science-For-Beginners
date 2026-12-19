# Vizualizacija odnosa: sve o medu 🍯

|![ Sketchnote: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/hr/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Vizualizacija odnosa – _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

Nastavljajući naše primjere usmjerene na prirodu, istražite odnose između proizvodnje meda, broja pčelinjih zajednica, prinosa i cijene pomoću skupa podataka izvedenog iz podataka [Ministarstva poljoprivrede Sjedinjenih Američkih Država](https://www.nass.usda.gov/About_NASS/index.php). Redci opisuju savezne države i godine, a ne vrste meda.

Skup podataka sadrži 626 opažanja za prijavljujuće savezne države i/godine od 1998. do 2012. Stupci bilježe broj pčelinjih zajednica, prinos po zajednici, ukupnu proizvodnju, zalihe, cijenu po funti i vrijednost proizvodnje. Nije svaka savezna država zastupljena u svakoj godini.

Možete istražiti kako proizvodnja i cijena variraju unutar savezne države ili usporediti prinos po pčelinjoj zajednici među saveznim državama. Razdoblje se preklapa s izvješćima o pojavi [poremećaja kolapsa pčelinjih zajednica](https://npic.orst.edu/envir/ccd.html), no ovaj skup podataka ne sadrži izravne mjere tog poremećaja, bolesti ni zdravlja pojedinačnih pčela.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Upotrijebite `geom_point()` i `geom_line()` za istraživanje [statističkih odnosa](https://ggplot2.tidyverse.org/). Započnite s pojedinačnim opažanjima, a zatim izričito sažmite vrijednosti potrebne za godišnju liniju.

## Raspršeni dijagrami

Raspršenim dijagramom prikažite kako se cijena meda mijenjala iz godine u godinu u pojedinim saveznim državama. ggplot2, koristeći `ggplot` i `geom_point`, praktično grupira podatke po saveznim državama te prikazuje podatkovne točke i za kategorijske i za numeričke podatke. 

Započnimo uvozom podataka:

Pokrenite R u direktoriju ove lekcije, u kojem je `ggplot2` već instaliran; pogledajte [vodič za postavljanje i provjeru R-a](../README.md). U 626 opažanja obuhvaćene su 44 prijavljujuće savezne države u razdoblju od 1998. do 2012., a zastupljenost se razlikuje po godinama. Proizvodnja se mjeri u funtama, prinos u funtama po pčelinjoj zajednici, a cijene u nominalnim američkim dolarima po funti (i nisu prilagođene inflaciji). Ovaj povijesni skup podataka ne može utvrditi uzroke promjena zdravlja pčela niti opisati trenutačno stanje.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Primijetili ste da podaci o medu sadrže nekoliko zanimljivih stupaca, uključujući godinu i cijenu po funti. Istražimo te podatke grupirane prema saveznoj državi SAD-a:

| savezna država | broj zajednica | prinos po zajednici | ukupna proizvodnja | zalihe   | cijena po funti | vrijednost proizvodnje | godina |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Izradite osnovni raspršeni dijagram koji prikazuje odnos između cijene meda po funti i savezne države podrijetla u SAD-u. Osi `y` postavite dovoljno visoko da se prikažu sve savezne države:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![raspršeni dijagram 1](../../../../../translated_images/hr/scatter1.86b8900674d88b26.webp)

Sada pridružite godinu kontinuiranoj ljestvici boja kako biste prikazali kada je zabilježeno svako opažanje:

> ✅ Saznajte više o perceptivno ujednačenim ljestvicama [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), osmišljenima tako da ostanu korisne i kod čestih oblika nedostatka raspoznavanja boja.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![raspršeni dijagram 2](../../../../../translated_images/hr/scatter2.4d1cbc693bad20e2.webp)

Provjerite stvarne vrijednosti neke savezne države umjesto da se oslanjate samo na boje. Nominalna cijena u Arizoni viša je na kraju razdoblja nego na početku, ali ne raste svake godine. Tablicu zadržite uz grafikon kako biste na pristupačan način mogli dohvatiti točne vrijednosti:

| savezna država | broj zajednica | prinos po zajednici | ukupna proizvodnja | zalihe  | cijena po funti | vrijednost proizvodnje | godina |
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


Godinu možete prikazati i veličinom točke. Veće točke označavaju kasnije godine, a ne više cijene; vodoravni položaj i dalje prikazuje cijenu. Zadržite legendu veličine kako biste razlikovali te prikaze.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Možete vidjeti kako se točke postupno povećavaju.

![raspršeni dijagram 3](../../../../../translated_images/hr/scatter3.722d21e6f20b3ea2.webp)

Mogu li promjene u proizvodnji pomoći objasniti obrasce cijena? To je pitanje za istraživanje, a ne zaključak. Samo ti zapisi ne mogu razlučiti ponudu, potražnju, inflaciju, promjene u izvješćivanju ni učinke okoliša. Započnite usporedbom godišnjih sažetaka.

## Linijski grafikoni

Pitanje: Postoji li jasan godišnji rast cijene meda po funti? To ćete najlakše utvrditi izradom jedinstvenog linijskog grafikona:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` predstavlja neponderiranu srednju vrijednost cijena prijavljenih po saveznim državama, a ne ponderiranu nacionalnu cijenu. `totalprod` i `numcol` predstavljaju ukupne vrijednosti prijavljene po saveznim državama; `yieldpercol` predstavlja ukupnu proizvodnju podijeljenu ukupnim brojem pčelinjih zajednica. `geom_line()` povezuje ove izričito izračunate godišnje sažetke bez zaglađivanja i bez intervala pouzdanosti. Interval oko srednjih vrijednosti po saveznim državama ne bi mjerio nesigurnost nacionalnog ukupnog iznosa.

Prosječna cijena po saveznim državama općenito raste tijekom cijelog razdoblja, ali ne svake godine. Primjerice, raste s oko $1.37/po funti 2002. na $1.49/po funti 2003., a zatim pada na $1.28/po funti 2004. Broj prijavljujućih saveznih država također se 2004. mijenja s 44 na 41.

![linijski grafikon 1](../../../../../translated_images/hr/line1.299b576fbb2a59e6.webp)

Je li se proizvodnja meda u prijavljujućim saveznim državama povećala ili smanjila od 2002. do 2003.? Usporedite godišnje ukupne vrijednosti:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![linijski grafikon 2](../../../../../translated_images/hr/line2.3b18fcda7176ceba.webp)

Proizvodnja se povećala sa 171 265 000 funti 2002. na 181 372 000 funti 2003., a obje su godine sudjelovale 44 prijavljujuće savezne države. U tom su razdoblju porasle i proizvodnja i prosječna cijena po saveznim državama; jednostavno objašnjenje „manja proizvodnja znači višu cijenu” ne opisuje ovu usporedbu.

Ova usporedba ne utvrđuje uzrok promjene cijene. Zatim pregledajte opažanja na razini saveznih država kako biste vidjeli koji se obrasci skrivaju iza godišnjih ukupnih vrijednosti.

## Mreže faseta

Mreža **faseta** ponavlja isti grafikon u zasebnim panelima za skupine opažanja (ovdje je u svakom panelu prikazana jedna godina). Upotrijebite iste varijable osi i iste mjerila kako biste olakšali usporedbu. ggplot2 prikazuje svako opažanje savezne države/i godine kao točku; nemojte povezivati različite savezne države linijom jer na ovoj osi nemaju prirodan redoslijed.

Izradite mrežu faseta pomoću `facet_wrap` kako preporučuje [dokumentacija ggplot2-a](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

U ovoj vizualizaciji možete usporediti prinos po pčelinjoj zajednici i broj zajednica iz godine u godinu, jednu uz drugu, uz prijelom stupaca nakon 3:

![mreža faseta](../../../../../translated_images/hr/facet.491ad90d61c2a7cc.webp)

Potražite savezne države s neuobičajeno velikim brojem zajednica ili visokim prinosima te provjerite zanimljive točke u tablici. Slični paneli ne dokazuju da su uvjeti ostali nepromijenjeni.

## Grafikoni s dvjema linijama

Grafikon **s dvjema osima** ima jednu zajedničku vodoravnu os, ali svakoj seriji podataka dodjeljuje zasebnu okomitu ljestvicu. Funkcije R-a `par()` i `plot()` omogućuju usporedbu ukupnog broja pčelinjih zajednica s prinosom po zajednici, koji imaju različite mjerne jedinice. Svaku liniju čitajte prema njezinoj zasebnoj označenoj osi:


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

![preklopljeni grafikoni](../../../../../translated_images/hr/dual-line.fc4665f360a54018.webp)

Kod dviju osi ljestvice se biraju neovisno; njihova sjecišta ne znače jednake vrijednosti ni uzročnost. Kao alternativu isprobajte zasebne, okomito poravnate grafikone. Povijesne slike iznad prethode izričito izračunatim ukupnim vrijednostima i raspršenim dijagramima s fasetama: tumačite trenutačni kod, razdoblje 1998.–2012. i promjenjivu zastupljenost prijavljujućih saveznih država, a ne današnje zdravlje pčela.

Naprijed, pčele, naprijed!

🐝❤️

## 🚀 Izazov

U ovoj ste lekciji naučili nešto više o drugim primjenama raspršenih dijagrama i mreža linijskih grafikona, uključujući mreže faseta. Isprobajte izraditi mrežu faseta pomoću drugog skupa podataka, možda onoga koji ste koristili prije ovih lekcija. Obratite pozornost na to koliko vam treba za izradu i koliko pažljivo morate razmotriti koliko mreža trebate nacrtati ovom tehnikom.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Ponavljanje i samostalno učenje

Linijski grafikoni mogu biti jednostavni ili prilično složeni. Pročitajte nešto više u [dokumentaciji ggplot2-a](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) o različitim načinima njihove izrade. Pokušajte dodatno doraditi linijske grafikone koje ste izradili u ovoj lekciji pomoću drugih metoda navedenih u dokumentaciji.

## Zadatak

[Zaronite u košnicu](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->