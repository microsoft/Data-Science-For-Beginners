# Andmeteaduse määratlemine

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Andmeteaduse määratlemine – _Sketšimärkmed: [@nitya](https://twitter.com/nitya)_               |

---

[![Andmeteaduse määratlemise video](../../../../translated_images/et/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Mis on andmed?
Igapäevaelus ümbritsevad meid pidevalt andmed. Tekst, mida praegu loed, on andmed.  Sinu nutitelefonis olev sõprade telefoninumbrite loend on samuti andmed, nagu ka kellal kuvatav praegune kellaaeg. Inimestena kasutame andmeid loomulikul viisil, näiteks loendame oma raha või kirjutame sõpradele kirju.

Arvutite loomisega muutusid andmed aga palju kriitilisemaks.  Arvutite peamine ülesanne on teha arvutusi, kuid selleks vajavad nad andmeid.  Seega peame mõistma, kuidas arvutid andmeid salvestavad ja töötlevad.

Interneti levikuga suurenes arvutite roll andmetöötlusseadmetena.  Kui järele mõelda, kasutame nüüd arvuteid üha rohkem andmete töötlemiseks ja suhtlemiseks, mitte niivõrd arvutuste tegemiseks. Kui kirjutame sõbrale e-kirja või otsime Internetist teavet, siis loome, salvestame, edastame ja töötleme sisuliselt andmeid.
> Kas mäletad, millal viimati kasutasid arvutit millegi arvutamiseks? 

## Mis on andmeteadus?

[Wikipedias](https://en.wikipedia.org/wiki/Data_science) määratletakse **andmeteadust** kui *teadusvaldkonda, mis kasutab teaduslikke meetodeid struktureeritud ja struktureerimata andmetest teadmiste ja arusaamade ammutamiseks ning rakendab andmetest saadud teadmisi ja praktilisi arusaamu paljudes rakendusvaldkondades*. 

See määratlus toob esile andmeteaduse järgmised olulised aspektid:

* Andmeteaduse peamine eesmärk on **andmetest teadmiste ammutamine** ehk teisisõnu andmete **mõistmine**, peidetud seoste leidmine ja **mudeli** loomine.
* Andmeteadus kasutab **teaduslikke meetodeid**, näiteks tõenäosusteooriat ja statistikat.  Kui mõiste *andmeteadus* esmakordselt kasutusele võeti, väitsid mõned inimesed, et andmeteadus on lihtsalt statistika uus ja uhke nimetus.  Tänapäeval on selgeks saanud, et see valdkond on palju laiem.    
* Saadud teadmisi tuleks kasutada **praktiliste arusaamade** loomiseks, st selliste praktiliste arusaamade jaoks, mida saab rakendada reaalsetes äriolukordades.
* Peaksime suutma töötada nii **struktureeritud** kui ka **struktureerimata** andmetega.  Andmetüüpide juurde tuleme kursuse jooksul hiljem tagasi.
* **Rakendusvaldkond** on oluline mõiste ning andmeteadlastel peab sageli olema vähemalt teatav asjatundlikkus probleemi valdkonnas, näiteks rahanduses, meditsiinis, turunduses jne.

> Andmeteaduse teine oluline aspekt on uurida, kuidas saab andmeid arvutite abil koguda, salvestada ja töödelda.  Statistika annab meile matemaatilised alused, andmeteadus aga rakendab matemaatilisi mõisteid, et andmetest tegelikult arusaamu tuletada.

Üks viis andmeteaduse käsitlemiseks (mida omistatakse [Jim Grayle](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) on pidada seda eraldiseisvaks teadusparadigmaks:
* **Empiiriline**, kus tugineme peamiselt vaatlustele ja katsete tulemustele
* **Teoreetiline**, kus olemasolevatest teadmistest kujunevad uued mõisted
* **Arvutuslik**, kus avastame uusi põhimõtteid arvutuskatsete põhjal
* **Andmepõhine**, mis põhineb andmetest seoste ja mustrite avastamisel  

## Teised seotud valdkonnad

Kuna andmeid leidub kõikjal, on ka andmeteadus ise lai valdkond, mis puudutab paljusid teisi erialasid.

<dl>
<dt>Andmebaasid</dt>
<dd>
Oluline küsimus on, <b>kuidas andmeid salvestada</b>, st kuidas neid struktureerida, et neid saaks kiiremini töödelda.  Olemas on eri tüüpi andmebaase, mis salvestavad struktureeritud ja struktureerimata andmeid; nendega <a href="../../2-Working-With-Data/README.md">tutvume kursuse jooksul</a>.
</dd>
<dt>Suurandmed</dt>
<dd>
Sageli peame salvestama ja töötlema väga suuri andmehulki, mille struktuur on suhteliselt lihtne.  Nende andmete hajutatud salvestamiseks arvutiklastris ja tõhusaks töötlemiseks on olemas spetsiaalsed lähenemisviisid ja tööriistad.
</dd>
<dt>Masinõpe</dt>
<dd>
Üks viis andmete mõistmiseks on <b>luua mudel</b>, mis suudab soovitud tulemust ennustada.  Andmetest mudelite loomist nimetatakse <b>masinõppeks</b>. Selle kohta lisateabe saamiseks võid tutvuda meie <a href="https://aka.ms/ml-beginners">algajatele mõeldud masinõppe</a> õppekavaga.
</dd>
<dt>Tehisintellekt</dt>
<dd>
Tehisintellekt (AI) tugineb samuti andmetele ning hõlmab suure keerukusega mudelite loomist, mis jäljendavad inimese mõtteprotsesse.  Masinõpe on üks tehisintellekti valdkond. Tehisintellekti meetodid võimaldavad meil sageli struktureerimata andmetest (nt loomulikust keelest) struktureeritud arusaamu tuletada.
</dd>
<dt>Visualiseerimine</dt>
<dd>
Inimene ei suuda tohutuid andmehulki mõista, kuid kui loome nende andmete põhjal kasulikke visualiseeringuid, saame andmetest paremini aru ja järeldusi teha. Seega on oluline tunda paljusid teabe visualiseerimise viise – seda käsitleme kursuse <a href="../../3-Data-Visualization/README.md">3. osas</a>. Seotud valdkondade hulka kuuluvad ka <b>infograafika</b> ja üldiselt <b>inimese ja arvuti suhtlus</b>. 
</dd>
</dl>

## Andmetüübid

Nagu juba mainisime, leidub andmeid kõikjal.  Peame need lihtsalt õigel viisil salvestama!  Kasulik on eristada **struktureeritud** ja **struktureerimata** andmeid. Esimesed on tavaliselt esitatud hästi struktureeritud kujul, sageli tabeli või tabelite kogumina, teised aga on lihtsalt failide kogum.  Mõnikord räägime ka **poolstruktureeritud** andmetest, millel on mingisugune struktuur, kuid see võib suuresti varieeruda.

| Struktureeritud                                                                   | Poolstruktureeritud                                                                                | Struktureerimata                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Inimeste loend koos nende telefoninumbritega                                      | Linkidega Wikipedia leheküljed                                                                     | Encyclopædia Britannica tekst        |
| Temperatuur hoone kõigis ruumides iga minuti järel viimase 20 aasta jooksul | Teadustööde kogu JSON-vormingus koos autorite, avaldamiskuupäeva ja kokkuvõttega | Ettevõtte dokumentidega failijagamisruum     |
| Kõigi hoonesse sisenevate inimeste vanuse ja soo andmed                  | Interneti-leheküljed                                                                                 | Valvekaamera töötlemata videovoog |

## Kust andmeid saada

Andmetel on palju võimalikke allikaid ja neid kõiki pole võimalik loetleda! Mainime aga mõningaid tüüpilisi kohti, kust andmeid saada:

* **Struktureeritud**
  - **Asjade internet** (IoT), sealhulgas eri andurite, näiteks temperatuuri- või rõhuandurite andmed, pakub palju kasulikku teavet.  Näiteks kui büroohoone on varustatud IoT-anduritega, saame kulude minimeerimiseks kütmist ja valgustust automaatselt juhtida. 
  - **Küsitlused**, mille palume kasutajatel täita pärast ostu sooritamist või veebisaidi külastamist.
  - **Käitumise analüüs** aitab näiteks mõista, kui süvitsi kasutaja saidil liigub ja mis on tavaliselt saidilt lahkumise põhjus.
* **Struktureerimata**
  - **Tekstid** võivad olla rikkalik arusaamade allikas, näiteks üldise **sentimendiskoori** leidmiseks või märksõnade ja semantilise tähenduse eraldamiseks.
  - **Pildid** või **video**. Valvekaamera videopilti saab kasutada liiklustiheduse hindamiseks teel ja inimeste hoiatamiseks võimalike liiklusummikute eest.
  - Veebiserveri **logide** abil saab teada, milliseid meie saidi lehti külastatakse kõige sagedamini ja kui kaua seal viibitakse.
* Poolstruktureeritud
  - **Sotsiaalvõrgustike** graafikud võivad olla suurepärane teabeallikas kasutajate isiksuse ja teabe levitamise võimaliku tõhususe kohta.
  - Kui meil on peolt terve hulk fotosid, võime proovida eraldada **rühmadünaamika** andmeid, luues graafiku inimestest, kes üksteisest pilte teevad.

Teades andmete erinevaid võimalikke allikaid, võid mõelda eri olukordadele, kus andmeteaduse tehnikaid saab rakendada olukorra paremaks mõistmiseks ja äriprotsesside täiustamiseks. 

## Mida saab andmetega teha

Andmeteaduses keskendume andmete teekonna järgmistele etappidele:

<dl>
<dt>1) Andmete hankimine</dt>
<dd>
Esimene samm on andmete kogumine.  Paljudel juhtudel on see lihtne protsess, näiteks andmete saabumine veebirakendusest andmebaasi, kuid mõnikord tuleb kasutada spetsiaalseid tehnikaid. Näiteks võib IoT-anduritest saabuvate andmete hulk olla tohutu, mistõttu on hea tava kasutada puhverdavaid lõpp-punkte, näiteks IoT Hubi, et koguda kõik andmed enne nende edasist töötlemist.
</dd>
<dt>2) Andmete salvestamine</dt>
<dd>
Andmete salvestamine võib olla keeruline, eriti suurandmete puhul.  Andmete salvestamise üle otsustades tasub ette mõelda, kuidas soovid neid tulevikus pärida.  Andmeid saab salvestada mitmel viisil:
<ul>
<li>Relatsiooniandmebaas salvestab tabelite kogu ja kasutab nende pärimiseks spetsiaalset keelt nimega SQL. Tavaliselt korraldatakse tabelid eri rühmadesse, mida nimetatakse skeemideks. Paljudel juhtudel tuleb andmed algsest vormist skeemiga sobivasse vormi teisendada.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a>-andmebaas, näiteks <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, ei kehtesta andmetele skeeme ning võimaldab salvestada keerukamaid andmeid, näiteks hierarhilisi JSON-dokumente või graafe. NoSQL-andmebaasidel pole aga SQL-i rikkalikke päringuvõimalusi ning need ei saa tagada viiteterviklust ehk reegleid selle kohta, kuidas andmed tabelites struktureeritakse ja millised on tabelitevahelised seosed.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Andmejärve</a> salvestusruumi kasutatakse suurte töötlemata ja struktureerimata andmete kogude jaoks. Andmejärvi kasutatakse sageli suurandmete puhul, kui kõik andmed ei mahu ühte arvutisse ning neid tuleb salvestada ja töödelda serveriklastris. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> on andmevorming, mida kasutatakse sageli koos suurandmetega.</li> 
</ul>
</dd>
<dt>3) Andmete töötlemine</dt>
<dd>
See on andmete teekonna kõige põnevam etapp, kus andmed teisendatakse algsest vormist visualiseerimiseks või mudeli treenimiseks sobivasse vormi.  Struktureerimata andmete, näiteks teksti või piltidega töötades peame võib-olla kasutama andmetest <b>tunnuste</b> eraldamiseks tehisintellekti tehnikaid, teisendades need seeläbi struktureeritud vormi.
</dd>
<dt>4) Visualiseerimine / inimeste arusaamad</dt>
<dd>
Andmete mõistmiseks tuleb neid sageli visualiseerida.  Kui meie tööriistakastis on palju erinevaid visualiseerimistehnikaid, saame valida õige vaate, et mõni arusaam esile tuua.  Andmeteadlane peab sageli andmetega katsetama, neid korduvalt visualiseerima ja seoseid otsima.  Samuti võime kasutada statistilisi meetodeid hüpoteesi kontrollimiseks või andmeosade vahelise korrelatsiooni tõestamiseks.   
</dd>
<dt>5) Ennustusmudeli treenimine</dt>
<dd>
Kuna andmeteaduse lõppeesmärk on võimaldada andmete põhjal otsuseid teha, võime ennustusmudeli loomiseks kasutada <a href="http://github.com/microsoft/ml-for-beginners">masinõppe</a> tehnikaid.  Seejärel saame mudeli abil teha ennustusi uute sarnase struktuuriga andmekogumite põhjal.
</dd>
</dl>

