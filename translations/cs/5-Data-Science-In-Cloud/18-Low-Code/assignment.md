# Plánování a vyhodnocení klasifikačního experimentu s nízkým množstvím kódu

## Pokyny

Použijte výukovou datovou sadu nebo navrhněte licencovanou tabulkovou datovou sadu, která neobsahuje soukromé údaje.
Popište cílovou proměnnou, okamžik predikce a zdroj/a licenci, typy sloupců a rizika úniku
dat. Připravte oddělená trénovací a závěrečná testovací data a zdůvodněte
metriky vyhodnocení a jednoduchou základní metodu.

Nakonfigurujte (nebo pokud k němu nemáte přístup, zdokumentujte) omezenou úlohu AutoML v Azure ML Studio:
verzovaná data, minimální počet trénovacích uzlů nula,/maximální počet jedna, jeden souběžný pokus a
výslovné časové/limity počtu pokusů. Spuštění v reálném prostředí vyžaduje schválený pracovní prostor, role,
kvótu a rozpočet. Zaznamenejte skutečné identifikátory datové sady,/modelu,/prostředí,/úlohy a pouze metriky
pokud jste ji spustili; jinak označte tyto kroky jako **zablokované**.

Nasazení spravované služby HTTPS je volitelné a má samostatný rozpočet. Pokud ho provedete,
zkontrolujte tvar odpovědi/na ověřený požadavek a zpracování chybně formátovaného vstupu, vyhodnoťte
závěrečnou odloženou testovací sadu bez dalšího dolaďování a ověřte, že úklid zahrnuje pouze určené prostředky. Vysvětlete, proč
model není klinický nástroj. Netvrďte, že konkrétní algoritmus nebo štítek je
zaručený.

## Hodnoticí kritéria

| Kritérium | Vynikající | Dostatečné | Vyžaduje zlepšení |
| --- | --- | --- | --- |
| Datová smlouva | Uvádí licenci/a zdroj, kontroluje schéma a verze, vysvětluje okamžik predikce a vylučuje únik informací. | Definuje cílovou proměnnou a kontroluje většinu sloupců. | Chybí informace o původu dat nebo jsou zahrnuty budoucí údaje/způsobující únik cílové proměnné. |
| Experiment | Reprodukovatelné, omezené nastavení, zdůvodněné ověření,/odložená testovací sada a základní metoda; zaznamenává důkazy z reálného spuštění nebo výslovné překážky. | Popisuje základní nastavení, ale vynechává některé limity nebo důkazy. | Používá nekontrolované výchozí nastavení nebo si vymýšlí úspěšné spuštění. |
| Interpretace | Vysvětluje metriku, nevyváženost tříd, nejistotu a nekauzální vysvětlení. | Uvádí výsledky s jedním omezením. | Považuje vítěze žebříčku za důkaz bezpečnosti v reálném světě. |
| Provoz | Volitelné nasazení je schválené; je zaznamenán úklid v určeném rozsahu a zbývající náklady, nebo je úklid poctivě naplánován, ale neproveden. | Zahrnuje úklid, ale přehlíží některé prostředky. | Nezohledňuje běžící prostředky nebo navrhuje jejich plošné odstranění. |

## Další volitelné vzdělávání

Přečtěte si od Microsoftu [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
a porovnejte generování obsahu s predikcí cílové proměnné pro tabulkovou klasifikaci.
Toto samostatné téma se zde nehodnotí a nevyžaduje další nasazení;
toto zadání zaměřte na klasické Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->