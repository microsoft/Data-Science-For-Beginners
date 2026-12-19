# Explore wan planetary computer dataset

## Instructions

Use di public [Catalog](https://planetarycomputer.microsoft.com/catalog) and
[Explorer](https://planetarycomputer.microsoft.com/explore) make una check one
small, wey person fit repeat, sustainability example. No Azure subscription, account
application or managed Hub no dey needed for dis main activity.

1. Read di [Explorer guide](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   and di description, license, providers, units and resolution for one collection.
2. Choose [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   or another collection wey dem document. For one example wey get clear boundary, use Seattle
   area (longitude -122.4 to -122.2; latitude 47.5 to 47.7) and July 2023.
3. Render one scene before you expand the query. Record di collection/item ID,
   bounding box, dates, bands wey you select/color scale and date wey you access am. No
   download one whole collection.
4. Add screenshot and text description of the same evidence wey dey visible.
   Separate wetin you observe from hypotheses wey need more data.

### Another option wey you fit use for public metadata

Dis standard-library Python example dey read no more than one page wit one
item. E need internet, but e no need sign-in or paid compute. E no download
satellite rasters or prove say Explorer render dem.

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

Dis query return `LC08_L2SP_046027_20230731_02_T1` during 11 December 2026
review. Order or contents for catalog fit change; write down the actual item wey you
receive instead of forcing that ID. Footprint of one scene fit extend pass the
bounding box wey dem request. Metadata dey describe wetin dem observe, no be environmental
conclusion.

Open di HTTPS preview link wey dem return to see dat one scene without downloading
im full-resolution raster bands. Dem retrieve di example 1.24 MB PNG and
inspect am visually during review: e show water, developed areas, vegetation,
mountains and bright clouds wey scatter/snow. Wetin dem observe no prove
say land-use change or climate trend don happen. Record di selected red/green/blue bands and
color settings for di returned link; interactive Explorer acceptance still remain one
separate check.

### Fallback wey dey work offline

If service, browser or network no dey available, use this bundled historical
Explorer illustration. Label am **historical illustration, no be fresh query**.
Talk only wetin dey visible; mark collection wey no dey known/date/band details as
wey no dey known and explain wetin you go need check. You fit answer the same five
questions, but you no fit claim say na new environmental measurement or current UI
validation.

![Interface of Historical Planetary Computer Explorer wey dem use for di offline critique](../../../../translated_images/pcm/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Wetin you need do

Tɔ́nsɔ gbogbo ibeere márùn-ún:

1. Dataset náà ní àwọn feature, unit àti spatial/àti temporal coverage wo?
2. Àwọn observation wo ni visualization náà ń support, èwo sì ṣì jẹ́ hypothesis?
3. Báwo ni àwọn observation yẹn ṣe lè ran lọ́wọ́ láti dáhùn ìbéèrè sustainability?
4. Àwọn limitation wo ló wáyé nítorí resolution, awọsánmà, sampling, date range tàbí rendering?
5. Visualization mìíràn wo ló máa ràn wá lọ́wọ́, àti data míì wo ló máa nílò?

## Extension wey no compulsory

Use the sample notebook wey dem document for the collection for **your own computer** to
check small part and create another way to visualize am. First read the
requirements for dependencies, download size, and license. Signed asset URLs
fit expire; use the documented Planetary Computer signing process instead of
publishing tokens. Cloud processing no dey required, and this assignment no authorize am
at all.

## Rubric

| Top-class | E okay | E need improvement |
| --- | --- | --- |
| E answer all five questions; e record query wey person fit reproduce/render choices or e clearly mark the offline fallback; e cite license/provider; e distinguish wetin dem observe, wetin no sure, and sustainability hypotheses; e provide text alternative. | E answer all five questions with one source and some limitations, but reproducibility or interpretation need more detail. | E leave out questions or attribution, present the historical image as fresh evidence, or draw conclusions wey the visualization no support. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->