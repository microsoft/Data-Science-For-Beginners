# Darbas su duomenimis: sąryšinės duomenų baztabases

|![ Sketchnote bės [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Darbas su duomenimis: sąryšinės duomenų bazės – _Sketchnote autorius [@nitya](https://twitter.com/nitya)_ |

Tikėtina, kad anksčiau naudojote skaičiuoklę informacijai saugoti. Joje buvo eilučių ir stulpelių rinkinys: eilutėse buvo pateikiama informacija (arba duomenys), o stulpeliuose aprašoma informacija (kartais vadinama metaduomenimis). Sąryšinė duomenų bazė grindžiama šiuo pagrindiniu stulpelių ir eilučių principu lentelėse, todėl informaciją galima paskirstyti keliose lentelėse. Taip galima dirbti su sudėtingesniais duomenimis, išvengti dubliavimo ir lanksčiau tyrinėti duomenis. Panagrinėkime sąryšinių duomenų bazių sąvokas.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Viskas prasideda nuo lentelių

Sąryšinės duomenų bazės pagrindas yra lentelės. Kaip ir skaičiuoklėje, lentelę sudaro stulpeliai ir eilutės. Eilutėje pateikiami duomenys arba informacija, su kuria norime dirbti, pavyzdžiui, miesto pavadinimas arba kritulių kiekis. Stulpeliuose aprašomi juose saugomi duomenys.

Pradėkime nagrinėti šią temą sukurdami lentelę informacijai apie miestus saugoti. Galėtume pradėti nuo jų pavadinimų ir šalių. Šią informaciją galima saugoti tokioje lentelėje:

| Miestas     | Šalis       |
| -------- | ------------- |
| Tokijas    | Japonija         |
| Atlanta  | Jungtinės Amerikos Valstijos |
| Oklandas | Naujoji Zelandija   |

Atkreipkite dėmesį, kad stulpelių pavadinimai **Miestas** ir **Šalis** apibūdina saugomus duomenis, o kiekvienoje eilutėje pateikiama informacija apie vieną miestą.

## Vienos lentelės metodo trūkumai

Tikėtina, kad aukščiau pateikta lentelė jums atrodo gana įprasta. Pridėkime prie augančios duomenų bazės dar šiek tiek informacijos – metinį kritulių kiekį (milimetrais). Dėmesį skirsime 2018, 2019 ir 2020 metams. Jei pridėtume Tokijo duomenis, lentelė galėtų atrodyti maždaug taip:

| Miestas  | Šalis | Metai | Kiekis |
| ----- | ------- | ---- | ------ |
| Tokijas | Japonija   | 2020 | 1690   |
| Tokijas | Japonija   | 2019 | 1874   |
| Tokijas | Japonija   | 2018 | 1445   |

Ką pastebite mūsų lentelėje? Galbūt matote, kad miesto pavadinimą ir šalį nuolat kartojame. Tai gali užimti nemažai vietos, o kelių kopijų saugoti dažniausiai nereikia. Juk mus dominantis Tokijo pavadinimas yra tik vienas.

Gerai, pabandykime kitaip. Pridėkime po naują stulpelį kiekvieniems metams:

| Miestas     | Šalis       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokijas    | Japonija         | 1445 | 1874 | 1690 |
| Atlanta  | Jungtinės Amerikos Valstijos | 1779 | 1111 | 1683 |
| Oklandas | Naujoji Zelandija   | 1386 | 942  | 1176 |

Taip išvengiama eilučių dubliavimo, tačiau atsiranda keletas kitų iššūkių. Kaskart prasidėjus naujiems metams reikėtų keisti lentelės struktūrą. Be to, augant duomenų kiekiui, saugant metus stulpeliuose būtų sudėtingiau gauti ir apskaičiuoti reikšmes.

Todėl mums reikia kelių lentelių ir jų ryšių. Išskaidę duomenis galime išvengti dubliavimo ir lanksčiau su jais dirbti.

## Ryšių sąvokos

Grįžkime prie mūsų duomenų ir nuspręskime, kaip juos norime išskaidyti. Žinome, kad norime saugoti miestų pavadinimus ir šalis, todėl geriausia tam būtų skirti vieną lentelę.

| Miestas     | Šalis       |
| -------- | ------------- |
| Tokijas    | Japonija         |
| Atlanta  | Jungtinės Amerikos Valstijos |
| Oklandas | Naujoji Zelandija   |

Tačiau prieš kurdami kitą lentelę turime išsiaiškinti, kaip nurodyti kiekvieną miestą. Mums reikia tam tikro identifikatoriaus, ID arba (techniniais duomenų bazių terminais) pirminio rakto. Pirminis raktas – reikšmė, naudojama konkrečiai lentelės eilutei identifikuoti. Nors tam būtų galima naudoti pačią reikšmę (pavyzdžiui, miesto pavadinimą), beveik visada tai turėtų būti skaičius ar kitas identifikatorius. Nenorime, kad ID kada nors pasikeistų, nes dėl to nutrūktų ryšys. Daugeliu atvejų pirminis raktas arba ID bus automatiškai sugeneruotas skaičius.

> ✅ Pirminis raktas dažnai trumpinamas kaip PK

### miestai

| city_id | Miestas     | Šalis       |
| ------- | -------- | ------------- |
| 1       | Tokijas    | Japonija         |
| 2       | Atlanta  | Jungtinės Amerikos Valstijos |
| 3       | Oklandas | Naujoji Zelandija   |

> ✅ Šiose lentelėse kiekvienas `city_id` yra pirminis raktas: jis turi būti unikalus ir negali būti NULL. Vėliau pristatomas pandas DataFrame indeksas automatiškai nėra pirminis raktas; pandas leidžia pasikartojančias indekso žymas, nebent jas patikrinsite arba apribosite.

Sukūrę miestų lentelę, išsaugokime kritulių duomenis. Užuot kartoję visą kiekvieno miesto aprašą, galime nurodyti jo ID. Čia kiekvienam kritulių įrašui suteikiame `rainfall_id` pirminį raktą. Pirminį raktą taip pat gali sudaryti keli stulpeliai: jei kiekvienam miestui yra vienas metinis matavimas, `(city_id, year)` gali būti unikalus stulpelių derinys.

### krituliai

| rainfall_id | city_id | Metai | Kiekis |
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

Atkreipkite dėmesį į **city_id** stulpelį naujai sukurtoje **kritulių** lentelėje. Šiame stulpelyje yra reikšmės, nurodančios ID iš **miestų** lentelės. Techninėje sąryšinių duomenų bazių terminijoje tai vadinama **išoriniu raktu**; – tai pirminis raktas iš kitos lentelės. Galite tiesiog laikyti jį nuoroda arba rodykle. **city_id** 1 nurodo Tokiją.

> [!NOTE] 
> Išorinis raktas dažnai trumpinamas kaip FK

## Duomenų gavimas

Kai duomenys atskirti į dvi lenteles, gali kilti klausimas, kaip juos gauti. Jei naudojame sąryšinę duomenų bazę, pavyzdžiui, MySQL, SQL Server ar Oracle, galime pasitelkti kalbą, vadinamą struktūrizuotų užklausų kalba, arba SQL. SQL (kartais tariama „sequel“) yra standartinė kalba, naudojama duomenims iš sąryšinės duomenų bazės gauti ir keisti.

Duomenims gauti naudojama komanda `SELECT`. Iš esmės ja **pasirenkami** stulpeliai, kuriuos norite matyti **iš** lentelės, kurioje jie yra. Jei norėtumėte rodyti tik miestų pavadinimus, galėtumėte naudoti šią užklausą:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` nurodote stulpelius, o `FROM` nurodote lenteles.

> [!NOTE] 
> SQL sintaksėje didžiųjų ir mažųjų raidžių skirtumai neturi reikšmės, taigi `select` ir `SELECT` reiškia tą patį. Tačiau, atsižvelgiant į naudojamos duomenų bazės tipą, stulpelių ir lentelių pavadinimuose raidžių dydis gali būti svarbus. Todėl programuojant geriausia visada laikyti, kad raidžių dydis yra svarbus. Rašant SQL užklausas įprasta raktinius žodžius rašyti vien didžiosiomis raidėmis.

Aukščiau pateikta užklausa parodys visus miestus. Tarkime, norime rodyti tik Naujosios Zelandijos miestus. Mums reikia tam tikro filtro. Tam skirti SQL raktiniai žodžiai yra `WHERE`, arba „kur sąlyga yra teisinga“.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Mokymosi tikslai ir būtinosios sąlygos

Naudodami pirmiau pateiktas lenteles, pasirinksite stulpelius, filtruosite eilutes ir sujungsite įrašus pagal raktus. Skaitymui nereikia paskyros ar duomenų bazės serverio. Užduočiai naudokite kartu pateiktą SQLite failą ir vietinę SQLite kliento programą; pavyzdinėse užklausose paaiškinta, kokių įrašų skaičių ir nesutampančių eilučių tikėtis.

## Duomenų sujungimas

Iki šiol duomenis gavome iš vienos lentelės. Dabar norime sujungti duomenis iš abiejų lentelių: **miestų** ir **kritulių**. Tai atliekama jas *sujungiant* tarpusavyje. Taip sukursite savotišką jungtį tarp dviejų lentelių ir sugretinsite abiejų lentelių stulpelių reikšmes.

Mūsų pavyzdyje sugretinsime **city_id** stulpelį lentelėje **krituliai** su **city_id** stulpeliu lentelėje **miestai**. Taip kritulių reikšmė bus susieta su atitinkamu miestu. Naudosime tokį sujungimo tipą, kuris vadinamas *vidiniu* sujungimu. Tai reiškia, kad eilutės, neturinčios atitikmens kitoje lentelėje, nebus rodomos. Mūsų atveju kritulių duomenys pateikti kiekvienam miestui, todėl bus rodomi visi įrašai.

Gaukime visų miestų 2019 m. kritulių duomenis.

Tai atliksime keliais etapais. Pirmiausia sujungsime duomenis, nurodydami jungčiai naudojamus stulpelius – **city_id** kaip nurodyta anksčiau.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Pažymėjome du norimus stulpelius ir tai, kad lenteles norime sujungti pagal **city_id**. Dabar galime pridėti `WHERE` sąlygą, kad būtų palikti tik 2019 m. duomenys.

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

## Santrauka

Sąryšinėse duomenų bazėse informacija paskirstoma keliose lentelėse, o vėliau vėl sujungiama, kad ją būtų galima rodyti ir analizuoti. Taip suteikiama daug lankstumo skaičiavimams atlikti ir duomenims kitaip apdoroti. Susipažinote su pagrindinėmis sąryšinių duomenų bazių sąvokomis ir sužinojote, kaip sujungti dvi lenteles.

## 🚀 Iššūkis

Internete galima rasti daugybę sąryšinių duomenų bazių. Galite tyrinėti jose esančius duomenis pritaikydami anksčiau įgytus įgūdžius.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Apžvalga ir savarankiškas mokymasis

Galite rasti įvairių išteklių [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) ir toliau gilintis į SQL bei sąryšinių duomenų bazių sąvokas

- [Apibūdinkite sąryšinių duomenų sąvokas](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Pradėkite rašyti užklausas su Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL yra SQL atmaina)
- [SQL mokomoji medžiaga svetainėje Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Užduotis

[Oro uostų duomenų rodymas](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->