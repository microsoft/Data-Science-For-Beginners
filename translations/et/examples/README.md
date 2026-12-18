# Andmeteaduse näited algajatele

Tere tulemast näidete kataloogi! See lihtsate ja põhjalikult kommenteeritud näidete kogu aitab sul andmeteadusega algust teha, isegi kui oled täielik algaja.

## 📚 Mida siit leiad

Iga näide on iseseisev ja sisaldab järgmist:

- **Selged kommentaarid** mis selgitavad iga sammu
- **Lihtne ja loetav kood** mis tutvustab korraga üht mõistet
- **Seos tegeliku eluga** et mõistaksid, millal ja miks neid võtteid kasutada
- **Oodatav väljund** et teaksid, mida oodata

## 🚀 Alustamine

### Eeltingimused

Enne nende näidete käivitamist veendu, et sul on olemas:

- keskkond, mida kirjeldab [paigaldusjuhend](../INSTALLATION.md): CPython 3.13.5 on korratavate õppetundide jaoks soovitatav baasversioon; toetatud on ka Python 3.12 ja hooldatavad 3.13 paigad. Enne vanema kindla paigaversiooni valimist loe juhendi turvalisust puudutavat hoiatust.
- Põhiteadmised Pythoni skriptide käivitamisest

### Vajalike teekide paigaldamine

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Käivita näited

Skriptid leiavad komplekti kuuluvad andmestikud oma failide asukoha põhjal, nii et need töötavad nii hoidla juurkataloogist kui ka `examples`. Näiteks:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Näide 05 peatub pärast küsimuste tutvustamist. Kasuta `--no-pause` järelevalveta käivitamiseks. Näited 04 ja 05 loovad vastavalt neli meekookide diagrammi ja kaks linnudiagrammi; kui `--output-dir`, salvestatakse pildid aktiivsesse kataloogi. Ära lisa loodud diagramme versioonihaldusse. Ilma graafilise kasutajaliideseta arvutis määra enne käivitamist shellis `MPLBACKEND=Agg` .

Oodatavad kontrolltulemused: näide 01 kuvab keskmiseks **87.60** ja Diana parimaks tulemuseks **95**; näide 02 laadib **443 rida ja 13 veergu**; näide 03 tuvastab, et **ND** on **33 120 000 naela** 2012. aastal. Näites 05 on komplekti kuuluva andmestiku järgi kõige raskem lind kühmnokk-luik ja suurima tiibade siruulatusega kaljukotkas. Need on ajaloolise andmestiku tulemused, mitte praegused rahvaarvu- või tootmisnäitajad.

Käivita `python -m unittest discover -s scripts -p "test_examples.py"` hoidla juurkataloogist, et kontrollida skripte, töökatalooge, ümbersuunatud väljundit ja loodud PNG-faile.

## 📖 Näidete ülevaade

### 1. Tere maailm – andmeteaduse moodi

**Fail:** `01_hello_world_data_science.py`

Sinu esimene andmeteaduse programm! Õpid, kuidas:

- Laadida lihtne andmestik
- Kuvada oma andmete põhiteavet
- Väljastada oma esimene andmeteaduse tulemus

Sobib suurepäraselt täiesti algajatele, kes soovivad näha oma esimest andmeteaduse programmi töös.

---

### 2. Andmete laadimine ja uurimine

**Fail:** `02_loading_data.py`

Õpi andmetega töötamise põhialuseid:

- Loe andmeid CSV-failidest
- Vaata andmestiku esimesi ridu
- Hangi oma andmete kohta põhistatistikat
- Mõista andmetüüpe

See on sageli iga andmeteaduse projekti esimene samm!

---

### 3. Lihtne andmeanalüüs

**Fail:** `03_simple_analysis.py`

Tee oma esimene andmeanalüüs:

- Arvuta põhistatistikuid (aritmeetiline keskmine, mediaan, mood)
- Leia suurimad ja väikseimad väärtused
- Loenda väärtuste esinemiskordi
- Filtreeri andmeid tingimuste alusel

Vaata, kuidas oma andmete kohta lihtsatele küsimustele vastata.

---

### 4. Andmete visualiseerimise alused

**Fail:** `04_basic_visualization.py`

Loo oma esimesed visualiseeringud:

- Koosta lihtne tulpdiagramm
- Loo joondiagramm
- Koosta sektordiagramm
- Salvesta visualiseeringud piltidena

Õpi tulemusi visuaalselt esitama!

---

### 5. Tegelike andmetega töötamine

**Fail:** `05_real_world_example.py`

Pane kõik kokku terviklikus näites:

- Laadi hoidlast tegelikud andmed
- Uuri puuduvaid andmeid ja selgita sobivaid puhastusvalikuid
- Tee analüüs
- Loo tähenduslikke visualiseeringuid
- Tee järeldusi

See näide tutvustab sulle terviklikku töövoogu algusest lõpuni.

---

## 🎯 Kuidas neid näiteid kasutada

1. **Alusta algusest**: Näited on raskusastme järgi nummerdatud. Alusta näitega `01_hello_world_data_science.py` ja liigu järjest edasi.

2. **Loe kommentaare**: Igas failis on üksikasjalikud kommentaarid, mis selgitavad, mida kood teeb ja miks. Loe need hoolikalt läbi!

3. **Katseta**: Proovi koodi muuta. Mis juhtub, kui muudad mõnda väärtust? Tee asjad katki ja paranda need ära – nii õpidki!

4. **Käivita kood**: Käivita iga näide ja jälgi väljundit. Võrdle seda oma ootustega.

5. **Arenda edasi**: Kui oled näitest aru saanud, proovi seda oma ideede abil täiendada.

## 💡 Nõuandeid algajatele

- **Ära kiirusta**: Enne järgmise näite juurde liikumist võta aega, et igast näitest aru saada
- **Kirjuta kood ise**: Ära lihtsalt kopeeri ja kleebi. Koodi ise sisestades õpid ja jätad selle paremini meelde
- **Otsi tundmatute mõistete kohta teavet**: Kui kohtad midagi, millest sa aru ei saa, otsi selle kohta teavet internetist või põhikursuse materjalidest
- **Esita küsimusi**: Liitu [selleks mõeldud Discordi kanaliga](https://aka.ms/foundry/discord) kui vajad abi
- **Harjuta regulaarselt**: Püüa iga päev natuke koodi kirjutada, selle asemel et kord nädalas pikalt harjutada

## 🔗 Järgmised sammud

Pärast nende näidete läbimist oled valmis järgmiseks:

- Töötama läbi põhikursuse õppetunnid
- Proovima iga õppetunni kaustas olevaid ülesandeid
- Tutvuma Jupyteri märkmikega, et õppida põhjalikumalt
- Loome oma andmeteaduse projekte

## 📚 Lisamaterjalid

- [Põhikursus](../README.md) - Täielik 20 õppetunnist koosnev kursus
- [Õpetajatele](../for-teachers.md) - Kuidas seda õppekava klassiruumis kasutada
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Tasuta veebiõppematerjalid
- [Pythoni dokumentatsioon](https://docs.python.org/3/) - Ametlik Pythoni teatmematerjal

## 🤝 Kaasavõitlemine

Leidsid vea või sul on idee uue näite jaoks? Ootame sinu panust! Vaata palun meie [kaasamisjuhendit](../CONTRIBUTING.md).

---

**Head õppimist! 🎉**

Pea meeles: iga ekspert on kunagi olnud algaja. Liigu sammhaaval edasi ja ära karda eksida – vead on osa õppimisest!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->