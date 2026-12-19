# Atsakymų paieška

Tai ankstesnės pamokos [užduoties](../14-Introduction/assignment.md), kurioje trumpai apžvelgėme duomenų rinkinį. Dabar jį nagrinėsime išsamiau.

Vėlgi, klientas nori sužinoti: **Ar Niujorko taksi keleiviai vairuotojams daugiau arbatpinigių palieka žiemą ar vasarą??**

Jūsų komanda yra duomenų mokslo gyvavimo ciklo [analizės](README.md) etape, kuriame esate atsakingi už tiriamąją duomenų rinkinio analizę. Jums pateikta užrašinė ir duomenų rinkinys, kuriame yra 200 taksi kelionių įrašų iš 2019 m. sausio ir liepos mėnesių.

## Instrukcijos

Šiame kataloge yra [užrašinė](assignment.ipynb) ir duomenys iš [Taksi ir limuzinų komisijos](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Daugiau informacijos apie duomenis rasite [duomenų rinkinio žodyne](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) ir [naudotojo vadove](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .


Pasinaudokite kai kuriais šioje pamokoje aptartais metodais ir atlikite savo tiriamąją duomenų analizę užrašinėje (jei norite, pridėkite langelių) ir atsakykite į šiuos klausimus:

- Kokie kiti duomenų veiksniai galėtų turėti įtakos arbatpinigių sumai?
- Kurie stulpeliai greičiausiai nebus reikalingi atsakant į kliento klausimus?
- Ar, remiantis iki šiol pateikta informacija, duomenys rodo kokių nors sezoninių arbatpinigių palikimo tendencijų?


## Vertinimo kriterijai

| Kriterijus | Puikiai | Pakankamai | Reikia tobulinti |
| --- | --- | --- | --- |
| Atkuriama analizė | Užrašinė paleidžiama iš šio katalogo; patikrinamos 200 eilučių, datos, trūkstamos reikšmės ir matavimo vienetai, aprašomas bet koks duomenų filtravimas. | Kodas veikia ir pateikiamos pagrindinės suvestinės. | Rezultatų negalima atkurti arba filtravimo priežastys nepaaiškintos. |
| Palyginimai | Sausis ir liepa palyginami naudojant suvestines ir aiškiai pažymėtą diagramą; atskiriama arbatpinigių suma nuo arbatpinigių procentinės dalies, o nulinės kelionių kainos aptariamos aiškiai. | Pateikiamas aiškiai pažymėtas palyginimas ir viena tinkama suvestinė. | Lyginami nesuderinami dydžiai arba neaiškiai nurodomi matavimo vienetai. |
| Šališkumas ir klaidinantys veiksniai | Aptariamas mokėjimo būdas (grynaisiais palikti arbatpinigiai nefiksuojami), kelionių kainos/ir trukmė, taip pat maža, nereprezentatyvi imtis. | Paaiškinamas bent vienas svarbus klaidinantis veiksnys arba imties ribotumas. | Koreliacija laikoma įrodymu, kad sezonas lemia arbatpinigių palikimą. |
| Atsakymas | Į visus tris klausimus atsakoma pateikiant įrodymų ir nurodant neapibrėžtumą; priimtinas ir atsakymas „įrodymų nepakanka“. | Į klausimus atsakoma pateikiant tam tikrų įrodymų. | Nepagrįstai daroma išvada, kad arbatpinigių daugiau paliekama žiemą/arba vasarą. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->