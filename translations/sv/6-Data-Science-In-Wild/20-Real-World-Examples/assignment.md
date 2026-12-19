# Utforska en datamängd i Planetary Computer

## Instruktioner

Använd den offentliga [Catalog](https://planetarycomputer.microsoft.com/catalog) och
[Explorer](https://planetarycomputer.microsoft.com/explore) för att undersöka ett
litet, reproducerbart hållbarhetsexempel. Ingen Azure-prenumeration, inget konto
eller någon hanterad Hub krävs för den här grundläggande aktiviteten.

1. Läs [guiden till Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   och en samlings beskrivning, licens, leverantörer, enheter och upplösning.
2. Välj [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   eller en annan dokumenterad samling. För ett avgränsat exempel använder du Seattles
   område (longitud -122.4 till -122.2; latitud 47.5 till 47.7) och juli 2023.
3. Rendera en enskild scen innan du utökar frågan. Anteckna samlingens/objekt-ID,
   begränsningsruta, datum, valda band/färgskala och åtkomstdatum. Ladda inte
   ned en hel samling.
4. Inkludera en skärmbild och en textbeskrivning av samma synliga belägg.
   Skilj dina observationer från hypoteser som kräver mer data.

### Alternativ med offentliga metadata

Följande Python-exempel, som endast använder standardbiblioteket, hämtar högst en sida med ett
objekt. Det kräver internet, men ingen inloggning eller betald beräkning. Det laddar inte ned
satellitrastrar och bevisar inte att Explorer har renderat dem.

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

Den här frågan gav `LC08_L2SP_046027_20230731_02_T1` vid granskningen den 11 december 2026
Resultatordningen eller innehållet i Catalog kan ändras. Anteckna det faktiska objekt du
får i stället för att tvinga fram det ID:t. En scens fotavtryck kan sträcka sig utanför den
begärda begränsningsrutan. Metadata beskriver en observation, inte en miljömässig
slutsats.

Öppna den returnerade HTTPS-förhandsvisningslänken för att visa den scenen utan att ladda ned
dess rasterband i full upplösning. PNG-filen på 1,24 MB i exemplet hämtades och
granskades visuellt vid genomgången: den visar vatten, bebyggda områden, vegetation,
berg och spridda ljusa moln/och snö. Dessa observationer fastställer inte
förändrad markanvändning eller en klimattrend. Anteckna de valda röda/gröna/blå banden och
färginställningarna i den returnerade länken; interaktiv validering i Explorer är en
separat kontroll.

### Offlinealternativ

Om tjänsten, webbläsaren eller nätverket inte är tillgängligt använder du den här medföljande historiska
illustrationen från Explorer. Märk den som **historisk illustration, inte en ny fråga**.
Beskriv bara det som är synligt; markera okänd samling/datum/och bandinformation som
okända och förklara vad du skulle behöva verifiera. Du kan besvara samma fem
frågor, men får inte hävda att det rör sig om en ny miljömätning eller en validering av det aktuella användargränssnittet
.

![Historiskt gränssnitt för Planetary Computer Explorer, använt för offlinegranskningen](../../../../translated_images/sv/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Din uppgift

Besvara alla fem frågor:

1. Vilka egenskaper, enheter och rumsliga/och tidsmässiga täckning har datamängden?
2. Vilka observationer stöds av visualiseringen, och vad förblir en hypotes?
3. Hur kan observationerna bidra till att belysa en hållbarhetsfråga?
4. Vilka begränsningar beror på upplösning, moln, urval, datumintervall eller återgivning?
5. Vilken alternativ visualisering skulle vara till hjälp, och vilka ytterligare data skulle den behöva?

## Valfri fördjupning

Använd samlingens dokumenterade exempelanteckningsbok på **din lokala dator** för att
utforska en liten delmängd och skapa den alternativa visualiseringen. Läs först om dess
beroenden, nedladdningsstorlek och licensvillkor. Signerade URL:er för resurser
kan upphöra att gälla; använd det dokumenterade signeringsflödet för Planetary Computer i stället för att
publicera token. Molnbearbetning krävs inte och är inte tillåten enligt
den här uppgiften.

## Bedömningsmatris

| Utmärkt | Tillräckligt | Behöver förbättras |
| --- | --- | --- |
| Besvarar alla fem frågor; dokumenterar reproducerbara fråge-/och återgivningsval eller märker tydligt offlinealternativet; anger licens och/leverantör; skiljer mellan observationer, osäkerhet och hållbarhetshypoteser; tillhandahåller ett textalternativ. | Besvarar alla fem frågor med en källa och vissa begränsningar, men reproducerbarheten eller tolkningen behöver utvecklas. | Utelämnar frågor eller källhänvisning, framställer den historiska bilden som nya belägg eller drar slutsatser som visualiseringen inte stöder. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->