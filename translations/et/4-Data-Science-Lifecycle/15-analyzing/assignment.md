# Vastuste otsimine

See on eelmise tunni [ülesande](../14-Introduction/assignment.md)jätk, kus heitsime andmestikule lühikese pilgu. Nüüd uurime andmeid põhjalikumalt.

Küsimus, millele klient vastust soovib, on taas järgmine: **Kas New Yorgi kollaste taksode reisijad annavad juhtidele talvel või suvel rohkem jootraha?**

Teie meeskond on andmeteaduse elutsükli [analüüsi](README.md) etapis. Teie ülesanne on teha andmestikule esialgne andmeanalüüs. Teile on antud märkmik ja andmestik, mis sisaldab 200 taksosõitu 2019. aasta jaanuarist ja juulist.

## Juhised

Selles kataloogis on [märkmik](assignment.ipynb) ja andmed, mille on esitanud [Taksode ja limusiinide komisjon](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Andmete kohta lisateabe saamiseks tutvuge [andmestiku sõnastikuga](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) ja [kasutusjuhendiga](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .


Kasutage selles tunnis käsitletud tehnikaid, et teha märkmikus ise esialgne andmeanalüüs (soovi korral lisage lahtreid) ning vastake järgmistele küsimustele:

- Millised muud andmetes leiduvad tegurid võivad jootraha suurust mõjutada?
- Milliseid veerge pole tõenäoliselt kliendi küsimustele vastamiseks vaja?
- Kas senise info põhjal näib, et andmed annavad tõendeid jootraha hooajalise varieerumise kohta?


## Hindamiskriteeriumid

| Kriteerium | Suurepärane | Piisav | Vajab parandamist |
| --- | --- | --- | --- |
| Taasesitatav andmete uurimine | Märkmikku saab käivitada sellest kataloogist; selles kontrollitakse 200 rida, kuupäevi, puuduvaid väärtusi ja mõõtühikuid ning dokumenteeritakse kõik andmete filtreerimised. | Kood töötab ja sisaldab põhilisi kokkuvõtteid. | Tulemusi ei saa taasesitada või filtreerimised on selgitamata. |
| Võrdlused | Võrdleb jaanuari ja juulit kokkuvõtete ning pealkirjastatud graafiku abil; eristab jootraha summat jootraha protsendist ja käsitleb nullhinnaga sõite selgesõnaliselt. | Esitab pealkirjastatud võrdluse ühe sobiva kokkuvõtte abil. | Võrdleb omavahel ühildamatuid näitajaid või jätab mõõtühikud ebaselgeks. |
| Kallutatus ja segavad tegurid | Käsitleb makseviisi (sularahas antud jootraha ei kajastu andmetes), sõiduhindu/sõitude pikkust ja väikest, mitteesinduslikku valimit. | Selgitab vähemalt üht asjakohast segavat tegurit või valimi piirangut. | Käsitleb korrelatsiooni tõendina selle kohta, et aastaaeg põhjustab jootraha andmist. |
| Vastus | Vastab tõenditele ja ebakindlusele tuginedes kõigile kolmele küsimusele; vastus „tõendeid pole piisavalt” on sobiv. | Vastab küsimustele ja esitab mõningaid tõendeid. | Järeldab põhjendamatult, et jootraha on suurem kas talvel/või suvel. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->