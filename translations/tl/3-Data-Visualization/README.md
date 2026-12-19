# Mga Biswalisasyon

![isang bubuyog sa bulaklak ng lavender](../../../translated_images/tl/bee.0aa1d91132b12e3a.webp)
> Kuha ni <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> sa <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Ang pagbibiswalisa ng datos ay isa sa pinakamahahalagang gawain ng isang data scientist. Katumbas ng 1000 salita ang isang larawan, at makakatulong ang isang biswalisasyon na matukoy mo ang iba't ibang kawili-wiling bahagi ng iyong datos, gaya ng mga biglaang pagtaas, outlier, pagpapangkat, trend, at marami pang iba, na makakatulong sa iyong maunawaan ang kuwentong nais ipahayag ng iyong datos.

Sa limang araling ito, susuriin mo ang datos na nagmula sa kalikasan at lilikha ka ng mga kawili-wili at magagandang biswalisasyon gamit ang iba't ibang pamamaraan.

Ihanda ang [nakabahaging kapaligiran ng Python](../INSTALLATION.md) bago buksan ang mga notebook (pandas, NumPy, Matplotlib, Seaborn at PyWaffle). Patakbuhin ang bawat notebook habang ang sarili nitong direktoryo ang ginagamit na working directory: ginagamit ng mga halimbawa sa README ng aralin ang `../../data`, samantalang ginagamit ng mga reference notebook sa `solution` ang `../../../data`. Sadyang walang laman ang mga starter notebook na heading lang, upang ikaw ang magsagawa ng pagsusuri. Para sa mga R package, working directory at pagsusuri ng pagpapatakbo, sundin ang [gabay sa pagse-setup ng R](R/README.md).

Patakbuhin ang mga nakatuong pagsusuri sa Python mula sa root ng repository gamit ang `python -m unittest discover -s 3-Data-Visualization/tests -v`. Pinapatakbo ng mga ito ang apat na reference notebook, ang correlation notebook, at ang mga Python code fence sa mga araling Ingles, sine-save ang mga na-render na plot sa ilalim ng hindi sinusubaybayang `artifacts`, at sinusuri ang mga numerikal na resulta. Para sa karagdagang pagsasanay sa klasikong prediksyon, pinalalawak ng [Machine Learning for Beginners ng Microsoft](https://github.com/microsoft/ML-For-Beginners) ang mga kasanayang ito sa pagsusuri ng datos.

| Bilang ng Paksa | Paksa | Naka-link na Aralin | May-akda |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Pagbibiswalisa ng mga dami | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Pagbibiswalisa ng distribusyon | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Pagbibiswalisa ng mga proporsyon | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Pagbibiswalisa ng mga ugnayan | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Paglikha ng Makabuluhang mga Biswalisasyon | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Mga Pagkilala

Isinulat ang mga araling ito tungkol sa biswalisasyon sa tulong ni 🌸 [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) at [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Kinuha ang datos tungkol sa Produksiyon ng Pulot-pukyutan sa US mula sa proyekto ni Jessica Li sa [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Ang [datos](https://usda.library.cornell.edu/concern/publications/rn301137d) ay nagmula sa [Kagawaran ng Agrikultura ng Estados Unidos](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Ang datos tungkol sa kabuteng Agaricus/at Lepiota ay nagmula sa [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), at binago ni Hatteras Dunton. Inilalarawan nito ang mga hipotetikal na sampol na kumakatawan sa 23 uri ng mga kabuteng may hasang, batay sa *Gabay sa mga Kabute ng Hilagang Amerika ng Audubon Society* (1981). Ibinigay ang orihinal na dataset sa UCI Machine Learning Repository noong 1987. Isa itong pagsasanay sa pagsusuri, hindi gabay sa pagtukoy ng mga nakakain na kabute.

🦆 Ang datos tungkol sa mga Ibon ng Minnesota ay mula sa [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) na kinuha mula sa [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) ni Hannah Collins.

Lisensyado ang lahat ng dataset na ito sa ilalim ng [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->