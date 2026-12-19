# Tuklasin ang isang dataset ng Planetary Computer

## Mga Tagubilin

Gamitin ang pampublikong [Catalog](https://planetarycomputer.microsoft.com/catalog) at
[Explorer](https://planetarycomputer.microsoft.com/explore) upang suriin ang isang
maliit at maaaring uliting halimbawa ng pagpapanatili. Hindi kailangan ng Azure subscription, aplikasyon
para sa account o managed Hub para sa pangunahing aktibidad na ito.

1. Basahin ang [gabay sa Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   at ang paglalarawan, lisensya, mga provider, yunit at resolusyon ng isang koleksiyon.
2. Piliin ang [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   o isa pang dokumentadong koleksiyon. Para sa isang limitadong halimbawa, gamitin ang
   lugar ng Seattle (longhitud -122.4 hanggang -122.2; latitud 47.5 hanggang 47.7) at Hulyo 2023.
3. I-render ang isang scene bago palawakin ang query. Itala ang ID ng koleksiyon/item,
   bounding box, mga petsa, napiling band/iskala ng kulay at petsa ng pag-access. Huwag
   i-download ang buong koleksiyon.
4. Magsama ng screenshot at tekstong paglalarawan ng parehong nakikitang ebidensya.
   Ihiwalay ang iyong mga obserbasyon sa mga hypothesis na nangangailangan ng dagdag na datos.

### Alternatibong pampublikong metadata

Ang sumusunod na halimbawa sa Python gamit ang standard library ay bumabasa ng hindi hihigit sa isang pahinang may isang
item. Kailangan nito ng internet, ngunit hindi ng pag-sign in o bayad na compute. Hindi nito dina-download ang
mga satellite raster o pinatutunayang na-render ng Explorer ang mga ito.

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

Ang query na ito ay nagbalik ng `LC08_L2SP_046027_20230731_02_T1` noong 11 Disyembre 2026 na
pagsusuri. Maaaring magbago ang pagkakasunod-sunod o nilalaman ng Catalog; itala ang aktuwal na item na
natanggap mo sa halip na piliting gamitin ang ID na iyon. Maaaring lumampas ang footprint ng isang scene sa
hiniling na bounding box. Inilalarawan ng metadata ang isang obserbasyon, hindi isang pangkapaligirang
konklusyon.

Buksan ang ibinalik na HTTPS preview link upang makita ang isang scene na iyon nang hindi dina-download
ang mga raster band nito sa buong resolusyon. Ang 1.24 MB PNG ng halimbawa ay nakuha at
biswal na sinuri noong pagsusuri: nagpapakita ito ng tubig, mga maunlad na lugar, mga halaman,
bundok at kalat-kalat na maliliwanag na ulap/niyebe. Hindi pinatutunayan ng mga obserbasyong iyon ang
pagbabago sa paggamit ng lupa o isang kalakaran sa klima. Itala ang napiling pula/berde/asul na mga band at
mga setting ng kulay sa ibinalik na link; hiwalay pa ring kailangang suriin ang pagtanggap ng interactive na
Explorer.

### Alternatibo kapag offline

Kung hindi available ang serbisyo, browser o network, gamitin ang kasamang historikal na
ilustrasyon ng Explorer. Lagyan ito ng label na **historikal na ilustrasyon, hindi bagong query**.
Ilarawan lamang ang nakikita; markahan bilang hindi alam ang hindi kilalang koleksiyon/petsa/mga detalye ng band bilang
hindi alam at ipaliwanag kung ano ang kakailanganin mong beripikahin. Maaari mong sagutin ang parehong limang
tanong, ngunit hindi ka dapat mag-angkin ng bagong pangkapaligirang pagsukat o kasalukuyang pagpapatunay ng UI
.

![Historikal na interface ng Planetary Computer Explorer na ginamit para sa offline na pagsusuri](../../../../translated_images/tl/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Iyong gawain

Sagutin ang lahat ng limang tanong:

1. Anong mga katangian, yunit at saklaw sa espasyo/panahon ang mayroon ang dataset?
2. Anong mga obserbasyon ang sinusuportahan ng visualization, at ano ang nananatiling hypothesis?
3. Paano makatutulong ang mga obserbasyong iyon sa isang tanong tungkol sa pagpapanatili?
4. Anong mga limitasyon ang dulot ng resolusyon, mga ulap, sampling, saklaw ng petsa o rendering?
5. Anong alternatibong visualization ang makatutulong, at anong karagdagang datos ang kakailanganin nito?

## Opsyonal na pagpapalawig

Gamitin ang dokumentadong sample notebook ng koleksiyon sa **iyong lokal na makina** upang
suriin ang isang maliit na subset at gawin ang alternatibong visualization. Basahin muna ang mga
kinakailangan nito para sa dependency, laki ng download at lisensya. Maaaring mawalan ng bisa ang mga signed asset URL;
gamitin ang dokumentadong signing workflow ng Planetary Computer sa halip na
maglathala ng mga token. Hindi kailangan ang cloud processing at hindi ito pinahihintulutan ng
takdang-araling ito.

## Rubric

| Huwaran | Sapat | Nangangailangan ng Pagpapabuti |
| --- | --- | --- |
| Nasasagot ang lahat ng limang tanong; naitatala ang mga pagpili sa query/render na maaaring ulitin o malinaw na nalalagyan ng label ang alternatibo kapag offline; nababanggit ang lisensya/provider; naihihiwalay ang mga obserbasyon, kawalan ng katiyakan at mga hypothesis tungkol sa pagpapanatili; nagbibigay ng tekstong alternatibo. | Nasasagot ang lahat ng limang tanong na may pinagmulan at ilang limitasyon, ngunit nangangailangan ng detalye ang kakayahang ulitin o ang interpretasyon. | May mga tanong o pagkilala sa pinagmulan na hindi naisama, itinatanghal ang historikal na larawan bilang bagong ebidensya, o gumagawa ng mga konklusyong hindi sinusuportahan ng visualization. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->