# Explorați un set de date din Planetary Computer

## Instrucțiuni

Utilizați serviciile publice [Catalog](https://planetarycomputer.microsoft.com/catalog) și
[Explorer](https://planetarycomputer.microsoft.com/explore) pentru a investiga un exemplu restrâns
și reproductibil de sustenabilitate. Pentru această activitate de bază nu este necesar un abonament Azure, un cont,
o aplicație sau un Hub gestionat.

1. Consultați [ghidul Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   și descrierea unei colecții, licența, furnizorii, unitățile și rezoluția.
2. Selectați [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   sau o altă colecție documentată. Pentru un exemplu delimitat, utilizați zona
   Seattle (longitudine -122.4 până la -122.2; latitudine 47.5 până la 47.7) și luna iulie 2023.
3. Randați o singură scenă înainte de a extinde interogarea. Înregistrați identificatorul/elementului din colecție,
   caseta de încadrare, datele și benzile selectate,/scara de culori și data accesării. Nu
   descărcați o colecție întreagă.
4. Includeți o captură de ecran și o descriere textuală a acelorași dovezi vizibile.
   Deosebiți observațiile de ipotezele care necesită mai multe date.

### Alternativă bazată pe metadate publice

Următorul exemplu Python, care utilizează doar biblioteca standard, citește cel mult o pagină cu un singur
element. Necesită internet, dar nu autentificare sau resurse de calcul cu plată. Nu descarcă
imagini raster satelitare și nu demonstrează că Explorer le-a randat.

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

Această interogare a returnat `LC08_L2SP_046027_20230731_02_T1` în timpul revizuirii din 11 decembrie 2026
acest rezultat. Ordinea sau conținutul Catalogului se pot schimba; înregistrați elementul pe care îl
primiți, în loc să impuneți acel ID. Amprenta unei scene se poate extinde dincolo de
caseta de încadrare solicitată. Metadatele descriu o observație, nu o
concluzie de mediu.

Deschideți linkul de previzualizare HTTPS returnat pentru a vizualiza scena respectivă fără a descărca
benzile raster la rezoluție maximă. Fișierul PNG de 1,24 MB din exemplu a fost recuperat și
inspectat vizual în timpul revizuirii: prezintă apă, zone construite, vegetație,
munți și nori luminoși răzleți/zăpadă. Aceste observații nu demonstrează
schimbări în utilizarea terenurilor sau o tendință climatică. Înregistrați benzile selectate: roșu,/verde,/albastru și
setările de culoare din linkul returnat; verificarea funcționării interactive a Explorer rămâne o
verificare separată.

### Alternativă offline

Dacă serviciul, browserul sau rețeaua nu sunt disponibile, utilizați această ilustrație istorică din
Explorer. Etichetați-o drept **ilustrație istorică, nu rezultat al unei interogări noi**.
Descrieți doar ceea ce este vizibil; marcați colecția/data/și detaliile benzilor ca fiind
necunoscute și explicați ce ar trebui să verificați. Puteți răspunde la aceleași cinci
întrebări, dar nu pretindeți că ați realizat o măsurătoare de mediu nouă sau o
validare a interfeței actuale.

![Interfața istorică Planetary Computer Explorer, utilizată pentru analiza offline](../../../../translated_images/ro/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Sarcina

Răspundeți la toate cele cinci întrebări:

1. Ce caracteristici, unități și acoperire spațio/temporală are setul de date?
2. Ce observații susține vizualizarea și ce rămâne o ipoteză?
3. Cum ar putea aceste observații să contribuie la o întrebare de sustenabilitate?
4. Ce limitări sunt cauzate de rezoluție, nori, eșantionare, intervalul de date sau randare?
5. Ce vizualizare alternativă ar fi utilă și de ce date suplimentare ar avea nevoie?

## Extensie opțională

Utilizați notebookul-exemplu documentat al colecției pe **computerul dumneavoastră** pentru a
explora un subset restrâns și a crea vizualizarea alternativă. Citiți mai întâi cerințele privind
dependențele, dimensiunea descărcării și licențierea. Adresele URL ale resurselor semnate
pot expira; utilizați fluxul documentat de semnare Planetary Computer, în loc să
publicați tokenuri. Procesarea în cloud nu este necesară și nu este autorizată prin
această temă.

## Grilă de evaluare

| Excelent | Satisfăcător | Necesită îmbunătățiri |
| --- | --- | --- |
| Răspunde la toate cele cinci întrebări; consemnează interogarea reproductibilă/și opțiunile de randare sau etichetează clar alternativa offline; citează licența/și furnizorul; distinge observațiile, incertitudinea și ipotezele de sustenabilitate; oferă o alternativă textuală. | Răspunde la toate cele cinci întrebări, indică o sursă și unele limitări, dar reproductibilitatea sau interpretarea necesită mai multe detalii. | Omite întrebări sau atribuirea sursei, prezintă imaginea istorică drept dovadă nouă ori trage concluzii care nu sunt susținute de vizualizare. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->