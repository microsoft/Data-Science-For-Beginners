# Korratav Azure ML SDK v2 katse

## Juhised

Kasutage õppetunni südamepuudulikkuse andmeid või valige mõni muu litsentsitud tabelandmestik
klassifitseerimiseks, millel on selgesõnaline sihtmuutuja ja ennustamise aeg. Ärge kasutage
isiklikke patsiendiandmeid. Koostage andmesõnastik ning märkige andmete allikas,/litsents,/kontrollsumma,
treeningu-/ja testandmete jaotus ning põhjendus, miks andmeleket põhjustavad tunnused välja jäeti.

Käivitage kohalikud skeemi-/ja koormusandmete testid ning koostage SDK v2 AutoML-i töö, milles on määratud
andmete versioonid, valideerimismõõdik ja piiratud arvutusressursside/kasutusaeg.
Selgitage, kuidas võrdleksite tulemusi lihtsa baasmudeliga. Ärge kasutage lõplikku testandmestikku
mudeli valimiseks.

Ainult kinnitatud tööruumi, õiguste, kvoodi ja eelarve olemasolul käivitage treenimine ning
registreerige valitud mudel. Salvestage andmete allika ja/jaotuse räside väärtused, andmeversioon ning ülem-
ja alamülesannete ID-d, lahendatud keskkonna versioon, mõõdik ja mudeli versioon.
Valikuline hallatav HTTPS-i juurutamine nõuab eraldi eelarvekinnitust, kehtivaid
päringu-/ja vastusekontrolle ning tõendeid piiratud ulatusega ressursside puhastamise kohta. Selgitage mudeli piiranguid;
ärge väitke, et tegu on kliinilise ennustussüsteemiga või et sildid on garanteeritud.

Kui juurdepääs puudub, esitage kohalikud tõendid ja märkige iga aktiivne samm **blokeerituks**.
Aus võrguühenduseta esitus võib vastata õpiväljundite hindamiskriteeriumidele; see ei tähenda pilvepõhist
vastuvõttu. Võrrelge oma tööd [viitelahendusega](solution/notebook.ipynb).

## Hindamiskriteeriumid

| Kriteerium | Suurepärane | Piisav | Vajab parandamist |
| --- | --- | --- | --- |
| Andmete/hindamise kavandamine | Viitab litsentsile ja kontrollsummale; põhjendab tunnuseid, ennustamise aega, jaotust, mõõdikut ja baasmudelit. | Määratleb sihtmuutuja ja andmete jaotuse ning toob välja mõned piirangud. | Sihtmuutuja või tulevikuteave lekib/andmestikku või andmete päritolu pole märgitud. |
| SDK/korratavus | Kasutab SDK v2, määrab versioonid selgesõnaliselt ning läbib võrguühenduseta skeemi-/ja API-kontrollid; salvestab töö käivitamisel tekkinud põlvnemisandmed või märgib sammud selgelt blokeerituks. | Koostab kehtiva töö ja salvestab enamiku sisenditest. | Kasutab aegunud API-sid või väidab, et käivitamata sammud läbisid kontrolli. |
| Tulemuste | tõlgendamine | Teatab tulemustest ja toob välja ühe piirangu. | Peab järjestusmõõdikuid kliinilise kehtivuse või põhjuslikkuse tõendiks. |
| Kulude/haldamine | Kasutab nullkuluga treenimist, piiratud otsingut, valikulist teenindamist ning piiratud ulatusega puhastamise tõendit (või sõnaselget plaani puhastamiseks, mida ei käivitatud). | Kirjeldab arvutuskulusid ja puhastamist, kuid jätab jääkkulud käsitlemata. | Jätab tasulised ressursid arvestamata või pakub välja ulatusliku kustutamise. |

## Valikuline lisalugemine

Microsofti [Generatiivne tehisintellekt algajatele](https://github.com/microsoft/generative-ai-for-beginners)
pakub eraldi rakenduste loomise õpperada. Hinnatava töö hulka mittekuuluva lugemisharjutusena
võrrelge selle hindamisküsimusi klassifitseerimisülesande mõõdikute ja
kõrvale jäetud testandmestikuga. Ärge asendage sellega Azure ML SDK v2 töövoogu ega juurutage
selle võrdluse jaoks lisavahendeid.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->