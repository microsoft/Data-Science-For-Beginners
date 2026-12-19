# Hodnotenie súboru údajov

Klient sa obrátil na váš tím so žiadosťou o pomoc pri skúmaní sezónnych výdavkov zákazníka taxislužby v New Yorku.

Chce vedieť: **Dávajú cestujúci žltými taxíkmi v New Yorku vodičom v zime alebo v lete vyššie prepitné?**

Váš tím sa nachádza vo fáze [zhromažďovania údajov](README.md#capturing) životného cyklu dátovej vedy a vy máte na starosti prácu so súborom údajov. Dostali ste notebook a [údaje](../../../../data/taxi.csv) na preskúmanie.

V tomto adresári sa nachádza [notebook](notebook.ipynb) ktorý pomocou Pythonu načítava údaje o jazdách žltými taxíkmi od [Komisie pre taxi a limuzíny v New Yorku.](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Súbor s údajmi o taxi si môžete otvoriť aj v textovom editore alebo tabuľkovom procesore, napríklad v Exceli.

## Pokyny

- Posúďte, či údaje v tomto súbore môžu pomôcť zodpovedať otázku.
- Preskúmajte [katalóg otvorených dát NYC](https://data.cityofnewyork.us/browse). Určte ďalší súbor údajov, ktorý by mohol pomôcť zodpovedať klientovu otázku.
- Napíšte tri otázky, ktoré by ste položili klientovi na objasnenie problému.

Ďalšie informácie nájdete v [dátovom slovníku](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) a [používateľskej príručke](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .

## Hodnotiace kritériá

| Kritérium | Vynikajúce | Dostatočné | Vyžaduje zlepšenie |
| --- | --- | --- | --- |
| Vhodnosť údajov | Kontroluje dátumy, jednotky, chýbajúce hodnoty a vzorku s 200 riadkami; odlišuje túto vzorku od všetkých jázd v NYC. Vysvetľuje, že zaznamenané prepitné nezahŕňa hotovostné prepitné. | Kontroluje dátumy a relevantné stĺpce; identifikuje aspoň jedno obmedzenie. | Bez overenia predpokladá, že vzorka reprezentuje všetky jazdy. |
| Ďalšie podklady | Uvádza ďalší súbor údajov a vysvetľuje jeho kľúče na spájanie, pokrytie a to, ako by pomohol zodpovedať otázku. | Identifikuje relevantný súbor údajov a jeho účel. | Neuvádza žiadny zdroj alebo jeho súvislosť s otázkou. |
| Otázky pre zainteresovanú stranu | Kladie tri odlišné otázky, ktoré objasňujú význam slova „viac“ (sumu alebo percento), populáciu//časové obdobie a zamýšľané rozhodnutie. | Kladie tri relevantné otázky, ktoré sa čiastočne prekrývajú. | Kladie menej než tri relevantné otázky. |
| Záver | Zdôvodňuje, či sú potrebné ďalšie podklady, bez tvrdenia o príčinnej sezónnej súvislosti. | Uvádza záver aj s obmedzením. | Bez dostatočných podkladov určuje, ktoré ročné obdobie je lepšie. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->