# Posouzení datové sady

Klient se obrátil na váš tým s žádostí o pomoc při zkoumání sezónních výdajových návyků zákazníka taxislužby v New Yorku.

Chtějí vědět: **Dávají cestující žlutými taxíky v New Yorku řidičům vyšší spropitné v zimě, nebo v létě?**

Váš tým se nachází ve fázi [Zachycování](README.md#capturing) životního cyklu datové vědy a máte na starosti práci s datovou sadou. Byl vám poskytnut notebook a [data](../../../../data/taxi.csv) k prozkoumání.

V tomto adresáři se nachází [notebook](notebook.ipynb) který používá Python k načtení dat o jízdách žlutými taxíky od [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Soubor s daty o taxislužbě můžete také otevřít v textovém editoru nebo tabulkovém procesoru, například v Excelu.

## Pokyny

- Posuďte, zda lze pomocí dat v této datové sadě odpovědět na otázku.
- Prozkoumejte [katalog NYC Open Data](https://data.cityofnewyork.us/browse). Najděte další datovou sadu, která by mohla pomoci odpovědět na klientovu otázku.
- Napište tři otázky, které byste klientovi položili, abyste upřesnili zadání.

Další informace najdete v [datovém slovníku](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) a [uživatelské příručce](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .

## Hodnoticí kritéria

| Kritérium | Vynikající | Přiměřené | Je třeba zlepšit |
| --- | --- | --- | --- |
| Vhodnost dat | Ověřuje data, jednotky, chybějící hodnoty a vzorek o 200 řádcích; rozlišuje tento vzorek od všech jízd v New Yorku. Vysvětluje, že zaznamenané spropitné nezahrnuje spropitné placené v hotovosti. | Ověřuje data a relevantní sloupce; uvádí alespoň jedno omezení. | Bez ověření předpokládá, že vzorek představuje všechny jízdy. |
| Další podklady | Uvádí další datovou sadu a vysvětluje klíče pro její propojení, rozsah pokrytí a to, jak by pomohla odpovědět na otázku. | Uvádí relevantní datovou sadu a její účel. | Neuvádí žádný zdroj ani souvislost s otázkou. |
| Otázky pro zainteresované strany | Klade tři odlišné otázky týkající se významu „více“ (částku, nebo procento), populaci/časové období a zamýšlené rozhodnutí. | Klade tři relevantní otázky, které se částečně překrývají. | Klade méně než tři relevantní otázky. |
| Závěr | Zdůvodňuje, zda jsou potřeba další podklady, aniž by tvrdil, že sezónnost má příčinný vliv. | Uvádí závěr s omezením. | Bez podkladů označuje jednu sezónu za vítěznou. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->