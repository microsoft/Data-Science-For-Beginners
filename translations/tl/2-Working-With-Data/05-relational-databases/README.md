# Paggawa sa Datos: Mga Relasyonal na Database

|![ Guhit-tala ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Paggawa sa Datos: Mga Relasyonal na Database - _Guhit-tala ni [@nitya](https://twitter.com/nitya)_ |

Malamang na gumamit ka na noon ng spreadsheet para mag-imbak ng impormasyon. Mayroon itong hanay ng mga row at column, kung saan nilalaman ng mga row ang impormasyon (o datos), at inilalarawan ng mga column ang impormasyon (na kung minsan ay tinatawag na metadata). Nakabatay ang relasyonal na database sa pangunahing prinsipyong ito ng mga column at row sa mga talahanayan, na nagbibigay-daan para maikalat ang impormasyon sa maraming talahanayan. Dahil dito, makakagawa ka gamit ang mas masalimuot na datos, makakaiwas sa pagdodoble, at magkakaroon ng kalayaan sa paraan ng pagsusuri mo sa datos. Tuklasin natin ang mga konsepto ng relasyonal na database.

## [Pagsusulit bago ang aralin](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Nagsisimula ang lahat sa mga talahanayan

Nasa ubod ng relasyonal na database ang mga talahanayan. Gaya ng spreadsheet, koleksiyon ng mga column at row ang isang talahanayan. Nasa row ang datos o impormasyong nais nating gamitin, gaya ng pangalan ng lungsod o dami ng ulan. Inilalarawan naman ng mga column ang datos na iniimbak ng mga ito.

Simulan natin ang pagsusuri sa pamamagitan ng paggawa ng talahanayan para mag-imbak ng impormasyon tungkol sa mga lungsod. Maaari tayong magsimula sa pangalan at bansa ng mga ito. Maaari mo itong iimbak sa talahanayan gaya ng sumusunod:

| Lungsod     | Bansa       |
| -------- | ------------- |
| Tokyo    | Japan         |
| Atlanta  | Estados Unidos |
| Auckland | New Zealand   |

Pansinin na inilalarawan ng mga pangalan ng column na **Lungsod** at **Bansa** ang iniimbak na datos, at naglalaman ang bawat row ng impormasyon tungkol sa isang lungsod.

## Mga limitasyon ng paggamit ng iisang talahanayan

Malamang na pamilyar sa iyo ang talahanayan sa itaas. Magdagdag tayo ng iba pang datos sa ating lumalaking database — ang taunang dami ng ulan (sa milimetro). Tututukan natin ang mga taong 2018, 2019 at 2020. Kung idaragdag natin ito para sa Tokyo, maaaring ganito ang hitsura nito:

| Lungsod  | Bansa | Taon | Dami |
| ----- | ------- | ---- | ------ |
| Tokyo | Japan   | 2020 | 1690   |
| Tokyo | Japan   | 2019 | 1874   |
| Tokyo | Japan   | 2018 | 1445   |

Ano ang napapansin mo sa talahanayan natin? Maaaring napansin mong paulit-ulit nating inilalagay ang pangalan at bansa ng lungsod. Maaari itong kumonsumo ng malaking espasyo sa imbakan, at hindi naman kailangan ang pagkakaroon ng maraming kopya. Tutal, iisa lang ang pangalang kailangan natin para sa Tokyo.

Sige, subukan naman natin ang ibang paraan. Magdagdag tayo ng bagong column para sa bawat taon:

| Lungsod     | Bansa       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Japan         | 1445 | 1874 | 1690 |
| Atlanta  | Estados Unidos | 1779 | 1111 | 1683 |
| Auckland | New Zealand   | 1386 | 942  | 1176 |

Bagaman iniiwasan nito ang pag-uulit ng mga row, nagdudulot naman ito ng ilang hamon. Kakailanganin nating baguhin ang estruktura ng talahanayan tuwing may bagong taon. Bukod pa rito, habang dumarami ang datos natin, mas hihirap kunin at kalkulahin ang mga halaga kung mga column ang mga taon.

Kaya kailangan natin ng maraming talahanayan at ugnayan. Sa paghahati-hati ng datos, maiiwasan natin ang pagdodoble at magkakaroon tayo ng higit na kalayaan sa paggamit nito.

## Mga konsepto ng mga ugnayan

Balikan natin ang datos at pag-isipan kung paano natin ito paghahatiin. Alam nating gusto nating iimbak ang pangalan at bansa ng mga lungsod, kaya pinakamainam na ilagay ang mga ito sa iisang talahanayan.

| Lungsod     | Bansa       |
| -------- | ------------- |
| Tokyo    | Japan         |
| Atlanta  | Estados Unidos |
| Auckland | New Zealand   |

Pero bago tayo gumawa ng susunod na talahanayan, kailangan nating malaman kung paano tutukuyin ang bawat lungsod. Kailangan natin ng uri ng pantukoy, ID o (sa teknikal na pananalita ng database) pangunahing susi. Halaga ang pangunahing susi na ginagamit para tukuyin ang isang partikular na row sa talahanayan. Bagaman maaari itong ibatay sa mismong isang halaga (halimbawa, maaari nating gamitin ang pangalan ng lungsod), halos palagi itong dapat na numero o ibang pantukoy. Ayaw nating magbago ang ID dahil masisira nito ang ugnayan. Sa karamihan ng mga kaso, awtomatikong binubuong numero ang pangunahing susi o ID.

> ✅ Madalas paikliin ang primary key bilang PK

### mga lungsod

| city_id | Lungsod     | Bansa       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Japan         |
| 2       | Atlanta  | Estados Unidos |
| 3       | Auckland | New Zealand   |

> ✅ Sa mga talahanayang ito, bawat `city_id` ay pangunahing susi: dapat natatangi ito at hindi null. Hindi awtomatikong pangunahing susi ang index ng pandas DataFrame na ipakikilala sa susunod; pinapayagan ng pandas ang magkakaparehong label ng index maliban kung susuriin o paghihigpitan mo ang mga ito.

Ngayong nagawa na natin ang talahanayan ng mga lungsod, iimbak naman natin ang dami ng ulan. Sa halip na ulitin ang buong paglalarawan ng bawat lungsod, maaari nating tukuyin ang ID nito. Dito, binibigyan natin ang bawat tala ng ulan ng `rainfall_id` pangunahing susi. Maaari ring binubuo ng ilang column ang pangunahing susi: para sa isang taunang sukat sa bawat lungsod, `(city_id, year)` maaaring natatanging kombinasyon ang gamitin.

### ulan

| rainfall_id | city_id | Taon | Dami |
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

Pansinin ang **city_id** column sa bagong likhang **ulan** talahanayan. Naglalaman ang column na ito ng mga halagang tumutukoy sa mga ID sa **mga lungsod** talahanayan. Sa teknikal na pananalita ng relasyonal na datos, tinatawag itong **panlabas na susi**; pangunahing susi ito mula sa ibang talahanayan. Isipin na lamang ito bilang sanggunian o panturo. **city_id** Tumutukoy ang 1 sa Tokyo.

> [!NOTE] 
> Madalas paikliin ang foreign key bilang FK

## Pagkuha ng datos

Ngayong pinaghiwalay na natin ang datos sa dalawang talahanayan, maaaring iniisip mo kung paano natin ito kukunin. Kung gumagamit tayo ng relasyonal na database gaya ng MySQL, SQL Server o Oracle, maaari tayong gumamit ng wikang tinatawag na Structured Query Language o SQL. Ang SQL (na kung minsan ay binibigkas na “sequel”) ay karaniwang wikang ginagamit para kumuha at magbago ng datos sa relasyonal na database.

Para kumuha ng datos, gamitin ang utos na `SELECT`. Sa pinakapayak na antas, **select** ang mga column na gusto mong makita **mula sa** talahanayang kinaroroonan ng mga ito. Kung pangalan lang ng mga lungsod ang gusto mong ipakita, maaari mong gamitin ang sumusunod:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` dito mo ililista ang mga column, at `FROM` dito mo ililista ang mga talahanayan.

> [!NOTE] 
> Hindi sensitibo sa laki ng titik ang sintaks ng SQL, ibig sabihin, `select` at `SELECT` ay iisa ang kahulugan. Gayunpaman, maaaring sensitibo sa laki ng titik ang mga column at talahanayan depende sa uri ng database na ginagamit mo. Kaya pinakamainam na ituring na sensitibo sa laki ng titik ang lahat ng bagay sa programming. Karaniwang kaugalian sa pagsulat ng mga SQL query na gamiting malalaking titik ang lahat ng keyword.

Ipapakita ng query sa itaas ang lahat ng lungsod. Ipagpalagay nating mga lungsod lang sa New Zealand ang gusto nating ipakita. Kailangan natin ng paraan para mag-filter. Ang SQL keyword para rito ay `WHERE`, o “kung saan totoo ang isang bagay”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Mga layunin sa pagkatuto at mga kailangan muna

Gamit ang mga talahanayang ipinakilala sa itaas, pipili ka ng mga column, magfi-filter ng mga row at magsasama ng mga tala gamit ang mga susi. Hindi kailangan ng account o database server para sa babasahin. Para sa takdang-aralin, gamitin ang SQLite file na kasama sa pakete at isang lokal na SQLite client; ipinapaliwanag ng mga reference query ang inaasahang bilang at mga row na walang katugma.

## Pagsasama ng datos

Hanggang ngayon, kumukuha tayo ng datos mula sa iisang talahanayan. Ngayon naman, gusto nating pagsamahin ang datos mula sa **mga lungsod** at **ulan**. Ginagawa ito sa pamamagitan ng *pagsasama* sa mga ito. Sa diwa, gagawa ka ng dugtungan sa pagitan ng dalawang talahanayan at itutugma ang mga halaga mula sa isang column ng bawat talahanayan.

Sa halimbawa natin, itutugma natin ang **city_id** column sa **ulan** sa **city_id** column sa **mga lungsod**. Itutugma nito ang halaga ng ulan sa katumbas nitong lungsod. Ang uri ng pagsasamang gagawin natin ay tinatawag na *panloob na* pagsasama, na nangangahulugang hindi ipapakita ang anumang row na walang katugma sa kabilang talahanayan. Sa kaso natin, may tala ng ulan para sa bawat lungsod, kaya ipapakita ang lahat.

Kunin natin ang dami ng ulan noong 2019 para sa lahat ng lungsod.

Gagawin natin ito nang sunod-sunod. Ang unang hakbang ay pagsamahin ang datos sa pamamagitan ng pagtukoy sa mga column na pagdurugtungin — **city_id** gaya ng itinampok kanina.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Itinampok natin ang dalawang column na gusto natin, pati ang katotohanang gusto nating pagsamahin ang mga talahanayan gamit ang **city_id**. Ngayon, maaari na nating idagdag ang `WHERE` pahayag para salain at makuha lamang ang taong 2019.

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

## Buod

Nakabatay ang mga relasyonal na database sa paghahati ng impormasyon sa maraming talahanayan, na muling pinagsasama para maipakita at masuri. Nagbibigay ito ng malaking kalayaan sa pagkalkula at iba pang paraan ng pagbabago sa datos. Natutuhan mo na ang mga pangunahing konsepto ng relasyonal na database at kung paano pagsamahin ang dalawang talahanayan.

## 🚀 Hamon

Maraming relasyonal na database ang makikita sa internet. Maaari mong tuklasin ang datos gamit ang mga kasanayang natutuhan mo sa itaas.

## [Pagsusulit pagkatapos ng aralin](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Pagbabalik-aral at Sariling Pag-aaral

May ilang mapagkukunan sa [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) para ipagpatuloy mo ang pagtuklas sa SQL at mga konsepto ng relasyonal na database

- [Ilarawan ang mga konsepto ng relasyonal na datos](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Magsimulang mag-query gamit ang Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Bersyon ng SQL ang Transact-SQL)
- [Nilalaman tungkol sa SQL sa Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Takdang-aralin

[Pagpapakita ng datos ng paliparan](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->