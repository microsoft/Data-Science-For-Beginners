# Zobrazovanie údajov o letiskách

Dostali ste k dispozícii [databázu](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) vytvorenú pomocou [SQLite](https://sqlite.org/index.html) ktorá obsahuje informácie o letiskách. Schéma je zobrazená nižšie. Na zobrazenie informácií o letiskách v rôznych mestách použijete [rozšírenie SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) vo [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) .

## Pokyny

Ak chcete začať s touto úlohou, budete musieť vykonať niekoľko krokov. Budete musieť nainštalovať niekoľko nástrojov a stiahnuť ukážkovú databázu.

### Nastavenie systému

Na prácu s databázou môžete použiť Visual Studio Code a rozšírenie SQLite.

1. Prejdite na [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) a podľa pokynov nainštalujte Visual Studio Code
1. Nainštalujte [rozšírenie SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) podľa pokynov na stránke Marketplace

### Stiahnutie a otvorenie databázy

Ďalej stiahnete a otvoríte databázu.

1. Stiahnite [súbor databázy z GitHubu](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) a uložte ho do adresára
1. Otvorte Visual Studio Code
1. Otvorte databázu v rozšírení SQLite výberom možnosti **Ctl-Shift-P** (alebo **Cmd-Shift-P** v systéme Mac) a zadaním `SQLite: Open database`
1. Vyberte **Vybrať databázu zo súboru** a otvorte súbor **airports.db** ktorý ste predtým stiahli
1. Po otvorení databázy (sa na obrazovke nič nezmení), vytvorte nové okno dotazu výberom možnosti **Ctl-Shift-P** (alebo **Cmd-Shift-P** v systéme Mac) a zadaním `SQLite: New query`

Po otvorení možno nové okno dotazu použiť na spúšťanie príkazov SQL nad databázou. Na spúšťanie dotazov nad databázou môžete použiť príkaz **Ctl-Shift-Q** (alebo **Cmd-Shift-Q** v systéme Mac) .

> [!NOTE] 
> Ďalšie informácie o rozšírení SQLite nájdete v [dokumentácii](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Schéma databázy

Schéma databázy predstavuje návrh a štruktúru jej tabuliek. Databáza **airports** má dve tabuľky, `cities`, ktorá obsahuje zoznam miest v Spojenom kráľovstve a Írsku, a `airports`, ktorá obsahuje zoznam všetkých letísk. Keďže niektoré mestá môžu mať viacero letísk, na uloženie informácií boli vytvorené dve tabuľky. V tomto cvičení použijete spojenia na zobrazenie informácií o rôznych mestách.

| Mestá           |
| ---------------- |
| id (PK, celé číslo) |
| city (text)      |
| country (text)   |

| Letiská                         |
| -------------------------------- |
| id (PK, celé číslo)                 |
| name (text)                      |
| code (text)                      |
| city_id (FK na id v tabuľke **Cities**) |

## Zadanie

Vytvorte dotazy, ktoré vrátia tieto informácie:

1. všetky názvy miest v tabuľke `Cities` tabuľke
1. všetky mestá v Írsku v tabuľke `Cities` tabuľke
1. všetky názvy letísk spolu s ich mestom a krajinou
1. všetky letiská v Londýne v Spojenom kráľovstve

## Hodnotiace kritériá

| Výborné | Dostatočné | Vyžaduje zlepšenie |
| --------- | -------- | ----------------- |
| Štyri spustiteľné dotazy iba na čítanie vracajú požadované stĺpce a správne riadky; vysvetľujú letiská bez zhody | Fungujú aspoň tri dotazy, ale spojenia alebo interpretácia si vyžadujú objasnenie | Menej ako tri správne dotazy alebo spojenie bez zodpovedajúceho kľúča |

## Referenčné dotazy a kontroly

Repozitár už obsahuje `airports.db`; po klonovaní nie je potrebné nič sťahovať. Editor podporujúci SQLite alebo štandardná knižnica Pythonu `sqlite3` môže vykonávať dotazy lokálne. Neupravujte databázu, aby sa počty zhodovali.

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

Pri priloženej verzii očakávajte **170**, **16**, **180** a **6** riadkov v uvedenom poradí. Je tu 181 letísk, ale jedno nemá zodpovedajúce mesto; vnútorné spojenie ho vynechá. Nájdite ho pomocou `LEFT JOIN` a `WHERE cities.id IS NULL`. Spojenie môže tiež zvýšiť počet riadkov, ak kľúče nie sú jedinečné, preto vždy skontrolujte kľúče a nepredpokladajte, že veľkosti tabuliek sú rovnaké.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->