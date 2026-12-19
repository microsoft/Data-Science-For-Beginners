# Andmestiku hindamine

Klient pöördus teie meeskonna poole palvega uurida New Yorgi taksokliendi hooajalisi kulutamisharjumusi.

Nad tahavad teada: **Kas New Yorgi kollaste taksode reisijad jätavad juhtidele talvel või suvel rohkem jootraha?**

Teie meeskond on andmeteaduse elutsükli [andmete kogumise](README.md#capturing) etapis ning teie ülesanne on andmestikuga tegeleda. Teile on antud märkmik ja [andmed](../../../../data/taxi.csv) uurimiseks.

Selles kataloogis on [märkmik](notebook.ipynb) mis kasutab Pythoni kollaste taksode sõiduandmete laadimiseks allikast [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Taksiandmete faili saate avada ka tekstiredaktoris või tabelarvutustarkvaras, näiteks Excelis.

## Juhised

- Hinnake, kas selle andmestiku andmed aitavad küsimusele vastata.
- Tutvuge [NYC Open Data kataloogiga](https://data.cityofnewyork.us/browse). Tuvastage täiendav andmestik, mis võiks aidata kliendi küsimusele vastata.
- Kirjutage kolm küsimust, mida esitaksite kliendile probleemi täpsustamiseks.

Vaadake [andmesõnastikku](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) ja [kasutusjuhendit](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) lisateabe saamiseks.

## Hindamiskriteeriumid

| Kriteerium | Suurepärane | Piisav | Vajab parandamist |
| --- | --- | --- | --- |
| Andmete sobivus | Kontrollib kuupäevi, ühikuid, puuduvaid väärtusi ja 200-realist valimit; eristab seda valimit kõigist NYC sõitudest. Selgitab, et registreeritud jootrahad ei hõlma sularahas antud jootraha. | Kontrollib kuupäevi ja asjakohaseid veerge; toob välja vähemalt ühe piirangu. | Eeldab kontrollimata, et valim esindab kõiki sõite. |
| Täiendavad tõendid | Viitab täiendavale andmestikule ning selgitab selle ühendusvõtmeid, katvust ja seda, kuidas see aitaks küsimusele vastata. | Tuvastab asjakohase andmestiku ja selgitab selle otstarvet. | Ei esita allikat või seost küsimusega. |
| Sidusrühma küsimused | Esitab kolm eri küsimust, mis käsitlevad mõiste „rohkem” tähendust (summa või protsendina), sihtrühma/, ajavahemikku ja kavandatavat otsust. | Esitab kolm asjakohast küsimust, mis osaliselt kattuvad. | Esitab vähem kui kolm asjakohast küsimust. |
| Järeldus | Põhjendab, kas on vaja täiendavaid tõendeid, väitmata, et hooajalisusel on põhjuslik mõju. | Esitab järelduse koos piirangu kirjeldusega. | Väidab põhjendamatult, kummal aastaajal jäetakse rohkem jootraha. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->