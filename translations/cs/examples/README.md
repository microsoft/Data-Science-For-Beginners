# Příklady datové vědy pro začátečníky

Vítejte v adresáři s příklady! Tato sada jednoduchých, dobře okomentovaných příkladů vám pomůže začít s datovou vědou, i když jste úplní začátečníci.

## 📚 Co zde najdete

Každý příklad je samostatný a obsahuje:

- **Srozumitelné komentáře** vysvětlující každý krok
- **Jednoduchý, čitelný kód** který vždy názorně ukazuje jeden koncept
- **Kontext z reálného světa** který vám pomůže pochopit, kdy a proč tyto techniky používat
- **Očekávaný výstup** abyste věděli, co máte hledat

## 🚀 Začínáme

### Předpoklady

Než tyto příklady spustíte, ujistěte se, že máte:

- Prostředí z [průvodce instalací](../INSTALLATION.md): CPython 3.13.5 je reprodukovatelným základem pro výuku; podporovány jsou také Python 3.12 a udržované opravné verze 3.13. Než zvolíte starší konkrétní opravnou verzi, přečtěte si bezpečnostní upozornění v průvodci.
- Základní znalost spouštění skriptů v Pythonu

### Instalace požadovaných knihoven

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Spuštění příkladů

Skripty vyhledávají přibalené datové sady relativně ke svým vlastním souborům, takže fungují z kořenového adresáře repozitáře i z `examples`. Například:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Příklad 05 se po uvedení otázek pozastaví. Pro spuštění bez obsluhy použijte `--no-pause` Příklady 04 a 05 vytvářejí čtyři grafy s medem, respektive dva grafy s ptáky; bez `--output-dir`se obrázky ukládají do aktuálního adresáře. Vygenerované grafy necommitujte. Na počítači bez grafického prostředí nastavte před spuštěním v shellu `MPLBACKEND=Agg` .

Očekávané kontrolní výsledky: příklad 01 vypíše průměrnou hodnotu **87.60** a nejvyšší Dianino skóre **95**; příklad 02 načte **443 řádků a 13 sloupců**; příklad 03 určí stát **ND** s hodnotou **33 120 000 liber** v roce 2012. Příklad 05 určí labuť velkou jako nejtěžšího ptáka a orla bělohlavého jako ptáka s největším rozpětím křídel v přibalených datech. Jde o výsledky z historické datové sady, nikoli o současné odhady populací nebo produkce.

Spusťte `python -m unittest discover -s scripts -p "test_examples.py"` z kořenového adresáře repozitáře a ověřte skripty, pracovní adresáře, přesměrovaný výstup a vygenerované soubory PNG.

## 📖 Přehled příkladů

### 1. Ahoj, světe – ve stylu datové vědy

**Soubor:** `01_hello_world_data_science.py`

Váš první program datové vědy! Naučíte se:

- Načíst jednoduchou datovou sadu
- Zobrazit základní informace o datech
- Vypsat svůj první výstup z datové vědy

Ideální pro úplné začátečníky, kteří chtějí vidět svůj první program datové vědy v akci.

---

### 2. Načítání a zkoumání dat

**Soubor:** `02_loading_data.py`

Naučte se základy práce s daty:

- Načítat data ze souborů CSV
- Zobrazit několik prvních řádků datové sady
- Získat základní statistiky o datech
- Porozumět datovým typům

Tohle bývá často první krok v každém projektu datové vědy!

---

### 3. Jednoduchá analýza dat

**Soubor:** `03_simple_analysis.py`

Proveďte svou první analýzu dat:

- Vypočítat základní statistiky (průměr, medián, modus)
- Najít maximální a minimální hodnoty
- Spočítat četnosti jednotlivých hodnot
- Filtrovat data podle podmínek

Zjistěte, jak odpovídat na jednoduché otázky týkající se vašich dat.

---

### 4. Základy vizualizace dat

**Soubor:** `04_basic_visualization.py`

Vytvořte své první vizualizace:

- Vytvořit jednoduchý sloupcový graf
- Vytvořit čárový graf
- Vytvořit koláčový graf
- Uložit vizualizace jako obrázky

Naučte se vizuálně sdělovat své poznatky!

---

### 5. Práce s reálnými daty

**Soubor:** `05_real_world_example.py`

Propojte vše v uceleném příkladu:

- Načíst reálná data z repozitáře
- Zkontrolovat chybějící data a vysvětlit vhodné možnosti čištění
- Provést analýzu
- Vytvořit smysluplné vizualizace
- Vyvodit závěry

Tento příklad vám ukáže kompletní pracovní postup od začátku do konce.

---

## 🎯 Jak tyto příklady používat

1. **Začněte od začátku**: Příklady jsou seřazeny podle obtížnosti. Začněte příkladem `01_hello_world_data_science.py` a postupujte dál.

2. **Čtěte komentáře**: Každý soubor obsahuje podrobné komentáře vysvětlující, co kód dělá a proč. Pečlivě si je přečtěte!

3. **Experimentujte**: Zkuste kód upravovat. Co se stane, když změníte nějakou hodnotu? Něco rozbijte a opravte – tak se učíte!

4. **Spusťte kód**: Spusťte každý příklad a sledujte výstup. Porovnejte ho s tím, co jste očekávali.

5. **Rozvíjejte příklady**: Až příkladu porozumíte, zkuste ho rozšířit podle vlastních nápadů.

## 💡 Tipy pro začátečníky

- **Nespěchejte**: Než přejdete k dalšímu příkladu, věnujte čas tomu, abyste každému porozuměli
- **Pište kód sami**: Jen ho nekopírujte a nevkládejte. Psaním se lépe učíte a zapamatujete si více
- **Vyhledejte si neznámé pojmy**: Pokud narazíte na něco, čemu nerozumíte, vyhledejte si to na internetu nebo v hlavních lekcích
- **Ptejte se**: Připojte se na [vyhrazený kanál na Discordu](https://aka.ms/foundry/discord) pokud potřebujete pomoc
- **Pravidelně procvičujte**: Zkuste každý den chvíli programovat, místo abyste tomu jednou týdně věnovali dlouhé hodiny

## 🔗 Další kroky

Po dokončení těchto příkladů můžete:

- Procházet lekce hlavního kurikula
- Vyzkoušet úkoly v jednotlivých složkách lekcí
- Prozkoumat notebooky Jupyter a učit se více do hloubky
- Vytvářet vlastní projekty datové vědy

## 📚 Další zdroje

- [Hlavní kurikulum](../README.md) – Kompletní kurz o 20 lekcích
- [Pro učitele](../for-teachers.md) – Jak používat toto kurikulum ve výuce
- [Microsoft Learn](https://docs.microsoft.com/learn/) – Bezplatné online vzdělávací zdroje
- [Dokumentace Pythonu](https://docs.python.org/3/) – Oficiální referenční příručka Pythonu

## 🤝 Přispívání

Našli jste chybu nebo máte nápad na nový příklad? Vaše příspěvky uvítáme! Podívejte se prosím do [průvodce přispíváním](../CONTRIBUTING.md).

---

**Přejeme příjemné učení! 🎉**

Pamatujte: Každý odborník byl kdysi začátečníkem. Postupujte krok za krokem a nebojte se dělat chyby – patří k učení!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->