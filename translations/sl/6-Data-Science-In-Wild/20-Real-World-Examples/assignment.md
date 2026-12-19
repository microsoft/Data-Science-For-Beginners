# Raziščite nabor podatkov Planetary Computer

## Navodila

Uporabite javni [Katalog](https://planetarycomputer.microsoft.com/catalog) in
[Raziskovalec](https://planetarycomputer.microsoft.com/explore) za raziskovanje enega
majhnega, ponovljivega primera trajnostnega razvoja. Za to osnovno dejavnost ne potrebujete naročnine na Azure, računa
aplikacije ali upravljanega središča Hub.

1. Preberite [vodnik za Raziskovalec](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   ter opis zbirke, licenco, ponudnike, enote in ločljivost.
2. Izberite [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   ali drugo dokumentirano zbirko. Za omejen primer uporabite območje Seattla
   območje (zemljepisna dolžina od -122.4 do -122.2; zemljepisna širina od 47.5 do 47.7) in julij 2023.
3. Preden razširite poizvedbo, prikažite en sam prizor. Zabeležite zbirko/ID elementa,
   omejitveni pravokotnik, datume, izbrane pasove/barvno lestvico in datum dostopa. Ne
   prenesite celotne zbirke.
4. Dodajte posnetek zaslona in besedilni opis istih vidnih dokazov.
   Ločite svoja opažanja od hipotez, za katere potrebujete več podatkov.

### Alternativa z javnimi metapodatki

Naslednji primer v Pythonu, ki uporablja samo standardno knjižnico, prebere največ eno stran z enim
elementom. Potrebuje internetno povezavo, ne pa prijave ali plačljivega računalniškega okolja. Ne prenese
satelitskih rastrskih podatkov in ne dokazuje, da jih je Raziskovalec prikazal.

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

Ta poizvedba je vrnila `LC08_L2SP_046027_20230731_02_T1` med pregledom 11. decembra 2026
Vrstni red ali vsebina kataloga se lahko spremeni; zabeležite dejanski prejeti element
namesto da vsilite ta ID. Odtis prizora lahko sega zunaj
zahtevanega omejitvenega pravokotnika. Metapodatki opisujejo opazovanje, ne pa okoljskega
sklepa.

Odprite vrnjeno povezavo HTTPS za predogled in si oglejte ta prizor, ne da bi prenesli njegove
rastrske pasove v polni ločljivosti. Primerna datoteka PNG velikosti 1,24 MB je bila med pregledom pridobljena in
vizualno pregledana: prikazuje vodo, pozidana območja, rastlinje,
gore in razpršene svetle oblake/sneg. Ta opažanja ne dokazujejo
sprememb rabe zemljišč ali podnebnega trenda. Zabeležite izbrane rdeče/zelene/modre pasove in
nastavitve barv v vrnjeni povezavi; delovanje Raziskovalca ostaja ločeno
preverjanje.

### Nadomestna možnost brez povezave

Če storitev, brskalnik ali omrežje niso na voljo, uporabite to priloženo zgodovinsko
ilustracijo Raziskovalca. Označite jo kot **zgodovinsko ilustracijo, ne kot rezultat nove poizvedbe**.
Opišite le vidno; kot neznane označite podatke o zbirki/datumu/in podrobnostih o pasovih
ter pojasnite, kaj bi morali preveriti. Odgovorite lahko na istih pet
vprašanj, vendar ne smete trditi, da gre za novo okoljsko meritev ali za preverjanje
trenutnega uporabniškega vmesnika.

![Zgodovinski vmesnik Planetary Computer Explorer, uporabljen za kritično presojo brez povezave](../../../../translated_images/sl/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Vaša naloga

Odgovorite na vseh pet vprašanj:

1. Katere značilnosti, enote ter prostorsko in/časovno pokritost ima nabor podatkov?
2. Katere ugotovitve podpira vizualizacija in kaj ostaja hipoteza?
3. Kako bi lahko te ugotovitve prispevale k vprašanju trajnostnega razvoja?
4. Katere omejitve izhajajo iz ločljivosti, oblakov, vzorčenja, časovnega obdobja ali upodabljanja?
5. Katera alternativna vizualizacija bi bila uporabna in katere dodatne podatke bi potrebovala?

## Izbirna nadgradnja

Uporabite dokumentirani vzorčni zvezek zbirke v **svojem lokalnem računalniku** za
raziskovanje majhnega podnabora in izdelavo alternativne vizualizacije. Najprej preberite zahteve glede
odvisnosti, velikosti prenosa in licenciranja. Podpisani URL-ji sredstev lahko
potečejo; namesto objave žetonov uporabite dokumentirani postopek podpisovanja Planetary Computer.
Obdelava v oblaku ni potrebna in je ta
naloga ne dovoljuje.

## Merila ocenjevanja

| Odlično | Ustrezno | Potrebno izboljšanje |
| --- | --- | --- |
| Odgovori na vseh pet vprašanj; zabeleži ponovljivo poizvedbo/in izbire upodabljanja ali jasno označi nadomestno možnost brez povezave; navede licenco/in ponudnika; loči opažanja, negotovost in hipoteze o trajnostnem razvoju; poda besedilno alternativo. | Odgovori na vseh pet vprašanj z navedbo vira in nekaterih omejitev, vendar je treba podrobneje opisati ponovljivost ali interpretacijo. | Izpusti vprašanja ali navedbo vira, zgodovinsko sliko predstavi kot svež dokaz ali iz vizualizacije izpelje neutemeljene sklepe. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->