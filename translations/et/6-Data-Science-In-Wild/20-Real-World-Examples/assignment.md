# Uuri andmestikku Planetary Computeris

## Juhised

Kasuta avalikku [kataloogi](https://planetarycomputer.microsoft.com/catalog) ja
[Explorerit](https://planetarycomputer.microsoft.com/explore) et uurida üht
väikest korratavat jätkusuutlikkuse näidet. Selle põhitegevuse jaoks pole vaja Azure’i tellimust, kontot,
rakendust ega hallatavat Hubi.

1. Loe [Exploreri juhendit](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   ning kogumiku kirjeldust, litsentsi, pakkujaid, ühikuid ja ruumilist lahutust.
2. Vali [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   või mõni muu dokumenteeritud kogumik. Piiritletud näite jaoks kasuta Seattle’i
   piirkonda (pikkuskraadid -122.4 kuni -122.2; laiuskraadid 47.5 kuni 47.7) ning 2023. aasta juulit.
3. Renderda enne päringu laiendamist üks stseen. Märgi üles kogumiku/üksuse ID,
   piirdekast, kuupäevad, valitud ribad,/värviskaala ja kasutuskuupäev. Ära
   laadi alla tervet kogumikku.
4. Lisa ekraanipilt ja sama nähtava tõendusmaterjali tekstiline kirjeldus.
   Erista oma tähelepanekuid hüpoteesidest, mille kontrollimiseks on vaja rohkem andmeid.

### Avalike metaandmete alternatiiv

Järgnev Pythoni standardteegi näide loeb kõige rohkem ühe lehe ühe
üksusega. Selleks on vaja internetiühendust, kuid mitte sisselogimist ega tasulist arvutusvõimsust. See ei laadi alla
satelliidipilte ega tõenda, et Explorer need renderdas.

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

See päring tagastas `LC08_L2SP_046027_20230731_02_T1` 11. detsembril 2026 toimunud
ülevaatuse käigus. Kataloogi järjestus või sisu võib muutuda; märgi üles tegelikult saadud üksus, mida
saad, selle ID-d peale surumata. Stseeni jalajälg võib ulatuda kaugemale kui
taotletud piirdekast. Metaandmed kirjeldavad vaatlust, mitte keskkonnaalast
järeldust.

Ava tagastatud HTTPS-i eelvaatelink, et vaadata seda üht stseeni ilma täiseraldusvõimega rasterribasid alla laadimata.
Näite 1,24 MB PNG-fail laaditi ülevaatuse ajal alla ja
vaadati visuaalselt üle: sellel on näha vett, hoonestatud alasid, taimestikku,
mägesid ja üksikuid eredaid pilvi/ning lund. Need tähelepanekud ei tõenda
maakasutuse muutust ega kliimatrendi. Märgi üles valitud punane,/roheline,/sinine riba ja
värviseaded tagastatud lingis; interaktiivse Exploreri toimivuse kontroll on
eraldi.

### Võrguühenduseta alternatiiv

Kui teenus, brauser või võrk pole saadaval, kasuta seda komplektis olevat ajaloolist
Exploreri illustratsiooni. Märgista see kui **ajalooline illustratsioon, mitte värske päring.**.
Kirjelda ainult nähtavat; märgi kogumik/ja kuupäev/ning ribade üksikasjad
teadmata olevaks ja selgita, mida peaksid kontrollima. Saad vastata samale viiele
küsimusele, kuid ei tohi väita, et tegu on uue keskkonnamõõtmise või praeguse kasutajaliidese
valideerimisega.

![Võrguühenduseta kriitika jaoks kasutatud ajalooline Planetary Computer Exploreri liides](../../../../translated_images/et/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Ülesanne

Vasta kõigile viiele küsimusele:

1. Millised tunnused, ühikud ning ruumiline/ja ajaline katvus on andmestikul?
2. Milliseid tähelepanekuid visualiseering toetab ja mis jääb hüpoteesiks?
3. Kuidas võiksid need tähelepanekud aidata jätkusuutlikkuse küsimuse uurimisel?
4. Millised piirangud tulenevad eraldusvõimest, pilvedest, valimist, ajavahemikust või renderdusest?
5. Milline alternatiivne visualiseering oleks abiks ja milliseid lisaandmeid see vajaks?

## Valikuline jätkuülesanne

Kasuta kogumiku dokumenteeritud näidismärkmikku **oma kohalikus arvutis** et
uurida väikest alamhulka ja luua alternatiivne visualiseering. Loe esmalt selle
sõltuvus-, allalaadimismahu- ja litsentsinõudeid. Allkirjastatud varade URL-id
võivad aeguda; kasuta dokumenteeritud Planetary Computeri allkirjastamise töövoogu, mitte
ära avalda tokeneid. Pilvetöötlus pole vajalik ega ole selle
ülesandega lubatud.

## Hindamisrubriik

| Suurepärane | Piisav | Vajab parandamist |
| --- | --- | --- |
| Vastab kõigile viiele küsimusele; märgib üles korratava päringu/renderduse valikud või märgistab selgelt võrguühenduseta alternatiivi; viitab litsentsile,/pakkujale; eristab tähelepanekuid, ebakindlust ja jätkusuutlikkuse hüpoteese; esitab tekstilise alternatiivi. | Vastab kõigile viiele küsimusele, toob allika ja nimetab mõningaid piiranguid, kuid korratavuse või tõlgenduse kohta on vaja rohkem üksikasju. | Jätab küsimusi või allika omistamist märkimata, esitab ajaloolise pildi värske tõendusena või teeb visualiseeringuga põhjendamata järeldusi. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->