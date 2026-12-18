# Príklady dátovej vedy pre začiatočníkov

Vitajte v adresári s príkladmi! Táto zbierka jednoduchých príkladov s podrobnými komentármi vám pomôže začať s dátovou vedou, aj keď ste úplný začiatočník.

## 📚 Čo tu nájdete

Každý príklad je samostatný a obsahuje:

- **Zrozumiteľné komentáre** vysvetľujúce každý krok
- **Jednoduchý, čitateľný kód** ktorý vždy názorne ukazuje jeden koncept
- **Kontext z reálneho sveta** ktorý vám pomôže pochopiť, kedy a prečo tieto techniky používať
- **Očakávaný výstup** aby ste vedeli, čo máte očakávať

## 🚀 Ako začať

### Predpoklady

Skôr než spustíte tieto príklady, uistite sa, že máte:

- Prostredie z [inštalačnej príručky](../INSTALLATION.md): CPython 3.13.5 je reprodukovateľným východiskom pre výučbu; podporované sú aj Python 3.12 a udržiavané opravné vydania 3.13. Pred výberom staršieho konkrétneho opravného vydania si prečítajte bezpečnostné upozornenie v príručke.
- Základné znalosti spúšťania skriptov v Pythone

### Inštalácia požadovaných knižníc

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Spustenie príkladov

Skripty vyhľadávajú pribalené súbory s údajmi vzhľadom na umiestnenie vlastných súborov, takže fungujú z koreňového adresára repozitára aj z adresára `examples`. Napríklad:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Príklad 05 sa po predstavení otázok pozastaví. Ak ho chcete spustiť bez obsluhy, použite `--no-pause` Príklady 04 a 05 vytvárajú štyri grafy s údajmi o mede a dva grafy s údajmi o vtákoch. Bez `--output-dir`sa obrázky ukladajú do aktuálneho adresára. Vygenerované grafy neodovzdávajte do repozitára. Na počítači bez grafického prostredia nastavte v shelli premennú `MPLBACKEND=Agg` pred spustením.

Očakávané kontrolné výsledky: príklad 01 uvádza priemer **87.60** a najvyššie skóre Diany **95**; príklad 02 načíta **443 riadkov a 13 stĺpcov**; príklad 03 identifikuje **ND** s **33 120 000 librami** v roku 2012. Príklad 05 identifikuje v pribalených údajoch labuť veľkú ako najťažšieho vtáka a orla bielohlavého ako vtáka s najväčším rozpätím krídel. Ide o historické výsledky zo súboru údajov, nie o aktuálne odhady populácie či produkcie.

Spustite `python -m unittest discover -s scripts -p "test_examples.py"` z koreňového adresára repozitára a skontrolujte skripty, pracovné adresáre, presmerovaný výstup a vygenerované súbory PNG.

## 📖 Prehľad príkladov

### 1. Ahoj, svet – v štýle dátovej vedy

**Súbor:** `01_hello_world_data_science.py`

Váš prvý program dátovej vedy! Naučíte sa:

- Načítať jednoduchý súbor údajov
- Zobraziť základné informácie o svojich údajoch
- Vypísať prvý výstup z dátovej vedy

Ideálne pre úplných začiatočníkov, ktorí chcú vidieť svoj prvý program dátovej vedy v praxi.

---

### 2. Načítanie a skúmanie údajov

**Súbor:** `02_loading_data.py`

Naučte sa základy práce s údajmi:

- Čítať údaje zo súborov CSV
- Zobraziť prvých niekoľko riadkov súboru údajov
- Získať základné štatistiky o svojich údajoch
- Porozumieť dátovým typom

Toto býva často prvým krokom každého projektu dátovej vedy!

---

### 3. Jednoduchá analýza údajov

**Súbor:** `03_simple_analysis.py`

Vykonajte svoju prvú analýzu údajov:

