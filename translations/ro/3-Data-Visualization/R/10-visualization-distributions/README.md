# Vizualizarea distribuțiilor

|![Schiță rezumativă despre distribuții și histograme](../../../../../translated_images/ro/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Vizualizarea distribuțiilor - _Schiță de [@nitya](https://twitter.com/nitya)_ |

În lecția anterioară, ai investigat valori suspecte ale anvergurii aripilor și ai comparat categoriile de păsări în funcție de lungime. Aici vei explora distribuția măsurătorilor pentru speciile enumerate. O valoare suspectă merită investigată; o valoare aberantă nu este automat o eroare.

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explorează setul de date despre păsări

O altă modalitate de a aprofunda analiza datelor este să le examinezi distribuția sau modul în care sunt organizate de-a lungul unei axe. De exemplu, poate dorești să afli distribuția generală, în acest set de date, a anvergurii maxime a aripilor sau a masei corporale maxime pentru păsările din Minnesota. 

Pornește R în directorul acestei lecții, cu `ggplot2` deja instalat (consultă [ghidul de configurare și validare R](../README.md)). Păstrează toate păsările pentru histogramele masei corporale: filtrul din lecția 09, care păstrează doar valorile anvergurii aripilor, nu se aplică masei.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Nume                         | Nume științific         | Categorie              | Ordin        | Familie   | Gen       | Statut de conservare | Lungime minimă | Lungime maximă | Masă corporală minimă | Masă corporală maximă | Anvergura minimă a aripilor | Anvergura maximă a aripilor |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Rață fluierătoare cu burta neagră | Dendrocygna autumnalis | Rațe/Gâște/Păsări de apă | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Rață fluierătoare roșcată       | Dendrocygna bicolor    | Rațe/Gâște/Păsări de apă | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Gâscă de zăpadă                   | Anser caerulescens     | Rațe/Gâște/Păsări de apă | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Gâsca lui Ross                 | Anser rossii           | Rațe/Gâște/Păsări de apă | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Gâscă mare cu frunte albă  | Anser albifrons        | Rațe/Gâște/Păsări de apă | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

În general, poți observa rapid distribuția datelor folosind o diagramă de dispersie, așa cum am făcut în lecția anterioară:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![lungimea maximă pentru fiecare ordin](../../../../../translated_images/ro/max-length-per-order.e5b283d952c78c12.webp)

Fiecare punct reprezintă lungimea maximă a unei specii, în centimetri, grupată după ordinul biologic. Pentru a vedea câte specii se încadrează în fiecare interval de măsurare, folosește o histogramă.

## Lucrul cu histogramele

O **histogramă** împarte valorile numerice în intervale numite **clase**, apoi numără observațiile din fiecare interval. Spre deosebire de o diagramă cu bare pentru categorii denumite, axa orizontală a acesteia urmează o scară numerică. În ggplot2, `geom_histogram()` desenează aceste bare. Aici, fiecare rând numără o specie, nu o pasăre individuală.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribuția întregului set de date](../../../../../translated_images/ro/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Majoritatea speciilor enumerate au o masă corporală maximă sub 2.000 g. Încearcă 30 de clase în loc de 10 pentru a vedea detaliile mai bine. Alegerea claselor schimbă afișarea, nu observațiile de la bază:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribuție-30-clase](../../../../../translated_images/ro/distribution-30bins.6a3921ea7a421bf7.webp)

Distribuția completă este **asimetrica spre dreapta**: majoritatea observațiilor sunt în apropierea valorilor mici, cu o coadă lungă spre mase mai mari. Pentru a studia speciile mai mici, selectează un subset — dar descrie clar filtrul, deoarece noua diagramă nu mai reprezintă toate speciile.

Filtrează datele pentru a păstra doar păsările a căror masă corporală maximă este mai mare de 1 și mai mică de 60 de grame și afișează 40 de clase `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![histogramă filtrată](../../../../../translated_images/ro/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Pentru a reveni la toate cele 443 de specii, folosește `data=birds` în loc de `data=birds_filtered_1`. Păstrează `aes(x=MaxBodyMass)` pentru a selecta aceeași măsurătoare.

Poți încerca și câteva îmbunătățiri plăcute pentru culoarea și etichetele histogramei:

O **histogramă 2D** împarte două axe numerice în clase dreptunghiulare. Culoarea fiecărui dreptunghi arată câte observații se află în perechea respectivă de intervale. Compară masa corporală maximă în grame cu lungimea maximă în centimetri:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Scara de culori indică numărul de specii, nu intensitatea unei corelații. Examinează locurile în care se grupează observațiile, apoi verifică dacă o relație aparentă persistă la alegeri diferite ale claselor.

![diagramă 2D](../../../../../translated_images/ro/2d-plot.c504786f439bd7eb.webp)

Histogramele funcționează bine, în mod implicit, pentru date numerice. Dar dacă trebuie să vezi distribuții în funcție de date textuale? 

## Explorează distribuțiile din setul de date folosind date textuale 

Acest set de date include și informații utile despre categoria păsării și genul, specia și familia acesteia, precum și despre statutul ei de conservare. Să analizăm aceste informații despre conservare. Care este distribuția păsărilor în funcție de statutul lor de conservare?

> ✅ În setul de date sunt folosite mai multe abrevieri pentru a descrie statutul de conservare. Aceste abrevieri provin din [categoriile Listei Roșii IUCN](https://www.iucnredlist.org/), o organizație care cataloghează statutul speciilor.
> 
> - CR: În pericol critic de dispariție
> - EN: Pe cale de dispariție
> - EX: Dispărută
> - LC: Risc scăzut
> - NT: Aproape amenințată
> - VU: Vulnerabilă

Grupează anvergurile minime ale aripilor după statutul de conservare, folosind aceleași limite pentru clase. O histogramă stratificată adună numărătorile pe verticală; o suprapunere desenează bare transparente unele peste altele, fără a le aduna înălțimile. Păstrează codurile originale de statut și atribuie etichetele după nume, nu după ordinea lor întâmplătoare.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![anvergura aripilor și gruparea după statutul de conservare](../../../../../translated_images/ro/wingspan-conservation-collation.4024e9aa6910866a.webp)

Subsetul de 193 de specii conține LC=179, NT=10, VU=3 și EN=1. Numărătorile brute reflectă în mare parte grupul LC; ele nu demonstrează că anvergura aripilor prezice statutul de conservare. Imaginile istorice prezintă versiuni anterioare; folosește etichetele claselor comune și totalurile din codul actual.

## Diagrame de densitate

O **estimare a densității nucleare (EDN)** desenează o estimare netedă a unei distribuții numerice. Axa verticală reprezintă densitatea de probabilitate, nu numărul de observații: aria de sub o curbă normalizată este 1. Acest lucru nu are legătură cu densitatea populației de păsări, pentru care ar fi necesare numărători ale păsărilor individuale pe unitatea de suprafață.

Folosește `geom_density()` pentru a estima distribuția anvergurii minime a aripilor:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![diagramă de densitate](../../../../../translated_images/ro/density-plot.675ccf865b76c690.webp)

Curba rezumă aceleași observații ale anvergurii minime a aripilor ca histograma, dar înălțimea sa nu este direct comparabilă cu o bară de numărare. Netezirea poate ascunde structura sau se poate extinde dincolo de limitele valide ale măsurătorilor. Acum estimează distribuția masei corporale maxime pe baza observațiilor sale:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![densitatea masei corporale](../../../../../translated_images/ro/bodymass-smooth.d31ce526d82b0a1f.webp)

Parametrul **lățime de bandă** controlează netezirea. O valoare mai mică `adjust` evidențiază mai multe variații locale; o valoare mai mare netezește mai mult. Niciuna dintre setări nu este automat mai precisă:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![masă corporală cu netezire redusă](../../../../../translated_images/ro/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Citește despre parametrii disponibili pentru acest tip de diagramă și experimentează!

Compară distribuțiile masei corporale după ordinul biologic. Aria curbei fiecărui grup este 1, așa că compari formele, nu mărimile grupurilor. Păstrează alături de diagramă un tabel cu numărători, pentru a indica volumul de date care susține fiecare curbă:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Doar grupurile cu cel puțin cinci observații variabile primesc o curbă de densitate. Această măsură didactică previne ajustarea unei curbe netede la o singură observație; nu este o garanție statistică. Examinează grupurile mici folosind puncte.
![masa corporală în funcție de ordin](../../../../../translated_images/ro/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Provocare

Găsește exemple de histograme folosite într-un alt domeniu. Ce măsurătoare este reprezentată, ce numără fiecare clasă și cum influențează lățimea claselor interpretarea? O diagramă mai complexă nu este automat mai utilă.

## [Test după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Recapitulare și studiu individual

Ai folosit `ggplot2` pentru a compara distribuții numerice. Pentru exerciții suplimentare, explorează `geom_density_2d()`, care desenează curbe de nivel ale densității estimate pentru două variabile numerice. Citește [documentația](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) și compară curbele cu o diagramă de dispersie a acelorași observații.

## Temă

[Aplică-ți abilitățile](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->