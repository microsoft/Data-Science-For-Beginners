# Prozkoumejte datovou sadu v Planetary Computer

## Pokyny

K prozkoumání jednoho [katalogu](https://planetarycomputer.microsoft.com/catalog) a
[průzkumníku](https://planetarycomputer.microsoft.com/explore) použijte veřejný
malý, reprodukovatelný příklad týkající se udržitelnosti. Pro tuto základní aktivitu není potřeba předplatné Azure, účet
ani spravované centrum Hub.

1. Přečtěte si [průvodce průzkumníkem](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   a popis kolekce, licenci, poskytovatele, jednotky a rozlišení.
2. Vyberte [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   nebo jinou zdokumentovanou kolekci. Pro omezený příklad použijte oblast Seattlu
   v rozsahu (zeměpisné délky -122.4 až -122.2; zeměpisné šířky 47.5 až 47.7) a červenec 2023.
3. Než rozšíříte dotaz, vykreslete jednu scénu. Zaznamenejte ID položky/kolekce,
   ohraničující obdélník, data a vybraná pásma/barevné měřítko a datum přístupu. Nestahujte
   celou kolekci.
4. Přiložte snímek obrazovky a textový popis týchž viditelných důkazů.
   Rozlišujte svá pozorování od hypotéz, které vyžadují více dat.

### Alternativa s veřejnými metadaty

Následující příklad v Pythonu využívající pouze standardní knihovnu načte nejvýše jednu stránku s jednou
položkou. Vyžaduje připojení k internetu, ale žádné přihlášení ani placený výpočetní výkon. Nestahuje
satelitní rastry ani nedokazuje, že je průzkumník vykreslil.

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

Tento dotaz vrátil `LC08_L2SP_046027_20230731_02_T1` během kontroly 11. prosince 2026
Třídění katalogu nebo jeho obsah se mohou změnit; zaznamenejte skutečně získanou položku
místo toho, abyste vynucovali toto ID. Záběr scény může přesahovat požadovaný
ohraničující obdélník. Metadata popisují pozorování, nikoli environmentální
závěr.

Otevřete vrácený odkaz na náhled HTTPS a zobrazte si danou scénu, aniž byste stahovali její
rastr v plném rozlišení. Během kontroly byl získán a
vizuálně prohlédnut soubor PNG o velikosti 1,24 MB: zobrazuje vodu, zastavěné oblasti, vegetaci,
hory a rozptýlené světlé mraky/sníh. Tato pozorování nedokazují
změnu využití půdy ani klimatický trend. Zaznamenejte vybraná červená/zelená/modrá pásma a
nastavení barev v odkazu, který se vrátí; funkčnost průzkumníka v interaktivním režimu je třeba ověřit
samostatně.

### Offline alternativa

Pokud služba, prohlížeč nebo síť nejsou dostupné, použijte tuto přiloženou historickou
ilustraci průzkumníka. Označte ji jako **historickou ilustraci, nikoli výsledek nového dotazu**.
Popište pouze to, co je viditelné; označte neznámou kolekci/datum/podrobnosti o pásmech jako
neznámé a vysvětlete, co byste potřebovali ověřit. Můžete odpovědět na stejných pět
otázek, nesmíte však tvrdit, že jde o nové environmentální měření nebo ověření aktuálního uživatelského rozhraní
.

![Historické rozhraní průzkumníka Planetary Computer použité pro offline kritické hodnocení](../../../../translated_images/cs/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Váš úkol

Odpovězte na všech pět otázek:

1. Jaké prvky, jednotky a prostorové/a časové pokrytí datová sada má?
2. Jaká pozorování vizualizace podporuje a co zůstává hypotézou?
3. Jak by tato pozorování mohla přispět k otázce udržitelnosti?
4. Jaká omezení vyplývají z rozlišení, oblačnosti, vzorkování, časového rozsahu nebo vykreslení?
5. Jaká alternativní vizualizace by byla užitečná a jaká další data by vyžadovala?

## Volitelné rozšíření

Použijte zdokumentovaný ukázkový notebook kolekce na **svém místním počítači** a
prozkoumejte malou podmnožinu a vytvořte alternativní vizualizaci. Nejprve si přečtěte požadavky na
závislosti, velikost stahovaných souborů a licencování. Podepsané adresy URL datových zdrojů
mohou vypršet; místo zveřejňování tokenů použijte zdokumentovaný postup podepisování Planetary Computer.
Zpracování v cloudu není vyžadováno a toto zadání je
neopravňuje k němu.

## Hodnoticí kritéria

| Výborně | Dostatečně | Je třeba zlepšit |
| --- | --- | --- |
| Odpovídá na všech pět otázek; zaznamenává reprodukovatelný dotaz/a volby vykreslení nebo jasně označuje offline alternativu; uvádí licenci/a poskytovatele; rozlišuje pozorování, nejistotu a hypotézy týkající se udržitelnosti; nabízí textovou alternativu. | Odpovídá na všech pět otázek a uvádí zdroj i některá omezení, ale reprodukovatelnost nebo interpretace potřebují podrobnější vysvětlení. | Vynechává otázky nebo uvedení zdroje, vydává historický obrázek za čerstvý důkaz nebo vyvozuje závěry, které vizualizace nepodporuje. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->