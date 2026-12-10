# Opredelitev podatkovne znanosti

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Opredelitev podatkovne znanosti – _Sketchnote avtorja [@nitya](https://twitter.com/nitya)_               |

---

[![Videoposnetek o opredelitvi podatkovne znanosti](../../../../translated_images/sl/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Kaj so podatki?
V vsakdanjem življenju smo nenehno obdani s podatki. Besedilo, ki ga trenutno berete, je podatek. Seznam telefonskih številk vaših prijateljev v pametnem telefonu je podatek, prav tako pa je podatek tudi trenutni čas, prikazan na vaši uri. Ljudje s podatki naravno ravnamo tako, da preštevamo denar, ki ga imamo, ali pišemo pisma prijateljem.

Vendar so podatki postali veliko pomembnejši z nastankom računalnikov. Glavna naloga računalnikov je izvajanje izračunov, za to pa potrebujejo podatke. Zato moramo razumeti, kako računalniki shranjujejo in obdelujejo podatke.

Z razmahom interneta se je povečala vloga računalnikov kot naprav za ravnanje s podatki. Če dobro pomislite, računalnike zdaj vse pogosteje uporabljamo za obdelavo podatkov in komunikacijo, ne pa za dejansko računanje. Ko prijatelju pošljemo e-pošto ali na internetu poiščemo informacije, podatke v bistvu ustvarjamo, shranjujemo, prenašamo in obdelujemo.
> Se spomnite, kdaj ste nazadnje uporabili računalnik za dejanski izračun? 

## Kaj je podatkovna znanost?

Na [Wikipediji](https://en.wikipedia.org/wiki/Data_science), **podatkovna znanost** je opredeljena kot *znanstveno področje, ki uporablja znanstvene metode za pridobivanje znanja in spoznanj iz strukturiranih in nestrukturiranih podatkov ter za uporabo znanja in uporabnih spoznanj iz podatkov na številnih področjih uporabe*. 

Ta opredelitev poudarja naslednje pomembne vidike podatkovne znanosti:

* Glavni cilj podatkovne znanosti je **pridobiti znanje** iz podatkov, z drugimi besedami – **razumeti** podatke, odkriti skrite povezave in zgraditi **model**.
* Podatkovna znanost uporablja **znanstvene metode**, kot sta verjetnost in statistika. Ko se je pravzaprav prvič pojavil izraz *podatkovna znanost* so nekateri trdili, da gre zgolj za novo, privlačnejše ime za statistiko. Danes je jasno, da je to področje veliko širše.    
* Pridobljeno znanje je treba uporabiti za oblikovanje **uporabnih spoznanj**, torej praktičnih spoznanj, ki jih lahko uporabite v resničnih poslovnih okoliščinah.
* Obdelovati moramo tako **strukturirane** kot tudi **nestrukturirane** podatke. O različnih vrstah podatkov bomo več govorili pozneje v tem tečaju.
* **Področje uporabe** je pomemben pojem, podatkovni znanstveniki pa pogosto potrebujejo vsaj nekaj strokovnega znanja s področja obravnavanega problema, na primer s področja financ, medicine, trženja itd.

> Drug pomemben vidik podatkovne znanosti je preučevanje načinov zbiranja, shranjevanja in obdelave podatkov z računalniki. Statistika nam daje matematične temelje, podatkovna znanost pa matematične koncepte uporablja za pridobivanje spoznanj iz podatkov.

Eden od načinov (za katerega je zaslužen [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) je obravnavati podatkovno znanost kot ločeno paradigmo znanosti:
* **Empirična**, pri kateri se zanašamo predvsem na opazovanja in rezultate poskusov
* **Teoretična**, pri kateri novi koncepti izhajajo iz obstoječega znanstvenega znanja
* **Računska**, pri kateri na podlagi računskih poskusov odkrivamo nova načela
* **Podatkovno vodena**, ki temelji na odkrivanju povezav in vzorcev v podatkih  

## Druga sorodna področja

Ker so podatki vseprisotni, je tudi podatkovna znanost široko področje, ki se prepleta s številnimi drugimi disciplinami.

<dl>
<dt>Podatkovne zbirke</dt>
<dd>
Pomembno je razmisliti o tem, <b>kako shraniti</b> podatke oziroma kako jih strukturirati, da jih bomo lahko hitreje obdelovali. Obstajajo različne vrste podatkovnih zbirk za shranjevanje strukturiranih in nestrukturiranih podatkov, ki jih <a href="../../2-Working-With-Data/README.md">bomo obravnavali v tem tečaju</a>.
</dd>
<dt>Veliki podatki</dt>
<dd>
Pogosto moramo shraniti in obdelati zelo velike količine podatkov z razmeroma preprosto strukturo. Za shranjevanje takih podatkov na porazdeljen način v računalniški gruči in njihovo učinkovito obdelavo so na voljo posebni pristopi in orodja.
</dd>
<dt>Strojno učenje</dt>
<dd>
Podatke lahko razumemo tudi tako, da <b>zgradimo model</b> ki bo lahko napovedal želeni izid. Razvijanje modelov iz podatkov se imenuje <b>strojno učenje</b>. Več o tem lahko izveste v našem učnem načrtu <a href="https://aka.ms/ml-beginners">Strojno učenje za začetnike</a> .
</dd>
<dt>Umetna inteligenca</dt>
<dd>
Umetna inteligenca (UI) se prav tako opira na podatke in vključuje gradnjo zelo zapletenih modelov, ki posnemajo človeške miselne procese. Strojno učenje je eno od področij umetne inteligence. Metode umetne inteligence nam pogosto omogočajo, da nestrukturirane podatke (npr. naravni jezik) pretvorimo v strukturirana spoznanja.
</dd>
<dt>Vizualizacija</dt>
<dd>
Ogromne količine podatkov so človeku nerazumljive, ko pa na njihovi podlagi ustvarimo uporabne vizualizacije, lahko podatke bolje razumemo in iz njih izpeljemo nekaj sklepov. Zato je pomembno poznati številne načine vizualizacije informacij – o njih bomo govorili v <a href="../../3-Data-Visualization/README.md">3. poglavju</a> našega tečaja. Med sorodna področja sodita tudi <b>infografika</b>in <b>interakcija med človekom in računalnikom</b> na splošno. 
</dd>
</dl>

## Vrste podatkov

Kot smo že omenili, so podatki povsod. Zbrati jih moramo le na pravi način!  Koristno je razlikovati med **strukturiranimi** in **nestrukturiranimi** podatki. Prvi so navadno predstavljeni v dobro strukturirani obliki, pogosto kot ena ali več tabel, drugi pa so zgolj zbirka datotek. Včasih govorimo tudi o **polstrukturiranih** podatkih, ki imajo določeno strukturo, vendar se ta lahko zelo razlikuje.

| Strukturirani                                                                   | Polstrukturirani                                                                                | Nestrukturirani                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Seznam ljudi z njihovimi telefonskimi številkami                                      | Strani Wikipedije s povezavami                                                                     | Besedilo Enciklopedije Britannica        |
| Temperatura v vseh prostorih stavbe vsako minuto v zadnjih 20 letih | Zbirka znanstvenih člankov v formatu JSON z avtorji, datumom objave in povzetkom | Mapa v skupni rabi s korporativnimi dokumenti     |
| Podatki o starosti in spolu vseh ljudi, ki vstopijo v stavbo                  | Spletne strani                                                                                 | Surov videoposnetek nadzorne kamere |

## Kje pridobiti podatke

Možnih virov podatkov je veliko in vseh ne bo mogoče našteti! Vseeno omenimo nekaj običajnih virov, kjer lahko pridobite podatke:

* **Strukturirani**
  - **internet stvari** (IoT), vključno s podatki različnih senzorjev, na primer temperaturnih ali tlačnih senzorjev, zagotavlja veliko uporabnih podatkov. Če je na primer poslovna stavba opremljena s senzorji IoT, lahko samodejno upravljamo ogrevanje in razsvetljavo ter tako zmanjšamo stroške. 
  - **Ankete** ki jih uporabnike prosimo izpolniti po nakupu ali obisku spletnega mesta.
  - **Analiza vedenja** nam lahko na primer pomaga razumeti, kako daleč uporabnik pride na spletnem mestu in zakaj ga običajno zapusti.
* **Nestrukturirani**
  - **Tekstovna besedila** so lahko bogat vir spoznanj, na primer splošne **ocene sentimenta**, ali pridobivanja ključnih besed in semantičnega pomena.
  - **Slike** ali **videoposnetki**. Videoposnetek nadzorne kamere lahko uporabimo za oceno prometa na cesti in ljudi opozorimo na morebitne zastoje.
  - Dnevniki **spletnega strežnika** nam lahko pomagajo ugotoviti, katere strani našega spletnega mesta so najpogosteje obiskane in koliko časa si jih uporabniki ogledujejo.
* Polstrukturirani
  - **Grafi družbenih omrežij** so lahko odličen vir podatkov o osebnostih uporabnikov in morebitni učinkovitosti širjenja informacij.
  - Ko imamo zbirko fotografij z zabave, lahko poskusimo izluščiti podatke o **skupinski dinamiki** tako, da sestavimo graf ljudi, ki se fotografirajo drug z drugim.

Če poznate različne možne vire podatkov, lahko razmislite o različnih primerih, v katerih bi lahko s tehnikami podatkovne znanosti bolje razumeli okoliščine in izboljšali poslovne procese. 

## Kaj lahko počnemo s podatki

V podatkovni znanosti se osredotočamo na naslednje korake na poti podatkov:

<dl>
<dt>1) Pridobivanje podatkov</dt>
<dd>
Prvi korak je zbiranje podatkov. V mnogih primerih je to lahko preprost postopek, na primer ko podatki iz spletne aplikacije prispejo v podatkovno zbirko, včasih pa moramo uporabiti posebne tehnike. Podatkov iz senzorjev IoT je lahko na primer ogromno, zato je priporočljivo za njihovo zbiranje pred nadaljnjo obdelavo uporabiti vmesne točke, kot je IoT Hub.
</dd>
<dt>2) Shranjevanje podatkov</dt>
<dd>
Shranjevanje podatkov je lahko zahtevno, zlasti pri velikih podatkih. Pri odločanju o načinu shranjevanja je smiselno predvideti, kako bomo želeli podatke poizvedovati v prihodnosti. Podatke lahko shranjujemo na več načinov:
<ul>
<li>Relacijska podatkovna zbirka hrani zbirko tabel in za poizvedovanje po njih uporablja poseben jezik, imenovan SQL. Tabele so navadno razvrščene v različne skupine, imenovane sheme. V mnogih primerih moramo podatke iz izvirne oblike pretvoriti, da ustrezajo shemi.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">Podatkovna zbirka NoSQL</a> na primer <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, za podatke ne predpisuje shem in omogoča shranjevanje kompleksnejših podatkov, na primer hierarhičnih dokumentov JSON ali grafov. Vendar podatkovne zbirke NoSQL nimajo tako zmogljivih možnosti poizvedovanja kot SQL in ne morejo uveljavljati referenčne celovitosti, torej pravil o strukturi podatkov v tabelah in povezavah med njimi.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Podatkovno jezero</a> se uporablja za velike zbirke podatkov v surovi, nestrukturirani obliki. Podatkovna jezera se pogosto uporabljajo pri velikih podatkih, kadar vseh podatkov ni mogoče shraniti na enem računalniku in jih je treba shranjevati ter obdelovati v gruči strežnikov. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> je format podatkov, ki se pogosto uporablja skupaj z velikimi podatki.</li> 
</ul>
</dd>
<dt>3) Obdelava podatkov</dt>
<dd>
To je najzanimivejši del poti podatkov, ki vključuje pretvorbo podatkov iz njihove izvirne oblike v obliko, primerno za vizualizacijo/in učenje modelov. Pri delu z nestrukturiranimi podatki, kot so besedila ali slike, bomo morda morali uporabiti tehnike umetne inteligence za pridobivanje <b>značilk</b> iz podatkov in njihovo pretvorbo v strukturirano obliko.
</dd>
<dt>4) Vizualizacija / Človeški uvidi</dt>
<dd>
Za razumevanje podatkov jih moramo pogosto vizualizirati. Če imamo na voljo različne tehnike vizualizacije, lahko poiščemo ustrezen prikaz, ki nam pomaga priti do spoznanja. Podatkovni znanstvenik mora pogosto »igrati se s podatki«: večkrat jih vizualizirati in iskati povezave. Za preverjanje hipoteze ali dokazovanje korelacije med različnimi podatki lahko uporabimo tudi statistične metode.   
</dd>
<dt>5) Učenje napovednega modela</dt>
<dd>
Ker je končni cilj podatkovne znanosti omogočiti sprejemanje odločitev na podlagi podatkov, lahko uporabimo tehnike <a href="http://github.com/microsoft/ml-for-beginners">strojnega učenja</a> za izdelavo napovednega modela. Nato ga lahko uporabimo za napovedi na podlagi novih naborov podatkov s podobno strukturo.
</dd>
</dl>

