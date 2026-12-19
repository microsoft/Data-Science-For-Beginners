# Andmeteaduse sissejuhatus pilves

|![ Visuaalmärkme autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Andmeteadus pilves: sissejuhatus – _Visuaalmärkme autor [@nitya](https://twitter.com/nitya)_ |


Selles õppetükis õpid tundma pilve põhiprintsiipe, seejärel saad teada, miks võiksid kasutada pilveteenuseid oma andmeteaduse projektide käitamiseks, ning vaatame mõnda näidet pilves teostatud andmeteaduse projektidest. 


## [Eeltest](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Mis on pilv?

Pilv ehk pilvandmetöötlus tähendab laia valiku kasutuspõhise hinnastusega arvutusteenuste pakkumist interneti kaudu majutatud taristus. Teenuste hulka kuuluvad näiteks salvestusruum, andmebaasid, võrgundus, tarkvara, analüütika ja intelligentsed teenused. 

Tavaliselt eristame avalikke, privaatseid ja hübriidpilvi järgmiselt: 

* Avalik pilv: avalik pilv kuulub kolmanda osapoole pilveteenuse pakkujale, kes haldab seda ja pakub oma arvutusressursse interneti kaudu avalikkusele. 
* Privaatpilv: pilvandmetöötluse ressursid, mida kasutab üksnes üks ettevõte või organisatsioon ning mille teenuseid ja taristut hallatakse privaatses võrgus. 
* Hübriidpilv: ühendab privaatpilve või kohapealse taristu avaliku pilve teenustega, võimaldades organisatsioonidel valida, kus eri töökoormusi ja andmeid hoida.

Enamik pilvandmetöötluse teenuseid kuulub kolme kategooriasse: taristu teenusena (IaaS), platvorm teenusena (PaaS) ja tarkvara teenusena (SaaS).

* Taristu teenusena (IaaS): kasutajad rendivad IT-taristut, näiteks servereid ja virtuaalmasinaid (VM-e), salvestusruumi, võrke ja operatsioonisüsteeme 
* Platvorm teenusena (PaaS): kasutajad rendivad keskkonna tarkvararakenduste arendamiseks, testimiseks, tarnimiseks ja haldamiseks. Kasutajad ei pea muretsema arenduseks vajaliku aluseks oleva serverite, salvestusruumi, võrgu ja andmebaaside taristu seadistamise ega haldamise pärast. 
* Tarkvara teenusena (SaaS): kasutajad saavad interneti kaudu nõudmisel ja tavaliselt tellimuse alusel tarkvararakendusi kasutada. Kasutajad ei pea muretsema tarkvararakenduse majutamise ja haldamise, aluseks oleva taristu ega hoolduse, näiteks tarkvarauuenduste ja turvapaikade paigaldamise pärast. 

Mõned suurimad pilveteenuste pakkujad on Amazon Web Services, Google Cloud Platform ja Microsoft Azure.

Vastutus on jagatud: isegi kui teenusepakkuja haldab servereid ja tarkvara
uuendusi, vajad endiselt sobivaid andmeõigusi, juurdepääsu kontrolle,
konfiguratsiooni- ja säilitamisotsuseid. Kasutuspõhine hind ei piira kulutusi.
Salvestusruum ja ettevalmistatud järelduspunkt võivad jätkuvalt tasu tekitada ka siis, kui ükski treeningu
töö ei käi.

## Miks valida andmeteaduseks pilv? 

Arendajad ja IT-spetsialistid otsustavad pilve kasutada mitmel põhjusel, sealhulgas järgmistel:

* Innovatsioon: saad oma rakendusi täiustada, integreerides pilveteenuse pakkujate loodud uuenduslikud teenused otse rakendustesse.
* Paindlikkus: maksad ainult vajalike teenuste eest ja saad valida laia teenustevaliku hulgast. Tavaliselt maksad kasutuse järgi ning kohandad teenuseid vastavalt muutuvatele vajadustele. 
* Eelarve: sul pole vaja teha esialgseid investeeringuid riistvara ja tarkvara ostmiseks ega kohapealsete andmekeskuste rajamiseks ja käitamiseks; saad lihtsalt maksta selle eest, mida kasutad. 
* Skaleeritavus: ressursse saab kohandada vastavalt projekti vajadustele. See tähendab, et rakendused saavad igal ajal väliste teguritega kohanedes kasutada rohkem või vähem arvutusvõimsust, salvestusruumi ja ribalaiust. 
* Tootlikkus: saad keskenduda oma põhitegevusele, selle asemel et kulutada aega ülesannetele, mida saab hallata keegi teine, näiteks andmekeskuste haldamisele. 
* Töökindlus: pilvandmetöötlus pakub andmete pidevaks varundamiseks mitut võimalust ning saad koostada taasteplaane, mis aitavad ka kriisi ajal ettevõttel ja teenustel töös püsida.
* Turvalisus: saad kasutada põhimõtteid, tehnoloogiaid ja kontrolle, mis tugevdavad sinu projekti turvalisust. 

 Need on mõned levinumad põhjused, miks inimesed pilveteenuseid kasutavad. Nüüd, kui mõistame paremini, mis on pilv ja millised on selle peamised eelised, vaatame lähemalt andmeteadlaste ning andmetega töötavate arendajate ülesandeid ja seda, kuidas pilv saab aidata neil lahendada mitmesuguseid probleeme: 

* Suure andmemahu talletamine: suurte serverite ostmise, haldamise ja kaitsmise asemel saad talletada andmed otse pilves, kasutades näiteks Azure Cosmos DB-d, Azure SQL Database'i ja Azure Data Lake Storage'i.
* Andmete integreerimine: andmete integreerimine on andmeteaduse oluline osa, mis aitab liikuda andmete kogumiselt tegudeni. Pilves pakutavate andmeintegratsiooni teenustega saad koguda, teisendada ja ühendada eri allikatest pärit andmeid ühte andmelattu, kasutades Data Factoryt. 
* Andmete töötlemine: suurte andmemahtude töötlemine nõuab palju arvutusvõimsust ja kõigil pole piisavalt võimsaid masinaid. Seetõttu kasutavad paljud inimesed oma lahenduste käitamiseks ja juurutamiseks otse pilve tohutut arvutusvõimsust. 
* Andmeanalüüsi teenuste kasutamine: pilveteenused, nagu Azure Synapse Analytics, Azure Stream Analytics ja Azure Databricks, aitavad muuta andmed rakendatavateks teadmisteks. 
* Masinõppe ja andmeanalüüsi teenuste kasutamine: nullist alustamise asemel saad kasutada pilveteenuse pakkuja pakutavaid masinõppe algoritme ja teenuseid, näiteks AzureML-i. Samuti saad kasutada kognitiivteenuseid, nagu kõne tekstiks teisendamine, teksti kõneks teisendamine, arvutinägemine ja palju muud.

## Õpieesmärgid ja eeldused

Selgitage andmete elutsükli põhjal, millal on kaugandmetöötlus ja/salvestusruum kasulikud,
võrrelge pilveteenuste vastutust ja kulusid ning tehke kindlaks, millal piisab kohalikust
analüüsist. See on lugemis- ja/uurimisülesanne: kontot, juurutust
ega tasulisi ressursse pole vaja. Järgmised kaks õppetükki käsitlevad Azure Machine
Learningut ja klassikalist tabelandmete masinõpet.

## Andmeteaduse näited pilves 

Vaatame mõnda stsenaariumi, et muuta see konkreetsemaks. 
 
### Sotsiaalmeedia meelsuse reaalajas analüüs

See on ajaloolise arhitektuuri näide, mitte käivitatav harjutus. Selle kursuse
ülevaatuse seisuga (11. detsember 2026), nõuab reaalajas X-i/Twitteri andmete kasutamine eraldi
kinnitatud API-juurdepääsu, kasutustingimuste, privaatsus- ja/nõusolekuotsuseid ning tasu maksmist. Azure'i vooandmetöötluse
ressursid võivad samuti kulusid tekitada. Ära loo neid selle õppetüki uurimisülesande jaoks; kasuta kujunduse arutamiseks sobiva litsentsiga staatilist näidisandmestikku.
kasuta kujunduse arutamiseks sobiva litsentsiga staatilist näidisandmestikku.

Alustame stsenaariumist, mida uurivad sageli inimesed, kes alustavad masinõppega: sotsiaalmeedia meelsuse reaalajas analüüs. 

Oletame, et haldad uudistemeedia veebisaiti ja tahad kasutada reaalajas andmeid, et mõista, milline sisu võiks lugejatele huvi pakkuda. Selle väljaselgitamiseks saad luua programmi, mis analüüsib reaalajas Twitteri postituste meelsust sinu lugejatele olulistel teemadel. 

Peamised näitajad, mida vaatled, on säutsude arv kindlatel teemadel (räsimärgid) ja meelsus, mida määratakse analüüsitööriistade abil, mis analüüsivad kindlate teemadega seotud meelsust. 

Selle projekti loomiseks vajalikud sammud on järgmised: 

* Loo voosisendi jaoks sündmuskeskus, mis kogub Twitterist andmeid 
* Seadista ja käivita Twitteri klientrakendus, mis kasutab Twitteri voogedastusliideseid 
* Loo Stream Analyticsi töö 
* Määra töö sisend ja päring 
* Loo väljundsihtkoht ja määra töö väljund 
* Käivita töö 

Kogu protsessi vaatamiseks tutvu [dokumentatsiooniga](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Teadusartiklite analüüs

Vaatame veel üht projekti, mille lõi [Dmitri Soshnikov](http://soshnikov.com), üks selle õppekava autoritest. 

Dmitri lõi tööriista COVID-teemaliste artiklite analüüsimiseks. Projekti uurides näed, kuidas luua tööriist, mis eraldab teadusartiklitest teadmisi, leiab kasulikke teadmisi ja aitab teadlastel suuri artiklikogusid tõhusalt läbi töötada.

Vaatame, milliseid samme selleks kasutati: 

* Teabe eraldamine ja eeltöötlemine teenusega [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Kasutades [Azure ML-i](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) töötlemise paralleelseks muutmiseks
* Teabe talletamine ja päringute tegemine teenusega [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Loo interaktiivne töölaud andmete uurimiseks ja visualiseerimiseks Power BI abil

Kogu protsessi vaatamiseks külasta [Dmitri blogi](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Nagu näed, saame pilveteenuseid andmeteaduses kasutada mitmel viisil. 

## Joonealune märkus

Allikad:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Järelt test

## [Järeltest](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Ülesanne

[Turu-uuring](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->