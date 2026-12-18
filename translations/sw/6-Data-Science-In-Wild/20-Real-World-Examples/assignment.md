# Gundua seti ya data ya Planetary Computer

## Maelekezo

Tumia [Katalogi ya umma](https://planetarycomputer.microsoft.com/catalog) na
[Explorer](https://planetarycomputer.microsoft.com/explore) kuchunguza mfano mmoja mdogo na unaoweza kurudiwa wa uendelevu.
Hakuna usajili wa Azure, akaunti, programu
au Hub inayosimamiwa inayohitajika kwa shughuli hii kuu.

1. Soma [mwongozo wa Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   na maelezo ya mkusanyiko, leseni, watoa huduma, vipimo na mwonekano wake wa anga.
2. Chagua [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   au mkusanyiko mwingine ulioandikwa. Kwa mfano wenye eneo maalum, tumia eneo la Seattle
   eneo (longitudo -122.4 hadi -122.2; latitudo 47.5 hadi 47.7) na Julai 2023.
3. Onyesha tukio moja kabla ya kupanua hoja. Rekodi mkusanyiko wa/kitambulisho cha kipengee,
   kisanduku cha mipaka, tarehe na bendi zilizochaguliwa/kipimo cha rangi na tarehe ya ufikiaji. Usifanye
   upakuaji wa mkusanyiko mzima.
4. Jumuisha picha ya skrini na maelezo ya maandishi ya ushahidi uleule unaoonekana.
   Tenganisha unavyoona na dhana zinazohitaji data zaidi.

### Mbadala wa metadata ya umma

Mfano ufuatao wa Python wa maktaba ya kawaida husoma ukurasa mmoja pekee wenye
kipengee kimoja. Unahitaji intaneti, lakini hauhitaji kuingia katika akaunti wala kompyuta ya kulipia. Hupakui
rasta za satelaiti wala kuthibitisha kwamba Explorer ilizionyesha.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

Hoja hii ilirudisha `LC08_L2SP_046027_20230731_02_T1` wakati wa ukaguzi wa tarehe 11 Desemba 2026
Mpangilio au maudhui ya Katalogi yanaweza kubadilika; rekodi kipengee halisi unachopokea
badala ya kulazimisha kitambulisho hicho. Eneo la tukio linaweza kuenea nje ya
kisanduku cha mipaka kilichoombwa. Metadata hufafanua uchunguzi, si hitimisho
kuhusu mazingira.

Fungua kiungo cha onyesho la kuchungulia cha HTTPS kilichorejeshwa ili kuona tukio hilo bila kupakua
bendi zake za rasta zenye mwonekano kamili. PNG ya mfano yenye MB 1.24 ilipatikana na
kukaguliwa kwa macho wakati wa ukaguzi: inaonyesha maji, maeneo yaliyoendelezwa, mimea,
milima na mawingu meupe yaliyotawanyika/theluji. Mambo hayo yaliyoonekana hayathibitishi
mabadiliko ya matumizi ya ardhi wala mwenendo wa tabianchi. Rekodi bendi nyekundu/kijani/bluu zilizochaguliwa na
mipangilio ya rangi katika kiungo kilichorejeshwa; uthibitishaji wa Explorer shirikishi ni
ukaguzi tofauti.

### Mbadala wa kufanya kazi bila intaneti

Ikiwa huduma, kivinjari au mtandao haupatikani, tumia kielelezo hiki cha kihistoria cha
Explorer. Kiweke lebo ya **kielelezo cha kihistoria, si hoja mpya**.
Eleza tu kile kinachoonekana; weka alama kwamba mkusanyiko,/tarehe/na maelezo ya bendi havijulikani
na ueleze unachohitaji kuthibitisha. Unaweza kujibu maswali yale yale matano,
lakini usidai kuwa umepata kipimo kipya cha mazingira au kuthibitisha kiolesura cha sasa
.

![Kiolesura cha kihistoria cha Planetary Computer Explorer kilichotumika kwa uchanganuzi bila intaneti](../../../../translated_images/sw/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Kazi yako

Jibu maswali yote matano:

1. Seti ya data ina vipengele na vipimo gani, na inahusu eneo na/kipindi gani?
2. Ni uchunguzi gani unaoungwa mkono na taswira, na ni nini kinachosalia kuwa dhana?
3. Uchunguzi huo unawezaje kusaidia kujibu swali la uendelevu?
4. Ni vikwazo gani vinavyotokana na mwonekano, mawingu, uchukuaji sampuli, kipindi cha tarehe au uwasilishaji?
5. Ni taswira gani mbadala ambayo ingesaidia, na ingehitaji data gani ya ziada?

## Ziada ya hiari

Tumia daftari la mfano lililoandikwa la mkusanyiko kwenye **kompyuta yako ya eneo lako** ili
kuchunguza sehemu ndogo na kuunda taswira mbadala. Soma kwanza mahitaji yake ya
vitegemezi, ukubwa wa upakuaji na leseni. URL za vipengee zilizotiwa sahihi
zinaweza kuisha muda wake; tumia mtiririko wa kazi wa kutia sahihi wa Planetary Computer ulioandikwa badala ya
kuchapisha tokeni. Uchakataji wa wingu hauhitajiki na haujaidhinishwa na
kazi hii.

## Vigezo vya tathmini

| Bora zaidi | Inatosha | Inahitaji kuboreshwa |
| --- | --- | --- |
| Hujibu maswali yote matano; hurekodi hoja inayoweza kurudiwa/na chaguo za uwasilishaji au huweka wazi kuwa ametumia mbadala wa bila intaneti; hunukuu leseni/na mtoa huduma; hutofautisha uchunguzi, kutokuwa na uhakika na dhana za uendelevu; hutoa mbadala wa maandishi. | Hujibu maswali yote matano kwa chanzo na baadhi ya vikwazo, lakini maelezo kuhusu kurudiwa au tafsiri yanahitaji kufafanuliwa zaidi. | Huacha maswali au maelezo ya chanzo, huwasilisha picha ya kihistoria kana kwamba ni ushahidi mpya, au hutoa hitimisho lisiloungwa mkono na taswira. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->