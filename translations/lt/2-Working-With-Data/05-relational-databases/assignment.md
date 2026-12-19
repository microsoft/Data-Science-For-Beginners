# Oro uostų duomenų rodymas

Jums buvo pateikta [duomenų bazė](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) sukurta naudojant [SQLite](https://sqlite.org/index.html) kurioje pateikiama informacija apie oro uostus. Schema pateikta toliau. Naudosite [SQLite plėtinį](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) programoje [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) norėdami peržiūrėti informaciją apie įvairių miestų oro uostus.

## Instrukcijos

Norėdami pradėti užduotį, turėsite atlikti kelis veiksmus. Reikės įdiegti tam tikrų įrankių ir atsisiųsti pavyzdinę duomenų bazę.

### Sistemos paruošimas

Galite naudoti Visual Studio Code ir SQLite plėtinį sąveikai su duomenų baze.

1. Eikite į [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) ir vykdykite instrukcijas, kaip įdiegti Visual Studio Code
1. Įdiekite [SQLite plėtinį](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) plėtinį pagal instrukcijas Marketplace puslapyje

### Atsisiųskite ir atidarykite duomenų bazę

Toliau atsisiųsite ir atidarysite duomenų bazę.

1. Atsisiųskite [duomenų bazės failą iš GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) ir išsaugokite jį kataloge
1. Atidarykite Visual Studio Code
1. Atidarykite duomenų bazę SQLite plėtinyje pasirinkdami **Ctl-Shift-P** (arba **Cmd-Shift-P** Mac kompiuteryje) ir įveskite `SQLite: Open database`
1. Pasirinkite **Pasirinkti duomenų bazę iš failo** ir atidarykite atsisiųstą **airports.db** failą
1. Atidarę duomenų bazę (ekrane jokių pokyčių nepamatysite), sukurkite naują užklausos langą pasirinkdami **Ctl-Shift-P** (arba **Cmd-Shift-P** Mac kompiuteryje) ir įveskite `SQLite: New query`

Atidarius naują užklausos langą, jį galima naudoti SQL sakiniams vykdyti duomenų bazėje. Užklausoms vykdyti galite naudoti komandą **Ctl-Shift-Q** (arba **Cmd-Shift-Q** Mac kompiuteryje) duomenų bazės užklausoms vykdyti.

> [!NOTE] 
> Daugiau informacijos apie SQLite plėtinį rasite [dokumentacijoje](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Duomenų bazės schema

Duomenų bazės schema apibrėžia jos lentelių dizainą ir struktūrą. Duomenų bazė **airports** turi dvi lenteles: `cities`, kurioje pateikiamas Jungtinės Karalystės ir Airijos miestų sąrašas, ir `airports`, kurioje pateikiamas visų oro uostų sąrašas. Kadangi kai kuriuose miestuose gali būti keli oro uostai, informacijai saugoti sukurtos dvi lentelės. Šioje užduotyje naudosite jungtis, kad pateiktumėte informaciją apie skirtingus miestus.

| Miestai           |
| ---------------- |
| id (pirminis raktas, sveikasis skaičius) |
| miestas (tekstas)      |
| šalis (tekstas)   |

| Oro uostai                         |
| -------------------------------- |
| id (pirminis raktas, sveikasis skaičius)                 |
| pavadinimas (tekstas)                      |
| kodas (tekstas)                      |
| city_id (išorinis raktas į lentelės **Miestai**) |

## Užduotis

Sukurkite užklausas, kurios pateiktų šią informaciją:

1. visų miestų pavadinimus lentelėje `Cities` lentelėje
1. visus Airijos miestus lentelėje `Cities` lentelėje
1. visų oro uostų pavadinimus, miestus ir šalis
1. visus Londono, Jungtinės Karalystės, oro uostus

## Vertinimo kriterijai

| Puikiai | Patenkinamai | Reikia tobulinti |
| --------- | -------- | ----------------- |
| Keturios vykdomos tik skaitymui skirtos užklausos pateikia prašomus stulpelius ir teisingas eilutes; paaiškinami oro uostai, neturintys atitikmenų | Veikia bent trys užklausos, tačiau reikia patikslinti jungtis arba rezultatų interpretaciją | Mažiau nei trys teisingos užklausos arba naudojama jungtis be atitinkamo rakto |

## Pavyzdinės užklausos ir patikros

Saugykloje jau yra `airports.db`; klonavus jos atsisiųsti nereikia. SQLite palaikantis redaktorius arba standartinė Python biblioteka `sqlite3` gali ją užklausti vietoje. Neredaguokite duomenų bazės, kad sutaptų įrašų skaičiai.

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

Pridėtoje versijoje tikėkitės **170**, **16**, **180** ir **6** eilučių atitinkamai. Yra 181 oro uostas, tačiau vienas neturi atitinkamo miesto; vidinė jungtis jo neįtraukia. Jį raskite naudodami `LEFT JOIN` ir `WHERE cities.id IS NULL`. Jungtis taip pat gali padidinti eilučių skaičių, jei raktai nėra unikalūs, todėl visada tikrinkite raktus, o ne manykite, kad lentelių dydžiai vienodi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->