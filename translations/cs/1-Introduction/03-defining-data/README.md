# Definování dat

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definování dat - _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

Data jsou souborem faktů, pozorování a měření používaných k prozkoumávání otázek a podpoře informovaných rozhodnutí. Jeden **datový bod** je jednotlivé pozorování nebo hodnota v rámci **datové sady**, , tedy souboru souvisejících dat. Datové sady mají různé formáty a struktury podle svého zdroje a účelu. Například měsíční výdělky mohou být v tabulce, zatímco chytré hodinky mohou zaznamenávat měření srdečního tepu ve formátu JavaScript Object Notation (**JSON**), což je textový formát pro pojmenované hodnoty a vnořené objekty. Jedna datová sada může obsahovat několik typů dat.

Tato lekce se zaměřuje na identifikaci a klasifikaci dat podle jejich vlastností a zdrojů.

## Výukové cíle a předpoklady

Po úvodních lekcích budete klasifikovat reprezentace, rozlišovat číselné hodnoty od kódů kategorií a vysvětlovat primární a sekundární data z pohledu výzkumníka. Programování není potřeba. Procvičujte si zdůvodňování klasifikace místo memorování přípon.

## [Přednáškový kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Jak jsou data popsána

### Surová data

Surová data jsou data uchovávaná v podobě, v jaké byla shromážděna, před transformacemi použitými při analýze. Mohou už mít určitou strukturu: původní export senzoru do CSV je stále surovými daty. Než je změníte, zkontrolujte zdrojový formát, jednotky a chybějící hodnoty a zachovejte původní kopii. Pojmy strukturovaná, částečně strukturovaná a nestrukturovaná popisují organizaci dat, nikoli to, zda byla analyzována.

### Kvantitativní data

Kvantitativní data jsou číselná pozorování ve skupině dat a obvykle je lze analyzovat, měřit a používat matematicky. Některé příklady kvantitativních dat jsou: populace země, výška osoby nebo čtvrtletní výdělky společnosti. S další analýzou by kvantitativní data mohla být použita k objevení sezónních trendů indexu kvality ovzduší (AQI) nebo k odhadu pravděpodobnosti dopravní špičky v typický pracovní den.

### Kvalitativní data

Kvalitativní údaje popisují kategorie nebo vlastnosti, nikoli množství. Kategorie lze zaznamenat objektivně (model automobilu) nebo subjektivně (názor člověka). Telefonní číslo je identifikátor, nikoli množství: průměr telefonních čísel nemá žádný užitečný význam. Identifikátory ukládejte jako řetězce, aby se zachovaly úvodní nuly a mezinárodní předvolby. Časová razítka jsou časové údaje: rozdíly mezi časovými razítky mohou měřit dobu trvání. Komentáře ve volném textu jsou kvalitativním obsahem, ale nemusí představovat pevně danou množinu kategorií.

### Strukturovaná data

Strukturovaná data mají pevně stanovené schéma, obvykle podobu řádků a sloupců. Každý sloupec má pojmenovaný význam a očekávaný typ. Validační pravidla pomáhají zajistit užitečné hodnoty: pole pro telefonní číslo může vyžadovat mezinárodní předvolbu a odpovídající počet číslic, přičemž se hodnota ukládá jako text, aby se zachovaly `+` a počáteční nuly. Pravidlo by mělo odpovídat účelu a osobám, jichž se data týkají, místo aby předpokládalo, že formát je ve všech zemích stejný.

Výhodou strukturovaných dat je, že mohou být uspořádána tak, aby bylo možné je vztáhnout k jiným strukturovaným datům. Nicméně, protože data jsou navržena k uspořádání určitým způsobem, může být změna jejich celkové struktury náročná. Například přidání sloupce s e-mailem do tabulky zákazníků, který nesmí být prázdný, znamená, že budete muset zjistit, jak tyto hodnoty přidat k existujícím řádkům zákazníků v sadě dat.

Příklady strukturovaných dat: konzistentně uspořádaný tabulkový sešit, relační tabulka nebo exportované bankovní transakce s pevně daným schématem. Telefonní číslo je hodnota pole, nikoli struktura datové sady; naskenovaný bankovní výpis je obrázek, nikoli tabulka, dokud z něj není extrahován obsah.

### Nestrukturovaná data

