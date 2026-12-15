# Explore a Planetary Computer dataset

## Instructions

Use the public [Catalog](https://planetarycomputer.microsoft.com/catalog) and
[Explorer](https://planetarycomputer.microsoft.com/explore) to investigate one
small, reproducible sustainability example. No Azure subscription, account
application or managed Hub is required for this core activity.

1. Read the [Explorer guide](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   and a collection's description, license, providers, units and resolution.
2. Select [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   or another documented collection. For a bounded example, use the Seattle
   area (longitude -122.4 to -122.2; latitude 47.5 to 47.7) and July 2023.
3. Render a single scene before expanding the query. Record collection/item ID,
   bounding box, dates, selected bands/color scale and access date. Do not
   download an entire collection.
4. Include a screenshot and a text description of the same visible evidence.
   Distinguish your observations from hypotheses that need more data.

### Public metadata alternative

The following standard-library Python example reads at most one page with one
item. It requires internet, but no sign-in or paid compute. It does not download
satellite rasters or prove that Explorer rendered them.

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

This query returned `LC08_L2SP_046027_20230731_02_T1` during the 11 December 2026
review. Catalog ordering or contents can change; record the actual item you
receive rather than forcing that ID. A scene's footprint can extend beyond the
requested bounding box. Metadata describes an observation, not an environmental
conclusion.

Open the returned HTTPS preview link to view that one scene without downloading
its full-resolution raster bands. The example's 1.24 MB PNG was retrieved and
visually inspected during review: it shows water, developed areas, vegetation,
mountains and scattered bright clouds/snow. Those observations do not establish
land-use change or a climate trend. Record the selected red/green/blue bands and
color settings in the returned link; interactive Explorer acceptance remains a
separate check.

### Offline fallback

If the service, browser or network is unavailable, use this bundled historical
Explorer illustration. Label it **historical illustration, not a fresh query**.
Describe only what is visible; mark unknown collection/date/band details as
unknown and explain what you would need to verify. You can answer the same five
questions, but must not claim a new environmental measurement or current UI
validation.

![Historical Planetary Computer Explorer interface used for the offline critique](../../../../translated_images/en/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Your task

Answer all five questions:

1. What features, units and spatial/temporal coverage does the dataset have?
2. What observations does the visualization support, and what remains a hypothesis?
3. How could those observations inform a sustainability question?
4. What limitations arise from resolution, clouds, sampling, date range or rendering?
5. What alternative visualization would help, and what additional data would it need?

## Optional extension

Use the collection's documented sample notebook on **your local machine** to
explore a small subset and create the alternative visualization. Read its
dependency, download-size and licensing requirements first. Signed asset URLs
may expire; use the documented Planetary Computer signing workflow rather than
publishing tokens. Cloud processing is not required and is not authorized by
this assignment.

## Rubric

| Exemplary | Adequate | Needs Improvement |
| --- | --- | --- |
| Answers all five questions; records reproducible query/render choices or clearly labels the offline fallback; cites license/provider; distinguishes observations, uncertainty and sustainability hypotheses; provides a text alternative. | Answers all five questions with a source and some limitations, but reproducibility or interpretation needs detail. | Omits questions or attribution, presents the historical image as fresh evidence, or draws conclusions unsupported by the visualization. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->