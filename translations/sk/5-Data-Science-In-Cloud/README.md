# Dátová veda v cloude

![cloud-picture](../../../translated_images/sk/cloud-picture.f5526de3c6c6387b.webp)

> Foto od [Jelleke Vanooteghem](https://unsplash.com/@ilumire) z [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Keď objem dát alebo tréningové úlohy presiahnu možnosti notebooku, môžu pomôcť cloudové zdroje.
Tieto tri lekcie predstavujú cloud a potom sa venujú klasifikácii
klasických tabuľkových údajov pomocou Azure Machine Learning Studio a podporovanej súpravy SDK pre Python
v2 (`azure-ai-ml`). Historický súbor údajov o srdcovom zlyhaní zaznamenáva **úmrtia počas
sledovania pacientov so srdcovým zlyhaním**, nie srdcové infarkty ani vznik
srdcového zlyhania. Ide o vzdelávací príklad, nie o nástroj na klinické rozhodovanie.

kontrakt/dátovej schémy
Príprava na lokálnom počítači a kontroly objektov SDK nevyžadujú účet Azure. Živé trénovanie
a nasadenie si vyžadujú výslovné schválenie pracovného priestoru, oprávnení, kvóty a rozpočtu;
offline kontroly ich **ne** overili.

![project-schema](../../../translated_images/sk/project-schema.420e56d495624541.webp)

## Témy

1. [Prečo používať cloud na dátovú vedu?](17-Introduction/README.md)
2. [Dátová veda v cloude: spôsob „Low code/No code“ ](18-Low-Code/README.md)
3. [Dátová veda v cloude: spôsob „Azure ML SDK“ ](19-Azure/README.md)

## Voliteľné ďalšie vzdelávanie

Spoločnosť Microsoft ponúka [Generatívna AI pre začiatočníkov](https://github.com/microsoft/generative-ai-for-beginners)
Táto séria sa venuje tvorbe aplikácií s generatívnou AI. Ide o samostatnú, voliteľnú vzdelávaciu
cestu – nie je predpokladom ani náhradou za klasické strojové učenie s tabuľkovými údajmi v tomto module
pomocou Azure Machine Learning Studio a SDK v2.

## Poďakovanie

Tieto lekcie vytvorili s ☁️ a 💕 [Maud Levy](https://twitter.com/maudstweets) a [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Cloudové príklady využívajú súbor údajov [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
s licenciou [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Lekcia 19 uvádza presný zdrojový súbor a kontrolný súčet, ktoré používajú obe cloudové
lekcie. Súbor údajov má aj [zrkadlovú kópiu na Kaggle, ktorú zdieľa Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
potichu nenahrádzajte bajty overeného zdroja bajtmi zo zrkadlovej kópie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->