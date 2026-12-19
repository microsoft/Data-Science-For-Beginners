# Lennujaamaandmete kuvamine

Sulle on antud [andmebaas](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) mis on üles ehitatud [SQLite](https://sqlite.org/index.html) abil ja sisaldab teavet lennujaamade kohta. Skeem on toodud allpool. Kasutad [SQLite'i laiendust](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) rakenduses [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) eri linnade lennujaamade andmete kuvamiseks.

## Juhised

Ülesande alustamiseks tuleb teha paar sammu. Pead installima vajalikud tööriistad ja laadima alla näidisandmebaasi.

### Süsteemi seadistamine

Andmebaasiga töötamiseks saad kasutada Visual Studio Code'i ja SQLite'i laiendust.

1. Mine veebilehele [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) ja järgi Visual Studio Code'i installimise juhiseid
1. Installi [SQLite'i laiendus](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) laiendus Marketplace'i lehel antud juhiste järgi

### Andmebaasi allalaadimine ja avamine

Järgmisena laadi andmebaas alla ja ava see.

1. Laadi alla [andmebaasifail GitHubist](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) ja salvesta see kataloogi
1. Ava Visual Studio Code
1. Ava andmebaas SQLite'i laienduses, valides **Ctl-Shift-P** (või **Cmd-Shift-P** Maci puhul) ja tippides `SQLite: Open database`
1. Vali **Vali andmebaas failist** ja ava varem alla laaditud fail **airports.db** fail
1. Pärast andmebaasi avamist (ei näe ekraanil midagi muutumas), loo uus päringuaken, valides **Ctl-Shift-P** (või **Cmd-Shift-P** Maci puhul) ja tippides `SQLite: New query`

Pärast avamist saab uues päringuaknas andmebaasi kohta SQL-lauseid käivitada. Andmebaasi päringute tegemiseks saad kasutada käsku **Ctl-Shift-Q** (või **Cmd-Shift-Q** Maci puhul) .

> [!NOTE] 
> SQLite'i laienduse kohta lisateabe saamiseks tutvu [dokumentatsiooniga](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Andmebaasi skeem

Andmebaasi skeem kirjeldab selle tabelite kujundust ja struktuuri. Andmebaasis **airports** on kaks tabelit: `cities`mis sisaldab Ühendkuningriigi ja Iirimaa linnade loendit, ja `airports`mis sisaldab kõigi lennujaamade loendit. Kuna mõnes linnas võib olla mitu lennujaama, loodi teabe talletamiseks kaks tabelit. Selles harjutuses kasutad eri linnade andmete kuvamiseks ühendamispäringuid.

| Cities           |
| ---------------- |
| id (PK, integer) |
| city (text)      |
| country (text)   |

| Airports                         |
| -------------------------------- |
| id (PK, integer)                 |
| name (text)                      |
| code (text)                      |
| city_id (FK viitab tabeli **Cities id-le**) |

## Ülesanne

Koosta päringud järgmise teabe väljastamiseks:

1. kõik linnanimed `Cities` tabelis
1. kõik Iirimaa linnad `Cities` tabelis
1. kõigi lennujaamade nimed koos linna ja riigiga
1. kõik lennujaamad Londonis, Ühendkuningriigis

## Hindamiskriteeriumid

| Suurepärane | Piisav | Vajab parandamist |
| --------- | -------- | ----------------- |
| Neli käivitatavat, ainult lugemiseks mõeldud päringut väljastavad soovitud veerud ja õiged read; selgitab vaste puudumisega lennujaamu | Vähemalt kolm päringut töötavad, kuid ühendamise või tulemuste tõlgendamine vajab selgitamist | Vähem kui kolm õiget päringut või ühendamine ilma sobiva võtmeta |

## Näidispäringud ja kontrollid

Andmehoidlas on juba olemas `airports.db`; pärast kloonimist pole vaja midagi alla laadida. Andmebaasi saab kohalikult pärida SQLite'i toega redaktori või Pythoni standardteegi abil `sqlite3` . Ära muuda andmebaasi, et arvud klapiksid.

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

Komplekti kuuluva versiooni puhul on oodatavad **170**, **16**, **180** ja **6** rida vastavalt. Lennujaamu on 181, kuid ühel neist puudub sobiv linn; sisemine ühendamine jätab selle välja. Leia see päringuga `LEFT JOIN` ja `WHERE cities.id IS NULL`. Ühendamine võib ridade arvu suurendada ka siis, kui võtmed pole unikaalsed, seega kontrolli alati võtmeid, selle asemel et eeldada tabelite suuruste võrdsust.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->