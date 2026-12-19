# Andmetega töötamine: relatsioonilised andmebaasid

|![ Visuaalmärkme autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Andmetega töötamine: relatsioonilised andmebaasid – _Visuaalmärkme autor [@nitya](https://twitter.com/nitya)_ |

Tõenäoliselt oled varem kasutanud teabe talletamiseks arvutustabelit. Selles oli ridade ja veergude kogum, kus read sisaldasid teavet (ehk andmeid), veerud aga kirjeldasid seda teavet (mida mõnikord nimetatakse metaandmeteks). Relatsiooniline andmebaas põhineb sellel veergude ja ridade põhimõttel, mis on paigutatud tabelitesse, võimaldades teavet jagada mitme tabeli vahel. Nii saad töötada keerukamate andmetega, vältida dubleerimist ning uurida andmeid paindlikumalt. Tutvume relatsioonilise andmebaasi mõistetega.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Kõik algab tabelitest

Relatsioonilise andmebaasi keskmes on tabelid. Nagu arvutustabelgi, koosneb tabel veergudest ja ridadest. Rida sisaldab andmeid või teavet, millega soovime töötada, näiteks linna nime või sademete hulka. Veerud kirjeldavad talletatavaid andmeid.

Alustame uurimist tabeliga, kuhu talletame teavet linnade kohta. Võime alustada linna nimest ja riigist. Selle võiks talletada näiteks järgmises tabelis:

| Linn     | Riik       |
| -------- | ------------- |
| Tokyo    | Jaapan         |
| Atlanta  | Ameerika Ühendriigid |
| Auckland | Uus-Meremaa   |

Pane tähele, et veergude nimed **Linn** ja **Riik** kirjeldavad talletatavaid andmeid ning iga rida sisaldab teavet ühe linna kohta.

## Ühe tabeli lähenemisviisi puudused

Tõenäoliselt tundub ülaltoodud tabel sulle üsna tuttav. Lisame oma kasvavasse andmebaasi veel andmeid – aasta sademete hulga (millimeetrites). Keskendume aastatele 2018, 2019 ja 2020. Kui lisaksime andmed Tokyo kohta, võiks tabel välja näha umbes selline:

| Linn  | Riik | Aasta | Kogus |
| ----- | ------- | ---- | ------ |
| Tokyo | Jaapan   | 2020 | 1690   |
| Tokyo | Jaapan   | 2019 | 1874   |
| Tokyo | Jaapan   | 2018 | 1445   |

Mida sa meie tabeli juures märkad? Tõenäoliselt paned tähele, et kordame ikka ja jälle linna nime ja riiki. See võib võtta päris palju salvestusruumi ning sama teabe mitmekordne talletamine on suuresti tarbetu. Lõppude lõpuks on Tokyol vaid üks nimi, mis meid huvitab.

Proovime midagi muud. Lisame iga aasta jaoks uue veeru:

| Linn     | Riik       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Jaapan         | 1445 | 1874 | 1690 |
| Atlanta  | Ameerika Ühendriigid | 1779 | 1111 | 1683 |
| Auckland | Uus-Meremaa   | 1386 | 942  | 1176 |

Kuigi nii väldime ridade dubleerimist, tekib paar muud probleemi. Iga uue aasta lisandumisel peaksime muutma tabeli struktuuri. Peale selle muutub väärtuste hankimine ja arvutamine keerulisemaks, kui andmestik kasvab ja aastad on veergudes.

Seepärast vajame mitut tabelit ja nendevahelisi seoseid. Andmeid osadeks jagades saame vältida dubleerimist ja töötada nendega paindlikumalt.

## Seoste mõisted

Naaseme oma andmete juurde ja otsustame, kuidas need osadeks jagada. Teame, et soovime talletada linnade nimed ja riigid, seega sobib selleks kõige paremini üks tabel.

| Linn     | Riik       |
| -------- | ------------- |
| Tokyo    | Jaapan         |
| Atlanta  | Ameerika Ühendriigid |
| Auckland | Uus-Meremaa   |

Enne järgmise tabeli loomist peame aga välja mõtlema, kuidas igale linnale viidata. Vajame mingit identifikaatorit, ID-d ehk (andmebaaside tehnilises kõnepruugis) primaarvõtit. Primaarvõti on väärtus, millega tuvastatakse tabelis kindel rida. Kuigi see võiks põhineda mõnel väärtusel endal (näiteks võiksime kasutada linna nime), peaks see peaaegu alati olema number või muu identifikaator. Me ei taha, et ID kunagi muutuks, sest see rikuks seose. Enamasti luuakse primaarvõti ehk ID automaatselt numbrina.

> ✅ Primaarvõtit lühendatakse sageli PK-ks

### linnad

| city_id | Linn     | Riik       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Jaapan         |
| 2       | Atlanta  | Ameerika Ühendriigid |
| 3       | Auckland | Uus-Meremaa   |

> ✅ Nendes tabelites on iga `city_id` primaarvõti: see peab olema kordumatu ega tohi olla tühi. Hiljem tutvustatav pandas DataFrame'i indeks ei ole automaatselt primaarvõti; pandas lubab korduvaid indeksisilte, kui sa neid ei kontrolli ega piira.

Nüüd, kui linnade tabel on loodud, talletame sademete andmed. Selle asemel et korrata iga linna täielikku kirjeldust, saame viidata selle ID-le. Siin anname igale sademete kirjele `rainfall_id` primaarvõtme. Primaarvõti võib koosneda ka mitmest veerust: kui iga linna kohta on üks aastane mõõtmistulemus, siis `(city_id, year)` võib nende kombinatsioon olla kordumatu.

### sademed

| rainfall_id | city_id | Aasta | Kogus |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Pane tähele **city_id** veergu vastloodud tabelis **sademed** tabelis. See veerg sisaldab väärtusi, mis viitavad tabeli **linnad** ID-dele. Relatsiooniliste andmete tehnilises kõnepruugis nimetatakse seda **võõrvõtmeks**; see on teise tabeli primaarvõti. Võid mõelda sellest kui viitest või osutist. **city_id** 1 viitab Tokyole.

> [!NOTE] 
> Võõrvõtit lühendatakse sageli FK-ks

## Andmete hankimine

Kui andmed on jagatud kahe tabeli vahel, võid mõelda, kuidas neid kätte saada. Kui kasutame relatsioonilist andmebaasi, näiteks MySQL-i, SQL Serverit või Oracle'it, saame kasutada keelt nimega SQL ehk struktureeritud päringukeel (Structured Query Language). SQL-i (hääldatakse mõnikord „siikvel”) kasutatakse relatsioonilisest andmebaasist andmete hankimiseks ja muutmiseks.

Andmete hankimiseks kasutatakse käsku `SELECT`. Põhimõtteliselt **valid** veerud, mida soovid näha, **tabelist,** kus need asuvad. Kui soovid kuvada ainult linnade nimed, saad kasutada järgmist:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` kohas loetled veerud ja `FROM` kohas tabelid.

> [!NOTE] 
> SQL-i süntaks ei ole tõstutundlik, mis tähendab, et `select` ja `SELECT` tähendavad sama asja. Olenevalt kasutatavast andmebaasist võivad veerud ja tabelid aga olla tõstutundlikud. Seetõttu on hea tava käsitleda programmeerimises alati kõike tõstutundlikuna. SQL-päringuid kirjutades on tavaks kirjutada märksõnad läbivalt suurtähtedega.

Ülaltoodud päring kuvab kõik linnad. Oletame, et soovime kuvada ainult Uus-Meremaa linnu. Vajame mingit filtrit. Selle SQL-i märksõna on `WHERE`ehk „kus mingi tingimus kehtib“.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Õpieesmärgid ja eeldused

Ülaltoodud tabeleid kasutades valid veerge, filtreerid ridu ja ühendad kirjeid võtmete abil. Lugemiseks pole vaja kontot ega andmebaasiserverit. Ülesande jaoks kasuta kaasasolevat SQLite'i faili ja kohalikku SQLite'i klienti; võrdluspäringud selgitavad eeldatavaid kirjete arve ja vaste leidmata ridu.

## Andmete ühendamine

Siiani oleme hankinud andmeid ühest tabelist. Nüüd soovime ühendada andmed mõlemast tabelist: **linnad** ja **sademed**. Seda tehakse nii, et *ühendatakse* need omavahel. Sisuliselt moodustad kahe tabeli vahele ühenduse ja seostad omavahel kummagi tabeli ühest veerust pärinevad väärtused.

Meie näites seostame **city_id** veeru tabelis **sademed** veeruga **city_id** tabelis **linnad**. Nii seostatakse sademete väärtus vastava linnaga. Kasutame ühendust, mida nimetatakse *sisemiseks* ühenduseks. See tähendab, et ridu, mis ei vasta teise tabeli ühelegi reale, ei kuvata. Meie puhul on kõigil linnadel sademete andmed, seega kuvatakse kõik read.

Hankime kõigi meie linnade 2019. aasta sademete andmed.

Teeme seda etappide kaupa. Kõigepealt ühendame andmed, määrates ühenduseks kasutatavad veerud – **city_id** nagu eespool esile tõstetud.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Oleme esile tõstnud kaks soovitud veergu ning märkinud, et tahame tabelid ühendada **city_id**. Nüüd saame lisada `WHERE` lause, et filtreerida välja ainult 2019. aasta andmed.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Kokkuvõte

Relatsiooniliste andmebaaside keskmes on teabe jagamine mitme tabeli vahel ning selle hilisem ühendamine kuvamiseks ja analüüsimiseks. See võimaldab arvutusi teha ja andmeid muul viisil töödelda väga paindlikult. Tutvusid relatsioonilise andmebaasi põhimõistetega ning sellega, kuidas kahte tabelit ühendada.

## 🚀 Väljakutse

Internetis on saadaval palju relatsioonilisi andmebaase. Saad andmeid uurida, kasutades eespool õpitud oskusi.

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Kordamine ja iseseisev õppimine

Jätkamiseks leiad mitmeid õppematerjale [Microsoft Learnist](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) ning saad edasi uurida SQL-i ja relatsiooniliste andmebaaside mõisteid

- [Kirjelda relatsiooniliste andmete mõisteid](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Alusta Transact-SQL-i päringute kirjutamist](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL on SQL-i versioon)
- [SQL-i õppematerjalid Microsoft Learnis](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Ülesanne

[Lennujaamaandmete kuvamine](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->