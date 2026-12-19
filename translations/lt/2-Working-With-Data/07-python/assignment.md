# Python duomenų apdorojimo užduotis

Šioje užduotyje paprašysime jūsų išplėtoti kodą, kurį pradėjome kurti ankstesnėse užduotyse. Užduotį sudaro dvi dalys:

## COVID-19 plitimo modeliavimas

 - [ ] Pavaizduokite 5–6 šalių keturių dienų registruotų atvejų augimo santykį tomis pačiomis datomis; nurodykite, kad tai tik pakaitinis rodiklis, o ne patvirtintas Rₜ įvertis
 - [ ] Pažiūrėkite, kaip mirčių ir pasveikimų skaičius koreliuoja su užsikrėtusiųjų skaičiumi.
 - [ ] Palyginkite paslinktas atvejų/ir mirčių kreives, aptarkite registravimo vėlavimus bei anomalijas. Paaiškinkite, kodėl pagal agreguotas kreives negalima nustatyti, kiek truko konkretaus žmogaus liga.
 - [ ] Apskaičiuokite aprašomąjį registruotų mirčių/ir registruotų atvejų santykį, aiškiai apdorodami nulines/ir trūkstamas reikšmes. Paaiškinkite, kodėl tai nėra mirtingumo nuo infekcijos rodiklis ir kaip nevisiškas atvejų nustatymas bei stebėsena jį veikia.

## COVID-19 straipsnių analizė

- [ ] Sukurkite skirtingų vaistų bendro pasireiškimo matricą ir pažiūrėkite, kurie vaistai dažnai pasitaiko kartu (t. y. paminėti vienoje santraukoje). Galite modifikuoti vaistų ir diagnozių bendro pasireiškimo matricos sudarymo kodą.
- [ ] Pavaizduokite šią matricą šilumos žemėlapyje.
- [ ] Kaip papildomą užduotį galite pavaizduoti vaistų bendrą pasireiškimą naudodami [akordų diagramą](https://en.wikipedia.org/wiki/Chord_diagram). [Ši biblioteka](https://pypi.org/project/chord/) gali padėti nubraižyti akordų diagramą.
- [ ] Kaip dar vieną papildomą užduotį išskirkite skirtingų vaistų dozes (pavyzdžiui, **400mg** pavyzdyje *kasdien vartoti 400mg chlorokvino*) naudodami reguliariąsias išraiškas ir sukurkite duomenų lentelę, kurioje būtų nurodytos skirtingų vaistų dozės. **Pastaba**: atsižvelkite į skaitines reikšmes, esančias tekste netoli vaisto pavadinimo.

## Vertinimo kriterijai

Puikiai | Pakankamai | Reikia tobulinti
--- | --- | -- |
Atlieka keturias laiko eilučių užduotis ir sudaro vaistų bendro pasireiškimo/šilumos žemėlapį, nurodo duomenų šaltinį ir apribojimus bei patikrina prasmingas invariantines savybes | Atlieka bent keturias pagrindines užduotis, pateikia įskaitomus grafikus ir nurodo kai kuriuos apribojimus | Atlieka mažiau nei keturias pagrindines užduotis arba pateikia medicinines/priežastines išvadas, nepagrįstas šiais duomenimis |

Papildomos užduotys neprivalomos ir nebūtinos norint gauti visą įvertinimą. Naudokite numatytąsias sintetines santraukas arba aiškiai nurodytą tikrą CORD-19 leidimą; niekada nepateikite sintetinių rezultatų kaip biomedicininių išvadų.

## Kontroliniai patikrinimai

Vaistų/bendro pasireiškimo atveju sudarykite dvejetainę buvimo matricą `present = df[medications].gt(0).to_numpy(dtype=int)` ir apskaičiuokite `present.T @ present`. Rezultatas yra 11 × 11 dydžio, simetriškas ir neneigiamas, o jo įstrižainės reikšmės lygios santraukų, kuriose paminėtas kiekvienas vaistas, skaičiui. Pakartotiniai paminėjimai vienoje santraukoje skaičiuojami tik vieną kartą.

COVID-19 atveju kiekvienos šalies/datos agreguota reikšmė turi būti lygi tos šalies provincijų eilučių sumai. Augimo santykio laiko langų reikšmes palikite trūkstamas, kai vardikliai lygūs nuliui arba koreguoti registravimo duomenys yra neigiami. Nurodykite tikrąsias momentinės duomenų kopijos datas ir atskirkite istorinius registruotus skaičius nuo dabartinės padėties. Geras neapibrėžtumo paaiškinimas svarbesnis už vizualiai glotnią kreivę.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->