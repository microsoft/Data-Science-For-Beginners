# Väike diabeediuuring

Selles ülesandes töötame väikese diabeedihaigete andmestikuga, mis on võetud [siit](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Juhised

* Ava [ülesande märkmik](assignment.ipynb) Jupyteri märkmiku keskkonnas
* Täida kõik märkmikus loetletud ülesanded, nimelt:
   * [ ] Arvuta kõigi väärtuste keskmised ja dispersioonid
   * [ ] Joonista BMI, BP ja Y kastdiagrammid registreeritud SEX-kategooria järgi; ära järelda selle koodi põhjal soolist identiteeti
   * [ ] Milline on muutujate Age, Sex, BMI ja Y jaotus?
   * [ ] Testi erinevate muutujate ja haiguse progresseerumise vahelist korrelatsiooni (Y)
   * [ ] Kasuta kahepoolset Welchi testi, et võrrelda Y keskmist kahe registreeritud SEX-kategooria vahel; esita teststatistik, p-väärtus ja piirangud

Käivita selle tunni kataloogist, kasutades juurkausta Pythoni keskkonda. Kaasasolevas andmestikus on **442 rida ja 11 veergu**. Y on kvantitatiivne haiguse progresseerumise mõõdik ühe aasta möödudes. SEX on kategooriline muutuja vaatamata arvulisele kodeeringule, seega pole selle aritmeetiline keskmine tähenduslik füüsikaline suurus. S5 on seerumi triglütseriidide logaritm ja S6 veresuhkur.

## Võrdlustulemus

See [lahenduse märkmik](solution/assignment.ipynb) käivitub selle `solution` kataloogist. BMI ja S5 on tunnustest Y-ga kõige tugevamalt positiivselt korreleerunud. Welchi test annab ligikaudu `p = 0.3674`: eelnevalt valitud 0,05 lävendil on see ebapiisav tõend selle kohta, et Y keskmised erinevad, kuid see ei tõesta keskmiste võrdsust ega anna tõendeid põhjusliku seose kohta. Üksnes histogrammid ei tõesta, et andmed järgivad kindlat jaotusperekonda. See ajalooline vaatluslik harjutus ei ole kliiniline nõuanne.
   
## Hindamiskriteeriumid

Suurepärane | Piisav | Vajab parandamist
--- | --- | -- |
Kõik nõutud ülesanded on täidetud, graafiliselt illustreeritud ja selgitatud | Enamik ülesandeid on täidetud, graafikute selgitused või neist tehtud järeldused ja/või saadud väärtused puuduvad | Täidetud on ainult põhiülesanded, näiteks keskmise arvutamine/dispersiooni arvutamine ja lihtsad graafikud; andmete põhjal järeldusi ei tehta

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->