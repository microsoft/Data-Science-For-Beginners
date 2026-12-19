# Vizualizări

![o albină pe o floare de lavandă](../../../translated_images/ro/bee.0aa1d91132b12e3a.webp)
> Fotografie de <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> pe <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Vizualizarea datelor este una dintre cele mai importante sarcini ale unui specialist în știința datelor. Imaginile valorează cât o mie de cuvinte, iar o vizualizare te poate ajuta să identifici tot felul de aspecte interesante ale datelor, precum vârfuri, valori aberante, grupări, tendințe și altele, care te pot ajuta să înțelegi povestea pe care încearcă să ți-o spună datele.

În aceste cinci lecții, veți explora date provenite din natură și veți crea vizualizări interesante și frumoase folosind diverse tehnici.

Pregătiți [mediul Python partajat](../INSTALLATION.md) înainte de a deschide notebookurile (pandas, NumPy, Matplotlib, Seaborn și PyWaffle). Rulați fiecare notebook cu propriul director ca director de lucru: exemplele din README-ul lecției folosesc `../../data`, în timp ce notebookurile de referință din `solution` utilizează `../../../data`. Notebookurile inițiale care conțin doar titluri vă lasă în mod intenționat analiza pe seama voastră. Pentru pachetele R, directoarele de lucru și verificările de execuție, urmați [ghidul de configurare R](R/README.md).

Rulați verificările Python specifice din rădăcina depozitului cu `python -m unittest discover -s 3-Data-Visualization/tests -v`. Acestea execută cele patru notebookuri de referință, notebookul de corelație și blocurile de cod Python în limba engleză din lecții, salvează graficele generate în `artifacts`și verifică rezultatele numerice. Pentru exerciții suplimentare de predicție clasică, proiectul Microsoft [Învățare automată pentru începători](https://github.com/microsoft/ML-For-Beginners) se bazează pe aceste competențe de explorare a datelor.

| Numărul subiectului | Subiect | Lecția asociată | Autor |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Vizualizarea cantităților | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Vizualizarea distribuției | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Vizualizarea proporțiilor | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Vizualizarea relațiilor | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Crearea unor vizualizări relevante | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Credite

Aceste lecții despre vizualizare au fost scrise cu 🌸 de [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) și [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Datele privind producția de miere din SUA provin din proiectul lui Jessica Li despre [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Setul de [date](https://usda.library.cornell.edu/concern/publications/rn301137d) provine de la [Departamentul Agriculturii al Statelor Unite](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Datele despre ciupercile Agaricus/și Lepiota provin de la [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), revizuite de Hatteras Dunton. Acestea descriu eșantioane ipotetice corespunzătoare a 23 de specii de ciuperci cu lamele, pe baza *Ghidului de teren al Societății Audubon pentru ciupercile din America de Nord* (1981). Setul de date original a fost donat către UCI Machine Learning Repository în 1987. Este un exercițiu de analiză, nu un ghid pentru identificarea ciupercilor comestibile.

🦆 Datele despre păsările din Minnesota provin de la [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) preluate de pe [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) de Hannah Collins.

Toate aceste seturi de date sunt distribuite sub licența [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->