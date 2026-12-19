# Práca s údajmi: relačné databázy

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Práca s údajmi: relačné databázy – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

Je pravdepodobné, že ste už niekedy použili tabuľkový procesor na ukladanie informácií. Mali ste súbor riadkov a stĺpcov, pričom riadky obsahovali informácie (alebo údaje)a stĺpce opisovali informácie (niekedy nazývané metadáta). Relačná databáza vychádza z tohto základného princípu stĺpcov a riadkov v tabuľkách a umožňuje rozložiť informácie do viacerých tabuliek. Vďaka tomu môžete pracovať so zložitejšími údajmi, predchádzať duplicite a flexibilnejšie skúmať údaje. Pozrime sa na koncepty relačných databáz.

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Všetko sa začína tabuľkami

Základom relačnej databázy sú tabuľky. Rovnako ako v tabuľkovom procesore je tabuľka súborom stĺpcov a riadkov. Riadok obsahuje údaje alebo informácie, s ktorými chceme pracovať, napríklad názov mesta alebo množstvo zrážok. Stĺpce opisujú údaje, ktoré uchovávajú.

Začnime naše skúmanie vytvorením tabuľky na ukladanie informácií o mestách. Mohli by sme začať ich názvom a krajinou. Tieto údaje by sme mohli uložiť do tabuľky takto:

| Mesto     | Krajina       |
| -------- | ------------- |
| Tokio    | Japonsko         |
| Atlanta  | Spojené štáty |
| Auckland | Nový Zéland   |

Všimnite si, že názvy stĺpcov **Mesto** a **Krajina** opisujú ukladané údaje a každý riadok obsahuje informácie o jednom meste.

## Nevýhody prístupu s jedinou tabuľkou

Je pravdepodobné, že tabuľka vyššie vám pripadá pomerne známa. Pridajme do našej vznikajúcej databázy ďalšie údaje – ročné zrážky (v milimetroch). Zameriame sa na roky 2018, 2019 a 2020. Ak by sme ich pridali pre Tokio, mohlo by to vyzerať takto:

| Mesto  | Krajina | Rok | Množstvo |
| ----- | ------- | ---- | ------ |
| Tokio | Japonsko   | 2020 | 1690   |
| Tokio | Japonsko   | 2019 | 1874   |
| Tokio | Japonsko   | 2018 | 1445   |

Čo si všímate na našej tabuľke? Možno ste si všimli, že názov mesta a krajinu opakujeme znova a znova. Zaberalo by to pomerne veľa úložného priestoru a viacero kópií je väčšinou zbytočných. Tokio má napokon iba jeden názov, ktorý nás zaujíma.

Dobre, skúsme niečo iné. Pridajme nový stĺpec pre každý rok:

| Mesto     | Krajina       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokio    | Japonsko         | 1445 | 1874 | 1690 |
| Atlanta  | Spojené štáty | 1779 | 1111 | 1683 |
| Auckland | Nový Zéland   | 1386 | 942  | 1176 |

Tým sa síce vyhneme opakovaniu riadkov, ale vznikne niekoľko ďalších problémov. Zakaždým, keď pribudne nový rok, by sme museli upraviť štruktúru tabuľky. Navyše, keďže naše údaje pribúdajú, uloženie rokov v stĺpcoch sťaží získavanie a výpočet hodnôt.

Preto potrebujeme viacero tabuliek a vzťahy medzi nimi. Rozdelením údajov sa môžeme vyhnúť duplicite a získať väčšiu flexibilitu pri práci s nimi.

## Koncepty vzťahov

Vráťme sa k našim údajom a rozhodnime sa, ako ich chceme rozdeliť. Vieme, že chceme ukladať názov a krajinu našich miest, takže najvhodnejšie bude umiestniť ich do jednej tabuľky.

| Mesto     | Krajina       |
| -------- | ------------- |
| Tokio    | Japonsko         |
| Atlanta  | Spojené štáty |
| Auckland | Nový Zéland   |

Skôr než vytvoríme ďalšiu tabuľku, musíme zistiť, ako budeme odkazovať na jednotlivé mestá. Potrebujeme nejaký identifikátor, ID alebo (v terminológii databáz) primárny kľúč. Primárny kľúč je hodnota, ktorá identifikuje konkrétny riadok v tabuľke. Hoci by mohol vychádzať zo samotnej hodnoty (napríklad by sme mohli použiť názov mesta), takmer vždy by to malo byť číslo alebo iný identifikátor. Nechceme, aby sa ID niekedy zmenilo, pretože by sa tým narušil vzťah. Vo väčšine prípadov zistíte, že primárny kľúč alebo ID je automaticky generované číslo.

> ✅ Primárny kľúč sa často skracuje ako PK

### mestá

| city_id | Mesto     | Krajina       |
| ------- | -------- | ------------- |
| 1       | Tokio    | Japonsko         |
| 2       | Atlanta  | Spojené štáty |
| 3       | Auckland | Nový Zéland   |

> ✅ V týchto tabuľkách je každý `city_id` primárnym kľúčom: musí byť jedinečný a nesmie mať hodnotu null. Index pandas DataFrame, ktorý si predstavíme neskôr, nie je automaticky primárnym kľúčom; pandas povoľuje duplicitné označenia indexu, pokiaľ ich sami nekontrolujete alebo neobmedzíte.