Muidugi võib sõltuvalt konkreetsetest andmetest mõni etapp puududa (nt kui andmed on juba andmebaasis või kui mudelit pole vaja treenida) või mõnda etappi võib korrata mitu korda (näiteks andmete töötlemist).

## Digitaliseerimine ja digiüleminek

Viimase kümne aasta jooksul on paljud ettevõtted hakanud mõistma andmete tähtsust äriotsuste tegemisel.  Andmeteaduse põhimõtete rakendamiseks ettevõtte juhtimisel tuleb kõigepealt koguda andmeid ehk äriprotsessid digitaalsesse vormi viia. Seda nimetatakse **digitaliseerimiseks**.  Andmeteaduse tehnikate rakendamine nende andmete põhjal otsuste suunamiseks võib tootlikkust märkimisväärselt suurendada (või isegi muuta ettevõtte suunda) ning seda nimetatakse **digiüleminekuks**.

Vaatame üht näidet.  Oletame, et meil on andmeteaduse kursus (nagu see), mida pakume õpilastele veebis, ja soovime seda andmeteaduse abil täiustada.  Kuidas saaksime seda teha?

Alustuseks võiksime küsida: „Mida saab digitaliseerida?”  Kõige lihtsam oleks mõõta, kui kaua kulub igal õpilasel iga mooduli läbimiseks, ning hinnata omandatud teadmisi iga mooduli lõpus valikvastustega testi abil. Arvutades kõigi õpilaste keskmise mooduli läbimiseks kuluva aja, saame teada, millised moodulid on õpilastele kõige keerulisemad, ja püüda neid lihtsustada.

