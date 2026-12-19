# Zisky zo sódy

## Pokyny

V [tabuľke spoločnosti Coca-Cola](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) chýbajú niektoré výpočty. Najprv si otvorte samostatnú kópiu v Exceli alebo LibreOffice Calc. Základné odčítanie a `AVERAGE` sú podporované v oboch programoch, formátovanie sa však môže líšiť. Makrá nechajte vypnuté; toto cvičenie ich nepotrebuje.

Vašou úlohou je:

1. Vypočítať hrubé zisky za fiškálne roky 2015, 2016, 2017 a 2018
    - Hrubý zisk = čisté prevádzkové výnosy − náklady na predaný tovar
1. Vypočítať priemer všetkých hrubých ziskov. Skúste na to použiť funkciu.
    - Priemer = súčet hrubých ziskov vydelený počtom fiškálnych rokov (10)
    - Dokumentácia k funkcii [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Poďakovanie Yiyi Wang za zdroj údajov](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Hodnotiace kritériá

Vynikajúce | Dostatočné | Vyžaduje zlepšenie
--- | --- | -- |
Všetky štyri chýbajúce zisky sú vypočítané pomocou vzorcov, desaťročný priemer odkazuje na desať číselných hodnôt ziskov a jeden výsledok je nezávisle overený | Zisky aj priemer sú správne, ale chýbajú vzorce alebo nezávislé overenie | Chýbajúce roky, nesprávne odčítanie alebo priemer vypočítaný z nesprávneho rozsahu |

## Referenčný postup

Do stĺpca každého fiškálneho roka zadajte `=<revenue cell>-<cost cell>` do riadka Hrubý zisk a potom ho vyplňte naprieč štyrmi chýbajúcimi rokmi. Na súhrnný výpočet použite `=AVERAGE(<ten gross-profit cells>)` a skontrolujte, či rozsah obsahuje desať čísel, nie názvy ani prázdne bunky. Vyberte vyplnenú bunku a overte, že odkazy smerujú na **ten istý rok**. `SUM` z týchto desiatich ziskov, vydelených číslom 10, by sa mal rovnať `AVERAGE`.

V priloženom zošite zadajte `=I4-I5` do `I6` a vyplňte až po `L6`. Očakávané zisky (miliónov USD) sú **26,812**, **25,398**, **22,155**, a **20,086**. V `C8`, `=AVERAGE(C6:L6)` je **25 061,2 milióna USD**. Overte `=SUM(C6:L6)/10` nezávisle. Tieto hodnoty sa týkajú fiškálnych rokov 2009 – 2018, nie súčasného finančného stavu spoločnosti.

Uložte samostatný vyplnený zošit a odošlite štyri zisky, desaťročný priemer, odkazy vo vzorcoch a snímku obrazovky alebo prístupný textový export. Úspešné otvorenie kontajnera ZIP nepotvrdzuje, že vzorce boli prepočítané.

Ak chcete vykonávať opakovateľné kontroly pre správcov, spustite `python 2-Working-With-Data/tests/validate_spreadsheets.py` z koreňového adresára repozitára s programami LibreOffice Calc a Poppler (`pdftotext` a `pdftoppm`) nainštalovanými. Dokončí a prepočíta dočasné kópie, zmení jeden vstupný údaj o výnosoch a overí, či sa aktualizujú závislé výsledky, a samostatne skontroluje príklad grafu z lekcie 16. Správy a vykreslené výstupy sa ukladajú do adresára `2-Working-With-Data/tests/artifacts/spreadsheets-*`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->