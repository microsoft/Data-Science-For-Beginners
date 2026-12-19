# Vizualizácie

![včela na kvete levandule](../../../translated_images/sk/bee.0aa1d91132b12e3a.webp)
> Foto: <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> na <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Vizualizácia údajov je jednou z najdôležitejších úloh dátového vedca. Obrázok vydá za tisíc slov a vizualizácia vám môže pomôcť identifikovať rôzne zaujímavé vlastnosti údajov, ako sú špičky, odľahlé hodnoty, zoskupenia, trendy a ďalšie, vďaka ktorým môžete pochopiť príbeh, ktorý sa vám údaje snažia vyrozprávať.

V týchto piatich lekciách preskúmate údaje z prírody a pomocou rôznych techník vytvoríte zaujímavé a pôsobivé vizualizácie.

Pripravte si [zdieľané prostredie Python](../INSTALLATION.md) pred otvorením notebookov (pandas, NumPy, Matplotlib, Seaborn a PyWaffle). Každý notebook spúšťajte s jeho vlastným adresárom ako pracovným adresárom: príklady v súboroch README k lekciám používajú `../../data`, zatiaľ čo referenčné notebooky v `solution` používajú `../../../data`. Úvodné notebooky obsahujúce iba nadpisy zámerne ponechávajú analýzu na vás. Informácie o balíkoch R, pracovných adresároch a kontrolách spustenia nájdete v [sprievodcovi nastavením R](R/README.md).

Cielené kontroly Pythonu spustite z koreňového adresára úložiska pomocou `python -m unittest discover -s 3-Data-Visualization/tests -v`. Spustia štyri referenčné notebooky, notebook korelácií a anglické bloky kódu Pythonu v lekciách, uložia vykreslené grafy do ignorovaného adresára `artifacts`Microsoftov kurz [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) nadväzuje na tieto zručnosti v oblasti skúmania údajov.

| Číslo témy | Téma | Prepojená lekcia | Autor |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Vizualizácia množstiev | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Vizualizácia rozdelenia | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Vizualizácia podielov | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Vizualizácia vzťahov | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Tvorba zmysluplných vizualizácií | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Poďakovanie

Tieto lekcie o vizualizáciách s 🌸 pripravili [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) a [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Údaje o produkcii medu v USA pochádzajú z projektu Jessicy Li na [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). [Údaje](https://usda.library.cornell.edu/concern/publications/rn301137d) sú odvodené od [Ministerstva poľnohospodárstva Spojených štátov](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Údaje o hubách Agaricus/a Lepiota pochádzajú z [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), upravil ich Hatteras Dunton. Opisujú hypotetické vzorky zodpovedajúce 23 druhom lupenatých húb a vychádzajú z diela *The Audubon Society Field Guide to North American Mushrooms* (1981). Pôvodný súbor údajov bol v roku 1987 darovaný do úložiska UCI Machine Learning Repository. Ide o analytické cvičenie, nie o príručku na určovanie jedlých húb.

🦆 Údaje o vtákoch v Minnesote pochádzajú z [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) a boli získané z [Wikipédie](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) Hannah Collinsovou.

Všetky tieto súbory údajov sú licencované ako [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->