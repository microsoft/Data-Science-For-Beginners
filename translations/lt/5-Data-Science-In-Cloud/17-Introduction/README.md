# Įvadas į duomenų mokslą the Cloud

|![ Sketchnote parengė [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Duomenų mokslas debesijoje: įvadas – _sketchnote sukūrė [@nitya](https://twitter.com/nitya)_ |


Šioje pamokoje sužinosite pagrindinius debesijos principus, tada pamatysite, kodėl jums gali būti naudinga naudotis debesijos paslaugomis duomenų mokslo projektams vykdyti, ir apžvelgsite keletą debesijoje vykdomų duomenų mokslo projektų pavyzdžių. 


## [Testas prieš pamoką](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Kas yra debesija?

Debesija arba debesų kompiuterija – tai įvairių mokamų pagal naudojimą kompiuterinių paslaugų teikimas per internetą, naudojant infrastruktūrą. Paslaugos apima tokius sprendimus kaip saugyklos, duomenų bazės, tinklai, programinė įranga, analitika ir išmaniosios paslaugos. 

Paprastai išskiriame viešąją, privačiąją ir hibridinę debesiją: 

* Viešoji debesija: ją valdo ir eksploatuoja trečiosios šalies debesijos paslaugų teikėjas, kuris teikia kompiuterinius išteklius visuomenei internetu. 
* Privati debesija: tai debesų kompiuterijos ištekliai, kuriuos išimtinai naudoja viena įmonė ar organizacija, o paslaugos ir infrastruktūra palaikomos privačiame tinkle. 
* Hibridinė debesija: ji sujungia privačiosios debesijos arba vietinę infrastruktūrą su viešosios debesijos paslaugomis, todėl organizacijos gali pasirinkti, kur laikyti skirtingus darbo krūvius ir duomenis.

Dauguma debesų kompiuterijos paslaugų priskiriamos trims kategorijoms: infrastruktūra kaip paslauga (IaaS), platforma kaip paslauga (PaaS) ir programinė įranga kaip paslauga (SaaS).

* Infrastruktūra kaip paslauga (IaaS): naudotojai nuomojasi IT infrastruktūrą, pavyzdžiui, serverius ir virtualiąsias mašinas (VM), saugyklas, tinklus, operacines sistemas 
* Platforma kaip paslauga (PaaS): naudotojai nuomojasi aplinką programoms kurti, išbandyti, teikti ir valdyti. Jiems nereikia rūpintis serverių, saugyklų, tinklų ir duomenų bazių, reikalingų kūrimui, infrastruktūros parengimu ar valdymu. 
* Programinė įranga kaip paslauga (SaaS): naudotojai pagal poreikį, paprastai už prenumeratos mokestį, internetu gauna prieigą prie programų. Jiems nereikia rūpintis programos priegloba ir valdymu, pagrindine infrastruktūra ar priežiūra, pavyzdžiui, programinės įrangos naujinimais ir saugos pataisomis. 

Vieni didžiausių debesijos paslaugų teikėjų yra Amazon Web Services, Google Cloud Platform ir Microsoft Azure.

Atsakomybė yra bendra: net jei teikėjas valdo serverius ir programinės įrangos
naujinimus, vis tiek turite tinkamai nustatyti duomenų leidimus, prieigos valdiklius,
konfigūraciją ir saugojimo trukmę. Mokėjimas pagal naudojimą nereiškia išlaidų ribos.
Už saugyklą ir parengtą išvadų gavimo galinį punktą gali būti skaičiuojamas mokestis, net kai
nevykdomas joks mokymo procesas.

## Kodėl duomenų mokslui verta rinktis debesiją? 

Kūrėjai ir IT specialistai renkasi debesiją dėl daugelio priežasčių, įskaitant šias:

* Inovacijos: galite papildyti savo programas naujoviškomis debesijos paslaugų teikėjų sukurtomis paslaugomis.
* Lankstumas: mokate tik už reikalingas paslaugas ir galite rinktis iš plataus jų asortimento. Paprastai mokate pagal naudojimą ir pritaikote paslaugas prie kintančių poreikių. 
* Biudžetas: nereikia iš anksto investuoti į aparatinę ir programinę įrangą, kurti ir eksploatuoti vietinių duomenų centrų – mokate tik už tai, ką naudojate. 
* Mastelio keitimas: išteklių kiekį galite pritaikyti prie projekto poreikių, todėl programos bet kuriuo metu gali naudoti daugiau arba mažiau skaičiavimo galios, saugyklos ir pralaidumo, atsižvelgiant į išorinius veiksnius. 
* Produktyvumas: galite susitelkti į savo veiklą, užuot gaišę laiką užduotims, kurias gali atlikti kiti, pavyzdžiui, duomenų centrų valdymui. 
* Patikimumas: debesų kompiuterija suteikia įvairių būdų nuolat kurti atsargines duomenų kopijas ir parengti atkūrimo po nelaimių planus, kad jūsų veikla ir paslaugos tęstųsi net krizės metu.
* Saugumas: galite pasinaudoti strategijomis, technologijomis ir valdikliais, kurie sustiprina jūsų projekto saugumą. 

 Štai kelios dažniausios priežastys, kodėl žmonės renkasi debesijos paslaugas. Dabar, kai geriau suprantame, kas yra debesija ir kokie pagrindiniai jos privalumai, konkrečiau aptarkime duomenų mokslininkų ir su duomenimis dirbančių kūrėjų veiklą bei tai, kaip debesija gali padėti įveikti įvairius jiems kylančius sunkumus: 

* Didelių duomenų kiekių saugojimas: užuot pirkę, valdę ir saugoję didelius serverius, galite saugoti duomenis tiesiogiai debesijoje, naudodami tokius sprendimus kaip Azure Cosmos DB, Azure SQL Database ir Azure Data Lake Storage.
* Duomenų integravimas: duomenų integravimas yra esminė duomenų mokslo dalis, leidžianti pereiti nuo duomenų rinkimo prie veiksmų. Naudodamiesi debesijoje teikiamomis duomenų integravimo paslaugomis, galite rinkti, transformuoti ir integruoti duomenis iš įvairių šaltinių į vieną duomenų saugyklą, pasitelkdami Data Factory. 
* Duomenų apdorojimas: dideliems duomenų kiekiams apdoroti reikia daug skaičiavimo galios, o ne visi turi pakankamai galingas mašinas. Todėl daugelis renkasi tiesiogiai pasitelkti didžiulę debesijos skaičiavimo galią savo sprendimams vykdyti ir diegti. 
* Duomenų analitikos paslaugų naudojimas: debesijos paslaugos, tokios kaip Azure Synapse Analytics, Azure Stream Analytics ir Azure Databricks, padeda paversti duomenis įžvalgomis, kuriomis galima remtis priimant sprendimus. 
* Mašininio mokymosi ir duomenų analizės paslaugų naudojimas: užuot pradėję nuo nulio, galite naudoti debesijos paslaugų teikėjo siūlomus mašininio mokymosi algoritmus, pavyzdžiui, AzureML. Taip pat galite naudoti kognityvines paslaugas, tokias kaip kalbos vertimas į tekstą, teksto vertimas į kalbą, kompiuterinė rega ir kitas.

## Mokymosi tikslai ir būtinos žinios

Remdamiesi duomenų gyvavimo ciklu, paaiškinkite, kada naudingi nuotoliniai skaičiavimo ištekliai/ir saugykla,
palyginkite debesijos paslaugų atsakomybes ir išlaidas bei nustatykite, kada pakanka vietinės
analizės. Tai skaitymo ir/tiriamųjų darbų pamoka: paskyros, diegimo
ar mokamų išteklių nereikia. Kitos dvi pamokos toliau nagrinėja Azure Machine
Learning klasikinį lentelinių duomenų mašininį mokymąsi.

## Duomenų mokslo debesijoje pavyzdžiai 

Kad tai būtų konkrečiau, aptarkime kelis scenarijus. 
 
### Nuotaikų socialiniuose tinkluose analizė realiuoju laiku

Tai istorinės architektūros iliustracija, o ne vykdoma užduotis. Šios
kurso peržiūros metu (2026 m. gruodžio 11 d.), tiesioginiams X/Twitter duomenims reikia atskirai gauti
patvirtintą API prieigą, įvertinti naudojimo sąlygas, privatumą,/sutikimo sprendimus ir kainas. Azure srautinio duomenų apdorojimo
ištekliai taip pat gali kainuoti. Šios pamokos tiriamajai užduočiai jų neparenkite; projekto aptarimui
naudokite tinkamai licencijuotą statinį pavyzdį.

Pradėsime nuo scenarijaus, kurį dažnai nagrinėja pradedantieji mokytis mašininio mokymosi: nuotaikų socialiniuose tinkluose analizės realiuoju laiku. 

Tarkime, valdote naujienų svetainę ir norite panaudoti tiesioginius duomenis, kad suprastumėte, koks turinys galėtų dominti jūsų skaitytojus. Tam galite sukurti programą, kuri realiuoju laiku analizuoja nuotaikas pagal Twitter įrašus jūsų skaitytojams aktualiomis temomis. 

Pagrindiniai rodikliai, kuriuos stebėsite, yra tviterio žinučių konkrečiomis temomis (saigtažymių) kiekis ir nuotaikos, nustatomos analitikos įrankiais, analizuojančiais nurodytas temas. 

Šiam projektui sukurti reikia atlikti šiuos veiksmus: 

* Sukurkite įvykių telkinį srautiniams duomenims priimti; jis rinks duomenis iš Twitter 
* Sukonfigūruokite ir paleiskite Twitter kliento programą, kuri iškvies Twitter Streaming API 
* Sukurkite Stream Analytics užduotį 
* Nurodykite užduoties įvestį ir užklausą 
* Sukurkite išvesties paskirties vietą ir nurodykite užduoties išvestį 
* Paleiskite užduotį 

Norėdami pamatyti visą procesą, peržiūrėkite [dokumentaciją](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Mokslinių straipsnių analizė

Panagrinėkime kitą projektą, kurį sukūrė [Dmitry Soshnikov](http://soshnikov.com), vienas iš šios mokymo programos autorių. 

Dmitry sukūrė įrankį COVID-19 straipsniams analizuoti. Išnagrinėję šį projektą pamatysite, kaip galima sukurti įrankį, kuris iš mokslinių straipsnių ištraukia žinias, suteikia įžvalgų ir padeda tyrėjams veiksmingai naršyti didelėse straipsnių kolekcijose.

Apžvelkime skirtingus tam naudotus veiksmus: 

* Informacijos ištraukimas ir išankstinis apdorojimas naudojant [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Naudojant [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) apdorojimui lygiagretinti
* Informacijos saugojimas ir užklausų vykdymas naudojant [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Sukurkite interaktyvią duomenų tyrinėjimo ir vizualizavimo ataskaitų sritį naudodami Power BI

Visą procesą rasite [Dmitry tinklaraštyje](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Kaip matote, duomenų mokslui atlikti galime įvairiai pasitelkti debesijos paslaugas. 

## Išnaša

Šaltiniai:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Testas po pamokos

## [Testas po pamokos](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Užduotis

[Rinkos tyrimas](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->