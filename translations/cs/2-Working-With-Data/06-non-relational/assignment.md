# Zisky společnosti Soda

## Pokyny

V tabulce [Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) chybí některé výpočty. Nejprve otevřete samostatnou kopii v Excelu nebo LibreOffice Calc. Základní odčítání a `AVERAGE` jsou podporovány v obou programech, formátování se však může lišit. Makra ponechte zakázaná; toto cvičení žádná nepotřebuje.

Vaším úkolem je:

1. Vypočítat hrubý zisk za fiskální roky 2015, 2016, 2017 a 2018
    - Hrubý zisk = čisté provozní výnosy − náklady na prodané zboží
1. Vypočítat průměr všech hrubých zisků. Zkuste k tomu použít funkci.
    - Průměr = součet hrubých zisků dělený počtem fiskálních let (10)
    - Dokumentace k [funkci AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Zdroj dat: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Hodnoticí kritéria

Výborně | Dostatečně | Vyžaduje zlepšení
--- | --- | -- |
Všechny čtyři chybějící zisky jsou vypočteny pomocí vzorců, desetiletý průměr odkazuje na deset číselných hodnot zisku a jeden výsledek je nezávisle ověřen | Zisky a průměr jsou správné, ale chybí vzorce nebo nezávislé ověření | Chybějící roky, nesprávné odčítání nebo průměr vypočtený z nesprávného rozsahu |

## Postup výpočtu

Do každého sloupce fiskálního roku zadejte `=<revenue cell>-<cost cell>` do řádku Hrubý zisk a poté vzorec vyplňte napříč všemi čtyřmi chybějícími roky. Pro souhrn použijte `=AVERAGE(<ten gross-profit cells>)` a ověřte, že rozsah obsahuje deset čísel, nikoli popisky nebo prázdné buňky. Výběrem vyplněné buňky ověřte, že odkazy směřují na **stejný rok**. `SUM` Součet těchto deseti zisků dělený 10 by měl odpovídat `AVERAGE`.

V přiloženém sešitu zadejte `=I4-I5` do `I6` a vyplňte až po `L6`. Očekávané zisky (mil. USD) jsou **26,812**, **25,398**, **22,155**, a **20,086**. V `C8`, `=AVERAGE(C6:L6)` je hodnota **25 061,2 mil. USD**. Ověřte `=SUM(C6:L6)/10` nezávisle. Tyto hodnoty se týkají fiskálních let 2009–2018, nikoli současných financí společnosti.

Uložte samostatný dokončený sešit a odevzdejte čtyři zisky, desetiletý průměr, odkazy ve vzorcích a snímek obrazovky nebo přístupný textový export. Úspěšné otevření kontejneru ZIP nepotvrzuje, že byly vzorce přepočítány.

Pro opakovatelné kontroly správci spusťte `python 2-Working-With-Data/tests/validate_spreadsheets.py` z kořenového adresáře repozitáře s nainstalovanými programy LibreOffice Calc a Poppler (`pdftotext` a `pdftoppm`) . Provede výpočty a přepočítá dočasné kopie, změní jeden vstup výnosů, aby ověřil aktualizaci závislých výsledků, a samostatně ověří příklad grafu v lekci 16. Protokoly a vykreslené artefakty se ukládají do `2-Working-With-Data/tests/artifacts/spreadsheets-*`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->