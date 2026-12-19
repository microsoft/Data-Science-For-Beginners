# Utforsk et Planetary Computer-datasett

## Instruksjoner

Bruk den offentlige [katalogen](https://planetarycomputer.microsoft.com/catalog) og
[Explorer](https://planetarycomputer.microsoft.com/explore) til å undersøke ett
lite, reproduserbart bærekraftseksempel. Du trenger ikke Azure-abonnement, konto
program eller administrert Hub for denne grunnleggende aktiviteten.

1. Les [veiledningen for Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   og beskrivelsen av en samling, lisensen, leverandørene, enhetene og oppløsningen.
2. Velg [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   eller en annen dokumentert samling. For et avgrenset eksempel kan du bruke området rundt Seattle
   område (lengdegrad -122.4 til -122.2; breddegrad 47.5 til 47.7) og juli 2023.
3. Vis én scene før du utvider spørringen. Noter samlingens/element-ID,
   avgrensningsboks, datoer, valgte bånd,/fargeskala og tilgangsdato. Ikke
   last ned en hel samling.
4. Ta med et skjermbilde og en tekstbeskrivelse av de samme synlige observasjonene.
   Skill mellom observasjonene dine og hypoteser som krever mer data.

### Alternativ med offentlige metadata

Python-eksempelet nedenfor bruker bare standardbiblioteket og leser maksimalt én side med ett
element. Det krever internettilgang, men ingen pålogging eller betalt databehandling. Det laster ikke ned
satellittraster og beviser ikke at Explorer viste dem.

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

Denne spørringen returnerte `LC08_L2SP_046027_20230731_02_T1` under gjennomgangen 11. desember 2026
Spørringsrekkefølgen eller innholdet kan endres. Noter det faktiske elementet du
mottar, i stedet for å tvinge fram denne ID-en. Fotavtrykket til en scene kan strekke seg utenfor den
forespurte avgrensningsboksen. Metadata beskriver en observasjon, ikke en miljømessig
konklusjon.

Åpne den returnerte HTTPS-forhåndsvisningslenken for å se den ene scenen uten å laste ned
rasterbåndene i full oppløsning. PNG-filen på 1,24 MB i eksempelet ble hentet og
inspisert visuelt under gjennomgangen: Den viser vann, bebygde områder, vegetasjon,
fjell og spredte, lyse skyer/snø. Disse observasjonene påviser ikke
endringer i arealbruk eller en klimatrend. Noter de valgte røde/grønne/blå båndene og
fargeinnstillingene i den returnerte lenken. Det må kontrolleres separat om Explorer fungerer interaktivt.
Separat kontroll.

### Frakoblet alternativ

Hvis tjenesten, nettleseren eller nettverket ikke er tilgjengelig, kan du bruke denne medfølgende historiske
illustrasjonen fra Explorer. Merk den som **historisk illustrasjon, ikke et nytt søk**.
Beskriv bare det som er synlig, og merk ukjent samling/dato/bånddetaljer som
ukjente. Forklar hva du måtte verifisere. Du kan svare på de samme fem
spørsmålene, men du må ikke hevde at dette er en ny miljømåling eller en
validering av dagens brukergrensesnitt.

![Historisk grensesnitt fra Planetary Computer Explorer brukt til den frakoblede vurderingen](../../../../translated_images/no/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Oppgaven din

Svar på alle fem spørsmålene:

1. Hvilke egenskaper, enheter og romlig/og tidsmessig dekning har datasettet?
2. Hvilke observasjoner støttes av visualiseringen, og hva forblir en hypotese?
3. Hvordan kan disse observasjonene bidra til å belyse et bærekraftsspørsmål?
4. Hvilke begrensninger skyldes oppløsning, skyer, utvalg, datoperiode eller gjengivelse?
5. Hvilken alternativ visualisering ville vært nyttig, og hvilke tilleggsdata ville den kreve?

## Valgfri utvidelse

Bruk samlingens dokumenterte eksempelnotatbok på **din lokale maskin** til å
utforske et lite delutvalg og lage den alternative visualiseringen. Les først gjennom kravene til
avhengigheter, nedlastingsstørrelse og lisensiering. Signerte ressursadresser
kan utløpe. Bruk den dokumenterte signeringsprosessen for Planetary Computer i stedet for å
publisere tilgangstokener. Skybasert databehandling er ikke nødvendig og er ikke tillatt i
denne oppgaven.

## Vurderingskriterier

| Fremragende | Tilfredsstillende | Trenger forbedring |
| --- | --- | --- |
| Besvarer alle fem spørsmålene; dokumenterer en reproduserbar spørring/og gjengivelsesvalg, eller merker tydelig det frakoblede alternativet; oppgir lisens/og leverandør; skiller mellom observasjoner, usikkerhet og bærekraftshypoteser; gir et tekstalternativ. | Besvarer alle fem spørsmålene med en kilde og noen begrensninger, men reproduserbarheten eller tolkningen trenger flere detaljer. | Utelater spørsmål eller kildeangivelse, framstiller det historiske bildet som nye observasjoner eller trekker konklusjoner som visualiseringen ikke underbygger. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->