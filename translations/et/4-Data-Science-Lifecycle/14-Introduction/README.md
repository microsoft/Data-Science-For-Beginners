# Sissejuhatus andmeteaduse elutsüklisse

|![ Visuaalse märkme autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Sissejuhatus andmeteaduse elutsüklisse – _Visuaalse märkme autor [@nitya](https://twitter.com/nitya)_ |

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Õpieesmärgid ja eeldused

Lähtu 1.–8. õppetunnist: erista andmete kogumise, töötlemise ja hooldamisega seotud otsuseid;
esita sidusrühmadele mõõdetavaid küsimusi ning hinda, kas andmestik võimaldab neile
vastata. Ülesandes kasutatakse kaasasolevat taksosõitude CSV-faili ja 7. õppetunnis käsitletud pandas’e põhialuseid
(või arvutustabeli vaaturit). Pilvekontot pole vaja.

Selleks hetkeks oled ilmselt mõistnud, et andmeteadus on protsess. Selle protsessi võib jaotada viieks etapiks:

- Andmete kogumine
- Töötlemine
- Analüüs
- Teabevahetus
- Hooldamine


Selles õppetunnis keskendutakse elutsükli kolmele osale: andmete kogumisele, töötlemisele ja hooldamisele.

![Andmeteaduse elutsükli diagramm](../../../../translated_images/et/data-science-lifecycle.a1e362637503c4fb.webp)
> Foto autor [Berkeley infoteaduste kool](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Andmete kogumine

Enne ülesandega alustamist kasuta kursuse Pythoni keskkonda ja ava
`notebook.ipynb` selle õppetunni kaust töökataloogina. Azure’i
kontot pole vaja: taksosõitude näidisandmed on juba repositooriumis olemas.

Elutsükli esimene etapp on väga oluline, sest järgnevad etapid sõltuvad sellest. See koosneb sisuliselt kahest ühendatud etapist: andmete hankimisest ning lahendamist vajavate eesmärkide ja probleemide määratlemisest. 
Projekti eesmärkide määratlemine nõuab probleemi või küsimuse põhjalikumat mõistmist. Kõigepealt tuleb leida need, kelle probleemi soovitakse lahendada, ja kaasata nad. Need võivad olla ettevõtte sidusrühmad või projekti rahastajad, kes aitavad välja selgitada, kes või mis projektist kasu saab ning mida ja miks neil vaja on. Hästi määratletud eesmärk peaks olema mõõdetav ja kvantifitseeritav, et saaks määrata vastuvõetava tulemuse. 

Küsimused, mida andmeteadlane võib esitada:

-	Kas seda probleemi on varem käsitletud? Mida avastati?
-	Kas kõik asjaosalised mõistavad eesmärki ja sihti?
-	Kas esineb mitmetimõistetavust ja kuidas seda vähendada?
-	Millised on piirangud?
-	Milline võib lõpptulemus välja näha?
-	Kui palju ressursse ((aega, inimesi, arvutusvõimsust)) on saadaval?

Järgmisena tuleb kindlaks teha, koguda ja lõpuks uurida nende määratletud eesmärkide saavutamiseks vajalikke andmeid. Selles hankimise etapis peavad andmeteadlased hindama ka andmete hulka ja kvaliteeti. Selleks tuleb andmeid uurida, et kontrollida, kas hangitud andmed aitavad soovitud tulemuseni jõuda.  

Küsimused, mida andmeteadlane võib andmete kohta esitada:

-	Millised andmed on mulle juba kättesaadavad?
-	Kellele need andmed kuuluvad?
-	Millised on privaatsusega seotud probleemid? 
-	Kas mul on selle probleemi lahendamiseks piisavalt andmeid?
-	Kas andmete kvaliteet on selle probleemi jaoks piisav?
-	Kui avastan nende andmete põhjal lisateavet, kas peaksime kaaluma eesmärkide muutmist või uuesti määratlemist?

## Töötlemine

Elutsükli töötlemisetapis keskendutakse andmetes mustrite avastamisele ja modelleerimisele. Mõned töötlemisetapis kasutatavad tehnikad vajavad mustrite leidmiseks statistilisi meetodeid. Tavaliselt oleks suure andmestiku käsitsi töötlemine inimesele tüütu ülesanne ning protsessi kiirendamiseks kasutatakse arvuteid, mis teevad ära suurema osa tööst. Selles etapis puutuvad kokku ka andmeteadus ja masinõpe. Nagu esimeses õppetunnis õppisid, on masinõpe andmete mõistmiseks mudelite loomise protsess. Mudelid kujutavad andmetes olevate muutujate vahelisi seoseid ja aitavad tulemusi ennustada.

Selles etapis kasutatavaid levinud tehnikaid käsitletakse algajatele mõeldud masinõppe õppekavas. Lisateabe saamiseks järgi linke:

- [Klassifitseerimine](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): andmete korraldamine kategooriatesse, et neid tõhusamalt kasutada.
- [Klasterdamine](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): andmete rühmitamine sarnastesse rühmadesse.
- [Regressioon](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): muutujatevaheliste seoste kindlakstegemine väärtuste ennustamiseks või prognoosimiseks.

## Hooldamine

Elutsükli diagrammil võisid märgata, et hooldamine asub andmete kogumise ja töötlemise vahel. Hooldamine on pidev andmete haldamise, säilitamise ja turvamise protsess kogu projekti vältel ning sellega tuleks arvestada projekti kõigis etappides. 

### Andmete säilitamine

Andmete säilitamise viisi ja koha valikud võivad mõjutada nii säilitamise maksumust kui ka andmetele juurdepääsu kiirust. Tõenäoliselt ei tee neid otsuseid ainult andmeteadlane, kuid ta võib teha valikuid andmetega töötamise kohta nende säilitamisviisi põhjal.

Siin on mõned tänapäevaste andmesalvestussüsteemide omadused, mis võivad neid valikuid mõjutada: 

**Kohapealne vs väljaspool asukohta vs avalik või privaatne pilv**

**Kohapealne** tähendab andmete majutamist ja haldamist teie organisatsiooni asukohas asuval taristul; **väljaspool asukohta** tähendab nende majutamist mujal. Avaliku pilve teenusepakkujad jagavad klientide vahel aluseks olevat taristut, eraldades samal ajal nende ressursid loogiliselt. Sobivad piirkonnad, juurdepääsuõigused, säilitusseaded ja andmekaitsemeetmed tuleb siiski ise valida; pilve kasutamine ei vabasta neist kohustustest. Privaatne pilv teenindab ühte organisatsiooni ja võib asuda kas kohapeal või mujal. Nende valikutega tutvud lähemalt [pilveõppetundides](../../5-Data-Science-In-Cloud/README.md).

**Külmad ja kuumad andmed**

Mudelitel treenimisel võib vaja minna rohkem treeningandmeid. Kui oled oma mudeliga rahul, saabub edaspidigi andmeid, mida mudel kasutab oma eesmärgi täitmiseks. Igal juhul suurenevad andmete säilitamise ja neile juurdepääsu kulud andmehulga kasvades. Harva kasutatavate külmade andmete eraldamine sageli kasutatavatest kuumadest andmetest võib olla riistvara- või tarkvarateenuste abil soodsam viis andmeid säilitada. Kui külmadele andmetele on vaja juurde pääseda, võib nende hankimine võtta kuumade andmetega võrreldes veidi kauem aega.

### Andmete haldamine

Andmetega töötades võid avastada, et osa neist tuleb puhastada, kasutades mõnda õppetunnis käsitletud tehnikat, mis keskendus [andmete ettevalmistamisele](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) täpsete mudelite loomiseks. Uute andmete saabumisel tuleb nende kvaliteedi ühtluse säilitamiseks kasutada mõningaid samu meetodeid. Mõne projekti puhul kasutatakse automaatset tööriista andmete puhastamiseks, koondamiseks ja tihendamiseks enne nende lõplikku asukohta viimist. Üks selline tööriist on Azure Data Factory.

### Andmete turvamine

Andmete turvamise üks peamisi eesmärke on tagada, et andmetega töötajad saaksid kontrollida, mida kogutakse ja millises kontekstis seda kasutatakse. Andmete turvalisuse tagamiseks tuleb piirata juurdepääs ainult neile, kes seda vajavad, järgida kohalikke seadusi ja määrusi ning hoida kinni eetikanormidest, nagu käsitletakse [eetikaõppetunnis](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Siin on mõned asjad, mida meeskond saab turvalisust silmas pidades teha:

- Veenduda, et kõik andmed on krüptitud
- Teavitada kliente sellest, kuidas nende andmeid kasutatakse
- Eemaldada projektist lahkunud inimestelt juurdepääs andmetele 
- Lubada andmeid muuta ainult teatud projektiga seotud liikmetel


## 🚀 Väljakutse

Andmeteaduse elutsüklist on palju versioone. Etappidel võivad olla erinevad nimed ja neid võib olla erinev arv, kuid need sisaldavad samu protsesse, mida selles õppetunnis mainiti.

Tutvu [meeskonna andmeteaduse protsessi elutsükliga](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) ja [andmekaeve valdkondadevahelise standardprotsessiga](https://www.datascience-pm.com/crisp-dm-2/). Nimeta kolm sarnasust ja erinevust nende kahe vahel.

|Meeskonna andmeteaduse protsess (TDSP)|Andmekaeve valdkondadevaheline standardprotsess (CRISP-DM)|
|--|--|
|![Andmeteaduse elutsükkel](../../../../translated_images/et/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Andmeteaduse protsessiliidu pilt](../../../../translated_images/et/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Pildi autor [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Pildi autor [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Kordamine ja iseseisev õppimine

Andmeteaduse elutsükli rakendamine hõlmab mitmesuguseid rolle ja ülesandeid, millest osa võib keskenduda konkreetsetele etappidele. Meeskonna andmeteaduse protsess pakub mitmeid materjale, mis selgitavad projektis ette tulevaid rolle ja ülesandeid.

* [Meeskonna andmeteaduse protsessi rollid ja ülesanded](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Andmeteaduse ülesannete täitmine: uurimine, modelleerimine ja juurutamine](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Ülesanne

[Andmestiku hindamine](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->