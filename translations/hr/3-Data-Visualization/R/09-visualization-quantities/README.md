# Vizualizacija količina

|![Sketchnote s prikazom načina vizualizacije količina](../../../../../translated_images/hr/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Vizualizacija količina – _Sketchnote izradio/la [@nitya](https://twitter.com/nitya)_ |

U ovoj ćete lekciji pomoću R-a uspoređivati mjerenja i brojati kategorije u skupu podataka o vrstama ptica u Minnesoti. Svaki od 443 retka opisuje jednu vrstu, a ne pojedinačnu pticu ni istraživanje populacije. Istražit ćete i sumnjiva mjerenja umjesto da pretpostavite kako je pripremljeni skup podataka bez pogrešaka.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Promatrajte raspon krila pomoću ggplot2

Izvrsna biblioteka za izradu jednostavnih i naprednih dijagrama i grafikona različitih vrsta jest [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Općenito, postupak prikazivanja podataka pomoću tih biblioteka obuhvaća prepoznavanje dijelova podatkovnog okvira koje želite prikazati, potrebne transformacije podataka, dodjeljivanje vrijednosti osima x i y, odabir vrste grafikona te njegovo prikazivanje.

`ggplot2` slijedi [Gramatiku grafike](https://en.wikipedia.org/wiki/Ggplot2): način opisivanja grafikona pomoću podataka, vizualnih mapiranja i slojeva. Jedno **estetsko mapiranje** povezuje stupac s vizualnim svojstvom, primjerice vodoravnim položajem ili bojom. Jedna **geometrija** određuje oznake koje treba nacrtati, primjerice točke, crte ili stupce.

> ✅ Grafikon = podaci + estetike + geometrija
>
> - Podaci se odnose na skup podataka
> - Estetike označavaju varijable koje se proučavaju (varijable x i y)
> - Geometrija se odnosi na vrstu grafikona (linijski grafikon, stupčasti grafikon itd.)

Odaberite najprikladniju geometriju (vrstu grafikona) prema svojim podacima i priči koju želite ispričati grafikonom. 

> - Za analizu trendova tijekom vremena: linijski grafikon
> - Za usporedbu vrijednosti kategorija: stupčasti ili trakasti grafikon
> - Za prikaz odnosa dijelova prema cjelini: tortni grafikon
> - Za prikaz numeričke distribucije: histogram ili okvirni dijagram
> - Za prikaz odnosa između dvaju mjerenja: dijagram raspršenja

✅ Možete pogledati i ovaj opisni [podsjetnik](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) za ggplot2.

## Izradite linijski grafikon vrijednosti raspona krila ptica

Otvorite R konzolu tako da direktorij ove lekcije bude vaš radni direktorij pa uvezite skup podataka. Prije početka pripremite R pomoću `ggplot2` i `dplyr` iz odobrenog izvora paketa svoje ustanove. Nijedan primjer ne instalira pakete; pogledajte [upute za provjeru valjanosti u R-u](../README.md).
> Napomena: Skup podataka pohranjen je u korijenskom direktoriju ovog repozitorija, u mapi `/data` .

Uvezimo skup podataka i pregledajmo njegove prve retke. R-ova funkcija `head()` prema zadanim postavkama prikazuje šest redaka; donja tablica prikazuje izdvojeni uzorak od pet redaka.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Prvi redci podataka sadrže kombinaciju teksta i brojeva:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Prikažimo maksimalne vrijednosti raspona krila. Duljine i rasponi krila izraženi su u centimetrima (cm), a tjelesna masa u gramima (g), a sumnjive ćemo vrijednosti istražiti u nastavku.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Ovdje učitavate već instalirani paket `ggplot2` pomoću `library("ggplot2")`. `ggplot()` određuje skup podataka i varijable osi; `geom_line()` dodaje liniju. Imena ptica ne čine vremenski niz, pa je ovaj prvi grafikon istraživanje vrijednosti, a ne dokaz trenda.

![MaxWingspan-lineplot](../../../../../translated_images/hr/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Što odmah primjećujete? Čini se da postoji barem jedna izdvojena vrijednost – to je prilično velik raspon krila! Raspon krila veći od 2000 centimetara iznosi više od 20 metara – lutaju li Minnesotom pterodaktili? Istražimo.

Mjerenja biste mogli sortirati u Excelu kako biste pronašli te neuobičajene vrijednosti. Ovdje ih nastavite istraživati izravno na grafikonu; nemojte ih ispravljati bez provjere izvora i mjernih jedinica.

Dodajte oznake osi x kako biste prikazali o kojim je vrstama ptica riječ:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Kut određujemo u `theme` a oznake osi x i y u `xlab()` odnosno `ylab()` Funkcija `ggtitle()` daje naziv grafikonu/grafikon.

![MaxWingspan-lineplot-improved](../../../../../translated_images/hr/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Čak i kada su oznake zakrenute za 45 stupnjeva, ima ih previše da bi se mogle pročitati. Pokušajmo s drukčijim pristupom: označimo samo izdvojene vrijednosti i postavimo oznake unutar grafikona. Možete upotrijebiti dijagram raspršenja kako biste ostavili više prostora za oznake:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Što se ovdje događa? Upotrijebili ste funkciju `geom_point()` za prikaz točaka raspršenja. Time ste dodali oznake za ptice čiji je `MaxWingspan > 500` te sakrili oznake na osi x kako biste rasteretili grafikon. 

Što ste otkrili?

![MaxWingspan-scatterplot](../../../../../translated_images/hr/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtrirajte podatke

Ćelavi orao i prerijski sokol imaju neuobičajeno velik zabilježeni raspon krila. Izdvojena vrijednost **je** vrijednost koja se znatno razlikuje od većine ostalih; može upućivati na nepodudaranje mjernih jedinica, pogrešku pri bilježenju ili stvarno opažanje. Sam grafikon ne može nam reći o čemu je riječ. Izradite zaseban podatkovni okvir s rasponima krila manjima od 500 cm kako biste usporedili preostale vrijednosti:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Izradili smo zaseban podatkovni okvir `birds_filtered` za ovaj prikaz raspona krila. Zadržite izvorne `birds` podatke za brojanja i druga mjerenja: sumnjiva vrijednost raspona krila ne čini nevaljanima kategoriju ni masu ptice. Prije ispravljanja ili uklanjanja opažanja provjerite mjerne jedinice u izvoru.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/hr/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Sada kada je preostale raspone krila lakše usporediti, vratite se na cijeli skup podataka kako biste razmotrili druga pitanja.

Premda linijski grafikoni i dijagrami raspršenja mogu prikazivati podatke o vrijednostima i njihovim distribucijama, želimo razmotriti vrijednosti svojstvene ovom skupu podataka. Možete izraditi vizualizacije koje odgovaraju na sljedeća pitanja o količinama:

> - Koliko je navedenih vrsta u svakoj kategoriji ptica?
> - Koliko navedenih vrsta ima svaki zabilježeni status očuvanosti?
> - Koliko navedenih vrsta pripada svakom rodu ili redu (skupine biološke klasifikacije)?

## Istražite stupčaste grafikone

Stupčasti grafikoni korisni su kada trebate prikazati skupine podataka. Istražimo kategorije ptica u ovom skupu podataka i utvrdimo koja je najčešća prema broju vrsta.
Prebrojimo vrste u izvornom skupu podataka. Nemojte zajedno zbrajati duljine, mase i raspone krila: njihove se različite mjerne jedinice ne mogu smisleno zbrajati.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Funkcija [dplyr `count()` vraća](https://dplyr.tidyverse.org/reference/count.html) po jedan redak za svaku kategoriju. `geom_col()` upotrebljava ta brojanja kao visine stupaca. Njihov zbroj jednak je broju svih 443 vrste.

Nazivi kategorija nagurali su se uz vodoravnu os. Možemo ih učiniti čitljivijima, a da pritom ne mijenjamo brojanja.

Budući da ima mnogo kategorija, postavimo njihove oznake uz okomitu os i upotrijebimo vodoravne stupce:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` broji retke za svaku kategoriju, a `sort = TRUE` sortira brojanja od najvećeg prema najmanjem. Postavljanje razina faktora čuva redoslijed kategorija na grafikonu. `coord_flip()` zamjenjuje osi i tako stvara vodoravne stupce.

![category-length](../../../../../translated_images/hr/category-length.7e34c296690e85d6.webp)

Kategorija Ducks/Geese/Waterfowl ima najviše navedenih vrsta: 45. To ne znači da u Minnesoti ima najviše pojedinačnih ptica iz te kategorije; skup podataka ne mjeri brojnost. Uključite `birds_count` kao tablicu uz grafikon kako bi čitatelji mogli pronaći točne vrijednosti bez oslanjanja na sliku.

✅ Isprobajte neka druga brojanja u ovom skupu podataka. Iznenađuje li vas nešto?

## Uspoređivanje podataka

Možete isprobati različite usporedbe grupiranih podataka stvaranjem novih osi. Usporedite MaxLength ptica prema kategoriji:

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

Sažimamo izvorne `birds` podatke prema `Category`: najveću maksimalnu i najmanju minimalnu duljinu u svakoj kategoriji, izraženu u centimetrima. Te dvije krajnje vrijednosti mogu pripadati različitim vrstama; ne predstavljaju raspon duljine jedne ptice.

![usporedba podataka](../../../../../translated_images/hr/comparingdata.f486a450d61c7ca5.webp)

Usporedite vrijednosti sa svojim očekivanjima o tim pticama, ali prije prihvaćanja rezultata provjerite tablicu. Grafikon koji djeluje uvjerljivo nije dokaz da su temeljna mjerenja točna.

Možete izraditi zanimljivije stupčaste grafikone preklapanjem podataka. Preklopimo minimalnu i maksimalnu duljinu za određenu kategoriju ptica:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![preklopljene vrijednosti](../../../../../translated_images/hr/superimposed-values.5363f0705a1da416.webp)

Plavi stupac prikazuje najveću zabilježenu maksimalnu duljinu u kategoriji, a narančasti – najmanju zabilježenu minimalnu duljinu. Stupci su preklopljeni, a ne zbrojeni. Navedite te vrijednosti u tablici i objasnite boje kako čitatelji ne bi morali nagađati što ti stupci znače.

## 🚀 Izazov

Ovaj skup podataka o pticama sadrži mnoštvo informacija o različitim vrstama ptica u određenom ekosustavu. Potražite na internetu druge skupove podataka o pticama. Vježbajte izradu dijagrama i grafikona o tim pticama kako biste otkrili činjenice koje dosad niste znali.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Ponavljanje i samostalno učenje

Upotrijebili ste `ggplot2` za vizualizaciju količina. Za dodatnu vježbu istražite neku drugu biblioteku za vizualizaciju, primjerice [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) ili [Plotly](https://github.com/plotly/plotly.R#readme), pa usporedite kako prikazuje iste podatke.

## Zadatak

[Linije, dijagrami raspršenja i stupci](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->