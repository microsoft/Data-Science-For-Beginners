# Zobrazení údajů o letištích

Byla vám poskytnuta [databáze](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) vytvořená v [SQLite](https://sqlite.org/index.html) která obsahuje informace o letištích. Schéma je uvedeno níže. K zobrazení informací o letištích v různých městech použijete [rozšíření SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) ve [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) .

## Pokyny

Než začnete s úkolem, je třeba provést několik kroků. Nainstalujte potřebné nástroje a stáhněte ukázkovou databázi.

### Nastavení systému

K práci s databází můžete použít Visual Studio Code a rozšíření SQLite.

1. Přejděte na [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) a podle pokynů nainstalujte Visual Studio Code
1. Nainstalujte [rozšíření SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) podle pokynů na stránce Marketplace

### Stažení a otevření databáze

Poté stáhněte a otevřete databázi.

1. Stáhněte [soubor databáze z GitHubu](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) a uložte jej do adresáře
1. Otevřete Visual Studio Code
1. Otevřete databázi v rozšíření SQLite výběrem možnosti **Ctl-Shift-P** (nebo **Cmd-Shift-P** na Macu) a zadáním `SQLite: Open database`
1. Vyberte **Vybrat databázi ze souboru** a otevřete soubor **airports.db** který jste předtím stáhli
1. Po otevření databáze (se na obrazovce nic nezmění), vytvořte nové okno dotazu výběrem možnosti **Ctl-Shift-P** (nebo **Cmd-Shift-P** na Macu) a zadáním `SQLite: New query`

Po otevření lze v novém okně dotazu spouštět příkazy SQL nad databází. K provedení dotazů nad databází můžete použít příkaz **Ctl-Shift-Q** (nebo **Cmd-Shift-Q** na Macu) .

> [!NOTE] 
> Další informace o rozšíření SQLite najdete v [dokumentaci](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Schéma databáze

Schéma databáze popisuje návrh a strukturu jejích tabulek. Databáze **airports** má dvě tabulky, `cities`, která obsahuje seznam měst ve Spojeném království a Irsku, a `airports`, která obsahuje seznam všech letišť. Protože některá města mohou mít více letišť, byly k uložení těchto informací vytvořeny dvě tabulky. V tomto cvičení pomocí spojení zobrazíte informace o různých městech.

| Cities           |
| ---------------- |
| id (PK, celé číslo) |
| city (text)      |
| country (text)   |

| Airports                         |
| -------------------------------- |
| id (PK, celé číslo)                 |
| name (text)                      |
| code (text)                      |
| city_id (FK na id v tabulce **Cities**) |

## Úkol

Vytvořte dotazy, které vrátí následující informace:

1. všechny názvy měst v tabulce `Cities` tabulka
1. všechna města v Irsku v tabulce `Cities` tabulka
1. názvy všech letišť včetně jejich města a země
1. všechna letiště v Londýně ve Spojeném království

## Hodnoticí kritéria

| Výborně | Dostatečně | Je třeba zlepšit |
| --------- | -------- | ----------------- |
| Čtyři spustitelné dotazy pouze pro čtení vracejí požadované sloupce a správné řádky; vysvětlují letiště bez odpovídajícího záznamu | Fungují alespoň tři dotazy, ale spojení nebo interpretace potřebují vysvětlení | Méně než tři správné dotazy nebo spojení bez odpovídajícího klíče |

## Referenční dotazy a kontroly

Repozitář již obsahuje `airports.db`; po naklonování není třeba nic stahovat. Databázi lze lokálně dotazovat v editoru s podporou SQLite nebo pomocí standardní knihovny Pythonu `sqlite3` . Neupravujte databázi, aby počty odpovídaly.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

U přiložené verze očekávejte **170**, **16**, **180** a **6** řádků v uvedeném pořadí. Databáze obsahuje 181 letišť, ale jedno z nich nemá odpovídající město; vnitřní spojení je proto vynechá. Najdete ho pomocí příkazu `LEFT JOIN` a `WHERE cities.id IS NULL`. Spojení může také zvýšit počet řádků, pokud klíče nejsou jedinečné, proto vždy ověřte klíče a nepředpokládejte, že mají tabulky stejný počet řádků.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->