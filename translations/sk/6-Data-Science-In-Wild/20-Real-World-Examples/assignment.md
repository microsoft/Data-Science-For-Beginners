# Preskúmajte dataset Planetary Computer

## Pokyny

Použite verejný [katalóg](https://planetarycomputer.microsoft.com/catalog) a
[Explorer](https://planetarycomputer.microsoft.com/explore) na preskúmanie jedného
malého, reprodukovateľného príkladu udržateľnosti. Na túto základnú aktivitu nepotrebujete predplatné Azure, konto,
aplikáciu ani spravované centrum Hub.

1. Prečítajte si [príručku k Exploreru](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   a popis kolekcie, licenciu, poskytovateľov, jednotky a rozlíšenie.
2. Vyberte [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   alebo inú zdokumentovanú kolekciu. Pre ohraničený príklad použite oblasť Seattlu
   súradnice (zemepisná dĺžka -122.4 až -122.2; zemepisná šírka 47.5 až 47.7) a júl 2023.
3. Pred rozšírením dopytu vykreslite jednu scénu. Zaznamenajte ID položky kolekcie,/jej
   ohraničujúci rámec, dátumy, vybrané pásma,/farebnú škálu a dátum prístupu. Nesťahujte
   celú kolekciu.
4. Priložte snímku obrazovky a textový opis tých istých viditeľných dôkazov.
   Odlišujte svoje pozorovania od hypotéz, na overenie ktorých je potrebných viac údajov.

### Alternatíva s verejnými metadátami

Nasledujúci príklad v Pythone využívajúci štandardnú knižnicu načíta najviac jednu stránku s jednou
položkou. Vyžaduje pripojenie na internet, ale nie prihlásenie ani platený výpočtový výkon. Nesťahuje
satelitné rastrové dáta ani nedokazuje, že ich Explorer vykreslil.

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

Tento dopyt vrátil `LC08_L2SP_046027_20230731_02_T1` počas kontroly 11. decembra 2026
zoradenie alebo obsah katalógu sa môže zmeniť; zaznamenajte skutočnú položku, ktorú
dostanete, namiesto vynucovania tohto ID. Záber scény môže presahovať
požadovaný ohraničujúci rámec. Metadáta opisujú pozorovanie, nie environmentálny
záver.

Otvorte vrátený odkaz HTTPS na náhľad a pozrite si túto jednu scénu bez sťahovania jej
rastrových pásiem v plnom rozlíšení. PNG s veľkosťou 1,24 MB z príkladu sa počas kontroly načítalo a
vizuálne skontrolovalo: zobrazuje vodu, zastavané oblasti, vegetáciu,
hory a roztrúsené svetlé oblaky/a sneh. Tieto pozorovania nedokazujú
zmenu využitia pôdy ani klimatický trend. Zaznamenajte vybrané červené,/zelené,/modré pásma a
farebné nastavenia v odkaze, ktorý sa vrátil; interaktívne fungovanie Exploreru treba overiť
osobitne.

### Offline alternatíva

Ak služba, prehliadač alebo sieť nie sú dostupné, použite túto priloženú historickú
ilustráciu Exploreru. Označte ju ako **historickú ilustráciu, nie ako výsledok nového dopytu**.
Opíšte iba to, čo je viditeľné; neznámu kolekciu,/dátum/a podrobnosti o pásmach označte ako neznáme a vysvetlite, čo by ste potrebovali overiť. Na rovnakých päť
otázok môžete odpovedať, ale nesmiete tvrdiť, že ide o nové environmentálne meranie alebo overenie
aktuálneho používateľského rozhrania.
—

![Historické rozhranie Planetary Computer Explorer použité na offline kritické zhodnotenie](../../../../translated_images/sk/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Vaša úloha

Odpovedzte na všetkých päť otázok:

1. Aké prvky, jednotky a priestorové/a časové pokrytie má dataset?
2. Ktoré pozorovania vizualizácia umožňuje a čo zostáva hypotézou?
3. Ako by tieto pozorovania mohli prispieť k riešeniu otázky udržateľnosti?
4. Aké obmedzenia vyplývajú z rozlíšenia, oblačnosti, vzorkovania, časového rozsahu alebo vykreslenia?
5. Aká alternatívna vizualizácia by pomohla a aké ďalšie údaje by potrebovala?

## Voliteľné rozšírenie

Použite zdokumentovaný ukážkový notebook kolekcie na **svojom lokálnom počítači** a
preskúmajte malú podmnožinu a vytvorte alternatívnu vizualizáciu. Najprv si prečítajte požiadavky na
závislosti, veľkosť sťahovania a licencovanie. Podpísané adresy URL aktív
môžu vypršať; namiesto zverejňovania tokenov použite zdokumentovaný postup podpisovania Planetary Computer.
Spracovanie v cloude nie je potrebné a toto zadanie ho nepovoľuje.
—

## Hodnotiace kritériá

| Vynikajúce | Dostatočné | Nedostatočné |
| --- | --- | --- |
| Odpovedá na všetkých päť otázok; zaznamenáva reprodukovateľný dopyt/a voľby vykreslenia alebo jasne označuje offline alternatívu; uvádza licenciu/a poskytovateľa; rozlišuje pozorovania, neistotu a hypotézy o udržateľnosti; poskytuje textovú alternatívu. | Odpovedá na všetkých päť otázok a uvádza zdroj aj niektoré obmedzenia, ale reprodukovateľnosť alebo interpretácia si vyžaduje viac podrobností. | Vynecháva otázky alebo uvedenie zdroja, prezentuje historický obrázok ako nový dôkaz alebo vyvodzuje závery, ktoré vizualizácia nepodporuje. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->