Po vytvorení tabuľky miest uložme údaje o zrážkach. Namiesto opakovania celého opisu každého mesta môžeme odkazovať na jeho ID. Každému záznamu o zrážkach tu priradíme `rainfall_id` primárny kľúč. Primárny kľúč môže pozostávať aj z viacerých stĺpcov: pri jednom ročnom meraní na mesto `(city_id, year)` môže ísť o jedinečnú kombináciu.

### zrážky

| rainfall_id | city_id | Rok | Množstvo |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Všimnite si **city_id** stĺpec v novovytvorenej tabuľke **zrážky** tabuľke. Tento stĺpec obsahuje hodnoty, ktoré odkazujú na ID v **mestá** tabuľke. V terminológii relačných databáz sa to nazýva **cudzí kľúč**; ide o primárny kľúč z inej tabuľky. Môžete si ho jednoducho predstaviť ako odkaz alebo ukazovateľ. **city_id** 1 odkazuje na Tokio.

> [!NOTE] 
> Cudzí kľúč sa často skracuje ako FK

## Získavanie údajov

Keď sú naše údaje rozdelené do dvoch tabuliek, možno sa pýtate, ako ich získame. Ak používame relačnú databázu, napríklad MySQL, SQL Server alebo Oracle, môžeme použiť jazyk s názvom Structured Query Language, čiže SQL. SQL (niekedy vyslovované ako „sequel“) je štandardný jazyk na získavanie a úpravu údajov v relačnej databáze.

Na získanie údajov použijete príkaz `SELECT`. V jeho základe **select** vyberiete stĺpce, ktoré chcete zobraziť **from** tabuľky, v ktorej sa nachádzajú. Ak by ste chceli zobraziť iba názvy miest, mohli by ste použiť nasledujúci príkaz:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` slúži na uvedenie stĺpcov a `FROM` slúži na uvedenie tabuliek.

> [!NOTE] 
> Syntax SQL nerozlišuje veľké a malé písmená, čo znamená, že `select` a `SELECT` znamenajú to isté. V závislosti od typu používanej databázy však môžu názvy stĺpcov a tabuliek rozlišovať veľké a malé písmená. Preto je dobrým zvykom vždy v programovaní predpokladať, že sa veľké a malé písmená rozlišujú. Pri písaní dotazov SQL sa kľúčové slová zvyčajne píšu veľkými písmenami.

Vyššie uvedený dotaz zobrazí všetky mestá. Predstavme si, že chceme zobraziť iba mestá na Novom Zélande. Potrebujeme nejaký filter. Kľúčové slovo SQL, ktoré na to slúži, je `WHERE`, čiže „kde platí nejaká podmienka“.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Ciele vzdelávania a predpoklady

Pomocou vyššie uvedených tabuliek vyberiete stĺpce, filtrujete riadky a spájate záznamy podľa kľúčov. Na čítanie nepotrebujete účet ani databázový server. Pri zadaní použite priložený súbor SQLite a lokálneho klienta SQLite; referenčné dotazy vysvetľujú očakávané počty a nespárované riadky.

## Spájanie údajov

Doteraz sme získavali údaje z jednej tabuľky. Teraz chceme spojiť údaje z tabuliek **cities** a **rainfall**. Dosiahneme to tak, že ich *spojíme* dokopy. V podstate vytvoríte spoj medzi týmito dvoma tabuľkami a spárujete hodnoty zo stĺpca jednej tabuľky s hodnotami zo stĺpca druhej tabuľky.

V našom príklade spárujeme stĺpec **city_id** v tabuľke **rainfall** so stĺpcom **city_id** v tabuľke **cities**. Takto sa hodnota zrážok priradí k príslušnému mestu. Typ spojenia, ktoré použijeme, sa nazýva *vnútorné* spojenie, čo znamená, že riadky, ktoré sa nezhodujú so žiadnym riadkom v druhej tabuľke, sa nezobrazia. V našom prípade má každé mesto údaje o zrážkach, takže sa zobrazí všetko.

Získajme údaje o zrážkach za rok 2019 pre všetky naše mestá.

Urobíme to postupne. Najprv spojíme údaje uvedením stĺpcov, ktoré vytvoria spojenie – **city_id** ako je zvýraznené vyššie.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Zvýraznili sme dva požadované stĺpce a skutočnosť, že chceme spojiť tabuľky podľa **city_id**. Teraz môžeme pridať príkaz `WHERE` na filtrovanie údajov tak, aby zostal iba rok 2019.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Zhrnutie

Základom relačných databáz je rozdelenie informácií do viacerých tabuliek, ktoré sa potom spoja na účely zobrazenia a analýzy. To poskytuje veľkú flexibilitu pri výpočtoch a ďalšom spracovaní údajov. Spoznali ste základné koncepty relačných databáz a spôsob, ako spojiť dve tabuľky.

## 🚀 Výzva

Na internete je k dispozícii množstvo relačných databáz. Údaje môžete skúmať pomocou zručností, ktoré ste si osvojili vyššie.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Opakovanie a samostatné štúdium

Na stránke [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) nájdete viacero zdrojov, ktoré vám umožnia pokračovať v skúmaní SQL a konceptov relačných databáz

- [Opíšte koncepty relačných údajov](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Začíname s dotazovaním pomocou Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL je verzia jazyka SQL)
- [Obsah o SQL na Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Zadanie

[Zobrazenie údajov o letiskách](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->