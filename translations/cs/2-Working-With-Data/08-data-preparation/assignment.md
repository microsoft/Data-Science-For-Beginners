# Vyhodnocení dat z formuláře

Klient testuje [krátký formulář](../../../../2-Working-With-Data/08-data-preparation/index.html) ke shromažďování základních údajů o své klientele. Předložil vám svá zjištění, abyste ověřili shromážděná data. Formulář si můžete prohlédnout na stránce `index.html` v prohlížeči.

Byla vám poskytnuta [datová sada záznamů CSV](../../../../data/form.csv) obsahující záznamy z formuláře a také několik základních vizualizací. Klient upozornil, že některé vizualizace vypadají nesprávně, ale není si jistý, jak je opravit. Prozkoumat je můžete v [notebooku k zadání](assignment.ipynb).

## Pokyny

Pomocí postupů z této lekce navrhněte změny formuláře, které zajistí přesné a konzistentní informace. 

## Hodnoticí kritéria

Vynikající | Dostatečné | Vyžaduje zlepšení
--- | --- | -- |
Identifikuje nekonzistentní hodnoty států/měsíců a problémy s validací formuláře, navrhuje přístupné opravy, zachovává původní hodnoty a vysvětluje chybějící/nejednoznačné záznamy | Najde alespoň dva problémy a navrhne věrohodné opravy, ale chybí důkazy nebo zohlednění nejednoznačnosti | Každý odlišný zápis považuje za novou kategorii nebo bez upozornění maže/odhadnuté hodnoty |

## Referenční postup

HTML je **záměrně chybně navržený příklad**, nikoli formulář určený k nasazení v produkci. Spusťte notebook k zadání z tohoto adresáře pomocí kořenového prostředí Pythonu; načte 10 řádků a 3 sloupce z `data/form.csv`.

Prohlédněte jedinečné hodnoty `state` a `birth_month` hodnoty před čištěním. Ověřené zkratky a úplné názvy států sjednoťte na jednu kanonickou hodnotu a normalizujte mezery/velikost písmen a ověřte měsíce podle známého seznamu. Zachovejte původní sloupce, označte nevyřešené hodnoty a porovnejte počty před/a po úpravách; součty kategorií spolu s chybějícími záznamy musí stále odpovídat všem deseti řádkům. Nevymýšlejte stát ani měsíc narození žádné osoby.

Doporučte výslovné popisky polí, jasné formáty, vhodné výběrové ovládací prvky, ovládání klávesnicí a užitečné chybové zprávy. Validace v prohlížeči zlepšuje zpětnou vazbu, ale ve skutečné aplikaci je nutné ji zopakovat na serveru. Shromažďujte pouze informace potřebné k deklarovanému účelu. Odevzdejte své mapování, upravené grafy a tři zdůvodněná doporučení k formuláři; neodevzdávejte skutečná zákaznická data.

## Referenční řešení úlohy v hlavním notebooku

U samostatné závěrečné úlohy TODO v `notebook.ipynb`, řádek 13 by měl zachovat `customer_id=13` a `purchase_amount=150.00`, normalizovat jméno na `Diana Prince`, přiřadit `U.S.A.` k hodnotě `USA`a věk 250 označit jako chybějící údaj do vyjasnění. Připojte jej pomocí `pd.concat` a označte oba záznamy se shodným normalizovaným jménem ke kontrole; novou objednávku nemažte ani nepředpokládejte, že oba záznamy patří téže osobě. Úplná odpověď vysvětluje každou transformaci a zachovává všech 13 ID.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->