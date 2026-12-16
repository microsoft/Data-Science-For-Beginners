# Suplanuokite ir įvertinkite mažo kodo klasifikavimo eksperimentą

## Instrukcijos

Naudokite pamokos duomenų rinkinį arba pasiūlykite licencijuotą, neprivatų lentelės formato duomenų rinkinį.
Aprašykite tikslinį kintamąjį, prognozavimo laiką, duomenų šaltinį,/licenciją, stulpelių tipus ir duomenų nutekėjimo
rizikas. Paruoškite atskirus mokymo ir galutinio testavimo duomenis ir pagrįskite vertinimo
metriką bei paprastą bazinį modelį.

Sukonfigūruokite (arba, jei neturite prieigos, aprašykite) ribotos apimties „Azure ML Studio AutoML“ užduotį:
versijuotus duomenis, mažiausiai nulį ir daugiausiai vieną/mokymo mazgą, vieną vienu metu vykdomą bandymą ir
aiškius laiko/bei bandymų apribojimus. Norint vykdyti užduotį realioje aplinkoje, reikia patvirtintos darbo srities, vaidmenų,
kvotos ir biudžeto. Užrašykite tik faktinių duomenų,/modelio,/aplinkos/ir užduoties ID bei metrikas
jei ją vykdėte; kitu atveju pažymėkite šiuos veiksmus kaip **negalimus atlikti**.

Valdomas HTTPS diegimas yra pasirinktinis ir jo biudžetas skaičiuojamas atskirai. Jei jį atliksite,
patikrinkite autentifikuotos užklausos/atsakymo struktūrą ir netaisyklingos įvesties apdorojimą, įvertinkite
galutinį atidėtą testavimo rinkinį nekeisdami parametrų ir patikrinkite, ar ištekliai tinkamai pašalinti. Paaiškinkite, kodėl
modelis nėra klinikinė priemonė. Netvirtinkite, kad konkretus algoritmas ar žyma yra
garantuoti.

## Vertinimo kriterijai

| Kriterijus | Puikiai | Pakankamai gerai | Reikia tobulinti |
| --- | --- | --- | --- |
| Duomenų sutartis | Nurodo licenciją,/duomenų šaltinį, tikrina schemą ir versijas, paaiškina prognozavimo laiką ir neįtrauktus duomenų nutekėjimo atvejus. | Apibrėžia tikslinį kintamąjį ir patikrina daugumą stulpelių. | Nenurodo kilmės arba įtraukia būsimos informacijos/nutekėjimą į tikslinį kintamąjį. |
| Eksperimentas | Atkuriami ribotos apimties nustatymai, pagrįstas validavimas,/galutinis atidėtas testavimo rinkinys ir bazinis modelis; pateikia vykdymo realioje aplinkoje įrodymus arba aiškiai nurodo kliūtis. | Aprašo pagrindinius nustatymus, tačiau neaptaria kai kurių apribojimų arba įrodymų. | Naudoja nekontroliuojamus numatytuosius nustatymus arba išgalvoja sėkmingą vykdymą. |
| Interpretavimas | Paaiškina metriką, klasių disbalansą, neapibrėžtumą ir priežastinio ryšio neįrodančius paaiškinimus. | Pateikia rezultatus ir nurodo vieną apribojimą. | Lyderių lentelės nugalėtoją laiko realaus pasaulio saugumo įrodymu. |
| Eksploatavimas | Pasirinktinis modelio pateikimas aptarnavimui yra autorizuotas; užfiksuotas išteklių pašalinimas pagal nustatytą apimtį ir likusios išlaidos arba sąžiningai nurodyta, kad tai suplanuota, bet neatlikta. | Apima išteklių pašalinimą, bet nepastebi kai kurių išteklių. | Neapskaito veikiančių išteklių arba siūlo ištrinti plačios apimties išteklius. |

## Papildomas mokymasis (pasirinktinai)

Perskaitykite „Microsoft“ medžiagą [„Generative AI for Beginners“](https://github.com/microsoft/generative-ai-for-beginners)
ir palyginkite turinio generavimą su lentelės formato klasifikavimo tikslinio kintamojo prognozavimu.
Ši atskira tema čia nevertinama ir nereikalauja papildomo diegimo;
šioje užduotyje apsiribokite klasikine „Azure ML Studio“.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->