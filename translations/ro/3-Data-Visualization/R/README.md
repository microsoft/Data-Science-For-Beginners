# Vizualizări cu R

Alternativele R în limba engleză acoperă lecțiile 09–12 cu aceleași seturi de date incluse ca parcursul Python. Lecția 13 folosește [proiectul de rețea JavaScript comun](../13-meaningful-visualizations/README.md), nu o aplicație R separată.

Pregătiți o instalare R acceptată în prezent, cu **ggplot2 4.0 sau o versiune mai nouă** și **dplyr 1.1 sau o versiune mai nouă** înainte de a începe. Folosiți oglinda CRAN aprobată de organizația dvs. și/procesul de gestionare a pachetelor; exemplele de analiză nu instalează niciodată pachete și nu descarcă date. Pentru aceste exemple nu aveți nevoie de tidyverse, lubridate, colorspace, webr sau waffle.

## Rulați o lecție

Setați directorul de lucru R la directorul care conține README-ul lecției respective (de exemplu `3-Data-Visualization/R/09-visualization-quantities`). Rulați blocurile de cod în ordine într-o sesiune R nouă. Căile către date, precum `r` Căile către date, precum `../../../data/birds.csv` sunt relative la acel director. Imaginile ilustrative existente sunt istorice; codul definește etichetele actuale, agregarea și semantica diagramelor.

Pachetele necesare pot fi verificate fără a instala nimic:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Validați exemplele în limba engleză

Din rădăcina depozitului, cu Python și `Rscript` în PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Executorul extrage doar blocurile R din cele patru fișiere README ale lecțiilor în limba engleză și execută fiecare secvență într-un **nou** `Rscript --vanilla` proces, afișează obiectele ggplot într-un PDF și verifică totalurile seturilor de date și agregarea. Nu execută niciodată blocuri shell de/instalare sau conținut localizat. Scripturile, PDF-urile și jurnalele sunt scrise în directorul ignorat `3-Data-Visualization/artifacts/r`; niciun notebook sursă sau nicio ilustrație nu este suprascrisă.

Lipsa unui mediu de execuție R sau a unui pachet este un **eșec al etapei de validare**, nu o validare reușită. Rulați această comandă pe un calculator cu R pentru a vă verifica modificările; testele pentru notebookuri Python sau JavaScript nu validează R. Consultați [înregistrarea validării](../../VALIDATION.md) din depozit pentru a vedea diferența dintre disponibilitatea locală a mediului de execuție și rulările CI R finalizate.

## Exerciții practice și rezultate așteptate

- [09: Cantități](09-visualization-quantities/README.md): 443 de înregistrări despre specii de păsări; numărul înregistrărilor pe categorii însumează 443. Păstrați în sursă observațiile suspecte privind anvergura aripilor.
- [10: Distribuții](10-visualization-distributions/README.md): 193 de înregistrări despre specii în subsetul de 1–60 g; intervale comune și etichete oneste ale numărului de observații.
- [11: Proporții](11-visualization-proportions/README.md): 8.124 de observații despre ciuperci; 4.208 comestibile și 3.916 otrăvitoare. Diagrama waffle cu 1.000 de dale folosește rotunjire explicită.
- [12: Relații](12-visualization-relationships/README.md): 626 de observații stat/an privind mierea; totalurile și randamentul ponderat după numărul de colonii diferă de prețul mediu neponderat la nivel de stat.
- [13: Vizualizări semnificative](13-meaningful-vizualizations/README.md): exercițiu comun despre grafuri și temă.

Temele rămân în sarcina cursanților. Activitatea Excel este un exercițiu manual de revizuire a diagramelor; rularea acestor verificări nu înseamnă că ați finalizat-o.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->