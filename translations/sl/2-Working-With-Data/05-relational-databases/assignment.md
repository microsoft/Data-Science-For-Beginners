# Prikaz podatkov o letališčih

Na voljo vam je [zbirka podatkov](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) zgrajena na [SQLite](https://sqlite.org/index.html) ki vsebuje podatke o letališčih. Shema je prikazana spodaj. Za prikaz podatkov o letališčih v različnih mestih boste uporabili [razširitev SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) v [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) .

## Navodila

Za začetek te naloge morate opraviti nekaj korakov. Namestiti boste morali nekaj orodij in prenesti vzorčno zbirko podatkov.

### Nastavitev sistema

Za delo z zbirko podatkov lahko uporabite Visual Studio Code in razširitev SQLite.

1. Obiščite [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) in sledite navodilom za namestitev Visual Studio Code
1. Namestite [razširitev SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) po navodilih na strani Marketplace

### Prenesite in odprite zbirko podatkov

Nato boste prenesli in odprli zbirko podatkov.

1. Prenesite [datoteko zbirke podatkov z GitHuba](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) in jo shranite v imenik
1. Odprite Visual Studio Code
1. Zbirko podatkov odprite v razširitvi SQLite tako, da izberete **Ctl-Shift-P** (ali **Cmd-Shift-P** v sistemu Mac) in vnesete `SQLite: Open database`
1. Izberite **Choose database from file** in odprite datoteko **airports.db** ki ste jo prej prenesli
1. Ko odprete zbirko podatkov (se na zaslonu ne bo nič spremenilo), zato ustvarite novo okno za poizvedbe tako, da izberete **Ctl-Shift-P** (ali **Cmd-Shift-P** v sistemu Mac) in vnesete `SQLite: New query`

Ko je novo okno za poizvedbe odprto, ga lahko uporabite za izvajanje stavkov SQL nad zbirko podatkov. Za izvajanje poizvedb nad zbirko podatkov lahko uporabite ukaz **Ctl-Shift-Q** (ali **Cmd-Shift-Q** v sistemu Mac) .

> [!NOTE] 
> Več informacij o razširitvi SQLite najdete v [dokumentaciji](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Shema zbirke podatkov

Shema zbirke podatkov opisuje zasnovo in strukturo njenih tabel. Zbirka podatkov **airports** ima dve tabeli, `cities`, ki vsebuje seznam mest v Združenem kraljestvu in na Irskem, in `airports`, ki vsebuje seznam vseh letališč. Ker imajo lahko nekatera mesta več letališč, sta bili za shranjevanje podatkov ustvarjeni dve tabeli. V tej vaji boste uporabili združevanja za prikaz podatkov o različnih mestih.

| Mesta           |
| ---------------- |
| id (primarni ključ, celo število) |
| mesto (besedilo)      |
| država (besedilo)   |

| Letališča                         |
| -------------------------------- |
| id (primarni ključ, celo število)                 |
| ime (besedilo)                      |
| koda (besedilo)                      |
| city_id (tuji ključ na id v tabeli **Cities**) |

## Naloga

Ustvarite poizvedbe, ki vrnejo naslednje podatke:

1. vsa imena mest v tabeli `Cities` cities
1. vsa mesta na Irskem v tabeli `Cities` cities
1. vsa imena letališč ter njihova mesta in države
1. vsa letališča v Londonu v Združenem kraljestvu

## Merila ocenjevanja

| Odlično | Ustrezno | Potrebne so izboljšave |
| --------- | -------- | ----------------- |
| Štiri izvedljive poizvedbe samo za branje vrnejo zahtevane stolpce in pravilne vrstice; pojasnjena so tudi letališča brez ujemanja | Delujejo vsaj tri poizvedbe, vendar je treba pojasniti združevanja ali interpretacijo | Manj kot tri pravilne poizvedbe ali združevanje brez ujemajočega se ključa |

## Referenčne poizvedbe in preverjanja

Repozitorij že vsebuje datoteko `airports.db`; po kloniranju je ni treba prenesti. Poizvedbe lahko izvajate lokalno z urejevalnikom, ki podpira SQLite, ali s standardno knjižnico Pythona `sqlite3` .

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

Za priloženo različico pričakujte **170**, **16**, **180** in **6** vrstic. Na voljo je 181 letališč, vendar eno nima ustreznega mesta; notranje združevanje ga izloči. Poiščite ga z izrazom `LEFT JOIN` in `WHERE cities.id IS NULL`. Združevanje lahko poveča tudi število vrstic, če ključi niso enolični, zato vedno preverite ključe, namesto da predpostavljate enako število vrstic v tabelah.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->