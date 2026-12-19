# Hledání odpovědí

Toto navazuje na [zadání](../14-Introduction/assignment.md)z předchozí lekce, ve kterém jsme se krátce podívali na datovou sadu. Nyní se na data podíváme podrobněji.

Opět otázka, na kterou chce klient znát odpověď: **Dávají cestující žlutými taxíky v New Yorku řidičům vyšší spropitné v zimě, nebo v létě?**

Váš tým se nachází ve fázi [Analýza](README.md) životního cyklu datové vědy, kdy zodpovídáte za průzkumnou analýzu datové sady. Máte k dispozici notebook a datovou sadu obsahující 200 jízd taxíkem z ledna a července 2019.

## Pokyny

V tomto adresáři se nachází [notebook](assignment.ipynb) a data od [Taxi & Limousine Commission](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Další informace o datech najdete v [datovém slovníku](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) a [uživatelské příručce](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .


Použijte některé techniky z této lekce a proveďte v notebooku vlastní průzkumnou analýzu dat (buňky můžete podle potřeby přidat) a odpovězte na následující otázky:

- Jaké další faktory v datech by mohly ovlivnit výši spropitného?
- Které sloupce pravděpodobně nebudou potřeba k zodpovězení klientových otázek?
- Zdá se na základě dosud poskytnutých údajů, že data dokládají sezónní chování při dávání spropitného?


## Hodnoticí kritéria

| Kritérium | Vynikající | Dostačující | Je třeba zlepšit |
| --- | --- | --- | --- |
| Reprodukovatelná analýza | Notebook lze spustit z tohoto adresáře; kontroluje 200 řádků, data, chybějící hodnoty a jednotky a popisuje případné filtrování. | Kód se spustí a obsahuje základní souhrny. | Výsledky nelze reprodukovat nebo nejsou vysvětleny použité filtry. |
| Srovnání | Srovnává leden a červenec pomocí souhrnných statistik a popsaného grafu; rozlišuje výši spropitného od jeho procentuálního podílu a výslovně se zabývá jízdami s nulovým jízdným. | Provádí popsané srovnání pomocí jednoho vhodného souhrnného ukazatele. | Srovnává neslučitelné veličiny nebo neuvádí jasně jednotky. |
| Zkreslení a matoucí faktory | Probírá způsob platby ((hotovostní spropitné se neeviduje)), jízdné/délky jízd a malý nereprezentativní vzorek. | Vysvětluje alespoň jeden relevantní matoucí faktor nebo omezení vzorkování. | Považuje korelaci za důkaz, že spropitné ovlivňuje roční období. |
| Odpověď | Odpovídá na všechny tři otázky, uvádí důkazy i míru nejistoty; odpověď „nedostatek důkazů“ je přijatelná. | Odpovídá na otázky a uvádí některé důkazy. | Vynucuje závěr ve prospěch zimy/léta bez opory v datech. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->