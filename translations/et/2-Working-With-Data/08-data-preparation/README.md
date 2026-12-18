# Andmetega töötamine: andmete ettevalmistamine

|![ Visuaalse märkmelehe autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Andmete ettevalmistamine – _Visuaalse märkmelehe autor [@nitya](https://twitter.com/nitya)_ |

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Olenevalt allikast võib algandmetes olla ebakõlasid, mis muudavad analüüsi ja modelleerimise keeruliseks. Teisisõnu võib neid andmeid pidada „mustaks“ ning need tuleb puhastada. Selles õppetunnis käsitletakse andmete puhastamise ja teisendamise võtteid, et tulla toime puuduvate, ebatäpsete või mittetäielike andmetega. Õppetunnis kasutatakse Pythoni ja Pandase teeki ning teemasid [demonstreeritakse märkmikus](notebook.ipynb) selles kataloogis.

Kasutage juurkataloogi Pythoni nõudeid ja käivitage märkmik selle õppetunni kataloogist. Märkmik tekitab tahtlikult vea `TypeError` summeerides massiivi, mis sisaldab `None`; lugege selgitust ja jätkake seejärel järgmise lahtriga. See üksik lahter on märgendatud `raises-exception` piiratud valideerimiseks. Ainult kommentaare sisaldavad harjutuslahtrid ja viimane TODO jäävad õpilasele lahendamiseks, mitte ei ole valmis lahendused.

Määrake täidetud veerud selgesõnaliselt, näiteks `df['age'] = df['age'].fillna(df['age'].median())`. Ärge kasutage `df['age'].fillna(..., inplace=True)`: valitud Series-objekti muutmine ei uuenda selle emaobjekti usaldusväärselt, eriti Pandase Copy-on-Write'i korral. Edasi- ja/tagasitäitmisel kasutatakse `.ffill()` ja `.bfill()`; kasutage neid ainult siis, kui ridade järjestus on tähenduslik.

Peaaegu duplikaatide puhul `.str.strip()` kärbib ainult otstest tühikud; `.str.replace(r'\s+', ' ', regex=True).str.strip()` eemaldab ka korduvad tühikud teksti seest. Ühesugused nimed võivad vajada ülevaatamist, kuid need **ei ole kordumatud isikutunnused**. Märkmik märgib võimalikud vasted ülevaatamiseks ning säilitab erinevad ID-d ja ostukirjed, selle asemel et inimesi vaikselt kustutada.

## Õpieesmärgid ja eeldused

Pärast õppetundi 07 oskate kontrollida puuduvaid väärtusi, valida puhastusstrateegia ja seda põhjendada ning eristada duplikaatkirjet võimalikust sama nimega inimesest. Juurkataloogi Pythoni keskkonnas on vajalikud teegid olemas; teenusekontot pole vaja. Säilitage algsed väärtused ja selgitage iga teisendust, et teine inimene saaks teie otsused üle vaadata.

## Andmete puhastamise tähtsus

- **Kasutamise ja taaskasutamise lihtsus**: Kui andmed on korralikult korrastatud ja normaliseeritud, on neid lihtsam otsida, kasutada ja teistega jagada.

- **Järjepidevus**: Andmeteaduses tuleb sageli töötada mitme andmestikuga, mis pärinevad eri allikatest ja tuleb omavahel ühendada. Kui iga andmestik on ühtlustatud sama standardi järgi, jäävad andmed kasulikuks ka siis, kui need üheks andmestikuks liidetakse.

- **Mudeli kvaliteet**: Asjakohane puhastamine võib mudeli kvaliteeti parandada; põhjendamatu väärtuste asendamine või kustutamine võib aga kallutatust tekitada. Õpitud eeltöötlus tuleb sobitada ainult treeningandmetega ning selle mõju hinnata, mitte eeldada, et iga puhastusetapp aitab.

## Levinud puhastamise eesmärgid ja strateegiad

- **Andmestiku uurimine**: Andmete uurimine, mida käsitletakse [hilisemas õppetunnis](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) võib aidata leida andmeid, mida on vaja puhastada. Andmestiku väärtuste visuaalne vaatlemine aitab kujundada ootusi selle kohta, millised ülejäänud andmed välja näevad, või märgata lahendatavaid probleeme. Uurimine võib hõlmata lihtsaid päringuid, visualiseeringuid ja valimite vaatlemist.

-  **Vormindamine**: Olenevalt allikast võib andmete esitusviis olla ebaühtlane. See võib muuta väärtuste otsimise ja esitamise keeruliseks: väärtus on küll andmestikus olemas, kuid seda ei kuvata visualiseeringutes ega päringutulemustes õigesti. Levinud vormindusprobleemid on seotud tühikute, kuupäevade ja andmetüüpidega. Vormindusprobleemide lahendamine jääb tavaliselt andmete kasutajate ülesandeks. Näiteks võivad kuupäevade ja arvude esitamise standardid riigiti erineda. 

- **Duplikaadid**: Korduvad read võivad tekkida juhusliku korduva importimise, õiguspäraselt korduva sündmuse või üks-mitmele ühendamise tõttu. Enne millegi eemaldamist määratlege, mida üks kirje tähistab. Kontrollige tunnuseid ja koondsumma väärtusi, et eristada duplikaatkirjeid korduvatest väärtustest.

- **Puuduvad andmed**: Puuduvad andmed võivad põhjustada ebatäpsusi ning nõrku või kallutatud tulemusi. Mõnikord saab need parandada andmete uuesti laadimisega, puuduvaid väärtusi arvutuste ja Pythoni koodiga täites või väärtuse koos vastavate andmetega lihtsalt eemaldades. Andmete puudumiseks on palju põhjuseid ning puuduva väärtuse lahendamise viis võib sõltuda sellest, kuidas ja miks see algselt puudu jäi. 

## DataFrame'i teabe uurimine
>
> **Õpieesmärk:** Selle alajaotuse lõpuks peaksite oskama leida üldist teavet Pandase DataFrame'ides talletatud andmete kohta.

Kui olete andmed Pandasesse laadinud, on need enamasti DataFrame'is(vaadake eelmist [õppetundi](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) üksikasjaliku ülevaate saamiseks). Kui teie DataFrame sisaldab aga 60 000 rida ja 400 veergu, siis kust alustada, et saada aimu, milliste andmetega töötate? Õnneks [pandas](https://pandas.pydata.org/) pakub käepäraseid tööriistu, millega saab kiiresti uurida DataFrame'i üldist teavet ning vaadata esimesi ja viimaseid ridu.

Selle funktsionaalsuse uurimiseks impordime Pythoni scikit-learni teegi ja kasutame tuntud andmestikku: **Iirise andmestik**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |tupplehe pikkus (cm)|tupplehe laius (cm)|kroonlehe pikkus (cm)|kroonlehe laius (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Alustuseks kasutatakse `info()` meetodit, et printida kokkuvõte `DataFrame`sisust. Vaatame, mida sellest andmestikust leida võib:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Sellest saame teada, et *Iirise* andmestikus on 150 kirjet neljas veerus ja puuduvad väärtused puuduvad. Kõik andmed on salvestatud 64-bitiste ujukomaarvudena.

- **DataFrame.head()**: Järgmisena kasutame `DataFrame`tegeliku sisu kontrollimiseks `head()` meetodit. Vaatame, millised näevad välja meie `iris_df` andmestiku esimesed read:

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Seevastu `DataFrame`kasutame viimaste ridade kontrollimiseks `tail()` meetodit:

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Kokkuvõte:** Juba DataFrame'i metaandmeid või selle esimesi ja viimaseid väärtusi vaadates saate kohe aimu töödeldavate andmete suurusest, kujust ja sisust.

## Puuduvate andmetega tegelemine
>
> **Õpieesmärk:** Selle alajaotuse lõpuks peaksite oskama DataFrame'idest puuduvaid väärtusi asendada või eemaldada.

Paljud andmestikud sisaldavad puuduvaid väärtusi. Nende käsitlemise viis võib mõjutada nii teie analüüsi kui ka selle põhjal tehtavaid otsuseid.

Üks juba nähtud puuduvate väärtuste tähiseid on `NaN`, ehk Not a Number. See on spetsiaalne ujukomaväärtus, mida pandas kasutab sageli puuduva arvvaatluse tähistamiseks.

Puuduva väärtuse tähis sõltub andmetüübist: ujukomaarvude veergudes kasutatakse tavaliselt tähist `NaN`, kuupäeva- ja kellaajaveergudes tähist `NaT`ning Pandase tühiväärtusi toetavates andmetüüpides tähist `pd.NA`. Pythoni `None` võib esineda ka object-veergudes või teisendada veeru puuduva väärtuse tähiseks. Kasutage `isna()`/`notna()` selle asemel, et neid tähiseid otse väärtustega võrrelda, ning kontrollige enne toimingu valimist andmetüüpi.

Uurige `NaN` ja `None` selle õppetunni [märkmikus](notebook.ipynb). Tahtlikult tekitatav `TypeError` demonstreerib NumPy object-massiivi, mitte iga Pandase koondfunktsiooni käitumist.

- **Puuduvate väärtuste tuvastamine**: Pandas `pandas`on `isnull()` ja `notnull()` meetodid peamised viisid puuduvate andmete tuvastamiseks. Mõlemad tagastavad andmete kohta tõeväärtusmaskid. Kasutame `numpy` väärtuste puhul `NaN` :

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Vaadake väljundit hoolikalt. Null on kehtiv arv, mitte puuduv väärtus. Ka tühja stringi `''` käsitletakse siin olemasoleva väärtusena. Kui teie andmeallikas kasutab tühja stringi tähenduses „teadmata“, dokumenteerige see tava ja teisendage tühjad stringid enne analüüsi sõnaselgelt puuduva väärtuse tähiseks.

Nüüd pöörame selle ümber ja kasutame neid meetodeid viisil, mis sarnaneb rohkem nende praktilise kasutamisega. Tõeväärtusmaske saab otse kasutada ``Series`` või ``DataFrame`` indeksina, mis võib olla kasulik üksikute puuduvate (või olemasolevate) väärtustega töötamisel.

> **Kokkuvõte**: Mõlemad `isnull()` ja `notnull()` meetodid annavad sarnaseid tulemusi, kui kasutate neid `DataFrame`s: need näitavad tulemusi ja nende indeksit, mis aitab teil andmetega töötamisel väga palju.

- **Puuduvate väärtuste eemaldamine**: pandas saab eemaldada puuduvad kirjed objektist `Series` või read ja veerud objektist `DataFrame`. Andmestiku suurus üksi ei õigusta andmete kustutamist: esmalt mõelge, miks väärtused puuduvad ja kas nende eemaldamine kallutaks tulemusi. Toimingu nägemiseks naaske `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Enne tulemuse tagasi määramist `example1.dropna()` valib samad väärtused nagu `example1[example1.notnull()]`. Tulemuse määramine asendab meie muutuja filtreeritud Series-objektiga; allesjäänud indeksisildid on endiselt 0 ja 2.

Kuna `DataFrame`-objektidel on kaks mõõdet, pakuvad need rohkem andmete eemaldamise võimalusi.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|puuduv|7  |
|1     |2.0|5.0|8  |
|2     |puuduv|6.0|9  |

(Kas märkasite, et pandas teisendas kaks veergu ujukomaarvudeks, et mahutada `NaN`väärtusi?)

Üksikut väärtust ei saa eemaldada objektist `DataFrame`, seega tuleb eemaldada terved read või veerud. Olenevalt ülesandest võite soovida teha üht või teist ning seepärast pakub pandas mõlemaks võimalusi. Kuna andmeteaduses tähistavad veerud üldjuhul muutujaid ja read vaatlusi, eemaldatakse tõenäolisemalt andmeridu; vaikimisi eemaldab `dropna()` kõik read, mis sisaldavad vähemalt üht puuduvat väärtust:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Vajaduse korral saate puuduvad väärtused veergudest eemaldada. Selleks kasutage `axis=1` :

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Pange tähele, et nii võib kaduda palju andmeid, mida sooviksite alles hoida, eriti väiksemate andmestike puhul. Mis siis, kui soovite eemaldada ainult need read või veerud, mis sisaldavad mitu või isegi ainult puuduvaid väärtusi? Need seaded määrate `dropna` funktsioonis parameetritega `how` ja `thresh` .

Vaikimisi `how='any'`. Kasutage saadaolevate valikute vaatamiseks `help(example2.dropna)` . Kui määrate `how='all'` , eemaldatakse ainult need read või veerud, mille kõik väärtused puuduvad. Lisame näitele täiesti puuduva veeru:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|puuduv|7  |puuduv|
|1     |2.0|5.0|8  |puuduv|
|2     |puuduv|6.0|9  |puuduv|

Parameetriga `thresh` saab juhtimist täpsemalt reguleerida: määrate, mitu *olemasolevat* väärtust peab reas või veerus olema, et see alles jäetaks:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Siin on eemaldatud esimene ja viimane rida, sest neis on ainult kaks olemasolevat väärtust.

- **Puuduvate väärtuste täitmine**: Olenevalt andmestikust võib puuduvate väärtuste eemaldamise asemel olla mõnikord mõistlikum täita need kehtivate väärtustega. Selleks võib kasutada `isnull` nende kohapeal täitmiseks, kuid see võib olla tülikas, eriti kui täidetavaid väärtusi on palju. Kuna see on andmeteaduses väga levinud ülesanne, pakub pandas `fillna`, mis tagastab koopia `Series` st või `DataFrame` tabelist, kus puuduvad väärtused on asendatud sinu valitud väärtusega. Loome veel ühe näite `Series` et näha, kuidas see praktikas toimib.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Kõik puuduvad väärtused saab täita ühe väärtusega, näiteks `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Puuduvaid väärtusi saab **edasi täita** , kasutades puuduvate väärtuste täitmiseks viimast kehtivat väärtust:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Samuti saab väärtusi **tagasi täita** nii, et järgmine kehtiv väärtus kantakse tagasi puuduva väärtuse kohale:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

Ühe `DataFrame`puhul saab määrata `axis` telje, mida mööda puuduvad väärtused täita. Kasutame `example2` uuesti:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Pane tähele, et kui edasi täitmiseks eelnev väärtus puudub, jääb puuduv väärtus alles.

See on tehniline näide, mitte soovitus kopeerida väärtusi omavahel mitteseotud veergude vahel. Puuduva temperatuuri täitmine naaberveeru rahvaarvu väärtusega oleks mõttetu. Kasuta edasi täitmist ainult siis, kui vaatluste järjestus ja tähendus seda õigustavad.

> **Põhisõnum:** Andmestike puuduvate väärtustega tegelemiseks on mitu võimalust. Kasutatava strateegia (olgu selleks nende eemaldamine, asendamine või isegi asendamise viis) peaks määrama konkreetse andmestiku eripära. Mida rohkem andmestikega töötad ja neid uurid, seda paremini oskad puuduvate väärtustega toime tulla.

## Duplikaatandmete eemaldamine

> **Õpieesmärk:** Selle alajaotuse lõpuks oskad DataFrame’idest duplikaatväärtusi tuvastada ja eemaldada.

Lisaks puuduvatele andmetele kohtad päriselulistes andmestikes sageli ka duplikaatandmeid. Õnneks `pandas` pakub lihtsa võimaluse duplikaatkirjete tuvastamiseks ja eemaldamiseks.

- **Duplikaatide tuvastamine: `duplicated`**: Duplikaatväärtusi saab hõlpsasti tuvastada, kasutades pandas’e `duplicated` meetodit, mis tagastab tõeväärtusmaski, mis näitab, kas kirje `DataFrame` on varasema kirje duplikaat. Loome veel ühe näite `DataFrame` et seda tegevuses näha.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |tähed|arvud|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Duplikaatide eemaldamine: `drop_duplicates`:** tagastab lihtsalt andmete koopia, milles kõikide `duplicated` väärtused on `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Nii `duplicated` kui ka `drop_duplicates` arvestavad vaikimisi kõiki veerge, kuid saad määrata, et need vaatleksid ainult osa veerge sinu `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Põhisõnum:** Uuri duplikaatkirjeid enne nende eemaldamist. Korduvad tehingud, mõõtmised või samanimelised isikud võivad olla täiesti õiguspärased. Määra kirje võti ja kontrolli mõju kogusummadele; dokumenteeri eemaldatud read.


## 🚀 Väljakutse

Kõik käsitletud materjalid on saadaval kujul [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Lisaks on iga jaotise järel harjutused – proovi neid!

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Kordamine ja iseseisev õpe

Andmete analüüsiks ja modelleerimiseks ettevalmistamise õppimiseks ja tegemiseks on palju võimalusi ning andmete puhastamine on oluline praktiline etapp. Proovi neid Kaggle’i väljakutseid, et tutvuda tehnikatega, mida selles õppetükis ei käsitletud.

- [Andmete puhastamise väljakutse: kuupäevade parsimine](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Andmete puhastamise väljakutse: skaleerimine ja normaliseerimine](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Ülesanne

[Vormiandmete hindamine](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->