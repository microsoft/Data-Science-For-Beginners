# Životný cyklus dátovej vedy: analýza

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Životný cyklus dátovej vedy: analýza – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Ciele vzdelávania a predpoklady

Použite kurzové prostredie Pythonu a spustite notebook v adresári
tejto lekcie. Nadväzujúc na lekcie 7 a 14 budete sumarizovať, vzorkovať a
dopytovať údaje, identifikovať nezrovnalosti a vysvetľovať, prečo vzorce samy osebe
nedokazujú príčinnú súvislosť ani reprezentatívnosť.

Analýza v životnom cykle dát skúma, či dostupné údaje dokážu pomôcť odpovedať na otázku. Môže odhaliť, že sú potrebné ďalšie alebo odlišné dôkazy. V tomto kroku možno tiež posúdiť, či model rieši zamýšľaný problém. Táto lekcia sa zameriava na exploračnú analýzu údajov (EDA): techniky na odhaľovanie vlastností, vzťahov a obmedzení pred modelovaním.

 Ako príklad použijeme súbor údajov z [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) a ukážeme, ako tento postup uplatniť v jazyku Python a knižnici Pandas. Tento súbor údajov obsahuje počty niektorých bežných slov v e-mailoch, ktorých zdroje sú anonymné. Na sledovanie postupu použite [notebook](notebook.ipynb) v tomto adresári.

## Exploračná analýza údajov

Vo fáze získavania v životnom cykle sa zhromažďujú údaje a určujú sa riešené problémy a otázky. Ako však vieme, či nám údaje pomôžu dosiahnuť konečný cieľ? 
Pripomeňme si, že dátový vedec si pri získavaní údajov môže klásť tieto otázky:

-   Mám dostatok údajov na vyriešenie tohto problému?
-   Majú údaje pre tento problém prijateľnú kvalitu?
-   Ak vďaka týmto údajom objavím ďalšie informácie, mali by sme zvážiť zmenu alebo nové vymedzenie cieľov?
Exploračná analýza údajov je proces, v ktorom sa s údajmi oboznamujeme. Pomáha odpovedať na tieto otázky a identifikovať aj náročné stránky práce so súborom údajov. Pozrime sa na niektoré techniky, ktoré sa na to používajú.

## Profilovanie údajov, deskriptívna štatistika a Pandas

Ako zistíme, či máme dostatok údajov na vyriešenie tohto problému? Profilovanie údajov môže pomocou techník deskriptívnej štatistiky sumarizovať a zhromaždiť všeobecné informácie o našom súbore údajov. Pomáha nám pochopiť, čo máme k dispozícii, a deskriptívna štatistika nám pomáha zistiť, koľko toho máme. 

V predchádzajúcich lekciách sme na sumarizáciu číselných stĺpcov použili metódu knižnice pandas [`describe()` metódu](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) . Vypíše počet neprázdnych hodnôt, minimálne a maximálne hodnoty, priemery, štandardné odchýlky a kvantily. Tieto súhrny pomáhajú preskúmať pokrytie údajov a neobvyklé hodnoty, samy osebe však nedokazujú, že sú údaje dostatočné alebo reprezentatívne.

## Vzorkovanie a dopytovanie

Preskúmanie rozsiahleho súboru údajov môže zabrať veľa času. Vzorka je menší výber, ktorý nám pomáha údaje preskúmať. Väčšia a dobre navrhnutá vzorka môže znížiť náhodnú neistotu, no samotná veľkosť nedokáže napraviť skreslenie výberu. Na zovšeobecnenie výsledkov na celú populáciu potrebujeme vedieť, ako boli pozorovania vybrané. Notebook používa `random_state=42` nastavenie, vďaka ktorému sa jeho kontrola desiatich riadkov dá opakovať; to však neznamená, že pôvodný zdroj e-mailov je reprezentatívny.
Pandas má vo svojej knižnici [`sample()` funkciu](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) , ktorej možno zadaním argumentu určiť, koľko náhodných vzoriek sa má vrátiť a použiť. 

Všeobecné dopytovanie údajov vám môže pomôcť zodpovedať všeobecné otázky a overiť teórie, ktoré máte. Na rozdiel od vzorkovania vám dopyty umožňujú zamerať sa na konkrétne časti údajov, ktoré vás zaujímajú. 
Metóda [`query()` metóda](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtruje **riadky** pomocou podmienky. V notebooku `email_df.query("the < to")` vyberá e-maily, v ktorých sa slovo „to“ vyskytuje častejšie než slovo „the“. Výber stĺpcov je samostatná operácia, napríklad `email_df[["the", "to"]]`.

## Skúmanie pomocou vizualizácií

S vytváraním vizualizácií nemusíte čakať, kým budú údaje dôkladne vyčistené a analyzované. Vizuálne znázornenie vám pri skúmaní môže pomôcť odhaliť vzorce, vzťahy a problémy v údajoch. Vizualizácie navyše umožňujú komunikovať s ľuďmi, ktorí sa na správe údajov nepodieľajú, a môžu byť príležitosťou podeliť sa o ďalšie otázky, ktoré vo fáze získavania údajov nezazneli, a objasniť ich. Ďalšie informácie nájdete v [časti o vizualizáciách](../../3-Data-Visualization/README.md) , kde sa dozviete viac o obľúbených spôsoboch vizuálneho skúmania.

## Skúmanie s cieľom odhaliť nezrovnalosti

Všetky témy tejto lekcie môžu pomôcť odhaliť chýbajúce alebo nekonzistentné hodnoty, no Pandas poskytuje funkcie na kontrolu niektorých z nich. [isna() alebo isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) môže slúžiť na kontrolu chýbajúcich hodnôt. Pri skúmaní týchto hodnôt v údajoch je dôležité zistiť, prečo sa tam vôbec ocitli. To vám môže pomôcť rozhodnúť sa, aké [kroky podniknúť na ich vyriešenie](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Zadanie

[Hľadanie odpovedí skúmaním údajov](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->