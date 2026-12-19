# Vähese koodiga klassifitseerimiskatse kavandamine ja hindamine

## Juhised

Kasuta õppetunni andmestikku või paku välja litsentsitud, mitteprivaatne tabelandmestik.
Kirjelda sihtmuutujat, ennustamise aega, allikat/litsentsi, veergude tüüpe ja andmelekkega seotud
riske. Valmista ette eraldi treening- ja lõplik testandmestik ning põhjenda hindamis-
mõõdikut ja lihtsat baasmeetodit.

Konfigureeri (või juurdepääsu puudumisel dokumenteeri) piiratud Azure ML Studio AutoML-i töö:
versioonitud andmed, minimaalselt null/ja maksimaalselt üks treenimissõlm, üks samaaegne katse ning
selged ajalised ja/katsete piirangud. Reaalajas käivitamine nõuab heakskiidetud tööruumi, rolle,
kvooti ja eelarvet. Salvesta tegelikud andmete,/mudeli,/keskkonna/ja töö ID-d ning mõõdikud ainult
siis, kui käivitasid töö; muul juhul märgi need sammud **blokeerituks**.

Hallatud HTTPS-i juurutus on valikuline ja selle jaoks tuleb arvestada eraldi eelarvega. Kui selle teed,
kontrolli autentitud päringu/vastuse kuju ja vigaste sisendite käsitlemist, hinda
lõplikku eraldatud testandmestikku ilma mudelit ümber häälestamata ning kontrolli piiratud ulatusega ressursside puhastamist. Selgita, miks
mudel ei ole kliiniline tööriist. Ära väida, et konkreetne algoritm või silt on
garanteeritud.

## Hindamiskriteeriumid

| Kriteerium | Suurepärane | Piisav | Vajab parandamist |
| --- | --- | --- | --- |
| Andmeleping | Viitab litsentsile,/allikale, kontrollib skeemi ja versioone ning selgitab ennustamise aega ja välistatud andmeleket. | Määratleb sihtmuutuja ja kontrollib enamikku veerge. | Päritoluteave puudub või andmestik sisaldab tulevikust pärinevat/sihtmuutuja leket. |
| Katse | Korratavad, piiratud seaded, põhjendatud valideerimine,/eraldi hoitud testandmestik ja baasmeetod; jäädvustab tõendid käivitamise kohta või sõnastab selgesõnalised takistused. | Kirjeldab põhiseadeid, kuid jätab mõned piirangud või tõendid esitamata. | Kasutab kontrollimata vaikesätteid või väidab väljamõeldult, et käivitamine õnnestus. |
| Tõlgendamine | Selgitab mõõdikut, klasside tasakaalustamatust, ebakindlust ja põhjuslikkust mitte tõendavaid selgitusi. | Esitab tulemused ja ühe piirangu. | Käsitleb edetabeli võitjat tõendina reaalse maailma ohutuse kohta. |
| Toimingud | Valikuline teenindamine on heaks kiidetud; piiratud ulatusega puhastamine ja allesjäänud kulud on dokumenteeritud või on ausalt märgitud, et need on kavandatud, kuid tegemata. | Sisaldab puhastamisjuhiseid, kuid jätab mõne ressursi tähelepanuta. | Jätab töötavad ressursid arvestamata või soovitab ulatuslikku kustutamist. |

## Valikuline lisateave

Loe Microsofti materjali [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
et võrrelda sisu genereerimist tabelandmestiku klassifikatsioonisihtmuutuja ennustamisega.
Seda eraldi teemat siin ei hinnata ja see ei nõua täiendavat juurutamist;
keskendu selles ülesandes klassikalisele Azure ML Studiole.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->