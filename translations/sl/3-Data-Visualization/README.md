# Vizualizacije

![čebela na cvetu sivke](../../../translated_images/sl/bee.0aa1d91132b12e3a.webp)
> Fotografija: <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> na <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Vizualizacija podatkov je ena najpomembnejših nalog podatkovnega znanstvenika. Slike povedo več kot tisoč besed, vizualizacija pa vam lahko pomaga prepoznati najrazličnejše zanimive značilnosti podatkov, kot so skoki, osamelci, skupine, trendi in še več, ter tako razumeti zgodbo, ki jo pripovedujejo vaši podatki.

V teh petih lekcijah boste raziskovali podatke iz narave ter z različnimi tehnikami ustvarili zanimive in čudovite vizualizacije.

Pripravite [skupno okolje Python](../INSTALLATION.md) pred odpiranjem zvezkov (pandas, NumPy, Matplotlib, Seaborn in PyWaffle). Vsak zvezek zaženite tako, da je njegov imenik delovni imenik: primeri v datotekah README za lekcije uporabljajo `../../data`, medtem ko referenčni zvezki v `solution` uporabljajo `../../../data`. Začetni zvezki, ki vsebujejo samo naslove, analizo namenoma prepuščajo vam. Za pakete R, delovne imenike in preverjanje izvajanja upoštevajte [vodnik za nastavitev R](R/README.md).

Osredotočena preverjanja Pythona zaženite iz korenskega imenika repozitorija z ukazom `python -m unittest discover -s 3-Data-Visualization/tests -v`. Izvedejo štiri referenčne zvezke, zvezek o korelaciji in odseke lekcij v Pythonu v angleščini, shranijo izrisane grafe v prezrti imenik `artifacts`ter preverijo numerične rezultate. Za dodatno vajo s klasičnim napovedovanjem je Microsoftov tečaj [Strojno učenje za začetnike](https://github.com/microsoft/ML-For-Beginners) nadgradnja teh veščin raziskovanja podatkov.

| Številka teme | Tema | Povezana lekcija | Avtor |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Vizualizacija količin | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Vizualizacija porazdelitve | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Vizualizacija deležev | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Vizualizacija povezav | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Ustvarjanje smiselnih vizualizacij | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Zahvale

Te lekcije o vizualizaciji so z 🌸 pripravile [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) in [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Podatki o proizvodnji medu v ZDA izvirajo iz projekta Jessice Li na spletnem mestu [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). [podatki](https://usda.library.cornell.edu/concern/publications/rn301137d) izhajajo iz virov [Ministrstva za kmetijstvo Združenih držav Amerike](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Podatki o gobah Agaricus/in Lepiota izvirajo s spletnega mesta [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), uredil pa jih je Hatteras Dunton. Opisujejo hipotetične vzorce, ki ustrezajo 23 vrstam gob z lističi, in temeljijo na delu *The Audubon Society Field Guide to North American Mushrooms* (1981). Izvirni nabor podatkov je bil leta 1987 podarjen repozitoriju UCI Machine Learning Repository. Gre za vajo iz analize, ne pa za vodnik za prepoznavanje užitnih gob.

🦆 Podatki o pticah v Minnesoti so s spletnega mesta [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) pridobljeni s spletne strani [Wikipedija](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) , pridobila pa jih je Hannah Collins.

Vsi ti nabori podatkov so licencirani pod licenco [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->