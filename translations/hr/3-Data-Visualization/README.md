# Vizualizacije

![pčela na cvijetu lavande](../../../translated_images/hr/bee.0aa1d91132b12e3a.webp)
> Fotografija autora <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> na <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplashu</a>


Vizualizacija podataka jedan je od najvažnijih zadataka podatkovnog znanstvenika. Slika vrijedi tisuću riječi, a vizualizacija vam može pomoći da prepoznate razne zanimljive značajke svojih podataka, kao što su skokovi, odstupajuće vrijednosti, grupiranja, trendovi i drugo, što vam može pomoći da razumijete priču koju vaši podaci pokušavaju ispričati.

U ovih pet lekcija istražit ćete podatke iz prirode i izraditi zanimljive i lijepe vizualizacije koristeći se raznim tehnikama.

Pripremite [zajedničko Pythonovo okruženje](../INSTALLATION.md) prije otvaranja bilježnica (pandas, NumPy, Matplotlib, Seaborn i PyWaffle). Pokrenite svaku bilježnicu tako da njezin vlastiti direktorij bude radni direktorij: primjeri u README datotekama lekcija koriste `../../data`, dok referentne bilježnice u `solution` koriste `../../../data`. Početne bilježnice koje sadrže samo naslove namjerno prepuštaju analizu vama. Za R pakete, radne direktorije i provjere izvođenja slijedite [vodič za postavljanje R-a](R/README.md).

Pokrenite ciljane Pythonove provjere iz korijena repozitorija pomoću `python -m unittest discover -s 3-Data-Visualization/tests -v`. One izvršavaju četiri referentne bilježnice, bilježnicu o korelaciji i Pythonove primjere u lekcijama na engleskom jeziku, spremaju prikazane grafikone u direktorij koji se zanemaruje `artifacts`, te provjeravaju numeričke rezultate. Za dodatnu vježbu s klasičnim predviđanjem, Microsoftov projekt [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) nadovezuje se na ove vještine istraživanja podataka.

| Broj teme | Tema | Povezana lekcija | Autor |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Vizualizacija količina | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Vizualizacija distribucije | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Vizualizacija udjela | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Vizualizacija odnosa | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Izrada smislenih vizualizacija | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Zahvale

Ove lekcije o vizualizaciji napisane su uz 🌸, a autorice su [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) i [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Podaci o proizvodnji meda u SAD-u preuzeti su iz projekta Jessice Li na platformi [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Ti [podaci](https://usda.library.cornell.edu/concern/publications/rn301137d) potječu od [Ministarstva poljoprivrede Sjedinjenih Američkih Država](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Podaci o gljivama Agaricus/i Lepiota preuzeti su s platforme [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), a Hatteras Dunton ih je doradio. Opisuju hipotetske uzorke koji odgovaraju 23 vrste listićavih gljiva, na temelju djela *Terenski vodič Audubonova društva za sjevernoameričke gljive* (1981). Izvorni skup podataka doniran je repozitoriju UCI Machine Learning Repository 1987. godine. Riječ je o analitičkoj vježbi, a ne o vodiču za prepoznavanje jestivih gljiva.

🦆 Podaci o pticama Minnesote preuzeti su s platforme [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) i preuzeti s [Wikipedije](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) gdje ih je prikupila Hannah Collins.

Svi ovi skupovi podataka licencirani su kao [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->