- Vypočítať základné štatistiky (priemer, medián, modus)
- Nájsť maximálne a minimálne hodnoty
- Spočítať výskyty hodnôt
- Filtrovať údaje podľa podmienok

Pozrite sa, ako odpovedať na jednoduché otázky o svojich údajoch.

---

### 4. Základy vizualizácie údajov

**Súbor:** `04_basic_visualization.py`

Vytvorte svoje prvé vizualizácie:

- Vytvoriť jednoduchý stĺpcový graf
- Vytvoriť čiarový graf
- Vytvoriť koláčový graf
- Uložiť vizualizácie ako obrázky

Naučte sa vizuálne prezentovať svoje zistenia!

---

### 5. Práca s reálnymi údajmi

**Súbor:** `05_real_world_example.py`

Vyskúšajte si všetko na kompletnom príklade:

- Načítať reálne údaje z repozitára
- Preskúmať chýbajúce údaje a vysvetliť vhodné možnosti ich čistenia
- Vykonať analýzu
- Vytvoriť zmysluplné vizualizácie
- Vyvodiť závery

Tento príklad vám ukáže kompletný pracovný postup od začiatku do konca.

---

## 🎯 Ako používať tieto príklady

1. **Začnite od začiatku**: Príklady sú zoradené podľa náročnosti. Začnite príkladom `01_hello_world_data_science.py` a postupne pokračujte ďalej.

2. **Čítajte komentáre**: Každý súbor obsahuje podrobné komentáre, ktoré vysvetľujú, čo kód robí a prečo. Pozorne si ich prečítajte!

3. **Experimentujte**: Skúste upraviť kód. Čo sa stane, keď zmeníte hodnotu? Niečo pokašlite a opravte – takto sa učíte!

4. **Spustite kód**: Spustite každý príklad a pozorujte výstup. Porovnajte ho s tým, čo ste očakávali.

5. **Nadviažte na to**: Keď príkladu porozumiete, skúste ho rozšíriť o vlastné nápady.

## 💡 Tipy pre začiatočníkov

- **Neponáhľajte sa**: Skôr než prejdete k ďalšiemu príkladu, venujte čas tomu, aby ste každému porozumeli
- **Napíšte kód sami**: Kód len nekopírujte a nevkladajte. Písanie vám pomôže učiť sa a zapamätať si ho
- **Vyhľadajte si neznáme pojmy**: Ak narazíte na niečo, čomu nerozumiete, vyhľadajte si to na internete alebo v hlavných lekciách
- **Pýtajte sa**: Pridajte sa na [vyhradený kanál na Discorde](https://aka.ms/foundry/discord) ak potrebujete pomoc
- **Pravidelne precvičujte**: Skúste každý deň trochu programovať namiesto dlhých lekcií raz za týždeň

## 🔗 Ďalšie kroky

Po dokončení týchto príkladov môžete:

- Prejsť si hlavné lekcie učebného plánu
- Vyskúšať zadania v priečinkoch jednotlivých lekcií
- Preskúmať zápisníky Jupyter, v ktorých sa učivo preberá podrobnejšie
- Vytvoriť vlastné projekty dátovej vedy

## 📚 Ďalšie zdroje

- [Hlavný učebný plán](../README.md) – Kompletný kurz s 20 lekciami
- [Pre učiteľov](../for-teachers.md) – Ako používať tento učebný plán v triede
- [Microsoft Learn](https://docs.microsoft.com/learn/) – Bezplatné online vzdelávacie zdroje
- [Dokumentácia Pythonu](https://docs.python.org/3/) – Oficiálna referencia jazyka Python

## 🤝 Prispievanie

Našli ste chybu alebo máte nápad na nový príklad? Vaše príspevky vítame! Pozrite si [príručku pre prispievateľov](../CONTRIBUTING.md).

---

**Príjemné učenie! 🎉**

Pamätajte: Každý odborník bol kedysi začiatočníkom. Postupujte krok za krokom a nebojte sa robiť chyby – aj tie patria k učeniu!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->