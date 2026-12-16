# Atkuriamas Azure ML SDK v2 eksperimentas

## Instrukcijos

Naudokite pamokos širdies nepakankamumo duomenis arba pasiūlykite kitą licencijuotą lentelinių duomenų
klasifikavimo duomenų rinkinį su aiškiai nurodytu tiksliniu kintamuoju ir prognozavimo laiku. Nenaudokite
privačių pacientų įrašų. Parenkite duomenų žodyną, šaltinio/licenciją/kontrolinę sumą,
mokymo/testavimo skaidinį ir pagrįskite, kodėl neįtraukėte duomenų nutekėjimą lemiančių požymių.

Paleiskite vietines schemos/ir užklausos duomenų naudingosios apkrovos patikras, o tada sukurkite SDK v2 AutoML užduotį su
aiškiai nurodytomis duomenų versijomis, validavimo metrika ir apribotais skaičiavimo/laiko nustatymais.
Paaiškinkite, kaip palygintumėte rezultatus su paprastu baziniu modeliu. Galutinio testavimo rinkinio
nenaudokite modeliams atrinkti.

Tik turėdami patvirtintą darbo sritį, reikiamus leidimus, kvotą ir biudžetą, vykdykite mokymą ir
užregistruokite pasirinktą modelį. Užfiksuokite šaltinio/skaidinio maišas, duomenų versiją, pirminės
ir antrinės užduoties ID, išspręstos aplinkos versiją, metriką ir modelio versiją.
Pasirenkamam valdomam HTTPS diegimui reikia atskiro biudžeto patvirtinimo, tinkamų
užklausos/ir atsakymo patikrų bei įrodymų apie ribotos apimties išteklių išvalymą. Paaiškinkite modelio ribotumus;
neteikite jo kaip klinikinės prognozavimo sistemos ir negarantuokite žymų tikslumo.

Jei prieigos neturite, pateikite vietinius įrodymus ir kiekvieną tiesioginį veiksmą pažymėkite kaip **užblokuotą**.
Sąžiningai pateiktas darbas neprisijungus gali atitikti mokymosi vertinimo kriterijus; tai nėra debesijos
priėmimas. Palyginkite savo darbą su [etaloniniu pavyzdžiu](solution/notebook.ipynb).

## Vertinimo kriterijai

| Kriterijus | Puikiai | Pakankamai | Reikia tobulinti |
| --- | --- | --- | --- |
| Duomenų/vertinimo planas | Nurodo licenciją ir kontrolinę sumą; pagrindžia požymių pasirinkimą, prognozavimo laiką, skaidinį, metriką ir bazinį modelį. | Apibrėžia tikslinį kintamąjį ir skaidinį, nurodo tam tikrus ribotumus. | Atskleidžia tikslinį kintamąjį/arba būsimą informaciją arba nenurodo duomenų kilmės. |
| SDK/atkuriamumas | Naudoja SDK v2, aiškiai nurodo versijas ir sėkmingai atlieka autonomines schemos/ir API patikras; užfiksuoja tiesioginės aplinkos duomenų kilmę arba aiškiai pažymi užblokuotus veiksmus. | Sukuria tinkamą užduotį ir užfiksuoja daugumą įvesčių. | Naudoja pasenusias API arba teigia, kad neatlikti veiksmai buvo sėkmingi. |
| Rezultatų | interpretavimas | Paaiškina neapibrėžtumą, klasių disbalansą ir atidėtojo testavimo rinkinio naudojimą, nežadėdamas garantuotų rezultatų. | Pateikia rezultatus ir nurodo ribotumą. |
| Laiko/sąnaudos ir veiksmai | Taiko mokymą be išlaidų, ribotos apimties paiešką, pasirenkamą modelio pateikimą ir pateikia ribotos apimties išteklių išvalymo patvirtinimą (arba aiškų neatlikto išvalymo planą). | Aprašo skaičiavimą ir išvalymą, bet neatsižvelgia į likusias sąnaudas. | Neapskaito mokamų išteklių sąnaudų arba siūlo plačios apimties ištrynimą. |

## Papildomas mokymasis (pasirinktinai)

„Microsoft“ [Generatyvinis DI pradedantiesiems](https://github.com/microsoft/generative-ai-for-beginners)
siūlo atskirą programų kūrimo kelią. Kaip nevertinamą skaitymo užduotį,
palyginkite ten pateiktus vertinimo klausimus su šios klasifikavimo užduoties metrikomis ir
atidėtuoju testavimo rinkiniu. Nepakeiskite Azure ML SDK v2 darbo eigos ir nediekite
papildomų išteklių šiam palyginimui atlikti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->