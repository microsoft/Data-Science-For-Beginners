# Vormi andmete hindamine

Klient on katsetanud [lihtsat vormi](../../../../2-Working-With-Data/08-data-preparation/index.html) et koguda oma kliendibaasi kohta põhiandmeid. Nad on toonud oma tulemused teie juurde, et kontrolliksite kogutud andmeid. Saate avada `index.html` lehe brauseris, et vormi vaadata.

Teile on antud [CSV-kirjete andmestik](../../../../data/form.csv) mis sisaldab vormi sisestusi ja mõningaid lihtsaid visualiseeringuid. Klient märkis, et osa visualiseeringuid tundub vale, kuid ta ei tea, kuidas seda parandada. Saate seda uurida [ülesande märkmikus](assignment.ipynb).

## Juhised

Kasutage selle õppetunni võtteid, et teha vormi kohta soovitusi, mis aitavad koguda täpseid ja järjepidevaid andmeid. 

## Hindamiskriteeriumid

Väga hea | Piisav | Vajab parandamist
--- | --- | -- |
Tuvastab ebajärjekindlad osariikide/kuude väärtused ja vormi valideerimise probleemid, pakub ligipääsetavaid lahendusi, säilitab algväärtused ja selgitab puuduvaid/mitmetähenduslikke kirjeid | Leiab vähemalt kaks probleemi ja pakub usutavaid lahendusi, kuid põhjendused või mitmetähenduslike väärtuste käsitlemine on puudulik | Käsitleb iga erinevat kirjapilti uue kategooriana või kustutab vaikselt/oletatavad väärtused |

## Võrdluslahendus

HTML on **tahtlikult vigane näidis**, mitte kasutuselevõtuks mõeldud tootmisvorm. Käivitage ülesande märkmik sellest kataloogist, kasutades juurkausta Pythoni keskkonda; see laadib failist 10 rida ja 3 veergu `data/form.csv`.

Vaadake enne puhastamist kordumatuid `state` ja `birth_month` väärtusi. Vastendage kinnitatud lühendid ja osariikide täisnimed ühe kanoonilise väärtusega, normaliseerige tühikud/ja suurtähed ning kontrollige kuude väärtusi teadaoleva loendi alusel. Säilitage algsed veerud, märkige lahendamata väärtused ja võrrelge enne/ja pärast loendusi; kategooriate koguarv koos puuduvate väärtustega peab endiselt hõlmama kõiki kümmet rida. Ärge mõelge inimese osariiki ega sünnikuud välja.

Soovitage selgeid väljade silte, üheselt mõistetavaid vorminguid, sobivaid valiknuppe, klaviatuuriga kasutatavust ja kasulikke veateateid. Brauseripoolne valideerimine parandab kasutajale antavat tagasisidet, kuid päris rakenduses tuleb seda korrata ka serveris. Koguge ainult kindlaksmääratud eesmärgi jaoks vajalikku teavet. Esitage oma vastendus, muudetud diagrammid ja kolm põhjendatud soovitust vormi kohta; ärge esitage päris klientide andmeid.

## Põhimärkmiku ülesande võrdluslahendus

Eraldi lõpus oleva TODO jaoks failis `notebook.ipynb`, peab rida 13 säilitama `customer_id=13` ja `purchase_amount=150.00`, normaliseerima nime kujule `Diana Prince`, vastendama `U.S.A.` väärtuseks `USA`, ning märkima vanuse 250 puuduvaks, kuni see on täpsustatud. Lisage see `pd.concat` abil ja märkige mõlemad normaliseeritud nime vasted ülevaatamiseks; ärge jätke uut ostu kõrvale ega eeldage, et need kaks kirjet tähistavad üht ja sama inimest. Täielik vastus selgitab iga teisendust ja säilitab kõik 13 ID-d.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->