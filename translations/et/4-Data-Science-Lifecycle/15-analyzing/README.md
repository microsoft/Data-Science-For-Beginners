# Andmeteaduse elutsükkel: analüüs

|![ Visuaalse kokkuvõtte autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Andmeteaduse elutsükkel: analüüs – _Visuaalse kokkuvõtte autor [@nitya](https://twitter.com/nitya)_ |

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Õpieesmärgid ja eeldused

Kasuta kursuse Pythoni keskkonda ja käivita selle tunni märkmik
kataloogis. Toetudes 7. ja 14. tunnile, teed andmetest kokkuvõtteid, võtad valimeid ja
esitad päringuid; tuvastad ebakõlasid ning selgitad, miks mustrid iseenesest ei tõenda põhjuslikkust ega andmete
esinduslikkust.

Andmete elutsükli analüüsietapis uuritakse, kas olemasolevad andmed võimaldavad küsimusele vastata. See võib näidata, et vaja on rohkem või teistsuguseid tõendeid. Selles etapis saab hinnata ka seda, kas mudel lahendab kavandatud probleemi. Selles tunnis keskendutakse uurivale andmeanalüüsile (EDA): meetoditele, mille abil avastada enne modelleerimist tunnuseid, seoseid ja piiranguid.

 Kasutame näidisandmestikku saidilt [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) et näidata, kuidas seda Pythoni ja Pandase teegi abil teha. Andmestik sisaldab loendit mõningate levinud sõnade esinemiskordadest meilides; nende meilide allikad on anonüümsed. Jälgi kaasa, kasutades selle kataloogi [märkmikku](notebook.ipynb) .

## Uuriv andmeanalüüs

Elutsükli andmete kogumise etapis hangitakse andmed ning selgitatakse välja käsitletavad probleemid ja küsimused. Aga kuidas teame, kas andmed aitavad soovitud tulemuseni jõuda? 
Tuleta meelde, milliseid küsimusi võib andmeteadlane andmeid hankides küsida:

-   Kas mul on selle probleemi lahendamiseks piisavalt andmeid?
-   Kas andmete kvaliteet on selle probleemi jaoks piisav?
-   Kui avastan nende andmete põhjal lisateavet, kas peaksime kaaluma eesmärkide muutmist või uuesti sõnastamist?
Uuriv andmeanalüüs aitab andmestikku tundma õppida ning vastata neile küsimustele ja tuvastada andmestikuga töötamisega seotud raskusi. Vaatleme mõningaid selleks kasutatavaid meetodeid.

## Andmete profileerimine, kirjeldav statistika ja Pandas

Kuidas hinnata, kas meil on selle probleemi lahendamiseks piisavalt andmeid? Andmete profileerimise abil saab kirjeldava statistika meetodite abil andmestiku kohta üldist teavet kokku võtta ja koguda. Andmete profileerimine aitab mõista, mis meil olemas on, ning kirjeldav statistika aitab aru saada, kui palju andmeid meil on. 

Varasemates tundides kasutasime Pandase [`describe()` meetodit](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) arvuliste veergude kokkuvõtete tegemiseks. See näitab puuduvate väärtusteta kirjete arvu, miinimum- ja maksimumväärtusi, keskmisi, standardhälbeid ja kvantiile. Need kokkuvõtted aitavad hinnata andmete katvust ja märgata ebatavalisi väärtusi, kuid ei tõenda iseenesest, et andmeid on piisavalt või et need on esinduslikud.

## Valimite võtmine ja päringute esitamine

Suure andmestiku täielik uurimine võib võtta palju aega. Valim on väiksem andmehulk, mis aitab andmeid lähemalt vaadelda. Suurem ja hästi koostatud valim võib vähendada juhuslikku ebakindlust, kuid üksnes suurus ei kõrvalda valikunihet. Üldistamiseks populatsioonile tuleb teada, kuidas vaatlused valiti. Märkmikus kasutatakse `random_state=42` selleks, et kümne reaga tutvumine oleks korratav; see ei muuda algset meiliallikat esinduslikuks.
Pandase teegis on [`sample()` funktsioon](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) , millele saab anda argumendina soovitud juhuslike valimite arvu. 

Andmete üldised päringud aitavad vastata üldistele küsimustele ja kontrollida hüpoteese. Erinevalt valimite võtmisest võimaldavad päringud keskenduda andmete konkreetsetele osadele, mille kohta soovite küsimusi esitada. 
Meetod [`query()` meetod](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtreerib **ridu** tingimuse alusel. Märkmikus `email_df.query("the < to")` valib välja meilid, milles esineb „to” rohkem kordi kui „the”. Veergude valimine on eraldi toiming, näiteks `email_df[["the", "to"]]`.

## Andmete uurimine visualiseerimise abil

Andmete põhjalikuks puhastamiseks ja analüüsimiseks ei pea ootama, et visualiseerimist alustada. Andmeid uurides võib visuaalne esitus aidata tuvastada mustreid, seoseid ja probleeme. Lisaks võimaldavad visualiseeringud tulemusi jagada nendega, kes andmete haldamisega ei tegele, ning nende abil saab esile tuua ja selgitada lisaküsimusi, mida andmete kogumise etapis ei käsitletud. Lisateavet leiad [visualiseerimise jaotisest](../../3-Data-Visualization/README.md) ning sealt saad teada, millised on mõned populaarsed viisid andmete visuaalseks uurimiseks.

## Ebakõlade tuvastamiseks uurimine

Kõik selle tunni teemad aitavad tuvastada puuduvaid või ebajärjekindlaid väärtusi, kuid Pandas pakub mõne sellise väärtuse kontrollimiseks funktsioone. [isna() või isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) abil saab puuduvaid väärtusi kontrollida. Nende väärtuste uurimisel on oluline välja selgitada, miks need üldse selliseks kujunesid. See aitab otsustada, milliseid [toiminguid nende lahendamiseks ette võtta](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Ülesanne

[Vastuste leidmine](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->