Nestrukturovaný obsah přímo neodpovídá pevně dané tabulce polí. Příkladem je próza v komentáři zákazníka, zvukový záznam nebo fotografie. Tyto soubory mají i nadále technické formáty a pravidla kódování; „nestrukturovaný“ neznamená „bez jakékoli struktury“.

Chcete-li tento obsah analyzovat jako tabulku, můžete nejprve extrahovat vlastnosti, jako je počet slov nebo rozměry obrázků. Původní obsah zachovejte a zdokumentujte, jak jste tyto vlastnosti odvodili. Záznam ze senzoru s pojmenovanými poli pro teplotu a tlak je obvykle strukturovaný nebo polostrukturovaný, i když některé hodnoty chybí nebo jsou neplatné.

Příklady nestrukturovaných dat: textové soubory, textové zprávy, video soubory

### Polostrukturovaná data

Polostrukturovaná data mají vlastnosti, které z nich činí kombinaci strukturovaných a nestrukturovaných dat. Obvykle neodpovídají formátu řádků a sloupců, ale jsou uspořádána způsobem, který je považován za strukturovaný a může dodržovat pevný formát nebo sadu pravidel. Struktura se bude lišit podle zdrojů, například od dobře definované hierarchie až po něco flexibilnějšího, co umožňuje snadnou integraci nových informací. Metadata jsou indikátory, které pomáhají rozhodnout, jak jsou data uspořádána a uložena, a mají různá jména podle typu dat. Některá běžná jména pro metadata jsou tagy, elementy, entity a atributy. Například běžný e-mail bude mít předmět, tělo a sadu příjemců a může být uspořádán podle toho, kdo nebo kdy byl odeslán.

Příklady polostrukturovaných dat: HTML a vnořená JavaScript Object Notation (JSON). Soubor CSV s konzistentními sloupci je obvykle strukturovanými tabulkovými daty; dokument JSON může také odpovídat přísnému schématu. Klasifikujte skutečnou reprezentaci a pole, nikoli pouze příponu názvu souboru. Jedna datová sada může obsahovat kvantitativní hodnoty, kategoriální identifikátory a nestrukturované komentáře zároveň.

## Zdroje dat

Zdrojem dat je místo, kde byla data vytvořena nebo získána. **Primární data** se shromažďují přímo pro aktuální výzkumnou studii; **sekundární data** byla shromážděna dříve nebo někým jiným a znovu se používají. Rozdíl závisí na tom, kdo otázku klade a proč byla data shromážděna, nikoli na tom, zda byla získána prostřednictvím API, nebo ze souboru. Pozorování deštného pralesa mohou být primární pro výzkumný tým pracující v terénu a sekundární pro jiný tým, který je znovu použije.

Databáze jsou běžným zdrojem a spoléhají na systém pro správu databází k hostování a udržování dat, kde uživatelé používají příkazy zvané dotazy k průzkumu dat. Soubory jako zdroje dat mohou být audio, obrazové a video soubory, stejně jako tabulky typu Excel. Internetové zdroje jsou běžným místem pro hostování dat, kde lze najít databáze i soubory. Rozhraní aplikačního programování, známá také jako API, umožňují programátorům vytvářet způsoby sdílení dat s externími uživateli přes internet, zatímco proces web scrapingu extrahuje data z webové stránky. [Lekce v sekci Práce s daty](../../../../../../../../../2-Working-With-Data) se zaměřují na to, jak využívat různé zdroje dat.

## Závěr

V této lekci jsme se naučili:

- Co jsou data
- Jak jsou data popsána
- Jak jsou data klasifikována a kategorizována
- Kde lze data najít

## 🚀 Výzva

Použijte nástroj Kaggle pro [vyhledávání datových sad](https://www.kaggle.com/datasets) k nalezení 3–5 datových sad. Zkontrolujte licenci a požadavky na přístup u každé datové sady a poté klasifikujte její skutečný obsah:

- Která pole jsou kvantitativní, kvalitativní nebo časová? Datová sada může zahrnovat všechny tři typy.
- Je datová sada strukturovaná, nestrukturovaná, nebo semistrukturovaná?

## [Popřednáškový kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Revize & Samostudium

- Tato jednotka Microsoft Learn, nazvaná [Identifikace formátů dat](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text), má podrobný rozbor strukturovaných, polostrukturovaných a nestrukturovaných dat.

## Úkol

[Klasifikace sad dat](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->