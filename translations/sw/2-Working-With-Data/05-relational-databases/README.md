# Kufanya kazi na data: Hifadhidata za uhusiano

|![ Mchoro wa muhtasari umechorwa na [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sw/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Kufanya kazi na data: Hifadhidata za uhusiano - _Mchoro wa muhtasari umechorwa na [@nitya](https://twitter.com/nitya)_ |

Huenda uliwahi kutumia lahajedwali kuhifadhi taarifa. Ulikuwa na seti ya safu mlalo na safu wima, ambapo safu mlalo zilikuwa na taarifa (au data), na safu wima zilieleza taarifa hizo (wakati mwingine huitwa metadata). Hifadhidata ya uhusiano hujengwa juu ya kanuni hii ya msingi ya safu wima na safu mlalo katika majedwali, na kukuruhusu kusambaza taarifa katika majedwali mengi. Hii hukuwezesha kufanya kazi na data changamano zaidi, kuepuka kurudia data, na kuchunguza data kwa njia mbalimbali. Hebu tuchunguze dhana za hifadhidata ya uhusiano.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Yote huanza na majedwali

Kiini cha hifadhidata ya uhusiano ni majedwali. Kama ilivyo kwa lahajedwali, jedwali ni mkusanyiko wa safu wima na safu mlalo. Safu mlalo huwa na data au taarifa tunayotaka kufanyia kazi, kama vile jina la jiji au kiasi cha mvua. Safu wima hueleza data inayohifadhiwa.

Tuanze uchunguzi wetu kwa kuunda jedwali la kuhifadhi taarifa kuhusu miji. Tunaweza kuanza na majina yake na nchi. Unaweza kuhifadhi data hii katika jedwali kama ifuatavyo:

| Jiji     | Nchi       |
| -------- | ------------- |
| Tokyo    | Japani         |
| Atlanta  | Marekani |
| Auckland | New Zealand   |

Angalia kwamba majina ya safu wima **Jiji** na **Nchi** yanaeleza data inayohifadhiwa, na kila safu mlalo ina taarifa kuhusu jiji moja.

## Mapungufu ya kutumia jedwali moja

Huenda jedwali lililo hapo juu likafahamika kwako. Tuanze kuongeza data nyingine kwenye hifadhidata yetu inayokua — kiasi cha mvua kwa mwaka (kwa milimita). Tutazingatia miaka ya 2018, 2019 na 2020. Tukiongeza data hiyo ya Tokyo, inaweza kuonekana hivi:

| Jiji  | Nchi | Mwaka | Kiasi |
| ----- | ------- | ---- | ------ |
| Tokyo | Japani   | 2020 | 1690   |
| Tokyo | Japani   | 2019 | 1874   |
| Tokyo | Japani   | 2018 | 1445   |

Unaona nini kwenye jedwali letu? Huenda umeona kwamba tunarudia jina na nchi ya jiji tena na tena. Hilo linaweza kuchukua nafasi nyingi ya kuhifadhi, na kwa kiasi kikubwa si lazima kuwa na nakala nyingi. Kwani, Tokyo ina jina moja tu tunalolihitaji.

Sawa, tujaribu jambo jingine. Tuongeze safu wima mpya kwa kila mwaka:

| Jiji     | Nchi       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Japani         | 1445 | 1874 | 1690 |
| Atlanta  | Marekani | 1779 | 1111 | 1683 |
| Auckland | New Zealand   | 1386 | 942  | 1176 |

Ingawa hii huepusha kurudia safu mlalo, huleta changamoto nyingine kadhaa. Tutahitaji kubadilisha muundo wa jedwali kila mwaka mpya unapoongezwa. Zaidi ya hayo, data yetu inapokua, kuhifadhi miaka kama safu wima kutafanya iwe vigumu zaidi kupata na kukokotoa thamani.

Ndiyo maana tunahitaji majedwali mengi na mahusiano. Kwa kugawa data yetu, tunaweza kuepuka kurudia data na kuwa na unyumbufu zaidi katika namna tunavyofanya kazi nayo.

## Dhana za mahusiano

Turudi kwenye data yetu na tuamue jinsi tunavyotaka kuigawa. Tunajua tunataka kuhifadhi jina na nchi za miji yetu, kwa hiyo huenda njia bora ni kutumia jedwali moja.

| Jiji     | Nchi       |
| -------- | ------------- |
| Tokyo    | Japani         |
| Atlanta  | Marekani |
| Auckland | New Zealand   |

Lakini kabla ya kuunda jedwali linalofuata, tunahitaji kufikiria jinsi ya kurejelea kila jiji. Tunahitaji aina fulani ya kitambulisho, ID au (kwa istilahi za kiufundi za hifadhidata) ufunguo msingi. Ufunguo msingi ni thamani inayotumiwa kutambua safu mlalo moja mahususi katika jedwali. Ingawa unaweza kutegemea thamani yenyewe (kwa mfano, tunaweza kutumia jina la jiji), karibu kila mara unapaswa kuwa nambari au kitambulisho kingine. Hatutaki kitambulisho (ID) kibadilike kamwe, kwa sababu hilo lingevunja uhusiano. Mara nyingi utaona kwamba ufunguo msingi au ID ni nambari inayozalishwa kiotomatiki.

> ✅ Ufunguo msingi mara nyingi hufupishwa kama PK

### cities

| city_id | Jiji     | Nchi       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Japani         |
| 2       | Atlanta  | Marekani |
| 3       | Auckland | New Zealand   |

> ✅ Katika majedwali haya, kila `city_id` ni ufunguo msingi: lazima uwe wa kipekee na usiwe na thamani tupu. Faharasa ya DataFrame ya pandas, itakayoelezwa baadaye, si ufunguo msingi kiotomatiki; pandas huruhusu lebo za faharasa zinazojirudia isipokuwa uzikague au uzizuie.

Baada ya kuunda jedwali la miji, tuhifadhi data ya mvua. Badala ya kurudia maelezo yote ya kila jiji, tunaweza kurejelea ID yake. Hapa tunatoa kila rekodi ya mvua `rainfall_id` ufunguo msingi. Ufunguo msingi unaweza pia kuwa na safu wima kadhaa: kwa kipimo kimoja cha kila mwaka kwa kila jiji, `(city_id, year)` huenda ikawa mchanganyiko wa kipekee.

### rainfall

| rainfall_id | city_id | Mwaka | Kiasi |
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

Angalia **city_id** safu wima ya **rainfall** jedwali jipya. Safu wima hii ina thamani zinazorejelea ID zilizo kwenye jedwali la **cities** . Katika istilahi za kiufundi za data za uhusiano, hii huitwa **ufunguo wa kigeni**; ni ufunguo msingi kutoka jedwali jingine. Unaweza kuufikiria tu kama rejeleo au kielekezi. **city_id** 1 inarejelea Tokyo.

> [!NOTE] 
> Ufunguo wa kigeni mara nyingi hufupishwa kama FK

## Kupata data

Kwa kuwa data yetu imegawanywa katika majedwali mawili, huenda unajiuliza jinsi ya kuipata. Tukitumia hifadhidata ya uhusiano kama MySQL, SQL Server au Oracle, tunaweza kutumia lugha inayoitwa Structured Query Language au SQL. SQL (wakati mwingine hutamkwa kama “sequel”) ni lugha sanifu inayotumiwa kupata na kurekebisha data katika hifadhidata ya uhusiano.

Ili kupata data, tumia amri `SELECT`. Kimsingi, wewe **select** safu wima unazotaka kuona **from** jedwali ilimohifadhiwa. Ikiwa ungetaka kuonyesha majina ya miji pekee, unaweza kutumia yafuatayo:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` ndipo unapoorodhesha safu wima, na `FROM` ndipo unapoorodhesha majedwali.

> [!NOTE] 
> Sintaksia ya SQL haizingatii herufi kubwa na ndogo; maana yake ni kwamba `select` na `SELECT` vina maana sawa. Hata hivyo, kutegemea aina ya hifadhidata unayotumia, majina ya safu wima na majedwali yanaweza kuzingatia herufi kubwa na ndogo. Kwa hiyo, ni desturi nzuri kuchukulia kila kitu katika upangaji programu kana kwamba herufi kubwa na ndogo ni tofauti. Unapoandika hoja za SQL, desturi ya kawaida ni kuandika maneno muhimu yote kwa herufi kubwa.

Hoja iliyo hapo juu itaonyesha miji yote. Tuseme tulitaka kuonyesha miji ya New Zealand pekee. Tunahitaji aina fulani ya kichujio. Neno muhimu la SQL kwa hili ni `WHERE`, au “ambapo sharti fulani ni kweli”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Malengo ya kujifunza na mahitaji ya awali

Kwa kutumia majedwali yaliyo hapo juu, utateua safu wima, kuchuja safu mlalo na kuunganisha rekodi kwa kutumia funguo. Usomaji huu hauhitaji akaunti wala seva ya hifadhidata. Kwa kazi hiyo, tumia faili ya SQLite iliyojumuishwa na programu ya SQLite ya ndani; hoja za marejeo zinaeleza hesabu zinazotarajiwa na safu mlalo zisizolingana.

## Kuunganisha data

Hadi sasa tumekuwa tukipata data kutoka jedwali moja. Sasa tunataka kuleta pamoja data kutoka **cities** na **rainfall**. Hili hufanywa kwa *kuviunganisha* pamoja. Kwa hakika utaunda kiungo kati ya majedwali hayo mawili na kulinganisha thamani za safu wima moja katika kila jedwali.

Katika mfano wetu, tutalinganisha safu wima ya **city_id** iliyo katika **rainfall** na safu wima ya **city_id** iliyo katika **cities**. Hii itaunganisha thamani ya mvua na jiji lake husika. Aina ya uunganishaji tutakaotumia huitwa *wa ndani* , ikimaanisha kwamba safu mlalo zozote zisizolingana na kitu chochote katika jedwali jingine hazitaonyeshwa. Katika mfano wetu kila jiji lina data ya mvua, kwa hiyo data yote itaonyeshwa.

Tupate data ya mvua ya mwaka 2019 kwa miji yetu yote.

Tutafanya hili kwa hatua. Hatua ya kwanza ni kuunganisha data kwa kubainisha safu wima za kiungo — **city_id** kama ilivyoangaziwa awali.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Tumeangazia safu wima mbili tunazotaka, pamoja na ukweli kwamba tunataka kuunganisha majedwali kwa kutumia **city_id**. Sasa tunaweza kuongeza kauli ya `WHERE` ili kuchuja na kupata data ya mwaka 2019 pekee.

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

## Muhtasari

Hifadhidata za uhusiano hugawanya taarifa katika majedwali mengi, ambayo baadaye huunganishwa tena kwa ajili ya kuonyesha na kuchanganua data. Hii hutoa unyumbufu mkubwa wa kufanya hesabu na kubadilisha data kwa njia nyingine. Umejifunza dhana kuu za hifadhidata ya uhusiano na jinsi ya kuunganisha majedwali mawili.

## 🚀 Changamoto

Kuna hifadhidata nyingi za uhusiano zinazopatikana kwenye intaneti. Unaweza kuchunguza data kwa kutumia ujuzi uliojifunza hapo juu.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Mapitio na kujisomea

Kuna nyenzo kadhaa zinazopatikana kwenye [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) ili uendelee kuchunguza SQL na dhana za hifadhidata za uhusiano

- [Eleza dhana za data za uhusiano](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Anza kuuliza maswali kwa Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL ni toleo la SQL)
- [Maudhui ya SQL kwenye Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Kazi

[Kuonyesha data ya viwanja vya ndege](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->