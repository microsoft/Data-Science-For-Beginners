# Udforsk et Planetary Computer-datasæt

## Instruktioner

Brug det offentlige [Catalog](https://planetarycomputer.microsoft.com/catalog) og
[Explorer](https://planetarycomputer.microsoft.com/explore) til at undersøge ét
lille, reproducerbart bæredygtighedseksempel. Der kræves ikke noget Azure-abonnement, nogen konto
applikation eller administreret Hub til denne kerneaktivitet.

1. Læs [vejledningen til Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   og en samlings beskrivelse, licens, udbydere, enheder og opløsning.
2. Vælg [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   eller en anden dokumenteret samling. Brug Seattle som afgrænset eksempel
   området (længdegrad -122.4 til -122.2; breddegrad 47.5 til 47.7) og juli 2023.
3. Vis én enkelt scene, før du udvider forespørgslen. Notér samlingens/element-id,
   afgrænsningsboks, datoer, valgte bånd/farveskala og adgangsdato. Undlad at
   downloade en hel samling.
4. Medtag et skærmbillede og en tekstbeskrivelse af det samme synlige indhold.
   Skeln mellem dine observationer og hypoteser, der kræver flere data.

### Alternativ med offentlige metadata

Følgende Python-eksempel bruger kun standardbiblioteket og henter højst én side med ét
element. Det kræver internetadgang, men ikke login eller betalt databehandling. Det downloader ikke
satellitrastere og beviser ikke, at Explorer har gengivet dem.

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

Denne forespørgsel returnerede `LC08_L2SP_046027_20230731_02_T1` under gennemgangen den 11. december 2026
Katalogets rækkefølge eller indhold kan ændre sig; notér det faktiske element, du
modtager, i stedet for at gennemtvinge det ID. En scenes fodaftryk kan strække sig ud over den
anmodede afgrænsningsboks. Metadata beskriver en observation, ikke en miljømæssig
konklusion.

Åbn det returnerede HTTPS-forhåndsvisningslink for at se den ene scene uden at downloade
dens rasterbånd i fuld opløsning. PNG-filen på 1,24 MB fra eksemplet blev hentet og
inspiceret visuelt under gennemgangen: Den viser vand, bebyggede områder, vegetation,
bjerge og spredte lyse skyer/sne. Disse observationer fastslår ikke
ændringer i arealanvendelse eller en klimatendens. Notér de valgte røde/grønne/blå bånd og
farveindstillinger i det returnerede link; interaktiv afprøvning i Explorer er en
separat kontrol.

### Offlinealternativ

Hvis tjenesten, browseren eller netværket ikke er tilgængeligt, kan du bruge denne medfølgende historiske
illustration fra Explorer. Mærk den som **historisk illustration, ikke en ny forespørgsel**.
Beskriv kun det synlige; markér ukendt samling/dato/bånddetaljer som
ukendte, og forklar, hvad du skulle verificere. Du kan besvare de samme fem
spørgsmål, men må ikke hævde, at der er foretaget en ny miljømåling, eller at den aktuelle brugergrænseflade er
valideret.

![Historisk Planetary Computer Explorer-grænseflade brugt til offlinekritikken](../../../../translated_images/da/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Din opgave

Besvar alle fem spørgsmål:

1. Hvilke egenskaber, enheder og geografiske/og tidsmæssige dækning har datasættet?
2. Hvilke observationer understøttes af visualiseringen, og hvad er stadig en hypotese?
3. Hvordan kan disse observationer bidrage til et bæredygtighedsspørgsmål?
4. Hvilke begrænsninger skyldes opløsning, skyer, stikprøvetagning, datointerval eller gengivelse?
5. Hvilken alternativ visualisering ville være nyttig, og hvilke yderligere data ville den kræve?

## Valgfri udvidelse

Brug samlingens dokumenterede eksempelnotesbog på **din lokale maskine** til at
udforske et lille udsnit og lave den alternative visualisering. Læs først kravene til
afhængigheder, downloadstørrelse og licensering. Underskrevne aktiv-URL'er
kan udløbe; brug den dokumenterede signeringsarbejdsgang for Planetary Computer i stedet for at
offentliggøre tokens. Databehandling i skyen er ikke påkrævet og er ikke tilladt i
denne opgave.

## Bedømmelseskriterier

| Fremragende | Tilstrækkeligt | Skal forbedres |
| --- | --- | --- |
| Besvarer alle fem spørgsmål; dokumenterer reproducerbar forespørgsel/og gengivelsesvalg eller markerer tydeligt offlinealternativet; angiver licens/og udbyder; skelner mellem observationer, usikkerhed og bæredygtighedshypoteser; giver et tekstalternativ. | Besvarer alle fem spørgsmål med en kilde og nogle begrænsninger, men reproducerbarheden eller fortolkningen mangler detaljer. | Udelader spørgsmål eller kildeangivelse, fremstiller det historiske billede som ny dokumentation eller drager konklusioner, der ikke understøttes af visualiseringen. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->