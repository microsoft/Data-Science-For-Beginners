# Koguste visualiseerimine

|![ Sketšinoodi autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Koguste visualiseerimine – _Sketšinoodi autor [@nitya](https://twitter.com/nitya)_ |

Selles õppetunnis kasutad Pythonit, et võrrelda mõõtmisi ja loendada kategooriaid Minnesota linnuliikide andmestikus. Kõik 443 rida kirjeldavad liiki, mitte üksikut lindu ega populatsiooniuuringut. Uurid ka kahtlasi mõõtmisi, selle asemel et eeldada, et ettevalmistatud andmestik on veatu.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Tiibade siruulatuse uurimine Matplotlibiga

Suurepärane teek mitmesuguste lihtsate ja keerukate jooniste ning diagrammide loomiseks on [Matplotlib](https://matplotlib.org/stable/index.html). Üldjoontes hõlmab andmete joonistamine nende teekide abil andmeraami vajalike osade määramist, nende andmete vajalikku teisendamist, x- ja y-telje väärtuste määramist, joonise tüübi valimist ning seejärel joonise kuvamist. Matplotlib pakub laia valikut visualiseeringuid, kuid selles õppetunnis keskendume koguste visualiseerimiseks kõige sobivamatele: joondiagrammidele, hajuvusdiagrammidele ja tulpdiagrammidele.

> ✅ Vali andmete struktuuri ja edasiantava sõnumiga sobivaim diagramm. 
>
> - Ajaliste trendide analüüsimiseks: joon
> - Kategooriate väärtuste võrdlemiseks: tulp- või veergdiagramm
> - Terviku osade omavahelise suhte näitamiseks: sektordiagramm
> - Arvandmete jaotuse näitamiseks: histogramm või kastdiagramm
> - Kahe mõõtmise vahelise seose näitamiseks: hajuvusdiagramm

Kui sul on andmestik ja pead kindlaks tegema, kui palju mingit asja see sisaldab, on üks esimesi ülesandeid selle väärtuste uurimine. 

✅ Matplotlibi jaoks on saadaval väga head spikrid [siin](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Koosta lindude tiibade siruulatuse väärtustest joondiagramm

Ava `notebook.ipynb` selle õppetunni kaustas asuv fail ja lisa lahter.

> Märkus: andmed on selle hoidla juurkaustas `/data` kaustas.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Need andmed koosnevad nii tekstist kui ka arvudest:


|      | Nimi                         | Teaduslik nimi         | Kategooria              | Selts        | Sugukond   | Perekond       | Kaitsestaatus | Minimaalne pikkus | Maksimaalne pikkus | Minimaalne kehamass | Maksimaalne kehamass | Minimaalne tiibade siruulatus | Maksimaalne tiibade siruulatus |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Mustkõht-vilepart | Dendrocygna autumnalis | Pardid/Haned/Veelinnud | Hanelised | Pardlased | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Pardid/Haned/Veelinnud | Hanelised | Pardlased | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Lumihani                   | Anser caerulescens     | Pardid/Haned/Veelinnud | Hanelised | Pardlased | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Rossi hani                 | Anser rossii           | Pardid/Haned/Veelinnud | Hanelised | Pardlased | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Suur-laukhani  | Anser albifrons        | Pardid/Haned/Veelinnud | Hanelised | Pardlased | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Joonistame maksimaalse tiibade siruulatuse väärtused. See esimene joon ühendab read andmestikus oleva järjestuse, mitte ajalise järjestuse järgi: ühenduslõigud on joonistamise demonstratsioon, mitte tõend trendi kohta. Pikkusi ja tiibade siruulatust käsitletakse sentimeetrites (cm), kehamassi aga grammides (g), allpool uurime ka kahtlasi väärtusi.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Maksimaalne tiibade siruulatus](../../../../translated_images/et/max-wingspan-02.e79fd847b2640b89.webp)

Mida märkad kohe? Näib, et leidub vähemalt üks erandlik väärtus – see on päris suur tiibade siruulatus! 2300 sentimeetri suurune tiibade siruulatus võrdub 23 meetriga – kas Minnesotas uitavad ringi pterodaktülid? Uurime asja.

Nende ebatavaliste väärtuste leidmiseks võid mõõtmised Excelis sortida. Jätka siin nende uurimist otse joonisel; ära paranda neid enne, kui oled allika ja ühikud üle kontrollinud.

Lisa x-teljele sildid, et näidata, millistest lindudest jutt käib:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![tiibade siruulatus koos siltidega](../../../../translated_images/et/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Isegi kui sildid on pööratud 45 kraadi, on neid lugemiseks liiga palju. Proovime teist lahendust: märgistame ainult erandlikud väärtused ja paigutame sildid joonise sisse. Siltidele rohkem ruumi tegemiseks saad kasutada hajuvusdiagrammi:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Mis siin toimub? Kasutasid `tick_params` alumiste siltide peitmiseks ja seejärel tegid lindude andmestikus tsükli. Joonistasid diagrammi väikeste ümarate siniste täppidega, kasutades `bo`, kontrollisid, kas mõne linnu maksimaalne tiibade siruulatus ületab 500, ning lisasid vajaduse korral selle linnu sildi täpi kõrvale. Nihutasid silte y-teljel veidi (`y * (1 - 0.05)`) ja kasutasid sildina linnu nime.

Mida avastasid?

![erandlikud väärtused](../../../../translated_images/et/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtreeri andmeid

Valgepea-merikotka ja preeriapistriku registreeritud tiibade siruulatused on ebatavaliselt suured. Erandlik **väärtus** on enamikust muudest väärtustest kaugel; see võib viidata ühikute segiajamisele, kirjaveale või tõelisele vaatlusele. Üksnes diagrammi põhjal ei saa öelda, milline neist. Võrdluseks koosta joonis, kus need kaks liiki on ajutiselt välja jäetud:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Sellel joonisel on ajutiselt välja jäetud kaks kahtlast tiibade siruulatust; see ei muuda `birds`. Enne mõõtmiste parandamist kontrolli ühikuid algallikast. Loendustes ja pikkuste analüüsis kasuta kõiki linde, sest need ei sõltu nendest tiibade siruulatustest.

![tiibade siruulatuse hajuvusdiagramm](../../../../translated_images/et/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Nüüd, kus ülejäänud tiibade siruulatusi on lihtsam võrrelda, pöördu teiste küsimuste uurimiseks tagasi täieliku andmestiku juurde.

Kuigi joondiagrammid ja hajuvusdiagrammid võivad näidata andmeväärtusi ja nende jaotust, tahame mõelda selles andmestikus sisalduvate koguste peale. Võid luua visualiseeringuid, et vastata järgmistele kogustega seotud küsimustele:

> - Mitu loetletud liiki kuulub igasse linnukategooriasse?
> - Mitu loetletud liiki on iga registreeritud kaitsestaatusega?
> - Mitu loetletud liiki kuulub igasse perekonda või seltsi (bioloogilise klassifikatsiooni rühma)?

## Tutvu tulpdiagrammidega

Tulpdiagrammid sobivad hästi andmerühmade näitamiseks. Uurime selles andmestikus leiduvaid linnukategooriaid, et selgitada välja, milline neist on liikide arvu poolest kõige levinum.

Loo märkmikufailis lihtne tulpdiagramm.

✅ Kasuta kategooriate loendamiseks kõiki 443 liigikirjet. Kahtlane tiibade siruulatus ei muuda liigi kategooriat kehtetuks.

Vali kogus, millel on üks selge ühik. Loenda igas kategoorias olevad liigid, selle asemel et liita kokku pikkusi ja kehamasse, mida ei saa sisukalt liita:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Paljud kategoorianimed ei mahu horisontaalteljele. Pööra tulbad horisontaalseks, et silte oleks lihtsam lugeda, ilma et loendused muutuksid.

✅ Pane tähele, et kasutad andmete haldamiseks Pandast ja jätad diagrammi joonistamise Matplotlibi hooleks.

Kuna kategooriaid on palju, paiguta nende sildid vertikaalteljele ja kasuta horisontaalseid tulpi:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategooria ja pikkus](../../../../translated_images/et/category-counts-02.0b9a0a4de42275ae.webp)

Pardid/Haned/Veelindude kategoorias on kõige rohkem loetletud liike: 45. See ei tähenda, et Minnesotas oleks seal kõige rohkem üksiklinde; andmestik ei mõõda lindude arvukust. Lisa diagrammi kõrvale kategooriate loendustabel, et lugejad saaksid täpsed väärtused teada ilma ainult pildile toetumata.

✅ Proovi selle andmestiku põhjal ka muid loendusi. Kas miski üllatab sind?

## Andmete võrdlemine

Rühmitatud andmete võrdlemiseks saad luua uued teljestikud. Proovi võrrelda linnu MaxLength-väärtust selle kategooria alusel:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![andmete võrdlemine](../../../../translated_images/et/category-length-02.7304bf519375c980.webp)

Võrdle väärtusi sellega, mida nende lindude kohta ootad, kuid kontrolli tulemust enne kinnitamist tabelist. Usutavana näiv diagramm ei tõesta, et algsed mõõtmised on õiged.

Tulpdiagrammidest saab luua huvitavamaid visualiseeringuid andmeid üksteise peale kandes. Kanname ühe linnukategooria puhul üksteise peale minimaalse ja maksimaalse pikkuse:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Igal kategoorial on üks tulp suurima maksimumi ja teine väikseima miinimumi jaoks. Need äärmused võivad pärineda eri liikidelt, seega ei näita nende vahe üksiku linnu kasvupiire. Ajaloolistel piltidel on varasemad versioonid; kasuta praeguses koodis selgesõnalist koondamist ja tingmärke.

![üksteise peale kantud väärtused](../../../../translated_images/et/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Väljakutse

See linnuandmestik sisaldab rohkelt teavet konkreetse ökosüsteemi eri linnuliikide kohta. Otsi internetist teisi lindudega seotud andmestikke. Harjuta nende lindude kohta diagrammide ja graafikute koostamist, et avastada fakte, mida sa varem ei teadnud.

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Kordamine ja iseseisev õppimine

See esimene õppetund tutvustas Matplotlibi kasutamist koguste visualiseerimiseks. Uuri teisi võimalusi andmestike visualiseerimiseks. [Plotly](https://github.com/plotly/plotly.py) on üks teek, mida me nendes õppetundides ei käsitle, seega vaata, mida see pakub.

## Ülesanne

[Jooned, hajuvusdiagrammid ja tulbad](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->