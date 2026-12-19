# Duomenų rinkinio vertinimas

Klientas kreipėsi į jūsų komandą, prašydamas padėti ištirti Niujorko taksi keleivių sezoninius išlaidų įpročius.

Jie nori sužinoti: **Ar Niujorko geltonųjų taksi keleiviai vairuotojams daugiau arbatpinigių palieka žiemą, ar vasarą??**

Jūsų komanda yra [duomenų rinkimo](README.md#capturing) etape pagal duomenų mokslo gyvavimo ciklą, o jūs esate atsakingi už duomenų rinkinio tvarkymą. Jums pateikta užrašinė ir [duomenys](../../../../data/taxi.csv) kuriuos reikia išnagrinėti.

Šiame kataloge yra [užrašinė](notebook.ipynb) kuri naudoja Python geltonųjų taksi kelionių duomenims įkelti iš [Niujorko taksi ir limuzinų komisijos](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Taksi duomenų failą taip pat galite atidaryti teksto rengyklėje arba skaičiuoklių programoje, pvz., „Excel“.

## Nurodymai

- Įvertinkite, ar šio duomenų rinkinio duomenys gali padėti atsakyti į klausimą.
- Išnagrinėkite [NYC Open Data katalogą](https://data.cityofnewyork.us/browse). Nustatykite papildomą duomenų rinkinį, kuris galėtų padėti atsakyti į kliento klausimą.
- Parašykite tris klausimus, kuriuos užduotumėte klientui, kad patikslintumėte problemą.

Daugiau informacijos rasite [duomenų žodyne](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) ir [naudotojo vadove](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .

## Vertinimo kriterijai

| Kriterijus | Puikiai | Pakankamai | Reikia tobulinti |
| --- | --- | --- | --- |
| Duomenų tinkamumas | Patikrina datas, vienetus, trūkstamas reikšmes ir 200 eilučių imtį; atskiria šią imtį nuo visų Niujorko kelionių. Paaiškina, kad įrašyti arbatpinigiai neapima grynaisiais duotų arbatpinigių. | Patikrina datas ir svarbius stulpelius; nurodo bent vieną apribojimą. | Daroma prielaida, kad imtis atspindi visas keliones, to nepatikrinus. |
| Papildomi įrodymai | Nurodo papildomą duomenų rinkinį ir paaiškina jo sujungimo raktus, aprėptį bei kaip jis padėtų atsakyti į klausimą. | Nurodo tinkamą duomenų rinkinį ir jo paskirtį. | Nenurodo šaltinio arba jo sąsajos su klausimu. |
| Klausimai klientui | Užduoda tris skirtingus klausimus, apimančius sąvokos „daugiau“ reikšmę (sumą arba procentą), populiaciją/laikotarpį ir numatomą sprendimą. | Užduoda tris aktualius klausimus, iš dalies besikartojančius. | Užduoda mažiau nei tris aktualius klausimus. |
| Išvada | Pagrindžia, ar reikia daugiau įrodymų, neteigdamas apie priežastinį sezoninį poveikį. | Pateikia išvadą ir nurodo apribojimą. | Nepagrįstai įvardija sezoną, kuriuo arbatpinigių paliekama daugiau. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->