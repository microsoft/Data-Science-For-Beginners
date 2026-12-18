# Vizualizace

![včela na květu levandule](../../../translated_images/cs/bee.0aa1d91132b12e3a.webp)
> Foto: <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> na <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Vizualizace dat je jedním z nejdůležitějších úkolů datového vědce. Obrázky vydají za tisíc slov a vizualizace vám může pomoci odhalit nejrůznější zajímavé vlastnosti dat, jako jsou výkyvy, odlehlé hodnoty, seskupení, tendence a další, které vám pomohou porozumět příběhu, který se vám vaše data snaží vyprávět.

V těchto pěti lekcích prozkoumáte data z přírody a pomocí různých technik vytvoříte zajímavé a působivé vizualizace.

Připravte [sdílené prostředí Pythonu](../INSTALLATION.md) před otevřením notebooků (pandas, NumPy, Matplotlib, Seaborn a PyWaffle). Každý notebook spouštějte s jeho vlastním adresářem jako pracovním adresářem: příklady v souboru README lekce používají `../../data`, zatímco referenční notebooky v `solution` používají `../../../data`. Úvodní notebooky obsahující pouze nadpisy záměrně ponechávají analýzu na vás. Informace o balíčcích R, pracovních adresářích a kontrolách spuštění najdete v [příručce k nastavení R](R/README.md).

Spusťte cílené kontroly Pythonu z kořenového adresáře repozitáře pomocí `python -m unittest discover -s 3-Data-Visualization/tests -v`. Spouštějí čtyři referenční notebooky, korelační notebook a anglické bloky kódu Pythonu v lekcích, ukládají vykreslené grafy do ignorovaného adresáře `artifacts`a ověřují numerické výsledky. Další procvičování klasické predikce nabízí projekt Microsoftu [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) , který navazuje na tyto dovednosti při průzkumu dat.

| Číslo tématu | Téma | Propojená lekce | Autor |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Vizualizace hodnot | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Vizualizace rozložení | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Vizualizace podílů | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Vizualizace vztahů | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Tvorba smysluplných vizualizací | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Poděkování

Tyto lekce o vizualizaci vytvořili s 🌸 [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) a [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Údaje o produkci medu v USA pocházejí z projektu Jessicy Li na [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Sada [dat](https://usda.library.cornell.edu/concern/publications/rn301137d) je odvozena od [Ministerstva zemědělství Spojených států](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Údaje o houbách Agaricus/a Lepiota pocházejí z [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), které Hatteras Dunton upravil. Popisují hypotetické vzorky odpovídající 23 druhům lupenatých hub podle díla *The Audubon Society Field Guide to North American Mushrooms* (1981). Původní soubor dat byl v roce 1987 věnován UCI Machine Learning Repository. Jde o analytické cvičení, nikoli o příručku k určování jedlých hub.

🦆 Údaje o ptácích v Minnesotě pocházejí z [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) ; z Wikipedie je získala [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) Hannah Collinsová.

Všechny tyto soubory dat jsou licencovány jako [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->