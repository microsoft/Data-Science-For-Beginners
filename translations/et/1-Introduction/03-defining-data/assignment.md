# Andmestike klassifitseerimine

## Juhised

Järgi selles ülesandes esitatud juhiseid, et tuvastada ja klassifitseerida andmed, kasutades igaüht järgmistest andmetüüpide paaridest:

**Struktuuritüübid**: Struktureeritud, poolstruktureeritud või struktureerimata

**Väärtustüübid**: Kvalitatiivne või kvantitatiivne 

**Allikatüübid**: Primaarne või sekundaarne

Ütle, kelle vaatenurgast lähtud ja milliseid välju klassifitseerid. Põhjenda iga valikut ühe lausega; võimalikud on nii eri tüüpi väljad kui ka põhjendatavad alternatiivid. Faililaiend üksi vastust ei määra.

1. Ettevõte on omandatud ja sellel on nüüd emaettevõte. Andmeteadlased on saanud emaettevõttelt klientide telefoninumbrite tabeli. 

Struktuuritüüp:

Väärtustüüp: 

Allikatüüp: 

---

2. Nutikell on kogunud selle kandja südame löögisageduse andmeid ning algandmed on JSON-vormingus.

Struktuuritüüp:

Väärtustüüp: 

Allikatüüp: 

---

3. Töötajate töörahulolu küsitlus, mis on salvestatud CSV-failina. 

Struktuuritüüp:

Väärtustüüp: 

Allikatüüp: 

---

4. Astrofüüsikud kasutavad kosmosesondi kogutud galaktikate andmebaasi. Andmed sisaldavad igas galaktikas olevate planeetide arvu.

Struktuuritüüp:

Väärtustüüp: 

Allikatüüp: 

---

5. Isikliku rahanduse rakendus kasutab API-sid kasutaja finantskontodega ühenduse loomiseks, et arvutada tema netoväärtus. Kasutaja näeb kõiki oma tehinguid ridade ja veergudena, arvutustabeliga sarnases vormingus.

Struktuuritüüp:

Väärtustüüp: 

Allikatüüp: 

## Hindamiskriteeriumid

Suurepärane | Piisav | Vajab parandamist
--- | --- | -- |
Klassifitseerib kõik viis stsenaariumi, selgitab välja tüübiga seotud valikuid ja uurija vaatenurka ning põhjendab mitmetimõistetavust | Esitab vähemalt kolme stsenaariumi kohta põhjendatavad klassifikatsioonid ja põhjendused | Esitab põhjendamata liigitusi või käsitleb vähem kui kolme stsenaariumi |

## Näidispõhjendused

1. **Kliendi telefoninumbrid**: struktureeritud arvutustabel; kvalitatiivsed tunnused; andmeid saavate analüütikute jaoks sekundaarsed. Telefoninumbritega aritmeetiliste tehete tegemisel pole mõtet.
2. **Kella näidud**: poolstruktureeritud JSON (või struktureeritud, kui kasutatakse kindlaksmääratud skeemi); kvantitatiivne südame löögisagedus koos ajaliste ajatemplitega; kandja jaoks primaarsed, kui ta kogub näite selle uuringu tarbeks, ja sekundaarsed uurija jaoks, kes kasutab neid uuesti.
3. **Töörahulolu küsitlus**: struktureeritud CSV; hindamisskaalade järjestuslikud kategooriad ja kvalitatiivne vabas vormis tekst. Hinded vajavad põhjendatud analüüsi; ei tohiks eeldada, et kategooriatevahelised kaugused on võrdsed. Küsitlust korraldava meeskonna jaoks primaarsed, hilisemal taaskasutamisel sekundaarsed.
4. **Galaktikate andmebaas**: struktureeritud tabel; kvantitatiivsed loendused ja kvalitatiivsed galaktikate tunnused; andmeid koguva missiooni uuringu jaoks primaarsed, teiste analüütikute jaoks sekundaarsed. See, kas mõõtmised tegelikult toetavad esitatud planeetide arvu, on eraldi andmekvaliteedi küsimus.
5. **Finantsrakendus**: struktureeritud tehingutabel, mis sisaldab kvantitatiivseid summasid, kvalitatiivseid kontotunnuseid ja ajalisi kuupäevi. Rakenduse analüüsi jaoks on need tavaliselt sekundaarsed, sest tehingud kogus pank.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->