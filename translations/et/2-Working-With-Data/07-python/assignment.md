# Pythoni andmetöötluse ülesanne

Selles ülesandes palume teil täiendada koodi, mille arendamist alustasime oma ülesannetes. Ülesanne koosneb kahest osast:

## COVID-19 leviku modelleerimine

 - [ ] Joonistage märkmiku nelja päeva teatatud juhtude kasvusuhe 5–6 riigi kohta samadel kuupäevadel; märkige, et see on ligikaudne näitaja, mitte valideeritud Rₜ hinnang
 - [ ] Vaadake, kuidas surmade ja paranemiste arv korreleerub nakatunute arvuga.
 - [ ] Võrrelge nihkega juhtude/ja surmade kõveraid ning arutlege teatamise viivituste ja anomaaliate üle. Selgitage, miks koondkõverate põhjal ei saa kindlaks teha ühe inimese haiguse kestust.
 - [ ] Arvutage kirjeldav teatatud surmade/ja teatatud juhtude suhtarv, käsitledes nulli/ja puuduvate väärtuste juhtumeid selgesõnaliselt. Selgitage, miks see ei ole nakkuse suremusmäär ning kuidas juhtude mittetäielik tuvastamine ja jälgimine seda mõjutavad.

## COVID-19 artiklite analüüs

- [ ] Koostage eri ravimite koosesinemismaatriks ja vaadake, millised ravimid esinevad sageli koos (st neid mainitakse samas abstraktis). Saate muuta ravimite ja diagnooside koosesinemismaatriksi koostamise koodi.
- [ ] Visualiseerige see maatriks soojuskaardina.
- [ ] Lisaväljakutsena visualiseerige ravimite koosesinemist, kasutades [akorddiagrammi](https://en.wikipedia.org/wiki/Chord_diagram). [See teek](https://pypi.org/project/chord/) võib aidata teil akorddiagrammi joonistada.
- [ ] Teise lisaväljakutsena eraldage eri ravimite annused (näiteks **400 mg** väljendist *võta iga päev 400 mg klorokiini*) regulaaravaldiste abil ning koostage andmeraamistik, mis näitab eri ravimite erinevaid annuseid. **Märkus**: arvestage arvväärtustega, mis asuvad teksti sees ravimi nimetuse vahetus läheduses.

## Hindamiskriteeriumid

Suurepärane | Piisav | Vajab parandamist
--- | --- | -- |
Täidab kõik neli aegridade ülesannet ja ravimite koosesinemise/soojuskaardi ülesande, kirjeldab sisendandmete päritolu ja piiranguid ning kontrollib oluliste invariantide kehtivust | Täidab vähemalt neli põhiülesannet, koostab loetavad joonised ja kirjeldab mõningaid piiranguid | Vähem kui neli põhiülesannet või meditsiinilised/põhjuslikud järeldused, mida need andmed ei toeta |

Lisaväljakutsed on valikulised ja nende täitmine pole täispunktide saamiseks vajalik. Kasutage vaikimisi sünteetilisi abstrakte või selgesõnaliselt tuvastatud CORD-19 tegelikku väljalaset; ärge esitage sünteetilisi tulemusi kunagi biomeditsiiniliste leidudena.

## Kontrollid

Ravimite/koosesinemise korral moodustage binaarne esinemismaatriks `present = df[medications].gt(0).to_numpy(dtype=int)` ja arvutage `present.T @ present`. Tulemuseks on 11 × 11 maatriks, mis on sümmeetriline ja mittenegatiivne ning mille diagonaal võrdub iga ravimit mainivate abstraktide arvuga. Ühes abstraktis korduvad mainimised lähevad arvesse ainult üks kord.

COVID-19 puhul peab iga riigi/kuupäevapõhine koondnäitaja võrduma selle provintside ridade summaga. Jätke kasvusuhte aknad puuduvaks, kui nimetaja on null või teatatud väärtust on negatiivse paranduse tõttu muudetud. Esitage tegelikud andmestiku väljavõtte kuupäevad ning eristage ajaloolisi teatatud arve praegusest olukorrast. Ebakindluse hea selgitus on olulisem kui visuaalselt sujuv kõver.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->