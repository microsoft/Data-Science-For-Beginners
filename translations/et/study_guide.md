# Õppejuhend: kasvata enesekindlust andmetega

Tere tulemast! Andmeteaduse kogu valdkonda pole vaja mõista enne, kui
alustad. Alusta küsimusest, mis sind huvitab, lahenda üks väike näide,
ja kasuta õpitut parema küsimuse esitamiseks.

See juhend aitab sul navigeerida [20 õppetunni õppekavas](README.md#lessons).
See täiendab õppetunde, mitte ei asenda nende selgitusi,
andmestikke, viktoriine ega ülesandeid. Tee õppimise käigus oma märkmeid.

## Sissejuhatus

Andmeteadus kasutab vaatlusi küsimuste uurimiseks. Näiteks võib igapäevaste
temperatuuride loend aidata kirjeldada üht nädalat, kuid see ei selgita kõiki
ilma muutumise põhjuseid. Sama oluline kui koodi kirjutamise õppimine on oskus
eristada, mida andmed näitavad ja mida nende põhjal järeldada ei saa.

Liigud küsimustest ja vastutustundlikust andmekasutusest ettevalmistuse, diagrammide
ja suhtlemiseni. Hilisemates õppetundides tutvustatakse pilveteenuseid ja
masinõpet, kus programm õpib näidete põhjal mustreid. Alusta kohalike
tegevustega; alustamiseks pole Azure'i kontot vaja.

## Õpieesmärgid

Eesmärk on oma valikuid selgitada, mitte lihtsalt tulemust korrata. Kasulik
tulemus sisaldab küsimust, kasutatud andmeid, tehtud samme ja järelduse piiranguid.
oma järeldusest.

Kasuta järgmisi eesmärke oma edusammude kontrollimiseks. Kui mõni neist tundub veel võõras,
naase selle õppetunni juurde ja proovi enne edasiliikumist väiksemat näidet.

- **Esita kasulik küsimus**: Mõtle, mida soovid teada saada ja kas
  olemasolevad vaatlused aitavad sellele vastata.
- **Kasuta andmeid vastutustundlikult**: Kontrolli luba, privaatsust ja võimalikku kallutatust,
  st süstemaatilist moonutust andmetes või nende tõlgendamises.
- **Valmista vaatlused ette ja uuri neid**: Otsi puuduvaid väärtusi, võrdle rühmi ja
  vali küsimusele sobivad arvutused.
- **Selgita tulemust selgelt**: Vali sobiv diagramm, kirjelda selle ühikuid
  ning väldi väidet, et seos tõestab põhjuslikkust.
- **Tee oma töö korratavaks**: Salvesta piisavalt teavet, et keegi teine saaks
  samade andmete ja tarkvaraga sinu samme korrata.

## Olulised eelteadmised

Alusta [paigaldusjuhendist](INSTALLATION.md), seejärel käivita üks
[sissejuhatav näide](examples/README.md). Need väikesed programmid annavad sulle
võimaluse kontrollida seadistust enne pikema märkmiku avamist.

Märkmik ühendab selgitused käivitatavate koodilahtritega. Selle *kernel* on
protsess, mis käivitab koodi ja jätab väärtused lahtrite vahele meelde. Kerneli taaskäivitamine
ja lahtrite järjekorras käivitamine aitab märgata samme, mis kogemata
sõltuvad varasemast katsetusest.

- **Pythoni põhialused**: Harjuta väärtuste salvestamist, elementide loendi kasutamist ja
  funktsiooni väljakutsumist. Funktsioon on nimega toiming, mis võib võtta sisendeid ja tagastada
  tulemuse. 07. õppetund tugineb nendele ideedele, mitte ei õpeta kogu Pythonit.
- **Eraldi keskkond**: Kasuta kursuse dokumenteeritud Pythoni keskkonda,
  pakettide kogumit, mida hoitakse teistest projektidest eraldi. Järgi
  paigaldusjuhendis nimetatud toetatud versioone ja turvamärkust, selle asemel et
  paigaldada suvaliselt kättesaadavaid versioone.
- **Koht oma töö jaoks**: Hoia oma märkmed ja harjutuste koopiad
  näidislahendustest eraldi. Hargnemise jagamisel ära lisa sinna mandaate, privaatseid andmeid ega loodud
  väljundeid.

## Planeeri oma teekond

Kursus soovitab kümmet nädalat, kaks õppetundi nädalas. Käsitle seda
planeerimisabina, mitte tähtajana: statistika või uus programmeerimisvahend võib
vajada täiendavat õppesessiooni.

Tabelis on igale etapile väike saavutatav eesmärk. Tee ära ka
õppetunni enda tegevused; need lühikesed vahekontrollid ei asenda selle
ülesannet ega hindamisjuhiseid.

| Nädal | Õppetunnid | Kasulik vahe-eesmärk |
| --- | --- | --- |
| 1 | [01: Andmeteaduse määratlus](1-Introduction/01-defining-data-science/README.md) ja [02: Eetika](1-Introduction/02-ethics/README.md) | Sõnasta küsimus ja tee kindlaks, keda andmete kasutamine võib mõjutada. |
| 2 | [03: Andmete määratlus](1-Introduction/03-defining-data/README.md) ja [04: Statistika ja tõenäosus](1-Introduction/04-stats-and-probability/README.md) | Kirjelda andmestiku väärtuste tüüpe ja selgita üht kokkuvõtlikku näitajat põhjuslikkust väitmata. |
| 3 | [05: Relatsioonandmed](2-Working-With-Data/05-relational-databases/README.md) ja [06: Mitterelatsioonandmed](2-Working-With-Data/06-non-relational/README.md) | Selgita, millal sobivad küsimusega seotud tabelid või dokumendikujulised kirjed. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) ja [08: Ettevalmistus](2-Working-With-Data/08-data-preparation/README.md) | Laadi tabel, vaata puuduvaid väärtusi ja selgita üht puhastusotsust. |
| 5 | [09: Kogused](3-Data-Visualization/09-visualization-quantities/README.md) ja [10: Jaotused](3-Data-Visualization/10-visualization-distributions/README.md) | Võrdle rühmi ja näita, kuidas mõõtmised jaotuvad. |
| 6 | [11: Proportsioonid](3-Data-Visualization/11-visualization-proportions/README.md) ja [12: Seosed](3-Data-Visualization/12-visualization-relationships/README.md) | Märgista osa ja terviku võrdlus ning selgita, miks korrelatsioon ei tõesta põhjuslikkust. |
| 7 | [13: Tähenduslikud visualiseeringud](3-Data-Visualization/13-meaningful-visualizations/README.md) ja [14: Andmeteaduse elutsükkel](4-Data-Science-Lifecycle/14-Introduction/README.md) | Vali sihtrühmale sobiv diagramm ja märgi üles, kust andmed pärinevad. |
| 8 | [15: Analüüs](4-Data-Science-Lifecycle/15-analyzing/README.md) ja [16: Suhtlus](4-Data-Science-Lifecycle/16-communication/README.md) | Esita üks järeldus koos seda toetavate tõendite ja piirangutega. |
| 9 | [17: Pilvepõhimõisted](5-Data-Science-In-Cloud/17-Introduction/README.md) ja [18: Koodivaba masinõpe](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Selgita, millal on pilveressurssidest abi, ning tee kindlaks nendega seotud õigused, kulud ja koristamise vajadused. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) ja [20: Näited päriselust](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Erista treenimist (mustrite õppimine) järelduste tegemisest (treenitud mudeli kasutamine ennustuste tegemiseks)ning hinda päriselulist väidet. |

Alternatiivse diagrammikeele jaoks
[R-i visualiseerimisrada](3-Data-Visualization/R/README.md) käsitleb õppetunde 09–12.
Kasuta selle enda seadistusjuhiseid; töötav Pythoni keskkond ei paigalda R-i.

## Loo õppetunni rutiin

Sul on nüüd kursuse läbimiseks teekond. Korratav rutiin aitab hõlpsamini
aru saada, kas raskus tuleneb uuest ideest, andmetest või seadistusest.

Proovi igas õppetunnis sama järjestust. Viktoriinid annavad võimaluse märgata,
mida tuleks veel üle vaadata; need ei ole põhjus kiirustamiseks ega oma tempot
kellegi teise omaga võrdlemiseks.

1. **Tee õppetunni-eelne viktoriin** ja pane kirja tundmatud terminid.
2. **Loe õppetundi väikeste osadena**, ning selgita iga uut ideed oma sõnadega
   enne selle koodi kopeerimist.
3. **Käivita näide dokumenteeritud keskkonnas ja töökataloogis**.
   Töökataloog on kaust, mille abil lahendatakse suhtelised failiteed.
4. **Muuda üht sisendit ja ennusta tulemust**. Võrdle oma ennustust sellega,
   mis tegelikult juhtub, ja proovi enne lahenduse avamist ülesannet.
5. **Tee õppetunni-järgne viktoriin ja pane kirja lühike mõtisklus**: mis toimis,
   mis sind üllatas ja mida soovid uuesti vaadata.

Pooleli jäetud harjutuse lahter võib olla tahtlik. Kasuta õppetunni
juhiseid ja [kontrollimisjuhendit](VALIDATION.md) et eristada õppija
TODOt näitest, mis peaks muudatusteta töötama.

## Harjuta väikese arvutusega

Enne suurema andmestikuga töötamist proovi arvutust, mida saad käsitsi kontrollida.
Allpool olevad kolme linnu massid on **väljamõeldud harjutusväärtused grammides**, mitte
kursuse linnuandmestiku vaatlused ega näidis päris populatsioonist.

Käivita iga näide eraldi Pythoni lahtris. Iga plokk sisaldab vajalikke
sisendeid, seega saad seda ka iseseisvalt käivitada. Kõigepealt loendame vaatlused,
seejärel arvutame nende keskmise ja lõpuks muudame arvutuse korduskasutatavaks.

### 1. samm: loenda vaatlused

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Nurksulgudega luuakse *loend*, ehk väärtuste järjestatud kogum.
`len` loendab selle elemendid ja `print` kuvab tulemuse: `3`. Mõtle sellest kui
salvestuslehe mõõtmiste kokkuvõtmisele eelnevast loendamisest.

### 2. samm: arvuta keskmine

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Aritmeetiline *keskmine* on mõõtmiste summa jagatuna nende arvuga.
Siin `20 + 35 + 45` on `100`ning `100 / 3` on ligikaudu `33.3` grammi.
Võid ette kujutada ka kogumassi võrdset jagamist kolme vaatluse vahel.

Programm väljastab `Mean mass: 33.3 g`. Enne jutumärke olev `f` võimaldab
loogeliste sulgude sees oleva väärtuse teksti lisada; `:.1f` kuvab ühe kümnendkoha
. Kuvamisel ümardamine ei muuda salvestatud arvutust.

### 3. samm: kasuta arvutust uuesti

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` defineerib funktsiooni ja `masses` nimetab loendi, mis antakse sellele
väljakutsumisel. `return` tagastab arvutatud keskmise kutsujale. Tulemus on
endiselt `Mean mass: 33.3 g`, kuid nüüd saad sama toimingut taaskasutada mõne teise
grammides arvuliste mõõtmiste loendiga.

`if not masses` kontrollib, kas loend on tühi. Sellisel juhul
`raise ValueError(...)` peatub selge veateatega, selle asemel et nulliga jagada.
Tühi loend ei tähenda, et keskmine oleks null; see tähendab, et keskmist ei saa arvutada
esitatud vaatluste põhjal.

## Kõik kokku

Väike näide järgib sama mustrit nagu suurem analüüs: esita
küsimus, uuri vaatlusi, tee sobiv arvutus ja selgita,
mida tulemus tähendab. Diagramm või treenitud mudel lisab sellesse protsessi tööriistu;
see ei kaota vajadust otsustusvõime järele.

Kasuta seda tsüklit kursuse osade ühendamiseks. Luba, privaatsus ja võimalik
kallutatus on olulised kogu protsessi vältel ning ootamatu tulemus võib sind suunata tagasi algse
küsimuse juurde.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Diagramm kasutab Mermaidit, tekstipõhist diagrammivormingut, mida GitHub toetab.
Kui sinu lugeja kuvab joonise asemel lähtekoodi, loe samme nii:
küsimus, andmed, ettevalmistus, analüüs, suhtlus ja seejärel järgmine küsimus.

## Juhendatud harjutamine

Oled vaatlused kokku lugenud ja keskmise arvutanud. Muuda nüüd sisendeid,
et näha, millised tulemuse osad sõltuvad andmetest ja millised nende
järjestusest.

Ennusta iga muudatuse tulemus enne selle tegemist, seejärel käivita kolmas näide uuesti.
Hoia algsed väärtused märkmetes, et saaksid tulemusi võrrelda, selle asemel et
püüda neid mälu järgi meenutada.

1. Lisa `100` harjutusloendisse. Ennusta, kas keskmine suureneb või väheneb.
2. Taasta algsed väärtused ja järjestada need ümber kujule `[45, 20, 35]`. Ennusta,
   kas järjestuse muutmine muudab keskmist.
3. Proovi `mean_mass([])` pärast funktsiooni määratlemist. Loe veateadet
   ja selgita, miks nulli tagastamine oleks eksitav.
4. Kirjuta kaks lauset: üks, mis kirjeldab arvutatud keskmist, ja teine,
   mis selgitab, miks need väljamõeldud vaatlused ei kirjelda kõiki linde.

Järgmiseks proovi tegelike kursuse andmetega
[andmete laadimise ja analüüsi näiteid](examples/README.md). Enne väärtuse tõlgendamist kontrolli nende andmeallikat,
veergude kirjeldusi ja ühikuid.

## Lahenduse läbikäik

Pärast harjutuste proovimist võrdle oma arutluskäiku nende selgitustega.
Ootamatu tulemus on kasulik tõend: kontrolli sisendväärtusi ja
tehtud toimingut, enne kui eeldad, et vajad keerukamat meetodit.

Sama funktsioon käsitleb kahte esimest muudatust, sest võtab sisendiks loendi.
Kolmas muudatus kontrollib tahtlikult tühja sisendi tingimust; see
viga on ootuspärane ega tähenda, et paigaldus oleks katki.

- **Suurema vaatluse lisamine**: Summa muutub väärtuseks `200` ja arv on
  seega on keskmine `4`, `50.0 g`. Suurem väärtus võib keskmist
  märkimisväärselt muuta, mistõttu tasub uurida ka jaotust.
- **Järjestuse muutmine**: Summa ja arv jäävad `100` ning `3`, seega
  kuvatav keskmine ei muutu `33.3 g`.
- **Kõigi vaatluste eemaldamine**: Funktsioon tõstatab erindi `ValueError` koos teatega
  `Provide at least one mass in grams.` Enne keskmise arvutamist kogu või sisesta kehtivad vaatlused
  .
- **Piirangu selgitamine**: Võid kirjutada: „Nende kolme harjutuse
  väärtuse keskmine on ligikaudu 33,3 g. Need mõeldi selle harjutuse jaoks välja, seega ei
  tõesta need ühegi linnupopulatsiooni keskmist massi.“

## Teadmiste kontroll

Peatu ja selgita neid ideid koodi vaatamata. Oskus anda
lihtsas keeles selgitus näitab hästi, kas arvutus tundub sulle
mõistlik.

Kui vastus jääb ebaselgeks, pöördu väikese näite juurde, selle asemel et lisada rohkem
tööriistu. Saad oma arutluskäiku võrrelda allpool toodud soovituslike vastustega.

1. Miks ei tohiks tühi loend anda keskmiseks nulli?
2. Kui kaks mõõtmist kipuvad koos suurenema, kas see tõestab, et üks põhjustab
   teise muutumise?

<details>
<summary>Võrdle oma arutluskäiku</summary>

Tühi loend ei sisalda vaatlusi. Null on võimalik mõõdetud tulemus,
ei asenda puuduvaid tõendeid.

Ei. Seos võib kajastada muid mõjutegureid, seda, kuidas vaatlused
valiti, või juhust. Põhjusliku seose kindlakstegemiseks on vaja täiendavaid tõendeid ja
sobivat uuringukava.

</details>

## Tähista oma edusamme ja vali järgmine samm

Sul on õpitee, korduvkasutatav õppetundide rutiin ja väike arvutus
mida oskad selgitada ja kohandada. Hoia neist harjumustest kinni ka siis, kui andmestikud muutuvad suuremaks:
vaata sisend üle, kontrolli tehet ja sõnasta tulemuse piirangud.

Jätka järgmise õppekava õppetunniga enne, kui lisad veel ühe platvormi.
Pilvetegevused nõuavad eraldi õigusi ja ressursside korrastamist ning edukas
kohalik või automatiseeritud kontroll ei tõenda, et kõik majutatud teenused oleksid
sinu kontole kättesaadavad.

- **Süvenda teadmisi klassikalise masinõppe alal**: Jätka kursusega
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  kui soovid rohkem harjutada mudelite valimist ja hindamist.
- **Tutvu laiemate tehisintellekti kontseptsioonidega**: Kasuta kursust
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) et õppida tundma
  lähenemisviise, mis jäävad selle andmeteaduse kursuse teemadest väljapoole.
- **Tutvu generatiivse tehisintellektiga eraldi**: Kasuta kursust
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  süsteemide tundmaõppimiseks, mis loovad sisu. See valikuline lisateema ei asenda
  kursuse klassikalise Azure Machine Learningu õpperada.

Kui mõni samm ei toimi, vaata [tõrkeotsingu juhendit](TROUBLESHOOTING.md) ja
[tuge](SUPPORT.md), või küsi
[selleks mõeldud Discordi kanalis](https://aka.ms/foundry/discord).
Abi küsides lisa õppetund, käsk,
tarkvaraversioonid ja veateade, kuid eemalda sisselogimisandmed ja isikuandmed.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->