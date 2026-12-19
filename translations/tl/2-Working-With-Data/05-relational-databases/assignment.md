# Pagpapakita ng datos ng paliparan

Binigyan ka ng isang [database](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) na binuo gamit ang [SQLite](https://sqlite.org/index.html) na naglalaman ng impormasyon tungkol sa mga paliparan. Ipinapakita sa ibaba ang schema. Gagamitin mo ang [SQLite extension](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) sa [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) upang magpakita ng impormasyon tungkol sa mga paliparan sa iba't ibang lungsod.

## Mga tagubilin

Para makapagsimula sa takdang-aralin, kailangan mong magsagawa ng ilang hakbang. Kakailanganin mong mag-install ng ilang tool at i-download ang sample na database.

### I-set up ang iyong system

Maaari mong gamitin ang Visual Studio Code at ang SQLite extension para makipag-ugnayan sa database.

1. Pumunta sa [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) at sundin ang mga tagubilin para i-install ang Visual Studio Code
1. I-install ang [SQLite extension](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) extension ayon sa mga tagubilin sa pahina nito sa Marketplace

### I-download at buksan ang database

Susunod, ida-download at bubuksan mo ang database.

1. I-download ang [file ng database mula sa GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) at i-save ito sa isang direktoryo
1. Buksan ang Visual Studio Code
1. Buksan ang database sa SQLite extension sa pamamagitan ng pagpili sa **Ctl-Shift-P** (o **Cmd-Shift-P** sa Mac) at pag-type ng `SQLite: Open database`
1. Piliin ang **Choose database from file** at buksan ang file na **airports.db** na dati mong na-download
1. Pagkabukas ng database (wala kang makikitang pagbabago sa screen), gumawa ng bagong query window sa pamamagitan ng pagpili sa **Ctl-Shift-P** (o **Cmd-Shift-P** sa Mac) at pag-type ng `SQLite: New query`

Kapag nakabukas na, magagamit ang bagong query window para magpatakbo ng mga SQL statement sa database. Maaari mong gamitin ang command na **Ctl-Shift-Q** (o **Cmd-Shift-Q** sa Mac) para magpatakbo ng mga query sa database.

> [!NOTE] 
> Para sa higit pang impormasyon tungkol sa SQLite extension, maaari mong konsultahin ang [dokumentasyon](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Schema ng database

Ang schema ng database ay ang disenyo at estruktura ng mga talahanayan nito. May dalawang talahanayan ang database na **airports** ; ang isa ay naglalaman ng listahan ng mga lungsod sa United Kingdom at Ireland, at ang `cities`, na naglalaman ng listahan ng lahat ng paliparan. Dahil maaaring may higit sa isang paliparan ang ilang lungsod, gumawa ng dalawang talahanayan para itago ang impormasyon. Sa pagsasanay na ito, gagamit ka ng mga join para magpakita ng impormasyon tungkol sa iba't ibang lungsod. `airports`, na naglalaman ng listahan ng lahat ng paliparan. Dahil maaaring may higit sa isang paliparan ang ilang lungsod, gumawa ng dalawang talahanayan para itago ang impormasyon. Sa pagsasanay na ito, gagamit ka ng mga join para magpakita ng impormasyon tungkol sa iba't ibang lungsod.

| Mga lungsod           |
| ---------------- |
| id (PK, integer) |
| city (text)      |
| country (text)   |

| Mga paliparan                         |
| -------------------------------- |
| id (PK, integer)                 |
| name (text)                      |
| code (text)                      |
| city_id (FK sa id sa **Cities**) |

## Takdang-aralin

Gumawa ng mga query na magbabalik ng sumusunod na impormasyon:

1. lahat ng pangalan ng lungsod sa talahanayang `Cities` talahanayan
1. lahat ng lungsod sa Ireland sa talahanayang `Cities` talahanayan
1. lahat ng pangalan ng paliparan, kasama ang lungsod at bansa nito
1. lahat ng paliparan sa London, United Kingdom

## Pamantayan sa pagmamarka

| Napakahusay | Katamtaman | Nangangailangan ng pagpapabuti |
| --------- | -------- | ----------------- |
| Nagbabalik ang apat na naipapatupad at read-only na query ng mga hiniling na column at tamang row; ipinapaliwanag ang mga paliparang walang katugma | Gumagana ang hindi bababa sa tatlong query, pero kailangang linawin ang mga join o ang interpretasyon | Mas kaunti sa tatlong query ang tama, o may join na walang katugmang key |

## Mga reference query at pagsusuri

Kasama na sa repository ang `airports.db`; hindi na kailangang mag-download matapos itong i-clone. Maaaring mag-query rito nang lokal gamit ang editor na sumusuporta sa SQLite o ang karaniwang library ng Python na `sqlite3` . Huwag baguhin ang database para tumugma ang mga bilang.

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

Para sa kasamang bersyon, asahan ang **170**, **16**, **180** at **6** row, ayon sa pagkakasunod-sunod. May 181 paliparan, pero walang katugmang lungsod ang isa sa mga ito; hindi ito isinasama ng inner join. Hanapin ito gamit ang `LEFT JOIN` at `WHERE cities.id IS NULL`. Maaari ring dumami ang bilang ng mga row dahil sa join kapag hindi natatangi ang mga key, kaya laging suriin ang mga key sa halip na ipagpalagay na magkapareho ang laki ng mga talahanayan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->