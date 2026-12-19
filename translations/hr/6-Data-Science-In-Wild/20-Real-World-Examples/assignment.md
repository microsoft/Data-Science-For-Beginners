# Istražite skup podataka u Planetary Computeru

## Upute

Upotrijebite javni [katalog](https://planetarycomputer.microsoft.com/catalog) i
[Explorer](https://planetarycomputer.microsoft.com/explore) kako biste istražili jedan
mali, ponovljivi primjer održivosti. Za ovu osnovnu aktivnost nije potrebna pretplata na Azure,
račun, aplikacija ni upravljani Hub.

1. Pročitajte [vodič za Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   te opis zbirke, licencu, pružatelje, mjerne jedinice i prostornu rezoluciju.
2. Odaberite [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   ili neku drugu dokumentiranu zbirku. Za ograničeni primjer upotrijebite područje Seattlea
   područje (geografska dužina od -122.4 do -122.2; geografska širina od 47.5 do 47.7) i srpanj 2023.
3. Prikažite jednu scenu prije proširivanja upita. Zabilježite ID stavke zbirke,/kutiju omeđenja,
   datume, odabrane pojaseve/ljestvicu boja i datum pristupa. Nemojte
   preuzeti cijelu zbirku.
4. Uključite snimku zaslona i tekstualni opis istih vidljivih dokaza.
   Razlikujte svoja opažanja od hipoteza za koje su potrebni dodatni podaci.

### Alternativa s javnim metapodacima

Sljedeći primjer Pythona koji upotrebljava samo standardnu biblioteku dohvaća najviše jednu stranicu s jednom
stavkom. Potreban je pristup internetu, ali ne i prijava ili plaćena računalna obrada. Primjer ne preuzima
satelitske rasterske podatke niti dokazuje da ih je Explorer prikazao.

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

Ovaj je upit vratio `LC08_L2SP_046027_20230731_02_T1` tijekom pregleda 11. prosinca 2026.
Poredak ili sadržaj kataloga mogu se promijeniti; zabilježite stvarnu stavku koju
dobijete, umjesto da inzistirate na tom ID-u. Otisak scene može se protezati izvan
zatražene omeđujuće kutije. Metapodaci opisuju opažanje, a ne zaključak o okolišu.
okolišu.

Otvorite vraćenu HTTPS poveznicu za pretpregled da biste pogledali tu scenu bez preuzimanja
njezinih rasterskih pojaseva u punoj rezoluciji. PNG datoteka veličine 1,24 MB iz primjera dohvaćena je i
vizualno pregledana tijekom provjere: prikazuje vodu, izgrađena područja, vegetaciju,
planine i raštrkane svijetle oblake/snijeg. Ta opažanja ne dokazuju
promjenu namjene zemljišta ni klimatski trend. Zabilježite odabrane crveni/zeleni/plavi pojas i
postavke boja u vraćenoj poveznici; interaktivnu funkcionalnost Explorera potrebno je
provjeriti zasebno.

### Izvanmrežna alternativa

Ako usluga, preglednik ili mreža nisu dostupni, upotrijebite ovu priloženu povijesnu
ilustraciju Explorera. Označite je kao **povijesnu ilustraciju, a ne novi upit**.
Opišite samo ono što je vidljivo; nepoznatu zbirku, datum/i/pojedinosti o pojasevima označite kao nepoznate i objasnite što biste trebali provjeriti. Možete odgovoriti na istih pet
pitanja, ali ne smijete tvrditi da je riječ o novom mjerenju okoliša ili provjeri
trenutačnog korisničkog sučelja.
trenutačnog sučelja.

![Povijesno sučelje Planetary Computer Explorera za izvanmrežnu kritičku analizu](../../../../translated_images/hr/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Vaš zadatak

Odgovorite na svih pet pitanja:

1. Koja obilježja, mjerne jedinice te prostornu i/vremensku pokrivenost ima skup podataka?
2. Koja opažanja vizualizacija podupire, a što ostaje hipoteza?
3. Kako bi ta opažanja mogla pomoći u razmatranju pitanja održivosti?
4. Koja ograničenja proizlaze iz rezolucije, oblaka, uzorkovanja, raspona datuma ili načina prikaza?
5. Koja bi alternativna vizualizacija bila korisna i koji bi joj dodatni podaci bili potrebni?

## Neobavezni dodatni zadatak

Upotrijebite dokumentiranu oglednu bilježnicu zbirke na **svom računalu** kako biste
istražili mali podskup i izradili alternativnu vizualizaciju. Najprije pročitajte zahtjeve za
ovisnosti, veličinu preuzimanja i licenciranje. Potpisani URL-ovi resursa
mogu isteći; umjesto objavljivanja tokena upotrijebite dokumentirani postupak potpisivanja Planetary Computera.
Obrada u oblaku nije potrebna i nije dopuštena ovim
zadatkom.

## Kriteriji ocjenjivanja

| Izvrsno | Zadovoljavajuće | Potrebno poboljšati |
| --- | --- | --- |
| Odgovara na svih pet pitanja; bilježi ponovljive postavke upita/i prikaza ili jasno označava izvanmrežnu alternativu; navodi licencu/i pružatelja; razlikuje opažanja, nesigurnost i hipoteze o održivosti; daje tekstualnu alternativu. | Odgovara na svih pet pitanja uz navođenje izvora i nekih ograničenja, no potrebno je više pojedinosti o ponovljivosti ili tumačenju. | Izostavlja pitanja ili navođenje izvora, prikazuje povijesnu sliku kao nove dokaze ili izvodi zaključke koje vizualizacija ne podupire. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->