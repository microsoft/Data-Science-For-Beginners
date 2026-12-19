# Vizualizarea cantităților

|![Schiță care rezumă modalități de vizualizare a cantităților](../../../../../translated_images/ro/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Vizualizarea cantităților - _Schiță de [@nitya](https://twitter.com/nitya)_ |

În această lecție, vei folosi R pentru a compara măsurători și a număra categorii într-un set de date cu specii de păsări din Minnesota. Fiecare dintre cele 443 de rânduri descrie o specie, nu o pasăre individuală sau un recensământ al populației. De asemenea, vei investiga măsurătorile suspecte, în loc să presupui că un set de date pregătit nu conține erori.

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observarea anvergurii aripilor cu ggplot2

O bibliotecă excelentă pentru a crea grafice și diagrame simple, dar și sofisticate, de diferite tipuri este [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). În general, procesul de reprezentare grafică a datelor folosind aceste biblioteci presupune identificarea părților din cadrul tău de date pe care vrei să le folosești, efectuarea transformărilor necesare asupra datelor, atribuirea valorilor pentru axele x și y, alegerea tipului de grafic și apoi afișarea graficului.

`ggplot2` urmează [Gramatica graficii](https://en.wikipedia.org/wiki/Ggplot2): un mod de a descrie o diagramă prin date, mapări vizuale și straturi. O **mapare estetică** conectează o coloană la o proprietate vizuală, precum poziția orizontală sau culoarea. O **geometrie** specifică marcajele de desenat, precum puncte, linii sau bare.

> ✅ Grafic = Date + Estetici + Geometrie
>
> - Datele se referă la setul de date
> - Esteticile indică variabilele care trebuie studiate (variabile x și y)
> - Geometria se referă la tipul de grafic (grafic liniar, diagramă cu bare etc.)

Alege geometria potrivită (tipul de grafic) în funcție de datele tale și de povestea pe care vrei să o spui prin intermediul graficului. 

> - Pentru a analiza tendințele în timp: linie
> - Pentru a compara valorile categoriilor: bară sau coloană
> - Pentru a arăta cum se raportează părțile la întreg: diagramă circulară
> - Pentru a arăta distribuția numerică: histogramă sau diagramă cu cutii
> - Pentru a arăta relațiile dintre două măsurători: diagramă de dispersie

✅ Poți consulta și această fișă de referință descriptivă [fișă de referință](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) pentru ggplot2.

## Construiește un grafic liniar al valorilor anvergurii aripilor păsărilor

Deschide consola R având directorul acestei lecții drept director de lucru și importă setul de date. Înainte de a începe, pregătește R cu `ggplot2` și `dplyr` folosind sursa de pachete aprobată de instituția ta. Niciun exemplu nu instalează pachete; consultă [instrucțiunile de validare R](../README.md).
> Notă: setul de date este stocat în rădăcina acestui depozit, în directorul `/data` folder.

Să importăm setul de date și să-i examinăm primele rânduri. Funcția R `head()` afișează implicit șase rânduri; tabelul de mai jos este un extras de cinci rânduri.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Primele rânduri ale datelor conțin atât text, cât și numere:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Să reprezentăm grafic valorile maxime ale anvergurii aripilor. Lungimile și anvergurile aripilor sunt exprimate în centimetri (cm), iar masa corporală în grame (g), iar valorile suspecte vor fi investigate mai jos.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Aici, încarci pachetul deja instalat `ggplot2` cu `library("ggplot2")`. `ggplot()` specifică setul de date și variabilele axelor; `geom_line()` adaugă o linie. Numele păsărilor nu reprezintă o serie temporală, așadar această primă linie explorează valorile, nu oferă dovezi ale unei tendințe.

![MaxWingspan-lineplot](../../../../../translated_images/ro/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Ce observi imediat? Pare să existe cel puțin o valoare aberantă — ce anvergură a aripilor!! O anvergură a aripilor de peste 2000 de centimetri înseamnă mai mult de 20 de metri — oare cutreieră pterodactilii Minnesota? Să investigăm.

Ai putea sorta măsurătorile în Excel pentru a localiza aceste valori neobișnuite. Aici, continuă să le investighezi direct în grafic; nu le corecta fără să verifici sursa și unitățile.

Adaugă etichete pe axa x pentru a indica despre ce fel de păsări este vorba:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Specificăm unghiul în `theme` și etichetele axelor x și y în `xlab()` și, respectiv, `ylab()` . Funcția `ggtitle()` dă graficului un nume/grafic.

![MaxWingspan-lineplot-improved](../../../../../translated_images/ro/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Chiar și cu etichetele rotite la 45 de grade, sunt prea multe pentru a putea fi citite. Să încercăm o altă strategie: etichetăm doar valorile aberante și plasăm etichetele în interiorul graficului. Poți folosi un grafic de dispersie pentru a face mai mult loc etichetelor:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Ce se întâmplă aici? Ai folosit funcția `geom_point()` pentru a reprezenta punctele de dispersie. Astfel, ai adăugat etichete pentru păsările ale căror valori `MaxWingspan > 500` și ai ascuns și etichetele de pe axa x pentru a reduce aglomerarea graficului. 

Ce ai descoperit?

![MaxWingspan-scatterplot](../../../../../translated_images/ro/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtrează-ți datele

Vulturul pleșuv și șoimul de prerie au anverguri ale aripilor înregistrate neobișnuit de mari. O valoare **aberantă** este o valoare care se îndepărtează mult de majoritatea celorlalte valori; ea poate reflecta o neconcordanță a unităților, o eroare de înregistrare sau o observație reală. Graficul singur nu ne poate spune care dintre acestea este cazul. Creează un cadru de date separat, cu anverguri ale aripilor sub 500 cm, pentru a compara valorile rămase:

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

Am creat un cadru de date separat `birds_filtered` pentru această ilustrare a anvergurii aripilor. Păstrează datele originale `birds` pentru numărători și alte măsurători: o anvergură suspectă a aripilor nu invalidează categoria sau masa unei păsări. Verifică unitățile în sursă înainte de a corecta sau elimina o observație.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/ro/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Acum că anvergurile rămase sunt mai ușor de comparat, revino la setul de date complet pentru alte întrebări.

Deși graficele liniare și cele de dispersie pot afișa informații despre valorile datelor și distribuțiile lor, vrem să ne gândim la valorile specifice acestui set de date. Ai putea crea vizualizări pentru a răspunde la următoarele întrebări despre cantități:

> - Câte specii listate aparțin fiecărei categorii de păsări?
> - Câte specii listate au fiecare dintre statuturile de conservare înregistrate?
> - Câte specii listate aparțin fiecărui gen sau ordin (grupuri de clasificare biologică)?

## Explorează diagramele cu bare

Diagramele cu bare sunt practice când trebuie să arăți grupări de date. Să explorăm categoriile de păsări din acest set de date și să aflăm care este cea mai frecventă după număr.
Să numărăm speciile din setul de date original. Nu combina lungimile, masele și anvergurile aripilor: unitățile lor diferite nu pot fi adunate în mod semnificativ.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Funcția [dplyr `count()` returnează](https://dplyr.tidyverse.org/reference/count.html) un rând pentru fiecare categorie. `geom_col()` folosește aceste numărători drept înălțimi ale barelor. Însumate, acestea reprezintă toate cele 443 de specii.

Numele categoriilor aglomerează axa orizontală. Le putem face mai ușor de citit fără a schimba numărătorile.

Deoarece există multe categorii, plasează etichetele lor pe axa verticală și folosește bare orizontale:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` numără rândurile pentru fiecare categorie, iar `sort = TRUE` ordonează numărătorile de la cea mai mare la cea mai mică. Setarea nivelurilor factorului păstrează ordinea categoriilor în grafic. `coord_flip()` inversează axele pentru a obține bare orizontale.

![category-length](../../../../../translated_images/ro/category-length.7e34c296690e85d6.webp)

Categoria Ducks/Geese/Waterfowl are cele mai multe specii listate: 45. Asta nu înseamnă că în această categorie se află cele mai multe păsări individuale din Minnesota; setul de date nu măsoară abundența. Include `birds_count` un tabel alături de grafic, astfel încât cititorii să poată afla valorile exacte fără a se baza pe imagine.

✅ Încearcă să faci și alte numărători în acest set de date. Te surprinde ceva?

## Compararea datelor

Poți încerca diferite comparații ale datelor grupate creând axe noi. Încearcă să compari MaxLength pentru o pasăre, în funcție de categoria acesteia:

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

Rezumatul datelor originale `birds` este realizat după `Category`: cea mai mare lungime maximă și cea mai mică lungime minimă din fiecare categorie, în centimetri. Aceste două extreme pot aparține unor specii diferite; ele nu reprezintă intervalul unei singure păsări.

![compararea datelor](../../../../../translated_images/ro/comparingdata.f486a450d61c7ca5.webp)

Compară valorile cu ceea ce te aștepți să observi la aceste păsări, dar verifică tabelul înainte de a accepta rezultatul. Un grafic care pare plauzibil nu dovedește că măsurătorile de la bază sunt corecte.

Poți crea vizualizări mai interesante cu diagrame cu bare suprapunând date. Să suprapunem lungimile minime și maxime pentru o anumită categorie de păsări:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![valori suprapuse](../../../../../translated_images/ro/superimposed-values.5363f0705a1da416.webp)

Bara albastră arată cea mai mare lungime maximă înregistrată pentru categorie; cea portocalie arată cea mai mică lungime minimă. Acestea sunt suprapuse, nu adunate. Prezintă valorile într-un tabel și explică culorile, astfel încât cititorii să nu fie nevoiți să deducă ce înseamnă cele două bare.

## 🚀 Provocare

Acest set de date despre păsări oferă o mulțime de informații despre diferitele tipuri de păsări dintr-un anumit ecosistem. Caută pe internet și vezi dacă poți găsi alte seturi de date despre păsări. Exersează crearea de diagrame și grafice despre aceste păsări pentru a descoperi lucruri pe care nu le știai.

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Recapitulare și studiu individual

Ai folosit `ggplot2` pentru a vizualiza cantități. Pentru exerciții opționale, explorează o altă bibliotecă de vizualizare, precum [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) sau [Plotly](https://github.com/plotly/plotly.R#readme), și compară modul în care prezintă aceleași date.

## Temă

[Linii, puncte de dispersie și bare](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->