Seveda so lahko glede na konkretne podatke nekateri koraki izpuščeni (npr. kadar podatke že imamo v podatkovni zbirki ali kadar nam ni treba učiti modela), nekateri koraki pa se lahko večkrat ponovijo (na primer obdelava podatkov).

## Digitalizacija in digitalna preobrazba

V zadnjem desetletju so mnoga podjetja začela razumeti pomen podatkov pri sprejemanju poslovnih odločitev. Za uporabo načel podatkovne znanosti pri vodenju podjetja je treba najprej zbrati nekaj podatkov, torej poslovne procese pretvoriti v digitalno obliko. Temu pravimo **digitalizacija**.  Uporaba tehnik podatkovne znanosti na teh podatkih za usmerjanje odločitev lahko privede do znatnega povečanja produktivnosti (ali celo preusmeritve poslovanja), kar imenujemo **digitalna preobrazba**.

Oglejmo si primer. Predpostavimo, da imamo tečaj podatkovne znanosti (podoben temu) ki ga izvajamo prek spleta za študente in ga želimo izboljšati s pomočjo podatkovne znanosti. Kako bi se tega lotili?

Začnemo lahko z vprašanjem: »Kaj lahko digitaliziramo?« Najpreprosteje bi bilo meriti čas, ki ga vsak študent potrebuje za dokončanje posameznega modula, in pridobljeno znanje oceniti s kvizom z več možnimi odgovori na koncu vsakega modula. Če izračunamo povprečni čas reševanja za vse študente, lahko ugotovimo, kateri moduli jim povzročajo največ težav, in jih poskusimo poenostaviti.

