# Išnagrinėkite „Planetary Computer“ duomenų rinkinį

## Instrukcijos

Naudokite viešąjį [Catalog](https://planetarycomputer.microsoft.com/catalog) ir
[Explorer](https://planetarycomputer.microsoft.com/explore) norėdami išnagrinėti vieną
nedidelį, atkuriamą tvarumo pavyzdį. Šiai pagrindinei veiklai nereikia „Azure“ prenumeratos, paskyros,
programos ar valdomo „Hub“.

1. Perskaitykite [Explorer vadovą](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   ir kolekcijos aprašą, licencijos, teikėjų, matavimo vienetų ir skiriamosios gebos informaciją.
2. Pasirinkite [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   arba kitą dokumentuotą kolekciją. Ribotos apimties pavyzdžiui pasirinkite Sietlo
   vietovę (ilguma nuo -122.4 iki -122.2; platuma nuo 47.5 iki 47.7) ir 2023 m. liepą.
3. Prieš išplėsdami užklausą, atvaizduokite vieną sceną. Užrašykite kolekcijos/elemento ID,
   ribojantį stačiakampį, datas, pasirinktas juostas/spalvų skalę ir prieigos datą. Ne
   atsisiųskite visos kolekcijos.
4. Pridėkite ekrano kopiją ir matomų įrodymų tekstinį aprašą.
   Atskirkite savo stebėjimus nuo hipotezių, kurioms patikrinti reikia daugiau duomenų.

### Viešųjų metaduomenų alternatyva

Toliau pateiktas standartinės bibliotekos „Python“ pavyzdys nuskaito ne daugiau kaip vieną puslapį su vienu
elementu. Reikalingas interneto ryšys, bet nereikia prisijungti ar naudoti mokamų skaičiavimo išteklių. Pavyzdys neatsisiunčia
palydovinių rastrų ir neįrodo, kad Explorer juos atvaizdavo.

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

Ši užklausa pateikė `LC08_L2SP_046027_20230731_02_T1` per 2026 m. gruodžio 11 d.
peržiūrą. Catalog tvarka ir turinys gali keistis; užrašykite gautą elementą,
o ne bandykite priverstinai gauti konkretų ID. Scenos aprėptis gali peržengti
užklausoje nurodytą ribojantį stačiakampį. Metaduomenys apibūdina stebėjimą, o ne
aplinkosauginę išvadą.

Atidarykite pateiktą HTTPS peržiūros nuorodą, kad pamatytumėte tą vieną sceną neatsisiųsdami
visos raiškos rastrinių juostų. Peržiūros metu buvo gautas ir vizualiai patikrintas pavyzdinis 1,24 MB PNG failas: jame matyti vanduo, urbanizuotos vietovės, augalija,
kalnai ir vietomis ryškūs debesys
debesys/sniegas. Šie stebėjimai neįrodo
žemės naudojimo pokyčių ar klimato tendencijos. Užrašykite pasirinktas raudoną,/žalią,/mėlynąsias juostas ir
spalvų nustatymus pateiktoje nuorodoje; atskirai patikrinkite, ar veikia interaktyvus Explorer.
–

### Atsarginis variantas neprisijungus

Jei paslauga, naršyklė arba tinklas nepasiekiami, naudokite šią pridėtą istorinę
Explorer iliustraciją. Pažymėkite ją kaip **istorinę iliustraciją, o ne naujos užklausos rezultatą**.
Aprašykite tik tai, kas matoma; nežinomą kolekciją/datą/juostų informaciją pažymėkite kaip nežinomą ir paaiškinkite, ką reikėtų patikrinti. Galite atsakyti į tuos pačius penkis
klausimus, bet negalite teigti, kad atliktas naujas aplinkos matavimas arba patvirtinta dabartinė naudotojo sąsaja.
–
–

![Istorinė „Planetary Computer Explorer“ sąsaja, skirta analizei neprisijungus](../../../../translated_images/lt/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Užduotis

Atsakykite į visus penkis klausimus:

1. Kokių požymių, matavimo vienetų ir erdvinės/bei laikinės aprėpties turi duomenų rinkinys?
2. Kokius stebėjimus pagrindžia vizualizacija, o kas lieka hipoteze?
3. Kaip šie stebėjimai galėtų padėti nagrinėti tvarumo klausimą?
4. Kokių apribojimų kelia skiriamoji geba, debesys, ėminių atranka, laikotarpis ar atvaizdavimas?
5. Kokia alternatyvi vizualizacija būtų naudinga ir kokių papildomų duomenų jai reikėtų?

## Papildoma užduotis (pasirinktinai)

Naudokite dokumentuotą kolekcijos pavyzdinį bloknotą **savo kompiuteryje** ir
išnagrinėkite nedidelį duomenų poaibį bei sukurkite alternatyvią vizualizaciją. Pirmiausia perskaitykite reikalavimus, susijusius su
priklausomybėmis, atsisiuntimo dydžiu ir licencijavimu. Pasirašytų išteklių URL
gali nebegalioti; užuot skelbę prieigos raktus, naudokite dokumentuotą „Planetary Computer“ pasirašymo eigą.
Apdorojimas debesijoje nėra būtinas ir šia
užduotimi nėra leidžiamas.

## Vertinimo kriterijai

| Puikiai | Pakankamai | Reikia tobulinti |
| --- | --- | --- |
| Atsakyta į visus penkis klausimus; užrašyta atkuriama užklausa/ir atvaizdavimo pasirinkimai arba aiškiai nurodytas atsarginis variantas neprisijungus; nurodyta licencija/ir teikėjas; atskirti stebėjimai, neapibrėžtumas ir tvarumo hipotezės; pateikta tekstinė alternatyva. | Atsakyta į visus penkis klausimus, nurodytas šaltinis ir kai kurie apribojimai, tačiau trūksta išsamumo atkuriamumo ar interpretavimo atžvilgiu. | Neatsakyta į dalį klausimų arba nenurodytas šaltinis, istorinis vaizdas pateiktas kaip naujas įrodymas arba daromos vizualizacijos nepagrįstos išvados. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->