> Võib väita, et see lähenemisviis pole ideaalne, sest moodulid võivad olla eri pikkusega.  Tõenäoliselt oleks õiglasem jagada kulunud aeg mooduli pikkusega (märkide arvuga) ja võrrelda hoopis neid väärtusi.

Kui hakkame valikvastustega testide tulemusi analüüsima, saame püüda kindlaks teha, milliste mõistete mõistmisega on õpilastel raskusi, ja kasutada seda teavet sisu täiustamiseks. Selleks peame testid kavandama nii, et iga küsimus oleks seotud kindla mõiste või teadmisteplokiga.

Kui tahame asja veelgi keerulisemaks teha, võime kõrvutada iga mooduli läbimiseks kulunud aega õpilaste vanuserühmaga. Võime avastada, et mõne vanuserühma puhul kulub mooduli läbimiseks ebamõistlikult palju aega või et õpilased katkestavad enne selle lõpetamist. See aitab meil anda moodulile vanusesoovitusi ja vähendada inimeste rahulolematust valede ootuste tõttu.

## 🚀 Väljakutse

Selles väljakutses püüame tekstide põhjal leida andmeteaduse valdkonnaga seotud mõisteid. Võtame Wikipedia artikli andmeteaduse kohta, laadime teksti alla ja töötleme seda ning koostame seejärel sellise sõnapilve:

![Andmeteaduse sõnapilv](../../../../translated_images/et/ds_wordcloud.664a7c07dca57de0.webp)

Koodi lugemiseks külasta [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore'). Võid ka koodi käivitada ja vaadata, kuidas see kõiki andmete teisendusi reaalajas teeb.

> Kui sa ei tea, kuidas Jupyter Notebookis koodi käivitada, vaata [seda artiklit](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Ülesanded

* **Ülesanne 1**: Muuda ülaltoodud koodi, et leida **suurandmete** ja **masinõppe** valdkondadega seotud mõisteid
* **Ülesanne 2**: [Mõtle andmeteaduse stsenaariumidele](assignment.md)

## Tänusõnad

Selle õppetunni autor on ♥️ [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->