> Lahko bi trdili, da ta pristop ni idealen, saj so moduli lahko različno dolgi. Verjetno bi bilo pravičneje čas deliti z dolžino modula (izraženo s številom znakov)in namesto tega primerjati te vrednosti.

Ko začnemo analizirati rezultate testov z vprašanji izbirnega tipa, lahko poskusimo ugotoviti, katere koncepte učenci težko razumejo, in te informacije uporabimo za izboljšanje vsebine. Da bi to dosegli, moramo teste zasnovati tako, da se vsako vprašanje nanaša na določen koncept ali sklop znanja.

Če želimo analizo še bolj zaplesti, lahko primerjamo čas, porabljen za posamezen modul, s starostno skupino učencev. Morda bomo ugotovili, da nekatere starostne skupine za dokončanje modula potrebujejo neprimerno veliko časa ali da učenci odnehajo, še preden ga dokončajo. To nam lahko pomaga pri pripravi starostnih priporočil za modul in zmanjšanju nezadovoljstva zaradi napačnih pričakovanj.

## 🚀 Izziv

V tem izzivu bomo s pomočjo besedil poskusili poiskati koncepte, povezane s področjem podatkovne znanosti. Prenesli in obdelali bomo članek Wikipedije o podatkovni znanosti, nato pa ustvarili oblak besed, kot je ta:

![Oblak besed za podatkovno znanost](../../../../translated_images/sl/ds_wordcloud.664a7c07dca57de0.webp)

Obiščite [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') in si oglejte kodo. Kodo lahko tudi zaženete in v realnem času spremljate, kako izvaja vse pretvorbe podatkov.

> Če ne veste, kako zagnati kodo v Jupyter Notebooku, si oglejte [ta članek](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Naloge

* **Naloga 1**: Spremenite zgornjo kodo in poiščite povezane koncepte s področij **velikih podatkov** in **strojnega učenja**
* **Naloga 2**: [Razmislite o primerih uporabe podatkovne znanosti](assignment.md)

## Zasluge

To lekcijo je s ♥️ pripravila [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->