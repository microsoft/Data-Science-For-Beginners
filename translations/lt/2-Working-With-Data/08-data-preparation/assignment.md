# Duomenų iš formos vertinimas

Klientas išbandė [nedidelę formą](../../../../2-Working-With-Data/08-data-preparation/index.html) pagrindiniams duomenims apie savo klientų bazę rinkti. Jis pateikė jums savo išvadas, kad patikrintumėte surinktus duomenis. Norėdami peržiūrėti formą, galite naršyklėje atidaryti `index.html` puslapį.

Jums pateiktas [CSV įrašų duomenų rinkinys](../../../../data/form.csv) su formos įrašais ir keliomis pagrindinėmis vizualizacijomis. Klientas pastebėjo, kad kai kurios vizualizacijos atrodo neteisingai, tačiau nežino, kaip tai ištaisyti. Galite jį peržiūrėti [užduoties užrašinėje](assignment.ipynb).

## Instrukcijos

Pasitelkite šioje pamokoje taikomus metodus ir pateikite rekomendacijų, kaip patobulinti formą, kad joje būtų surenkama tiksli ir nuosekli informacija. 

## Vertinimo kriterijai

Puikiai | Pakankamai | Reikia tobulinti
--- | --- | -- |
Nustato nenuoseklias valstijų/ir mėnesių reikšmes bei formos tikrinimo problemas, siūlo prieinamus pataisymus, išsaugo neapdorotas reikšmes ir paaiškina trūkstamus/arba dviprasmiškus įrašus | Randa bent dvi problemas ir pasiūlo tikėtinus pataisymus, tačiau nepateikia pagrindimo arba neaptaria dviprasmybių | Kiekvieną skirtingą rašybos variantą laiko nauja kategorija arba tyliai pašalina/spėjamas reikšmes |

## Pavyzdinis sprendimo būdas

HTML yra **tyčia su trūkumais pateiktas pavyzdys**, — tai nėra gamybinė forma, kurią reikėtų naudoti. Šiame kataloge paleiskite užduoties užrašinę naudodami pagrindinę Python aplinką; ji įkelia 10 eilučių ir 3 stulpelius iš `data/form.csv`.

Peržiūrėkite unikalias `state` ir `birth_month` reikšmes prieš valydami duomenis. Patikrintas santrumpas ir pilnus valstijų pavadinimus suvienodinkite pagal vieną kanoninę reikšmę, normalizuokite tarpus/ir raidžių registrą, o mėnesius tikrinkite pagal žinomą sąrašą. Išsaugokite neapdorotus stulpelius, pažymėkite neišspręstas reikšmes ir palyginkite įrašų skaičius prieš ir/po pakeitimų; kategorijų sumos ir trūkstami įrašai kartu vis tiek turi sudaryti visas dešimt eilučių. Neišgalvokite asmens valstijos ar gimimo mėnesio.

Rekomenduokite aiškias laukų etiketes, suprantamus formatus, tinkamus pasirinkimo valdiklius, galimybę naudotis klaviatūra ir naudingus klaidų pranešimus. Naršyklės tikrinimas padeda pateikti grįžtamąjį ryšį, tačiau tikroje programoje jį reikia pakartoti serveryje. Rinkite tik informaciją, kurios reikia aiškiai nurodytam tikslui. Pateikite savo susiejimą, pataisytas diagramas ir tris pagrįstas rekomendacijas dėl formos; nepateikite tikrų klientų duomenų.

## Pagrindinės užrašinės užduoties sprendimo pavyzdys

Atskiro galutinio TODO punkto atveju `notebook.ipynb`, 13-oje eilutėje turi likti `customer_id=13` ir `purchase_amount=150.00`, vardą normalizuokite į `Diana Prince`, susiekite `U.S.A.` su `USA`ir pažymėkite 250 metų amžių kaip trūkstamą duomenį, kol bus patikslinta. Pridėkite šį įrašą naudodami `pd.concat` ir pažymėkite peržiūrai abu įrašus, kurių vardai po normalizavimo sutampa; neišmeskite naujo pirkimo ir nemanykite, kad abu įrašai priklauso tam pačiam asmeniui. Išsamiame atsakyme paaiškinamas kiekvienas pakeitimas ir išsaugomi visi 13 ID.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->