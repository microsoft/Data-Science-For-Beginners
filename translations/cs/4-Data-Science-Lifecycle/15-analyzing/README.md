# Životní cyklus datové vědy: analýza

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Životní cyklus datové vědy: analýza – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Výukové cíle a předpoklady

Použijte kurzovní prostředí Pythonu a spusťte notebook z této lekce
v adresáři. Navážeme na lekce 7 a 14 a shrneme, vzorkujeme a
dotazujeme data; identifikujeme nesrovnalosti a vysvětlíme, proč vzorce samy o sobě
neprokazují příčinnou souvislost ani reprezentativnost.

Analýza v životním cyklu dat zkoumá, zda dostupná data mohou pomoci odpovědět na otázku. Může odhalit, že jsou zapotřebí další nebo jiné důkazy. V této fázi lze také vyhodnotit, zda model řeší zamýšlený problém. Tato lekce se zaměřuje na explorační analýzu dat (EDA): techniky pro objevování vlastností, vztahů a omezení před modelováním.

 Použijeme ukázkovou datovou sadu z webu [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) a předvedeme, jak ji lze analyzovat pomocí Pythonu a knihovny Pandas. Tato datová sada obsahuje počty některých běžných slov v e-mailech; zdroje těchto e-mailů jsou anonymní. V tomto [notebooku](notebook.ipynb) v tomto adresáři můžete postupovat spolu s námi.

## Explorační analýza dat

Ve fázi získávání dat v životním cyklu se data shromažďují a zároveň se určují řešené problémy a otázky. Jak ale zjistíme, zda nám data pomohou dosáhnout zamýšleného výsledku? 
Připomeňme si, že datový vědec si při získávání dat může klást následující otázky:

-   Mám k vyřešení tohoto problému dostatek dat?
-   Mají data pro tento problém přijatelnou kvalitu?
-   Pokud díky těmto datům zjistím další informace, měli bychom zvážit změnu nebo nové vymezení cílů?
Explorační analýza dat je proces, při kterém se s daty seznamujeme. Pomáhá odpovědět na tyto otázky a také určit výzvy spojené s prací s datovou sadou. Zaměřme se na některé techniky, které k tomu slouží.

## Profilování dat, popisná statistika a Pandas

Jak vyhodnotíme, zda máme k vyřešení tohoto problému dostatek dat? Profilování dat umožňuje pomocí metod popisné statistiky shrnout a shromáždit obecné informace o naší datové sadě. Pomáhá nám porozumět tomu, co máme k dispozici, a popisná statistika zase ukazuje, kolik toho máme k dispozici. 

V předchozích lekcích jsme pomocí [`describe()` metody](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) knihovny pandas shrnovali číselné sloupce. Uvádí počty neprázdných hodnot, minimální a maximální hodnoty, průměry, směrodatné odchylky a kvantily. Tyto souhrny pomáhají kontrolovat pokrytí a neobvyklé hodnoty, samy o sobě však nedokazují, že jsou data dostatečná nebo reprezentativní.

## Vzorkování a dotazování

Prozkoumávání rozsáhlé datové sady může zabrat hodně času. Vzorek je menší výběr, který nám pomáhá data zkontrolovat. Větší a dobře navržený vzorek může snížit náhodnou nejistotu, samotná velikost však nedokáže napravit zkreslení výběru. Abychom výsledky zobecnili na celou populaci, musíme vědět, jak byla pozorování vybrána. Notebook používá `random_state=42` aby bylo deset řádků při každé kontrole vybráno stejně; tím se však nezajistí, že jsou původní zdroje e-mailů reprezentativní.
Knihovna Pandas obsahuje [`sample()` funkci](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) , které lze předat argument určující počet požadovaných náhodných vzorků. 

Obecné dotazování nad daty vám může pomoci zodpovědět obecné otázky a ověřit hypotézy, které máte. Na rozdíl od vzorkování vám dotazy umožňují zaměřit se na konkrétní části dat, které vás zajímají. 
Metoda [`query()` metoda](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtruje **řádky** podle podmínky. V notebooku `email_df.query("the < to")` vybírá e-maily, v nichž se „to“ vyskytuje častěji než „the“. Výběr sloupců je samostatná operace, například `email_df[["the", "to"]]`.

## Zkoumání pomocí vizualizací

S vytvářením vizualizací nemusíte čekat, až budou data důkladně vyčištěna a analyzována. Vizuální znázornění vám naopak může při průzkumu pomoci odhalit vzorce, vztahy a problémy v datech. Vizualizace navíc umožňují komunikovat s lidmi, kteří se správou dat nezabývají, a mohou posloužit k sdílení a upřesnění dalších otázek, které nebyly řešeny ve fázi získávání dat. Více informací najdete v [části o vizualizacích](../../3-Data-Visualization/README.md) , kde jsou popsány některé oblíbené způsoby vizuálního průzkumu.

## Zkoumání za účelem odhalení nesrovnalostí

Všechna témata této lekce mohou pomoci odhalit chybějící nebo nekonzistentní hodnoty, ale pandas nabízí funkce, které umožňují některé z nich kontrolovat. [isna() nebo isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) umožňují kontrolovat chybějící hodnoty. Při zkoumání těchto hodnot v datech je důležité zjistit, proč se tam vůbec objevily. To vám může pomoci rozhodnout, jaká [opatření přijmout k jejich vyřešení](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Zadání

[Hledání odpovědí](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->